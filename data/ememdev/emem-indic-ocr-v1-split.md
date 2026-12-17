# ememdev/emem-indic-ocr-v1-split

## Resumen

emem-indic-ocr-v1-split es un modelo de OCR multilingüe para lenguas índicas desarrollado por ememdev, presentado como una variante "dividida y sellada" de emem-indic-ocr-v1. El modelo separa la inferencia en dos mitades: un codificador de visión y proyector (439 M de parámetros, 878 MB) que se ejecuta en el dispositivo del usuario y convierte la imagen en un embedding de unos 750 KB, y un decodificador de lenguaje (467 M de parámetros) que reconstruye el texto a partir de ese embedding. El objetivo es permitir la lectura de documentos sin enviar nunca la imagen original a un tercero.

La propuesta de privacidad se apoya en HPKE (RFC 9180, con X25519, HKDF-SHA256 y ChaCha20-Poly1305) y firmas Ed25519: el dispositivo firma y sella el embedding con la clave pública del lector, de modo que solo quien posea la clave privada del lector puede abrirlo. El modelo cubre 22 lenguas índicas más inglés y se distribuye bajo licencia Apache-2.0, con el codificador y el decodificador como pesos separados en formato safetensors.

Su relevancia actual reside en la combinación de OCR multilingüe con un esquema de privacidad verificable y de código abierto: el embedding sellado es idéntico bit a bit al del modelo fusionado, y el formato de sobre (`emem.split_envelope.v1`) es compartido con el lector sellado de emem. No obstante, el modelo es muy reciente (diciembre de 2026), con 0 descargas y 3 likes, y el código de sellado no ha pasado revisión externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + projector (439 M) y decoder de lenguaje (467 M), inferencia dividida |
| Parametros totales | 906 M (439 M codificador + 467 M decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se evalua en fp16; el embedding se redondea a fp16) |
| Idiomas soportados | 22 lenguas índicas (as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`encoder.safetensors` y `decoder.safetensors`), mas `config/` |

## Arquitectura y entrenamiento

El modelo parte de `altslate/indic-ocr-0.9b` y se entrena mediante ajuste supervisado con adaptadores LoRA en dos rondas. Entre ambas rondas se ejecuta una etapa de RLVR (GRPO, 773 pasos) con recompensa verificable basada en el error de carácter y palabra de cada lectura frente al texto verdadero de la página, sin juez de modelo. La regla de selección se registró antes de ejecutar: se leían páginas retenidas cada 150 pasos y se conservaba el mejor estado, incluido el punto de partida supervisado. El score retenido fue mejor en el paso 0 (80,75, cayendo a 78,63 en el paso 750), por lo que se conservaron los pesos supervisados; pass@8 superó a pass@1 en solo 2,42 puntos (70,04 frente a 67,62), lo que se consideró poco margen para el refuerzo. La segunda ronda supervisada se eligió por precisión de palabra sobre bloques de desarrollo, fijada de antemano.

La innovación técnica principal es la inferencia dividida: el codificador de visión y el proyector generan un embedding de imagen (unos 750 KB para un bloque de texto típico) que se firma con Ed25519 y se sella con HPKE (X25519, HKDF-SHA256, ChaCha20-Poly1305) hacia la clave del lector. El sellado tarda 1,5 ms. El embedding del codificador coincide bit a bit con las características de imagen del modelo fusionado redondeadas a fp16 (diferencia máxima 0,0). El sobre incluye relleno de tamaño (Padme) y, en v1.1, un nonce aleatorio de 32 bytes y la marca de tiempo para protección contra replay. La implementación HPKE es propia (`sealed_envelope.py`, sobre el paquete `cryptography`) y reproduce el vector de prueba A.2.1 de la RFC 9180, pero no ha tenido revisión externa.

## Capacidades

- OCR de imágenes de documentos con salida de texto, orientado a lenguas índicas y a inglés.
- Reconocimiento de texto en 22 lenguas índicas: asamés, bengalí, bodo, dogri, guyaratí, hindi, canarés, cachemir, konkani, maithili, malayalam, manipuri, maratí, nepalí, oriya, panyabí, sánscrito, santali, sindhi, tamil, telugu y urdu.
- Inferencia dividida en dispositivo: el codificador se ejecuta localmente y nunca se transmite la imagen.
- Cifrado del embedding con HPKE y firma con Ed25519; sobre en formato `emem.split_envelope.v1`.
- Protección contra replay con nonce y marca de tiempo (v1.1): el lector rechaza sobres más antiguos que `--max-age` (900 s por defecto), fechados en el futuro o con nonce ya visto.
- Compatibilidad con el lector sellado de emem: un sobre de `seal_page.py` se abre sin cambios en el lector propio de emem.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión general ni audio.

## Casos de uso

- Digitalización de documentos confidenciales en el dispositivo: el codificador procesa la página localmente y solo sale un embedding sellado; el lector autorizado lo abre y obtiene el texto, de modo que ni la imagen ni el texto en claro salen del entorno controlado.
- Cumplimiento normativo y protección de datos: en flujos donde la imagen contiene datos personales, el sellado con HPKE impide que relés, colas, registros o copias de seguridad puedan leer el contenido, incluso si se compromete un disco.
- OCR de archivos históricos en lenguas índicas: el modelo cubre 22 lenguas, con una precisión de palabra de 72,30 en el conjunto de prueba (macro sobre 23 lenguas, 5.735 bloques) y 71,07 en desarrollo (1.173 bloques), lo que lo hace adecuado para proyectos de preservación documental multilingüe.
- Pipelines de digitalización con separación de responsabilidades: un dispositivo captura y sella, y un servidor con la clave del lector descifra y transcribe; útil en organizaciones donde la captura y el procesamiento los realizan equipos distintos.
- Procesamiento por lotes en entornos con privacidad reforzada: varios dispositivos pueden sellar hacia una misma clave de lector (el sobre admite múltiples lectores), lo que permite agregar lecturas en un lector central sin exponer las imágenes originales.
- Integración con el ecosistema emem: los sobres generados por `seal_page.py` se abren en el lector sellado de emem sin conversión, lo que facilita reutilizar la infraestructura existente de archivos sellados.
- Evaluación y auditoría de OCR: el script `check_split.py` permite verificar que la lectura dividida coincide token a token con la del modelo fusionado, útil para validar despliegues antes de producción.

## Benchmarks y rendimiento

La model card remite al modelo base `ememdev/emem-indic-ocr-v1` para las métricas completas. Los datos publicados son:

| Metrica | Valor | Conjunto |
|---|---|---|
| Precisión de palabra (desarrollo) | 71,07 | 1.173 bloques, macro sobre 23 lenguas |
| Precisión de palabra (prueba) | 72,30 | 5.735 bloques, macro sobre 23 lenguas |
| Score retenido en RLVR | 80,75 (paso 0) frente a 78,63 (paso 750) | Páginas retenidas |
| pass@8 vs pass@1 | 70,04 frente a 67,62 | Tarea de lectura |
| Tiempo de sellado | 1,5 ms | HPKE |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el decodificador (467 M de parámetros) ocupa aproximadamente 0,9 GB en fp16; el codificador (439 M, 878 MB) se ejecuta en el dispositivo y puede correr en CPU o GPU modesta.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el decodificador en fp16; el codificador puede ejecutarse en CPU. No se especifican GPU concretas en la documentación.
- Cabe en GPU de consumo: sí, el decodificador en fp16 cabe en tarjetas como RTX 3060 o superiores; el codificador es aún más ligero.
- Opciones de despliegue: transformers (versiones 5.8 a 5.14.1, probado en ese rango; versiones posteriores pasan la entrada de imagen de forma distinta), torch, torchvision, pillow, safetensors, cryptography y blake3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo el tiempo de sellado de 1,5 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem-indic-ocr-v1-split | 906 M (439 M + 467 M) | No disponible | 22 índicas + inglés | Apache-2.0 | Hugging Face (0 descargas) |
| emem-indic-ocr-v1 (base) | No disponible | No disponible | 22 índicas + inglés | Apache-2.0 | Hugging Face |
| altslate/indic-ocr-0.9b | ~0,9 B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de otros sistemas OCR comparables.

## Limitaciones y advertencias

- El embedding sin sellar no es cifrado: con los pesos públicos se puede reconstruir el texto, por lo que debe mantenerse sellado hasta llegar al lector.
- Las claves públicas del dispositivo y de los lectores son visibles en el sobre; el tamaño está rellenado (Padme), pero no oculto.
- No hay forward secrecy: una clave de lector filtrada posteriormente abre todos los sobres sellados hacia ella; se recomienda rotar las claves.
- La implementación HPKE es propia y no ha pasado revisión externa; solo se ha verificado contra el vector de prueba A.2.1 de la RFC 9180.
- La protección contra replay requiere un conjunto de nonces vistos compartido (`--seen`, modo 0600) si el lector corre en varios hosts; de lo contrario, cada host puede leer una copia una vez.
- El decodificador solo está probado en transformers 5.8 a 5.14.1; versiones posteriores cambian el paso de la entrada de imagen.
- El modelo es muy reciente (diciembre de 2026) y tiene 0 descargas, por lo que no hay evidencia de uso en producción.
- La precisión de palabra es de 71-72 %, lo que implica errores de transcripción no despreciables en documentos reales.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque al ser un modelo de OCR la salida está condicionada por la imagen.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que la clave del lector debe mantenerse en una máquina de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/ememdev/emem-indic-ocr-v1-split
- Modelo base: https://huggingface.co/ememdev/emem-indic-ocr-v1
- Modelo de partida del entrenamiento: altslate/indic-ocr-0.9b (referenciado en la model card, sin URL directa)
- RFC 9180 (HPKE): https://www.rfc-editor.org/rfc/rfc9180
- Repositorio de emem: no disponible en la información proporcionada
