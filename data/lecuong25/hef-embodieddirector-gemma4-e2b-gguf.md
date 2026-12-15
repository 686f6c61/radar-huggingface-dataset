# lecuong25/HEF-EmbodiedDirector-Gemma4-E2B-GGUF

## Resumen

HEF-EmbodiedDirector-Gemma4-E2B-GGUF es un modelo derivado de `google/gemma-4-E2B-it`, publicado por el autor `lecuong25` como parte del proyecto de investigacion Holistic-Embodied-Flow (HEF). Su proposito es actuar como "director encarnado" (embodied director): un modelo de texto que genera instrucciones estructuradas para controlar animaciones 3D de personajes con esqueletos de 55 huesos y 52 unidades FACS de expresion facial, orientado a companeros virtuales en tiempo real.

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M) con las 70 compuertas Per-Layer Embedding (PLE) de 256 dimensiones preservadas en F16, lo que segun el autor permite mantener precision en la cinematica de muneca y piernas. El autor reporta 2,57 GiB de VRAM y 63,4 tok/s en una RTX 3050 de 4 GB, y lo compara con modelos de la familia Qwen3.5 en tareas de animacion 3D.

Es relevante porque ejemplifica un caso de destilacion entre familias (Gemma como estudiante, Qwen3.5 como profesor) para una tarea muy especifica y con requisitos de hardware muy bajos, aunque la documentacion disponible proviene unicamente de la model card del autor y no hay verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B-it` (familia Gemma 4, con Per-Layer Embedding gates) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con PLE en F16 (unico GGUF publicado) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`hef_director_gemma4_e2b_q4_k_m_f16ple.gguf`, 2,63 GB); LoRA en PyTorch (`hef_director_gemma4_e2b_lora.pt`, 69,25 MB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se ajusta mediante destilacion entre familias ("Cross-Family Distillation") en dos idiomas (vietnamita e ingles), segun la model card. El proceso declarado es: ajuste en BF16 puro, fusion con LoRA y posterior cuantizacion a Q4_K_M conservando las compuertas PLE en F16. La model card menciona 70 compuertas PLE de 256 dimensiones que, segun el autor, preservan la flexion de muneca de 3 grados de libertad (-25 grados) y la suavidad de la cinematica de la parte inferior del cuerpo.

El autor describe un esquema de destilacion desde un modelo profesor de mayor tamano (Qwen3.5-122B-A10B en AWQ-4bit con LoRA) hacia varios estudiantes de distinto tamano, de los cuales este Gemma-4-E2B es una de las variantes. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacada es la preservacion en F16 de las compuertas PLE dentro de un GGUF cuantizado, junto con las metricas de cinematica 3D reportadas por el autor.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles (pipeline `text-generation`, tag `conversational`).
- Generacion de instrucciones estructuradas para animacion 3D de esqueletos de 55 huesos y 52 unidades FACS, segun la model card.
- Control de cinematica corporal: postura de pies plantados, elevacion de muslo, flexion de muneca y suavidad de movimiento (metrica Jerk).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a vietnamita e ingles.
- Capacidad especial: modo "Embodied Director" con evaluacion en 12 escenarios (`RawStrict` 11/12 y `JawLock` 12/12 segun el autor).

## Casos de uso

- Companeros virtuales 3D en tiempo real: el modelo genera secuencias de control para personajes VRM con esqueleto de 55 huesos, y su bajo consumo (2,57 GiB de VRAM reportados) permite ejecutarlo en GPUs de gama de entrada junto al motor de render.
- Animacion procedural de personajes en aplicaciones de escritorio: puede producir instrucciones de postura y movimiento que un runtime de animacion interpreta, reduciendo la necesidad de animaciones preautoradas.
- Evaluacion academica de destilacion entre familias: sirve como caso de estudio de como un modelo Gemma ajustado con datos destilados de Qwen3.5 mantiene metricas de cinematica cercanas a las del profesor en un tamano mucho menor.
- Prototipado de sistemas de captura de movimiento sin hardware: a partir de texto, el modelo genera poses y transiciones que pueden validarse en un visor 3D antes de pasar a produccion.
- Educacion y demostraciones de IA encarnada: el repositorio incluye un video de evaluacion de 4 vistas y un informe JSON que facilitan reproducir la comparativa entre modelos de distinto tamano.
- Despliegue en entornos con recursos limitados: al caber en 4 GB de VRAM con `llama-server -ngl 99`, es adecuado para demos en portatiles o equipos con RTX 3050 y similares.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y no tienen verificacion independiente.

| Metrica | HEF-EmbodiedDirector-Gemma4-E2B | Qwen3.5-4B (referencia del autor) | Qwen3.5-2B (referencia del autor) |
|---|---|---|---|
| VRAM objetivo | 2,57 GiB | 2,04 / 2,62 GiB | 1,23 GiB |
| Throughput | 63,4 tok/s | 40,0-40,4 tok/s | 86,4 tok/s |
| RawStrict / JawLock | 91,7% / 100% | 100% / 100% | 100% / 100% |
| InDomain MPJPE | 1,17 cm | 1,02 cm | 1,23 cm |
| OOD_Hard MPJPE | 2,99 cm | 2,93 cm | 3,62 cm |
| OOD_Hard E2E | 0,9257 | no disponible | no disponible |
| Eye | 0,048 grados | no disponible | no disponible |
| F12 Jerk | 2.063 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,57 GiB con el GGUF Q4_K_M + F16-PLE y `-ngl 99`, segun el autor.
- GPU recomendada por el autor: RTX 3050 de 4 GB; cabe en GPUs consumer con 4 GB o mas de VRAM.
- GPU de gama alta (A100, H100, RTX 4090): compatibles, pero no se reportan mediciones especificas.
- Opciones de despliegue: `llama-server` (llama.cpp) con el comando documentado; otros runners GGUF (Ollama, LM Studio) no se mencionan en la informacion disponible.
- Throughput reportado: 63,4 tok/s en RTX 3050 4GB, que el autor presenta como un 57% mas rapido que Qwen3.5-4B en el mismo entorno.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Gemma4-E2B | 4,65B (metadatos) | no disponible | 63,4 tok/s; MPJPE 1,17/2,99 cm; RawStrict 91,7% | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (Slim/MaxPrec GGUF) | no disponible | no disponible | 40,0-40,4 tok/s; MPJPE 1,02/2,93 cm; RawStrict 100% | no disponible | GGUF, segun el autor |
| Qwen3.5-2B (Q4_K_M GGUF) | no disponible | no disponible | 86,4 tok/s; MPJPE 1,23/3,62 cm; RawStrict 100% | no disponible | GGUF, segun el autor |
| Qwen3.5-0.8B (Q5_K_M GGUF) | no disponible | no disponible | 133,8 tok/s; MPJPE 1,20/3,63 cm; RawStrict 100% | no disponible | GGUF, segun el autor |

La comparativa se limita a los modelos que el propio autor incluye en su tabla; no se dispone de datos independientes de estos modelos en la misma tarea.

## Limitaciones y advertencias

- Los datos de rendimiento, VRAM y metricas de cinematica proceden unicamente de la model card del autor; no hay evaluacion independiente ni benchmarks estandar publicados.
- El modelo esta especializado en una tarea muy concreta (direccion de animacion 3D con esqueleto de 55 huesos); su utilidad como modelo de texto general no esta documentada.
- Idiomas limitados a vietnamita e ingles; no se declara soporte de castellano.
- La longitud de contexto no se especifica, lo que impide planificar aplicaciones con conversaciones largas.
- El ajuste se realizo con datos destilados de Qwen3.5, por lo que puede heredar sesgos o patrones del modelo profesor; no se detalla la composicion del dataset.
- Riesgo de alucinacion en instrucciones de animacion: las metricas reportadas (RawStrict 91,7%) indican que el 8,3% de los escenarios no cumplio la restriccion estricta, por lo que en produccion conviene validar las salidas antes de aplicarlas al personaje.
- La licencia Apache 2.0 permite uso comercial del modelo, pero el personaje mostrado en las demos (Mornye, de Wuthering Waves) pertenece a Kuro Games y no se redistribuye; las demos son solo para evaluacion academica no comercial.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integracion en pipelines complejos.
- El repositorio incluye un LoRA en PyTorch sin documentacion sobre su uso independiente del GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Gemma4-E2B-GGUF
- Repositorio de investigacion (codigo, studio y figuras): https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil del autor en Hugging Face: https://huggingface.co/lecuong25
- Video de demostracion (4 vistas, 1080p): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Gemma4-E2B-GGUF/resolve/main/demo_4view.mp4
- Modelo base: `google/gemma-4-E2B-it` (referenciado en la model card; no se proporciona URL directa)
