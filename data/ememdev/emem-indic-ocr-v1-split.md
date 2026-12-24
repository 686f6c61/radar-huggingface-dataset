# ememdev/emem-indic-ocr-v1-split

## Resumen

emem Indic OCR v1 split es una variante de inferencia dividida del modelo de OCR emem Indic OCR v1, desarrollado por ememdev. El modelo original es un sistema de reconocimiento óptico de caracteres para 22 lenguas de la India y el inglés, basado en un ajuste fino con LoRA sobre altslate/indic-ocr-0.9b. Esta versión parte el modelo en dos mitades independientes: un codificador visual y proyector de 439 M de parámetros que se ejecuta en el dispositivo del usuario, y un decodificador de lenguaje de 467 M de parámetros que se ejecuta en un lector de confianza. El objetivo es permitir leer páginas sin enviar la imagen original: solo se transmite una incrustación de unos 750 KB, cifrada con HPKE y firmada con Ed25519.

La relevancia de esta variante radica en su enfoque de privacidad de extremo a extremo para OCR en dispositivos. La incrustación se sella con HPKE (RFC 9180, X25519, HKDF-SHA256, ChaCha20-Poly1305) y la firma el dispositivo con una clave Ed25519, de modo que relés, colas, registros y copias intermedias solo ven un sobre cifrado. El modelo base reporta una precisión de palabra del 71,07 % en desarrollo (1.173 bloques) y del 72,30 % en prueba (5.735 bloques), con macro sobre 23 idiomas.

La versión dividida produce, según el autor, exactamente el mismo texto que el modelo fusionado en los tres bloques verificados (konkani, santali y kannada), token a token, con una diferencia máxima nula entre la incrustación del codificador y las características de imagen del modelo fusionado redondeadas a fp16. Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Base altslate/indic-ocr-0.9b con adaptadores LoRA (encoder visual + proyector + decoder LM); inferencia dividida en dos mitades |
| Parametros totales | 906 M (439 M encoder + proyector, 467 M decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor ejecuta en fp16; no documenta GGUF ni cuantizaciones int8/int4) |
| Idiomas soportados | 22 lenguas de la India más inglés: as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur y en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (encoder.safetensors, decoder.safetensors) con carpeta config/ |

## Arquitectura y entrenamiento

El modelo base es un OCR multimodal tipo PaddleOCR-VL ajustado con LoRA sobre altslate/indic-ocr-0.9b. La arquitectura combina un codificador visual y un proyector de 439 M de parámetros que transforman la imagen de una página en una secuencia de tokens visuales (habitualmente entre 150 y 160 tokens por bloque de texto, según los ejemplos publicados) y una incrustación de aproximadamente 750 KB; y un decodificador tipo LM de 467 M de parámetros que genera el texto a partir de esa incrustación. En esta versión split, cada mitad se carga de forma independiente y nunca se alloca la otra.

El entrenamiento del modelo base consistió en dos rondas de ajuste fino supervisado con adaptadores LoRA. Entre ambas se ejecutó una etapa de RLVR (GRPO) de 773 pasos con recompensa verificable basada en error de carácter y palabra frente al texto real, sin juez de modelo. La regla de selección pre-registrada comprobaba páginas retenidas cada 150 pasos y conservaba el mejor estado: la puntuación retenida fue máxima en el paso 0 (80,75) y cayó hasta 78,63 en el paso 750, por lo que se mantuvieron los pesos supervisados. pass@8 superó a pass@1 en solo 2,42 puntos (70,04 frente a 67,62). La segunda ronda supervisada se eligió con una puntuación fijada de antemano: precisión de palabra sobre bloques de desarrollo.

La capa de sellado añade una implementación propia de HPKE (RFC 9180, modo base, X25519, HKDF-SHA256, ChaCha20-Poly1305) en `sealed_envelope.py` sobre la librería `cryptography` de Python, validada contra el vector de prueba A.2.1 de la RFC. La partición se verificó con `check_split.py`: la incrustación del codificador coincide bit a bit con las características del modelo fusionado redondeadas a fp16 (diferencia máxima 0,0), y los sobres sellados producen el mismo texto que el modelo fusionado en konkani (113 tokens = 113), santali (244 = 244) y kannada (69 = 69).

## Capacidades

- Reconocimiento óptico de caracteres sobre páginas e imágenes con texto en 22 lenguas indias y en inglés.
- Generación de texto a partir de tokens visuales (pipeline image-text-to-text).
- Inferencia dividida: el codificador visual puede ejecutarse en un dispositivo local y el decodificador en un lector de confianza, sin enviar la imagen fuera del dispositivo.
- Sellado criptográfico de la incrustación con HPKE (X25519, HKDF-SHA256, ChaCha20-Poly1305) y firma Ed25519 por dispositivo.
- Protección anti-replay en v1.1 (5 de diciembre de 2026): el dispositivo firma un nonce aleatorio de 32 bytes y el instante de creación; el lector rechaza sobres más antiguos que `--max-age` segundos (900 por defecto), fechados en el futuro o con nonce ya visto (fichero `--seen` en modo 0600).
- El formato de sobre es `emem.split_envelope.v1`; los sobres generados por `seal_page.py` se abren en el lector sellado propio de emem.
- No se documentan capacidades de chat, tool calling, agentes ni razonamiento multi-paso más allá de la propia transcripción OCR.

## Casos de uso

- Digitalización de documentos en dispositivos móviles con privacidad reforzada: el codificador de 439 M de parámetros se ejecuta en el dispositivo y solo se envía una incrustación cifrada de unos 750 KB; el lector de confianza descifra y transcribe. Adecuado para documentos sensibles que no deben salir del dispositivo en imagen original.
- Archivo y cumplimiento normativo en la administración pública india: el modelo cubre 22 lenguas del país con una única salida de texto y permite que el archivo de sobres cifrados (entre 559 KB y 592 KB por bloque, según los ejemplos) se conserve sin exponer contenido en tránsito ni en reposo.
- Procesamiento de formularios en kioscos o terminales compartidas: al ejecutarse la mitad codificadora localmente en fp16 con 878 MB de pesos, cabe en terminales con 1-2 GB de memoria de dispositivo; el texto se reconstruye en un servidor lector bajo control del operador.
- Integración en pipelines de OCR multilingüe donde el texto generado se almacena luego en claro (como en emem Files), manteniendo el sellado solo en la fase de tránsito.
- Verificación de integridad criptográfica de lotes de escaneos: la firma Ed25519 y el nonce con ventana de frescura de 900 segundos por defecto permiten detectar sobres manipulados (un byte cambiado o una clave de lector incorrecta hacen fallar la apertura sin leer nada) y sobres reproducidos.
- Distribución de un lector propio sin dependencia de terceros: ambos mitades están bajo Apache-2.0 y el autor no publica una clave de lector para este modelo, por lo que el operador ejecuta su propio lector y conserva la clave en una máquina de confianza.
- Escenarios de investigación sobre privacidad en OCR: el formato de sobre documentado (`emem.split_envelope.v1`) y la separación encoder/decoder permiten auditar el flujo de extremo a extremo o comparar la paridad de salida frente al modelo fusionado.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks de este split frente a modelos externos. Los datos de precisión del modelo base reportados en la model card de ememdev/emem-indic-ocr-v1 son los siguientes (macro sobre 23 idiomas, ejecutados con los adaptadores fusionados en fp16 sobre GPU):

| Metrica | Valor | Conjunto |
|---|---|---|
| Precisión de palabra (desarrollo) | 71,07 | 1.173 bloques |
| Precisión de palabra (prueba) | 72,30 | 5.735 bloques |
| Puntuación retenida en paso 0 (RLVR) | 80,75 | páginas retenidas |
| Puntuación retenida en paso 750 (RLVR) | 78,63 | páginas retenidas |
| pass@1 / pass@8 (RLVR) | 67,62 / 70,04 | tarea del bench |

Paridad split frente a fusionado (check_split.json):

| Bloque | Tokens de imagen | Incrustación | Sobre sellado (JSON) | Mismo texto | Tokens |
|---|---|---|---|---|---|
| Konkani | 150 | 307 KB | 559 KB | Sí | 113 = 113 |
| Santali | 154 | 315 KB | 570 KB | Sí | 244 = 244 |
| Kannada | 160 | 328 KB | 592 KB | Sí | 69 = 69 |

No se han publicado resultados de benchmarks comparativos con modelos de la competencia en la información disponible.

## Requisitos de hardware

- Mitad codificadora (encoder + proyector): 439 M de parámetros, 878 MB en fp16. Cabe en dispositivos con entorno de 1 GB disponible, incluidos móviles de gama media-alta y SBC; el autor la describe como la mitad "on-device".
- Mitad decodificadora (LM): 467 M de parámetros, tamaño no cifrado explícitamente en la model card (en el orden de 900 MB-1 GB en fp16).
- El modelo ejecuta en fp16; el autor no publica cuantizaciones int8/int4 ni GGUF para esta variante.
- Una GPU consumer única (RTX 3060/4060/4090 o equivalente) ejecuta cualquiera de las dos mitades con holgura; no hay datos de VRAM pico medidos.
- Opciones de despliegue documentadas: `transformers` (versiones 5.8 a 5.14.1) con torch, torchvision, pillow, safetensors, cryptography y blake3; scripts propios `seal_page.py`, `open_and_read.py` y `check_split.py`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Costes operativos reportados: sellado de 1,5 ms por sobre. No se publican latencias de inferencia ni throughput.
- El lector en producción requiere una clave X25519 privada en una máquina de confianza, un fichero `--seen` con permisos 0600 compartido entre hosts o una ventana de caducidad apropiada (`--max-age`, 900 segundos por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión reportada | Licencia | Privacidad / despliegue |
|---|---|---|---|---|---|
| emem Indic OCR v1 split | 906 M (439 M + 467 M) | No disponible | 71,07 dev / 72,30 test (macro 23 idiomas, modelo base) | Apache-2.0 | Sellado HPKE + firma Ed25519; inferencia dividida encoder local / decoder remoto |
| emem Indic OCR v1 (fusionado) | No disponible | No disponible | Mismas métricas (es el modelo de referencia) | Apache-2.0 | Ejecución local o remota del modelo completo |
| altslate/indic-ocr-0.9b | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Modelo base; sin capa de sellado documentada |
| Alternativas comerciales de OCR multilingüe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que la comparativa cuantitativa frente a sistemas externos queda no disponible.

## Limitaciones y advertencias

- La implementación de HPKE (`sealed_envelope.py`) es propia del autor y no ha tenido revisión externa; solo está validada contra el vector de prueba A.2.1 de la RFC 9180.
- La incrustación en claro no es cifrado: con los pesos públicos se permite reconstruir el texto. Debe mantenerse sellada hasta que alcance al lector; el sobre sellado no debe procesarse en un relé que no sea el lector.
- Sin secreto hacia delante (forward secrecy): una clave de lector comprometida con posterioridad abre todos los sobres sellados con ella. Requiere rotación de claves.
- Metadatos visibles: las claves públicas del dispositivo y del lector aparecen en el sobre; el tamaño está rellenado (Padme) pero no oculto.
- Anti-replay solo en v1.1 (5 de diciembre de 2026). Un lector que corra en varios hosts necesita un `--seen` compartido o cada host puede leer una copia una sola vez.
- El modelo no publica una clave de lector; el operador debe alojar su propio lector y custodiar la clave en una máquina de confianza.
- Compatibilidad de versiones estrecha: `transformers` entre 5.8 y 5.14.1; versiones posteriores pasan la entrada de imagen de forma distinta.
- Riesgo de alucinación y sesgos propios de un OCR: la model card no documenta tasas de error por idioma ni análisis de sesgos; la precisión media (72,30 % de palabra en test) implica errores frecuentes en lenguas menos representadas.
- Desempeño desigual por idioma: la métrica es macro sobre 23 idiomas y no se publica el desglose por lengua.
- Longitud de contexto y comportamiento en páginas muy densas: no documentados; los bloques reportados ocupan entre 150 y 160 tokens visuales y entre 69 y 244 tokens de salida.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantías sobre la revisión criptográfica del formato de sobre.
- El sobre de `seal_page.py` y el de los ficheros sellados de la app de emem son formatos distintos; no intercambiables.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ememdev/emem-indic-ocr-v1-split
- Modelo base (OCR completo, métricas de idioma y regla de parada): https://huggingface.co/ememdev/emem-indic-ocr-v1
- Modelo preentrenado de partida: https://huggingface.co/altslate/indic-ocr-0.9b
- RFC 9180 (HPKE): https://www.rfc-editor.org/rfc/rfc9180
- Biblioteca `cryptography` de Python: https://cryptography.io/
- Repositorio del proyecto emem: no disponible en la información proporcionada
- Documentación o demo pública: no disponible en la información proporcionada
