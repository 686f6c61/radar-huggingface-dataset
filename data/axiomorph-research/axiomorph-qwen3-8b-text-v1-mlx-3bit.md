# axiomorph-research/Axiomorph-Qwen3-8B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Qwen3-8B-Text-v1-MLX-3bit es una cuantizacion a 3 bits del modelo Qwen/Qwen3-8B de Alibaba, empaquetada especificamente para Apple Silicon mediante la libreria MLX y el runtime mlx-lm. La publica el repositorio axiomorph-research en Hugging Face y su objetivo es hacer viable la inferencia local de un modelo de 8.000 millones de parametros en equipos Mac con tan solo 8 GB de memoria unificada, reduciendo el peso de los pesos a un unico fichero safetensors de 3,66 GiB.

El modelo conserva las capacidades del Qwen3-8B original (generacion de texto, codigo, matematicas, chat y soporte multilingue ingles-chino) y anade una evaluacion publica propia sobre ARC-Challenge, MMLU, HellaSwag, HumanEval, MBPP y GSM8K, con una media macro de 69,11% frente al 73,33% del modelo base en bfloat16. Es relevante ahora porque demuestra que la cuantizacion agresiva a 3 bits para MLX mantiene un rendimiento competitivo en tareas de codigo y matematicas, con una perdida media de unos 4,2 puntos porcentuales.

La ficha incluye la arquitectura heredada del Qwen3-8B, los resultados de los seis benchmarks publicados, la comparativa con el modelo base y con alternativas cuantizadas del mismo ecosistema, y los requisitos de hardware especificos para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | ~8.000 millones (heredados del Qwen3-8B; el recuento exacto no se publica en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; heredada del Qwen3-8B base |
| Tipos de cuantizacion | 3 bits (MLX); la model card menciona `--kv-bits 4` para la cache KV en los ejemplos |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue general (segun etiquetas del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3-8B, un transformer denso de unos 8.000 millones de parametros desarrollado por el equipo Qwen. La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base, por lo que los datos disponibles se limitan a la información del repo base y a las etiquetas del propio repositorio (qwen3, 3-bit, mlx, quantized).

El aporte propio de Axiomorph Research es la cuantizacion a 3 bits utilizando el framework MLX de Apple. El resultado es un unico fichero `model.safetensors` de 3,66 GiB empaquetado para Apple Silicon. Segun la model card, esta reduccion de precision sacrifica aproximadamente 4,2 puntos porcentuales de la media macro de los seis benchmarks frente al modelo en bfloat16, a cambio de reducir drasticamente el footprint de memoria. Se recomienda usar decodificacion por pasos (chain-of-thought) para tareas aritmeticas complejas, ya que la division decimal directa puede fallar a 3 bits.

## Capacidades

- Generacion de texto conversacional y de un solo turno con chat template incluido (`chat_template.jinja`).
- Generacion de codigo: la model card publica 75,61% en HumanEval (pass@1) y 66,54% en MBPP (pass@1), resultados competitivos para un modelo cuantizado a 3 bits.
- Razonamiento matematico: 81,05% en GSM8K (exact match), superior al modelo base en bfloat16.
- Comprension del lenguaje natural: 67,92% en MMLU, 69,47% en HellaSwag, 54,10% en ARC-Challenge.
- Capacidades multilingues limitadas a ingles, chino y cobertura multilingue general (segun etiquetas); no se publican evaluaciones por idioma.
- Modo "thinking" opcional: la model card muestra el parametro `enable_thinking=False` en `apply_chat_template`, lo que indica soporte para etiquetas think heredadas de Qwen3.
- Compatibilidad con `mlx-lm`: generacion interactiva (`mlx_lm.generate`), servidor compatible con OpenAI (`mlx_lm.server`), integracion Python con `load()` y `generate()`.
- Docker no mencionado; despliegue nativo en macOS con Apple Silicon.

## Casos de uso

- Asistencia de programacion en local en un Mac con 8 GB de RAM: con `--kv-bits 4` y el paquete de 3,66 GiB, el modelo cabe en un MacBook Air de entrada y permite generar funciones con pruebas unitarias como muestra el quickstart de la model card.
- Prototipado de ideas en entornos sin GPU: mediante `mlx-lm` se puede cargar el modelo y ejecutar `mlx_lm.server` para exponer una API compatible con OpenAI en localhost, usando clientes existentes como LangChain o el SDK de OpenAI sin escribir adaptadores.
- Automatizacion de tareas de matematicas paso a paso en un portatil: con 81,05% en GSM8K y recomendacion explicita de habilitar chain-of-thought, es adecuado para resolver problemas aritmeticos en scripts locales de analisis.
- Generacion de codigo en cuadernos de investigacion: con 75,61% en HumanEval y 66,54% en MBPP, puede integrarse en flujos de notebooks para autocompletar funciones o escribir tests unitarios sin salir del portatil.
- Chat multilingue ligero en aplicaciones macOS: soporte nativo de ingles y chino plus multilingue general, con chat template incluido, adecuado para prototipos de asistentes personales embebidos en apps nativas.
- Clasificacion y resumen de texto en el borde: 69,47% en HellaSwag y 67,92% en MMLU permiten usar el modelo en pipelines de procesamiento documental en local, evitando el envio de datos a APIs externas.
- Evaluacion comparativa de cuantizaciones en investigacion: el propio repo publica resultados frente al modelo bfloat16, lo que conviene para estudiar degradacion de rendimiento segun bits en MLX.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor comparan el modelo con el Qwen3-8B base en bfloat16:

| Benchmark | Metrica | Qwen/Qwen3-8B (bf16) | Axiomorph-Qwen3-8B-MLX-3bit | Delta |
|---|---:|---:|---:|---:|
| ARC-Challenge (1.172) | Accuracy | 56,23% | 54,10% | -2,13 pp |
| MMLU (14.042) | Accuracy | 72,88% | 67,92% | -4,96 pp |
| HellaSwag (10.042) | Accuracy | 73,61% | 69,47% | -4,14 pp |
| HumanEval (164) | pass@1 | 82,93% | 75,61% | -7,32 pp |
| MBPP (257) | pass@1 | 75,88% | 66,54% | -9,34 pp |
| GSM8K (1.319) | Exact Match | 78,47% | 81,05% | +2,58 pp |
| Media macro 6 benchmarks | Media | 73,33% | 69,11% | -4,22 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: como minimo 8 GB de memoria unificada en Apple Silicon, segun la model card, con el paquete de 3,66 GiB de pesos; con cache KV a 4 bits (`--kv-bits 4`) el consumo total se mantiene por encima de 4 GB incluso con contexto moderado.
- GPUs recomendadas: el modelo es especifico para Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max). No esta diseñado para GPUs NVIDIA (CUDA) ni AMD por los kernels MLX.
- Compatibilidad con consumer hardware: si cabe en Mac de 8 GB de memoria unificada, como MacBook Air M1/M2 o Mac mini M1/M2. En Mac con 16 GB o superior se tiene mas margen para contexto largo.
- Opciones de despliegue: `mlx-lm` (generacion interactiva y servidor OpenAI-compatible), integracion Python con `mlx_lm.load()`. No hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI al no ser formato GGUF.
- Requisitos de software: `mlx >= 0.33.0` y `mlx-lm >= 0.32.2` (segun la model card).
- Latencia y throughput: no disponibles en la model card; el autor invita a reportar mediciones por el tab de Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Distribucion |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-8B-Text-v1-MLX-3bit | 8B (3 bits) | no disponible | Media 69,11% (6 benchmarks) | Apache-2.0 | Apple MLX |
| Qwen/Qwen3-8B (modelo base) | 8B (bf16) | no disponible en esta ficha | Media 73,33% (6 benchmarks) | Apache-2.0 | safetensors estandar |
| Qwen3-8B-GGUF (versiones comunitarias 4-bit) | 8B (~4 bits) | heredada del base | no disponible en esta ficha | Apache-2.0 | GGUF (llama.cpp) |
| Qwen3-8B-MLX (versiones comunitarias) | 8B (MLX) | heredada del base | no disponible en esta ficha | Apache-2.0 | MLX |

No se dispone de tablas comparativas oficiales frente a otras cuantizaciones MLX 3-bit o 4-bit en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de rendimiento por cuantizacion: 4,22 puntos porcentuales de media macro frente al modelo base en bfloat16; en HumanEval y MBPP la caida es de 7,3 a 9,3 puntos, por lo que no conviene usarlo como reemplazo directo del modelo base en tareas de codigo de alta exigencia.
- Aritmetica directa: la model card avisa de que la division decimal sin chain-of-thought puede fallar ocasionalmente a 3 bits; conviene activar razonamiento paso a paso.
- Idiomas: cobertura oficial solo de ingles, chino y multilingue general; no hay evaluacion por idioma y el comportamiento en castellano no esta documentado.
- Ventana de contexto: no se publica en la model card, aunque se hereda del Qwen3-8B; no se recomienda asumir el valor del repo base sin confirmarlo.
- Limitaciones heredadas: sesgos, corte de conocimiento y comportamiento general del Qwen3-8B original no se re-evaluan en este repositorio.
- Restricciones de licencia: Apache-2.0, uso comercial permitido, pero se exige mantener avisos y atribucion al modelo base Qwen y a Axiomorph Research.
- Compatibilidad: sin soporte para CUDA, llama.cpp u Ollama; requiere Apple Silicon y versiones concretas de MLX.
- Riesgo de alucinacion: heredado del modelo base; no se publican evaluaciones de fidelidad factual mas alla de MMLU/HellaSwag.
- Estado del repositorio: creado el 25 de diciembre de 2026 sin descargas ni likes registrados; no hay evidencia independiente de uso.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-8B-Text-v1-MLX-3bit
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Benchmark hub: https://github.com/axiomorph-research/benchmarks
- mlx-lm: https://github.com/ml-explore/mlx-lm
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
- Contacto evals: mailto:evals@axiomorph-research.org
- Contacto feedback: mailto:feedback@axiomorph-research.org
