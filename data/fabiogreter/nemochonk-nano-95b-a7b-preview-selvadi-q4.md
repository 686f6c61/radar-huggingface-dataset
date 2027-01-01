# fabiogreter/NemoChonk-Nano-95B-A7B-Preview-selvadi-q4

## Resumen
NemoChonk-Nano-95B-A7B-Preview-selvadi-q4 es una conversión cuantizada a 4 y 8 bits del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario fabiogreter. No es un lanzamiento oficial de Mistral, sino una derivación independiente orientada a un único motor de inferencia: selvadi, un servidor Metal para Apple Silicon escrito en Rust que expone la API de chat y completions de OpenAI. El modelo conserva el tower de visión en coma flotante y la cabeza de predicción multitécno (multi-token prediction) para poder hacer decodificación especulativa sobre el propio modelo.

El problema que resuelve es permitir la ejecución de un modelo Mixture-of-Experts de gran tamaño (512 expertos, 10 activos por token, 40 capas) en un único Mac con memoria unificada, reduciendo los pesos a 57,2 GB en disco (53,2 GiB) mediante cuantización mixta: expertos enrutados en MXFP4 de 4 bits, proyecciones de atención lineal y LM head en 4 bits afines, y el resto de proyecciones en 8 bits afines. La arquitectura híbrida alterna 32 capas de atención lineal con estado recurrente y 8 capas de atención dispersa, con tamaño oculto de 3072 y vocabulario de 262 144 tokens.

Es relevante ahora por su enfoque práctico: demuestra que es viable servir un MoE multimodal con ventana de contexto de hasta 131 072 tokens en hardware de consumo de gama alta (M5 Max de 128 GB), obteniendo entre 88 y 103 tokens por segundo con decodificación especulativa. Su disponibilidad es muy restringida: exige Apple GPU family 10 (M5 o superior) y macOS 26 o posterior, y solo ha sido probado en selvadi 0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) híbrido con atención lineal y atención dispersa; 40 capas (32 de atención lineal con estado recurrente, 8 de atención dispersa), 512 expertos, 10 activos por token, tamaño oculto 3072, vocabulario de 262 144 tokens |
| Parametros totales | No disponible (el identificador indica 95B, pero el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (el identificador indica A7B, es decir, aproximadamente 7B activos, pero no está verificado) |
| Longitud de contexto | Hasta 131 072 tokens en el ejemplo de lanzamiento del servidor (configurable con `--max-seq`); la arquitectura del modelo base se describe como ventana amplia sin cifra confirmada en la información disponible |
| Tipos de cuantizacion | Mixta: MXFP4 de 4 bits (grupo 32) en expertos enrutados y cabeza de borrador; 4 bits afín (grupo 64) en proyección de entrada de atención lineal (`wqkv_gate`, 32 capas) y LM head; 8 bits afín (grupo 64) en el resto de proyecciones cuantizadas, embedding y proyecciones propias de la cabeza de borrador; sin cuantizar (coma flotante) en normas, gates, indexador de atención dispersa, decaimientos, convoluciones y tower de visión |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada); la derivación se distribuye bajo los mismos términos |
| Formato de pesos | safetensors (33 archivos, 57,2 GB / 53,2 GiB); 1 697 tensores, de los cuales 41 pertenecen a la cabeza de borrador y 276 al tower de visión y su proyector |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base, sin cambios: 40 capas, de las cuales 32 usan atención lineal con estado recurrente y 8 usan atención dispersa, con 512 expertos y 10 activos por token, tamaño oculto de 3072 y vocabulario de 262 144 tokens. Se conservan dos componentes clave: el tower de visión en coma flotante, que habilita la entrada de imágenes, y la cabeza de predicción multitécno (multi-token prediction), que el servidor selvadi utiliza para generar borradores y aplicar decodificación especulativa. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO del modelo base.

La innovación técnica de esta derivación reside en la cuantización mixta. Los expertos enrutados son los propios bytes MXFP4 del lanzamiento original, apilados sin recuantizar; las proyecciones densas que el lanzamiento sirve en FP8 se redondean a FP8 antes de cuantizarse. Los rangos de los grupos afines se buscan minimizando el error cuadrático (opciones del conversor: `--q4 gdp,head --fit search`), y el número de bits por grupo queda registrado en el bloque `selvadi` de `config.json`. Como referencia de fidelidad, sobre 900 tokens con teacher forcing de las propias respuestas del modelo, los logits de esta variante y los de la variante XL difieren en un KL medio de 0,017, con un token superior distinto en 43 de las 900 posiciones; el propio autor advierte que se trata de un texto corto y no de una prueba de calidad.

## Capacidades
- Generación de texto conversacional y de completions mediante la API de chat y completions de OpenAI.
- Entrada multimodal de imagen y texto (`image-text-to-text`): admite imágenes en base64 como data URI (PNG o JPEG); no admite vídeo ni descarga de URL.
- Razonamiento con esfuerzos configurables: `low`, `high` (valor por defecto) y `max`; no es posible desactivar el razonamiento (una petición en ese sentido recibe `low`).
- Decodificación especulativa mediante la cabeza de predicción multitécno incluida en los pesos.
- Atención con contexto largo de hasta 131 072 tokens configurable en el servidor.
- Soporte de conversaciones multi-turno con caché de sesión y caché K/V en bf16.
- Concurrencia de hasta cuatro peticiones decodificando a la vez (con borradores: dos tokens por paso en solitario, uno con dos o tres peticiones simultáneas, ninguno con cuatro).
- No se documentan capacidades de tool calling, function calling, uso de agentes ni multilingüismo en la información disponible.

## Casos de uso
- Asistente local con contexto largo: analizar documentos extensos o historiales de conversación de hasta 131 072 tokens en un único Mac, manteniendo los datos en local sin salida a la nube, gracias a la ventana configurable del servidor.
- Análisis de documentos visuales: extraer información de capturas, diagramas o páginas escaneadas enviadas como PNG o JPEG en base64; el tower de visión sin cuantizar preserva la calidad de la percepción visual frente a la cuantización de las capas de texto.
- Razonamiento por lotes en estación de trabajo: tareas de análisis, resumen o razonamiento complejo ejecutadas en modo `high` o `max` en un M5 Max de 128 GB, con la ventaja de no requerir GPU de centro de datos.
- Sustitución de API en desarrollo y prototipado: al hablar el protocolo de OpenAI, cualquier cliente compatible puede apuntar a `127.0.0.1:8000` para pruebas de integración sin modificar código.
- Evaluación comparativa de cuantizaciones: comparar esta variante con la variante XL (8 bits en más tensores) para medir el compromiso entre velocidad (88-92 frente a 70-73 tokens/s sin borradores) y fidelidad de logits, con la métrica KL del autor como referencia inicial.
- Investigación sobre decodificación especulativa: el modelo incluye la cabeza de borrador y permite estudiar el rendimiento de la generación especulativa con distintos números de borradores y niveles de concurrencia en Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

Los únicos datos de rendimiento disponibles son de velocidad de inferencia, medidos en un M5 Max con 128 GB de memoria (128 tokens greedy tras un prompt de 1 024 tokens, dos rondas alternas, 2026-12-28, con la máquina en uso, por lo que el autor los califica de cifras aproximadas):

| Checkpoint | Pesos leídos por token | Sin borradores | Con 2 borradores (por defecto) |
|---|---:|---:|---:|
| q4 (esta variante) | 4,14 GB | 88-92 tokens/s | 96-103 tokens/s |
| q4-xl | 5,45 GB | 70-73 tokens/s | 85-87 tokens/s |

## Requisitos de hardware
- GPU: Apple Silicon M5 o superior (Apple GPU family 10); el servidor rechaza arrancar en M1 a M4.
- Sistema operativo: macOS 26 o posterior.
- Memoria: unos 58 GB de pesos más la caché de sesión; no existe modo para máquinas más pequeñas. Solo se ha probado un M5 Max de 128 GB.
- Disco: 58 GB libres, más espacio adicional si se habilita el nivel en disco de la caché de sesión. El repositorio ocupa 57,2 GB en 33 archivos safetensors.
- VRAM estimada: no aplica en el sentido habitual (memoria unificada de Apple Silicon); el consumo de pesos es de aproximadamente 58 GB.
- Despliegue: exclusivamente con el servidor selvadi 0.3.0 o posterior (compilado con `cargo build --release --locked`); los tensores usan nombres y disposición de MLX, pero su carga en otros motores no está probada; para otros motores, el autor recomienda partir del repositorio base. La model card marca `inference: false` en metadatos.
- Rendimiento: 88-103 tokens/s en solitario con la configuración por defecto en M5 Max de 128 GB; latencia no documentada. Concurrencia máxima de cuatro peticiones con decodificación simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-selvadi-q4 (este) | 95B/A7B según identificador (no verificado) | Hasta 131 072 tokens configurados | 88-103 tokens/s en M5 Max 128 GB | Mistral 5 Ecosystem Open-Weight License | Solo selvadi 0.3.0+ en Apple M5+ y macOS 26+ |
| NemoChonk-Nano-95B-A7B-Preview-selvadi-q4-xl | 95B/A7B según identificador (no verificado) | Hasta 131 072 tokens configurados | 70-87 tokens/s en M5 Max 128 GB | Mistral 5 Ecosystem Open-Weight License | Solo selvadi 0.3.0+ en Apple M5+ y macOS 26+ |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B/A7B según identificador (no verificado) | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face; motor de serving no especificado en la información disponible |

La variante XL mantiene todos los tensores cuantizados en 8 bits salvo los expertos enrutados en MXFP4, mientras que esta variante reduce además la proyección de entrada de la atención lineal y el LM head a 4 bits; no se ha medido cuál de las dos obtiene mejores resultados en tareas reales. No se dispone de datos comparativos frente a modelos de otras familias.

## Limitaciones y advertencias
- El modelo base es una versión preview; su comportamiento puede cambiar en lanzamientos posteriores.
- Solo está probado en selvadi 0.3.0 o posterior, exclusivamente en Apple M5 o superior con macOS 26 o posterior; no hay modo de baja memoria y no se ha ensayado en otras máquinas que un M5 Max de 128 GB.
- Solo solicitudes de imagen en base64 data URI (PNG o JPEG); sin vídeo ni obtención de URL.
- La caché K/V es únicamente bf16.
- El presupuesto de pensamiento y los estímulos del servidor están desactivados por defecto en este modelo, porque se ajustaron en otro modelo y no se han medido en este.
- La salida cuantizada no es idéntica bit a bit a la del lanzamiento original; los empates cercanos pueden resolverse de forma distinta. La métrica KL de 0,017 procede de un solo texto corto y no valida la calidad general.
- Riesgo de alucinación: no cuantificado para este modelo; aplican las advertencias generales de los modelos de lenguaje y el hecho de que es una versión preview.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada); la model card indica que es obligatorio leer el texto completo en LICENSE.md antes de usar los pesos, y que impone condiciones adicionales (el extracto disponible queda cortado en "requires").
- Se trata de una conversión independiente, no de un lanzamiento de Mistral; conviene validar su idoneidad para producción antes de adoptarla.

## Enlaces
- Hugging Face: https://huggingface.co/fabiogreter/NemoChonk-Nano-95B-A7B-Preview-selvadi-q4
- Variante XL: https://huggingface.co/fabiogreter/NemoChonk-Nano-95B-A7B-Preview-selvadi-q4-xl
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor selvadi: https://github.com/fabiogreter/selvadi
- Documento del servidor (opciones específicas de Mistral 5): https://github.com/fabiogreter/selvadi/blob/main/docs/server.md#mistral-5
