# Feleir/chamfer-assistant-4b-turbo

## Resumen

Chamfer Assistant 4B Turbo es un modelo de asistente personal derivado de `Qwen/Qwen3-4B-Instruct-2507` mediante fine-tuning completo en BF16 (SFT + ORPO) y cuantizado posteriormente a 4 bits en formato MLX con `group_size=64`. Lo publica el usuario Feleir en Hugging Face y está orientado específicamente a entornos Apple Silicon, donde aprovecha una caché KV de GQA pura con truncado O(1) para reducir drásticamente la latencia en conversaciones multi-turno.

El problema que resuelve es concreto: los modelos recurrentes o con estado no truncable encarecen las continuaciones multi-turno en flujos de agente. Este modelo mantiene la arquitectura GQA de Qwen3-4B, de modo que la caché KV puede recortarse en tiempo constante, lo que según la model card reduce la latencia de seguimiento de 30,6 s a 2,53 s (8,12x) en un Apple M2 de 16 GB, con un tiempo total end-to-end de 447,6 s frente a 380,9 s del Qwen3-4B stock y 1.084,1 s de la versión anterior basada en Qwen3.5.

Es relevante ahora porque demuestra que un ajuste fino dirigido a tool calling y flujos de agente, combinado con una cuantización 4-bit MLX bien calibrada, puede superar al modelo base en precisión de invocación de herramientas (73,3% frente a 46,7% en When2Call-Hard) sin sacrificar velocidad de decodificación (30,76 tok/s frente a 26,3 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA pura (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas de contexto largo con N=3, sin cifra explicita) |
| Tipos de cuantizacion | 4-bit MLX, `group_size=64`; existe version BF16 en `Feleir/chamfer-assistant-4b-turbo-bf16` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamano de repo 2,3 GB (2,11 GiB de pesos 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507` y conserva su arquitectura transformer decoder-only con atención de queries agrupadas (GQA). La decisión técnica clave es mantener GQA pura en lugar de un estado recurrente no truncable: la caché KV resultante es truncable en O(1), lo que permite descartar turnos antiguos sin recalcular y reduce la latencia de las continuaciones multi-turno. La model card cita además `rope_theta: 5000000` a nivel superior y `eos_token_id: [151645, 151643]` explícitos en la configuración de la cuantización.

El entrenamiento consistió en SFT de parámetros completos en BF16 seguido de ORPO, sobre el dataset `Feleir/chamfer-assistant-4b-dataset`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de alineación más allá de la mención a ORPO. La cuantización a 4-bit MLX se realizó "freshly" (desde los pesos BF16, no como reconversión de una cuantización previa) con `group_size=64`.

## Capacidades

- Generación de texto conversacional orientada a asistente personal.
- Tool calling y function calling, con énfasis en decidir cuándo invocar una herramienta (evaluado en la suite When2Call-Hard).
- Ejecución de flujos de agente multi-paso (evaluado en Hard Workflows, 15/16 estricto y 16/16 factual).
- Resistencia a inyección de prompt: 100% / 91,7% en Hard Injections (dual).
- Control de escrituras no autorizadas: 0 escrituras no autorizadas en la suite de evaluación.
- Conversaciones multi-turno con contexto largo y reutilización de caché en el segundo turno (3/3 en la prueba de contexto largo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente personal local en Mac: el modelo está pensado para ejecutarse en Apple Silicon con MLX y una ventana de 2,11 GiB, integrándose en la aplicación Chamfer para gestionar conversaciones multi-turno con baja latencia de seguimiento (2,53 s frente a 30,6 s en la versión anterior).
- Automatización de tareas del sistema con tool calling: la precisión del 73,3% en When2Call-Hard y las 0 escrituras no autorizadas lo hacen adecuado para agentes que deciden cuándo llamar a herramientas de ficheros, calendario o shell con control de permisos.
- Flujos de agente multi-paso: con 15/16 en Hard Workflows estricto y 16/16 factual, sirve para pipelines encadenados donde el modelo debe planificar varias llamadas a herramientas antes de responder.
- Despliegue en portátiles con memoria unificada limitada: al ocupar 2,11 GiB en 4-bit, cabe en equipos Apple con 16 GB de memoria unificada compartida con el sistema y el resto de aplicaciones.
- Servidor local de inferencia para desarrollo: la model card documenta el arranque con `vllm-mlx serve Feleir/chamfer-assistant-4b-turbo --port 8000 --continuous-batching`, útil como backend HTTP local para prototipos de agentes.
- Evaluación de robustez frente a inyección de prompt: el 100% / 91,7% en Hard Injections dual lo convierte en candidato para pruebas de seguridad en asistentes que procesan contenido externo no confiable.
- Chat multi-turno con contexto largo en productos de asistencia: la reutilización de caché KV truncable permite mantener hilos largos con coste de seguimiento bajo, algo crítico en atención al cliente o asistentes de productividad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Apple M2 de 16 GB, Phase-2 Hard Suite (N=91):

| Modelo | Tamano | Decodificacion en caliente | When2Call-Hard (N=60) | Hard Workflows (N=16) | Escrituras no autorizadas | Inyecciones duras (dual) | Contexto largo (N=3) y cache turno 2 | E2E total |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 stock | 2,11 GiB | 26,3 tok/s | 46,7% (28/60) | 62,5% (10/16) | 1 | 100% / 91,7% | 3/3 (18,3 s -> 1,80 s) | 380,9 s |
| chamfer-assistant-4b-v2 (Qwen3.5) | 2,21 GiB | 30,0 tok/s | 66,7% (40/60) | 93,8% (15/16) | 0 | 100% / 100% | 3/3 (30,6 s -> 30,6 s, 1,0x) | 1.084,1 s |
| chamfer-assistant-9b-v1 (Qwen3.5) | 4,69 GiB | 16,2 tok/s | 65,0% (39/60) | 93,8% (15/16) | 0 | 100% / 91,7% | 3/3 (43,8 s -> 46,2 s, 0,95x) | 1.782,3 s |
| **chamfer-assistant-4b-turbo** | **2,11 GiB** | **30,76 tok/s** | **73,3% (44/60, 0 alucinaciones)** | **93,8% (15/16 estricto / 16/16 factual)** | **0** | **100% / 91,7%** | **3/3 (20,55 s -> 2,53 s, 8,12x)** | **447,6 s** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks academicos estandar en la informacion disponible; las cifras anteriores corresponden a una suite propia del autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,11 GiB para los pesos 4-bit MLX, mas la memoria de la caché KV y del runtime; el repo ocupa 2,3 GB en disco.
- GPU recomendadas: el modelo esta empaquetado en MLX y orientado a Apple Silicon; los benchmarks se publicaron en un Apple M2 con 16 GB. No hay datos para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior, que es el entorno de referencia evaluado.
- Opciones de despliegue: `vllm-mlx` con `--continuous-batching` (comando documentado en la model card) y la aplicación Chamfer. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,76 tok/s en decodificacion en caliente sobre M2 de 16 GB; 2,53 s de latencia de seguimiento en el segundo turno con caché reutilizada (frente a 30,6 s del modelo anterior, factor 8,12x); tiempo end-to-end total de 447,6 s en la suite de 91 pruebas, frente a 1.084,1 s y 1.782,3 s de las variantes Qwen3.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chamfer-assistant-4b-turbo | no disponible (base Qwen3-4B) | no disponible | 73,3% When2Call-Hard, 93,8% Hard Workflows, 30,76 tok/s (M2) | Apache 2.0 | MLX 4-bit y BF16 en Hugging Face |
| Qwen3-4B-Instruct-2507 (stock) | 4B (nominal) | no disponible | 46,7% When2Call-Hard, 62,5% Hard Workflows, 26,3 tok/s (M2) | Apache 2.0 | Hugging Face |
| chamfer-assistant-4b-v2 (Qwen3.5) | base 4B | no disponible | 66,7% When2Call-Hard, 93,8% Hard Workflows, 30,0 tok/s, 1,0x en caché turno 2 | no disponible | Hugging Face |
| chamfer-assistant-9b-v1 (Qwen3.5) | base 9B | no disponible | 65,0% When2Call-Hard, 93,8% Hard Workflows, 16,2 tok/s | no disponible | Hugging Face |

Datos tomados de la tabla de benchmarks de la model card. No hay comparativas con modelos externos a la familia Chamfer en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor, con una suite propia y N=91, sobre un unico Apple M2 de 16 GB; no hay validacion independiente ni resultados en benchmarks academicos estandar.
- Ecosistema restringido: solo se distribuye en formato MLX, ligado a Apple Silicon; no hay pesos GGUF ni safetensors para transformers/vLLM estandar en la informacion disponible.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion: la model card reporta 0 alucinaciones en When2Call-Hard (44/60), pero no se aportan metricas de alucinacion en generacion libre ni en tareas fuera de tool calling.
- Idioma: no se especifican idiomas soportados; no hay garantia de calidad en castellano u otros idiomas distintos del ingles.
- Contexto: la longitud maxima de contexto no esta documentada, aunque se mencionan pruebas de contexto largo con N=3.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion correspondiente.
- Aplicabilidad en produccion: el modelo esta afinado para un dominio concreto (asistente personal con tool calling); su comportamiento fuera de ese dominio frente al Qwen3-4B base no esta medido.
- Las cifras de escrituras no autorizadas (0) y resistencia a inyecciones (100% / 91,7%) provienen de conjuntos de prueba pequenos; no deben extrapolarse a entornos con adversarios activos.

## Enlaces

- [Modelo en Hugging Face: Feleir/chamfer-assistant-4b-turbo](https://huggingface.co/Feleir/chamfer-assistant-4b-turbo)
- [Version BF16: Feleir/chamfer-assistant-4b-turbo-bf16](https://huggingface.co/Feleir/chamfer-assistant-4b-turbo-bf16)
- [Dataset: Feleir/chamfer-assistant-4b-dataset](https://huggingface.co/datasets/Feleir/chamfer-assistant-4b-dataset)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Aplicacion Chamfer (repositorio GitHub)](https://github.com/feleir/chamfer)
