# ememdev/emem-indic-ocr-v1-split

## Resumen

emem Indic OCR v1 split es una variante de inferencia dividida del modelo de reconocimiento óptico de caracteres ememdev/emem-indic-ocr-v1, desarrollado por ememdev. El modelo original se ha partido en dos mitades independientes: un codificador visual (439 M de parámetros, 878 MB) que se ejecuta en el dispositivo del usuario y transforma la imagen en un embedding, y un decodificador de lenguaje (467 M de parámetros) que se ejecuta en el lector y reconstruye el texto a partir de ese embedding. La motivación es la privacidad: la imagen original nunca abandona el dispositivo, solo viaja el embedding, que va sellado criptográficamente.

El sellado se realiza con HPKE (RFC 9180: X25519, HKDF-SHA256, ChaCha20-Poly1305) a la clave pública del lector, y el dispositivo firma el sobre con su clave Ed25519. El formato del sobre es `emem.split_envelope.v1`, compartido con otras herramientas de emem. Según la model card, el texto resultante es idéntico token a token al del modelo completo, y el embedding del codificador coincide bit a bit con las características de imagen del modelo fusionado redondeadas a fp16.

El modelo cubre 22 lenguas indias más el inglés y se distribuye bajo licencia Apache-2.0. Está pensado para despliegues en los que el envío de imágenes a un servidor es problemático por motivos regulatorios o de confidencialidad, y para ejecución en dispositivo con un lector propio o con el lector de emem.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + proyector + decodificador de lenguaje), partido en dos mitades para inferencia dividida |
| Parametros totales | 906 M (439 M codificador + proyector, 467 M decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el embedding se redondea a fp16) |
| Idiomas soportados | as, bn, brx, doi, en, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (22 lenguas indias + inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`encoder.safetensors`, `decoder.safetensors`) + `config/` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text construido sobre altslate/indic-ocr-0.9b. La variante split separa el codificador visual y el proyector (439 M de parámetros) del decodificador de lenguaje (467 M de parámetros), de modo que cada mitad se carga de forma independiente y nunca se asigna en memoria la otra. El embedding de imagen resultante ocupa unos 750 KB para un bloque de texto típico (307-328 KB en los ejemplos de la model card para bloques de 150-160 tokens de imagen).

El entrenamiento consistió en un ajuste fino supervisado con adaptadores LoRA en dos rondas, con una etapa intermedia de RLVR (GRPO, 773 pasos) cuyo reward se basaba en el error de carácter y palabra contra el texto verdadero, sin juez de modelo. La regla de selección se registró antes de ejecutarse: leer páginas retenidas cada 150 pasos y conservar el mejor estado. El score retenido fue mejor en el paso 0 (80,75, cayendo a 78,63 en el paso 750), por lo que se conservaron los pesos supervisados; pass@8 superó a pass@1 solo en 2,42 puntos (70,04 frente a 67,62), insuficiente para justificar el refuerzo. La segunda ronda supervisada se eligió por precisión de palabra sobre bloques de desarrollo.

La innovación técnica principal es el esquema de inferencia dividida con sellado: el dispositivo firma el embedding con Ed25519 y lo sella con HPKE a la clave X25519 del lector (1,5 ms por sellado). El sobre incluye relleno de tamaño (Padme) para no revelar la longitud exacta. La implementación HPKE es propia (`sealed_envelope.py`, sobre X25519, HKDF y ChaCha20-Poly1305 del paquete `cryptography`) y reproduce el vector de prueba A.2.1 de RFC 9180, aunque no ha tenido revisión externa.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas y bloques de texto.
- Cobertura de 22 lenguas indias (asamés, bengalí, bodo, dogri, guyaratí, hindi, canarés, cachemir, konkani, maithili, malayalam, manipuri, maratí, nepalí, oriya, panyabí, sánscrito, santali, sindhi, tamil, telugu, urdu) más inglés.
- Inferencia dividida: codificador en dispositivo, decodificador en lector, sin transmisión de la imagen.
- Sellado criptográfico del embedding con HPKE (RFC 9180) y firma Ed25519 del dispositivo.
- Soporte de múltiples lectores: un mismo sobre puede sellarse a varias claves públicas a la vez.
- Formato de sobre `emem.split_envelope.v1` compatible con el lector sellado de emem.
- Verificación de integridad: una clave incorrecta o un byte alterado hacen fallar la apertura.
- No se documentan tool calling, function calling, agentes, visión general ni audio; la capacidad es específicamente OCR.

## Casos de uso

- Digitalización de documentos confidenciales en dispositivo: el codificador procesa la página en el terminal del usuario y solo sale el embedding sellado, de modo que la imagen original nunca se transmite ni se almacena en servidores intermedios.
- Cumplimiento normativo en sectores regulados: entidades que no pueden enviar imágenes de documentos a terceros (sanidad, legal, administración) pueden desplegar el lector en su propia infraestructura y mantener la clave de lectura bajo su control.
- OCR de formularios y expedientes en lenguas indias: con 22 lenguas cubiertas, sirve para procesar documentación multilingüe de la India sin depender de servicios en la nube que no soporten esas escrituras.
- Despliegue en dispositivos con recursos limitados: la mitad del codificador (878 MB) puede residir en el dispositivo y la mitad del decodificador en un servidor propio, repartiendo la carga entre ambos extremos.
- Archivo y recuperación con registro sellado: los sobres sellados pueden almacenarse en colas, registros o copias de seguridad sin exponer el contenido, ya que solo el poseedor de la clave de lectura puede abrirlos.
- Integración en pipelines de digitalización con múltiples lectores: un mismo sobre puede sellarse a la vez al lector propio, a una segunda máquina y a una clave de recuperación, lo que facilita la redundancia operativa.
- Verificación de integridad documental: la firma Ed25519 del dispositivo permite comprobar el origen del embedding y detectar alteraciones antes de leer el texto.

## Benchmarks y rendimiento

La model card reporta precisión de palabra en desarrollo de 71,07 sobre 1.173 bloques; el score de test está pendiente ("coming"). También se documenta una comparación de equivalencia entre el modelo fusionado y el dividido:

| Bloque | Tokens de imagen | Embedding | Sobre sellado (JSON) | Mismo texto | Tokens |
|---|---|---|---|---|---|
| Konkani | 150 | 307 KB | 559 KB | sí | 113 = 113 |
| Santali | 154 | 315 KB | 570 KB | sí | 244 = 244 |
| Kannada | 160 | 328 KB | 592 KB | sí | 69 = 69 |

El embedding del codificador coincide con las características de imagen del modelo fusionado redondeadas a fp16 (diferencia máxima 0,0). El sobre de Konkani, sellado a dos lectores a la vez, se abrió también en el servicio de lectura sellada de emem y devolvió el mismo texto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el codificador: 878 MB de pesos, aproximadamente 2-3 GB en fp16 con activaciones para un bloque típico.
- VRAM estimada para el decodificador: 467 M de parámetros, aproximadamente 1-2 GB en fp16.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en dispositivo, por lo que el codificador puede correr en CPU o en GPU integrada.
- Cabe en GPU de consumo: sí, ambas mitades por separado caben en GPUs de consumo (por ejemplo, RTX 3060 o superiores) e incluso en hardware móvil para el codificador.
- Opciones de despliegue: `transformers>=5.8` con `torch`, `pillow`, `safetensors`, `cryptography` y `blake3`; las herramientas `seal_page.py`, `open_and_read.py` y `check_split.py` gestionan el sellado y la lectura.
- Latencia y throughput: el sellado tarda 1,5 ms; no se publican cifras de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem-indic-ocr-v1-split | 906 M (439 M + 467 M) | no disponible | 22 indias + inglés | Apache-2.0 | Hugging Face |
| emem-indic-ocr-v1 (base) | no disponible | no disponible | 22 indias + inglés | Apache-2.0 | Hugging Face |
| altslate/indic-ocr-0.9b (base de entrenamiento) | ~0,9 B | no disponible | indias | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos OCR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El embedding plano no es un cifrado: con los pesos públicos, el embedding se puede releer al texto. Debe mantenerse sellado hasta que llegue al lector.
- Las claves públicas del dispositivo y de los lectores son visibles en el sobre; el tamaño se rellena (Padme) pero no se oculta.
- No hay forward secrecy: una clave de lector que se filtre posteriormente abre todos los sobres sellados a ella. Hay que rotar las claves de lector.
- No hay protección contra replay: el sobre lleva una hora de creación firmada, pero nada rechaza una copia enviada dos veces.
- La capa HPKE es una implementación propia que reproduce el vector de prueba A.2.1 de RFC 9180, pero no ha tenido revisión externa.
- El score de test del modelo base está pendiente; la precisión de palabra en desarrollo es 71,07, lo que implica una tasa de error no despreciable en producción.
- El alcance es específicamente OCR de lenguas indias e inglés; no se documentan capacidades de razonamiento, código, matemáticas, tool calling ni agentes.
- Riesgo de alucinación en la transcripción de texto no presente en la imagen, inherente a los modelos generativos de OCR.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la seguridad del esquema de sellado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ememdev/emem-indic-ocr-v1-split
- Modelo base: https://huggingface.co/ememdev/emem-indic-ocr-v1
- Modelo de entrenamiento: https://huggingface.co/altslate/indic-ocr-0.9b
- RFC 9180 (HPKE): https://www.rfc-editor.org/rfc/rfc9180
