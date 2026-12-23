# met4citizen/Kokoro-82M-v1.0-ONNX-HeadTTS

## Resumen

Kokoro-82M-v1.0-ONNX-HeadTTS es una exportación a ONNX del modelo de síntesis de voz Kokoro-82M (hexgrad), adaptada por met4citizen para su uso con la librería transformers.js y el proyecto HeadTTS. Se trata de un modelo text-to-speech de 82 millones de parámetros con licencia Apache 2.0, orientado a la generación de audio en navegador y entornos web mediante ONNX Runtime y WebGPU.

La aportación principal de esta variante es la reescritura de las operaciones `ConvTranspose` del vocoder como inserción de ceros seguida de convolución ordinaria, con el objetivo de mejorar la compatibilidad con el execution provider WebGPU de ONNX Runtime. El modelo conserva las marcas de tiempo (timestamps) del modelo base `onnx-community/Kokoro-82M-v1.0-ONNX-timestamped`, lo que permite sincronizar el audio con animaciones de cabeza y boca en HeadTTS.

Es relevante porque demuestra que un TTS de calidad puede ejecutarse íntegramente en el cliente (navegador) sin servidor de inferencia, con un peso de repositorio de 2,9 GB y soporte para múltiples voces en inglés americano y británico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal con vocoder (operaciones ConvTranspose reescritas como inserción de ceros + convolución); arquitectura interna detallada no disponible |
| Parámetros totales | 82M (según nombre del modelo base Kokoro-82M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | ONNX; cuantizaciones específicas no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Librería | transformers.js |
| Tamaño del repositorio | 2,9 GB |
| Modelo base | hexgrad/Kokoro-82M |

## Arquitectura y entrenamiento

El modelo deriva de `hexgrad/Kokoro-82M` y de la versión `onnx-community/Kokoro-82M-v1.0-ONNX-timestamped`. La modificación técnica principal afecta al vocoder: las operaciones `ConvTranspose` se sustituyen por inserción de ceros seguida de convolución ordinaria, transformando los pesos de convolución para preservar el cálculo matemático original, manteniendo los sesgos y ajustando el padding para conservar la alineación y longitud de salida. Esto mejora la compatibilidad con el execution provider WebGPU de ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo conserva las marcas de tiempo del modelo base timestamped, lo que habilita la sincronización labial y de cabeza en HeadTTS.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Generación de marcas de tiempo (timestamps) para sincronización con animaciones (HeadTTS).
- Múltiples voces predefinidas: americanas (femeninas y masculinas) y británicas (femeninas y masculinas), con nombres como af_heart, am_adam, bf_alice, bm_george, entre otras.
- Ejecución en navegador mediante transformers.js y ONNX Runtime con WebGPU.
- Compatibilidad con el proyecto HeadTTS para avatares animados.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Avatares animados en web: el modelo genera audio con timestamps que HeadTTS usa para sincronizar movimientos de cabeza y boca, permitiendo agentes conversacionales con animación en el navegador.
- Asistentes de voz en el cliente: al ejecutarse con transformers.js y WebGPU, puede integrarse en aplicaciones web sin servidor de inferencia, reduciendo latencia y costes de infraestructura.
- Accesibilidad web: lectura en voz alta de contenido dinámico en inglés dentro de páginas web, con múltiples voces para personalizar la experiencia.
- Narración de contenido educativo: generación de audio para cursos, tutoriales o documentación en inglés con voces americanas y británicas.
- Prototipado de interfaces conversacionales: pruebas rápidas de UX de voz en navegador sin desplegar infraestructura de TTS.
- Generación de audio para vídeos y demos: creación de locuciones en inglés para contenido multimedia en pipelines de producción ligeros.
- Integración en extensiones o aplicaciones de escritorio basadas en web tech: al ser ONNX, puede ejecutarse en entornos Electron o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 82M de parámetros y el repositorio ocupa 2,9 GB (incluye múltiples voces y variantes ONNX).
- GPU recomendadas: no disponible; el objetivo declarado es WebGPU en navegador, por lo que GPUs integradas o dedicadas con soporte WebGPU son suficientes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: transformers.js, ONNX Runtime (WebGPU), y el proyecto HeadTTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-v1.0-ONNX-HeadTTS | 82M | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| hexgrad/Kokoro-82M | 82M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| onnx-community/Kokoro-82M-v1.0-ONNX-timestamped | 82M | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe declarado.
- No es un modelo de lenguaje: no realiza razonamiento, tool calling ni generación de texto.
- Riesgo de artefactos o pronunciación incorrecta en texto fuera de dominio o nombres propios; no se documentan evaluaciones de calidad.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución.
- El repositorio es grande (2,9 GB) por incluir múltiples voces y variantes ONNX; el despliegue en navegador puede requerir descargas considerables.
- La compatibilidad con WebGPU depende del navegador y del soporte del execution provider; no se garantiza en todos los entornos.
- No se dispone de información sobre sesgos demográficos o de género en las voces.

## Enlaces

- Hugging Face: https://huggingface.co/met4citizen/Kokoro-82M-v1.0-ONNX-HeadTTS
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo ONNX timestamped: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped
- Proyecto HeadTTS: https://github.com/met4citizen/HeadTTS
