# johnthegreat/Sanad-Duet

## Resumen

Sanad-Duet es un motor de decisión ("pairing engine") publicado por el usuario johnthegreat en Hugging Face. No es un modelo nuevo: no entrena pesos propios, sino que combina las respuestas de dos modelos abiertos ya existentes, karpo-decision-31B (de MachinePulseAI) y APUS Reflex 2.2 (de APUS AI Lab), ponderando sus probabilidades con pesos 2/3 y 1/3 respectivamente. El repositorio es solo de código y expone un endpoint HTTP (`POST /v1/systemone`) que devuelve decisiones de texto con probabilidades asociadas, orientado a tareas de clasificación o elección entre criterios definidos por el usuario.

El modelo base principal, karpo-decision-31B, deriva de google/gemma-4-31B-it y se sirve en su build oficial FP8; el segundo, APUS Reflex 2.2, es un merge de Jeffan-27B-1211 y d3-ultra sobre Qwen/Qwen3.8-27B, cuantizado a FP8 en memoria al cargar. La relevancia de esta ficha es acotada: se trata de una pieza de infraestructura experimental (0 descargas, 0 likes en el momento de la consulta) que ilustra un patrón de ensemble por ponderación de probabilidades para tareas de decisión, con requisitos de hardware muy elevados (una NVIDIA RTX PRO 6000 Blackwell de 96 GB) y un despliegue en tres procesos.

La licencia declarada es Apache-2.0, si bien el linaje incluye un componente bajo licencia Gemma de Google, cuyos avisos se reproducen en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de dos modelos transformer (karpo-decision-31B y APUS Reflex 2.2); no es un modelo único |
| Parámetros totales | 31B (karpo-decision-31B) y 27B (APUS Reflex 2.2); total combinado no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32768 tokens (max_length declarado por el backend karpo); no disponible para APUS |
| Tipos de cuantización | FP8 (karpo en build oficial; APUS convertido a FP8 en memoria al cargar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con avisos de terceros, incluida licencia Gemma) |
| Formato de pesos | safetensors (shards BF16 de APUS) y checkpoint FP8 de karpo; repositorio solo de código |

## Arquitectura y entrenamiento

Sanad-Duet no entrena pesos. Su arquitectura es un front HTTP que reenvía cada petición en paralelo a dos backends independientes: karpo-decision-31B (servido en FP8) y APUS Reflex 2.2 (cargado en BF16 en memoria de host y cuantizado a FP8 en GPU durante el arranque). El front combina las distribuciones de probabilidad de ambos backends con pesos 2/3 para karpo y 1/3 para APUS. Si un backend rechaza por capacidad, se conserva la respuesta del otro; si ambos rechazan, se devuelve una respuesta canónica de "no soportado".

El linaje de los componentes es el siguiente: karpo-decision-31B deriva de google/gemma-4-31B-it y se sirve desde el checkpoint oficial MachinePulseAI/karpo-decision-31B-FP8; APUS Reflex 2.2 es un merge de Jeffan-27B-1211 (anchor) y d3-ultra (donor), ambos sobre Qwen/Qwen3.8-27B, servido desde apus-ailab/APUS_Reflex2.2 y convertido a FP8 al cargar. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información disponible.

## Capacidades

- Decisión de texto con probabilidades: el endpoint `/v1/systemone` devuelve una elección con probabilidades para criterios definidos por el usuario (por ejemplo, "red" y "blue").
- Clasificación por criterios arbitrarios: el cliente envía un estado y un conjunto de preguntas con tipo "choice" y criterios etiquetados.
- Procesamiento paralelo de dos backends con agregación ponderada de probabilidades.
- Tolerancia a fallos parcial: si un backend rechaza por capacidad, el otro responde.
- Límites declarados por el backend karpo: `max_length=32768`, `max_request_tokens=120000`, `max_request_images=64` (indica soporte de imágenes en ese backend, aunque no se detalla la capacidad multimodal).
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Clasificación binaria o multiclase en pipelines de decisión: el endpoint devuelve probabilidades para criterios etiquetados, lo que permite integrarlo como clasificador en sistemas que necesitan una distribución de confianza en lugar de una etiqueta dura.
- Enrutamiento de consultas en sistemas multi-agente: usar la salida probabilística para decidir a qué agente o flujo derivar una petición, aprovechando la agregación de dos modelos para reducir varianza.
- Evaluación comparativa de modelos de decisión: el repositorio está diseñado para ejecutar la suite pública del Decision Index 0.3 y enviar resultados a su leaderboard, por lo que sirve como banco de pruebas reproducible.
- Investigación sobre ensembles por ponderación de probabilidades: permite estudiar el efecto de pesos 2/3 y 1/3 sobre dos modelos de distinto linaje (Gemma y Qwen) en tareas de elección.
- Moderación o filtrado con criterios configurables: definir criterios como "aceptable" y "rechazable" y usar las probabilidades para fijar umbrales de revisión humana.
- Prototipado de sistemas de decisión con tolerancia a fallos: el comportamiento de degradación controlada (un backend rechaza, el otro responde) es útil en entornos donde la disponibilidad parcial es preferible a un error total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona una suite pública del Decision Index 0.3 y un leaderboard, pero no incluye cifras de rendimiento en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el despliegue de referencia usa una única GPU NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB para ambos backends y el front.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Workstation Edition (96 GB) como tarjeta de referencia; no se documentan alternativas.
- Cabe en GPU consumer: no disponible; el requisito de 96 GB de VRAM y dos modelos de 31B y 27B en FP8 hace inviable el despliegue en GPUs consumer convencionales.
- Sistema operativo y software: Linux x86-64, Python 3.12, Git, CUDA toolkit 13.3 para karpo, driver 595.112.07 en la tarjeta de referencia, funcionando a 350 W.
- Almacenamiento: aproximadamente 110 GB de disco para los assets públicos upstream, más espacio para tres entornos Python.
- Opciones de despliegue: tres procesos independientes (karpo en el puerto 18601, APUS en el 18611, front en el 18621) con entornos Python separados (`requirements-front.txt`, `requirements-karpo.txt`, `requirements-apus.txt`) y scripts `start_karpo.sh`, `start_apus.sh` y `start_front.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se recomienda ejecutar el cliente de evaluación con concurrencia uno y timeout de 1800 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sanad-Duet | 31B + 27B (ensemble) | 32768 (karpo) | Ensemble por ponderación de probabilidades | Apache-2.0 (con avisos Gemma) | Repositorio solo de código, 0 descargas |
| karpo-decision-31B | 31B | no disponible | Modelo de decisión sobre Gemma-4-31B-it | Apache-2.0 | Checkpoint FP8 oficial en Hugging Face |
| APUS Reflex 2.2 | 27B | no disponible | Merge sobre Qwen3.8-27B | Apache-2.0 | Pesos BF16 en Hugging Face |
| Jeffan-27B-1211 | 27B | no disponible | Anchor del merge APUS | no disponible | Referenciado en el linaje |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora atribuible a Sanad-Duet proviene exclusivamente de la combinación de los dos modelos base, no de pesos propios.
- Requisitos de hardware extremos: una GPU de 96 GB y unos 110 GB de disco, además de tres entornos Python, lo que limita su reproducibilidad.
- Licencia mixta: aunque se declara Apache-2.0, el linaje de karpo incluye google/gemma-4-31B-it bajo licencia Gemma, con avisos que deben respetarse; conviene revisar `notices/LICENSE.gemma-4.txt` antes de uso comercial.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un ensemble de modelos generativos, el riesgo persiste y no hay métricas publicadas.
- Comportamiento ante rechazos: si ambos backends rechazan por capacidad, se devuelve una respuesta canónica de "no soportado", lo que puede confundirse con una decisión válida si el cliente no distingue ese caso.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el proyecto parece experimental y sin validación comunitaria.
- Contexto: el límite de 32768 tokens solo está declarado para el backend karpo; el comportamiento del ensemble con entradas más largas no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnthegreat/Sanad-Duet
- Modelo base karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Checkpoint FP8 oficial de karpo: https://huggingface.co/MachinePulseAI/karpo-decision-31B-FP8/tree/8ad00de488988e848fb9723f05d627c5f0a82846
- Modelo base APUS Reflex 2.2: https://huggingface.co/apus-ailab/APUS_Reflex2.2/tree/a3ca5ca8eed3f6c28eeef6ea58a7fdabccc2238f
- Guía de reproducción nativa de APUS: https://huggingface.co/datasets/gump2049/APUS-Reflex2-eval-dataset/blob/971fa0250a6d3a14054af3988990d9a4991f4738/runs/APUS_Reflex2.2/native/README.md
- Decision Index (leaderboard y envío de modelos): https://github.com/apolinario/decision-index/blob/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d/README.md#submitting-a-model-to-the-leaderboard
