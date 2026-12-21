# HyperionGrayAI/cybermodels-superuser-os-8b

## Resumen

HyperionGrayAI/cybermodels-superuser-os-8b (v0.3) es un adaptador LoRA de especialización en administración y resolución de problemas de sistemas operativos, construido sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla Hyperion Gray y forma parte de la familia Cybermodels, orientada a conocimiento técnico y seguridad defensiva. El adaptador se entrena sobre preguntas y respuestas de SuperUser centradas en administración avanzada de Linux, Windows y macOS, herramientas de shell, sistemas de ficheros y redes.

El interés técnico del proyecto reside en su método de entrenamiento: MeZO nativo promediado sin GPU (GPUless) combinado con pTPU VNNI, con una adaptación rank-4 dispersa sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El repositorio incluye el adaptador PEFT en safetensors, un índice de referencia SQLite FTS5 para recuperación offline, resultados de evaluación exactos sobre un conjunto reservado y un LoRA en formato GGUF v3 para llama.cpp.

El modelo está pensado como especialista de conocimiento de dominio, no como un modelo generalista: su alcance declarado es estrictamente seguridad defensiva e ingeniería de sistemas, y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptación rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y LoRA GGUF v3; no se especifican cuantizaciones del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json`, LoRA GGUF v3 (`adapter.gguf`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT acoplado al modelo base Qwen/Qwen3-8B, con una adaptación rank-4 dispersa sobre la capa `lm_head`. El entrenamiento emplea lo que el autor denomina "GPUless native averaged MeZO + pTPU VNNI": optimización sin memoria de gradiente (MeZO, zeroth-order) promediada y ejecutada sobre pTPU con instrucciones VNNI, lo que permite afinar el adaptador sin GPU dedicada. El autor declara explícitamente ausencia de fuga de pasajes entre los splits de entrenamiento y de evaluación reservada.

El conjunto de datos de dominio proviene de preguntas y respuestas de SuperUser con más votos, cubriendo administración avanzada de Linux, Windows y macOS, utilidades de shell, sistemas de ficheros y redes. El repositorio incluye además un índice de referencia SQLite FTS5 fijado para recuperación offline, lo que permite usar el adaptador en modo RAG (búsqueda full-text sobre el corpus de referencia) sin conexión a servicios externos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto técnico en inglés sobre administración de sistemas operativos (Linux, Windows, macOS).
- Resolución de problemas de shell, sistemas de ficheros, redes y herramientas de línea de comandos.
- Conocimiento de seguridad defensiva y ingeniería de sistemas, alcance declarado del adaptador.
- Recuperación aumentada con índice FTS5 offline incluido en el repositorio (`references.sqlite`).
- Despliegue como adaptador PEFT sobre Qwen3-8B o como LoRA GGUF v3 en llama.cpp.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia técnica en administración Linux: el modelo responde consultas sobre systemd, permisos, sistemas de ficheros y diagnóstico de red, apoyándose en el índice FTS5 incluido para recuperar respuestas de referencia de SuperUser.
- Soporte a equipos de operaciones: consultas sobre configuración de servicios, resolución de incidencias de arranque o depuración de conectividad, con el adaptador cargado sobre Qwen3-8B en un entorno interno.
- Base para un asistente RAG de documentación técnica: el índice SQLite FTS5 permite construir un pipeline de recuperación offline sin dependencias de servicios externos, útil en entornos aislados.
- Formación y documentación interna: generación de guías paso a paso sobre herramientas de shell y automatización de tareas administrativas, con el sesgo hacia respuestas de SuperUser como fuente.
- Evaluación de técnicas de ajuste sin GPU: el adaptador sirve como referencia reproducible de MeZO + pTPU VNNI para investigadores que quieran replicar el método en otros dominios.
- Despliegue ligero en llama.cpp: el LoRA GGUF v3 permite aplicar el adaptador sobre una cuantización del base en equipos sin GPU dedicada, coherente con el enfoque GPUless del proyecto.

## Benchmarks y rendimiento

Evaluación reservada publicada por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1380 | 53.26% | 53.26% | 2.885 | 2.876 |
| Con recuperación FTS5 (`test-rag`) | 1811 | 93.43% | 93.48% | 0.632 | 0.593 |

Lectura: en modo cerrado (sin recuperación) el adaptador no mejora el Top-1 del base y solo reduce ligeramente la NLL; la ganancia principal aparece con recuperación FTS5, donde el sistema alcanza un 93.48% de Top-1 y reduce la NLL de 0.632 a 0.593. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (rank-4 disperso en `lm_head`); el requisito real de VRAM lo marca el modelo base Qwen3-8B.
- VRAM estimada para el base: no disponible en la información proporcionada; depende de la cuantización elegida (no se documentan cuantizaciones concretas).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el proyecto está diseñado para entrenamiento sin GPU (GPUless) y ofrece LoRA GGUF v3 para llama.cpp, lo que sugiere despliegue en CPU.
- Opciones de despliegue: PEFT sobre Qwen3-8B, llama.cpp con `adapter.gguf` (GGUF v3), y pipeline de `text-generation`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-superuser-os-8b | Adaptador LoRA sobre Qwen3-8B | No disponible | Top-1 93.48% con RAG FTS5 (evaluación propia) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Top-1 93.43% con RAG FTS5 (evaluación del autor) | No disponible en esta ficha | Hugging Face |
| Otros especialistas LoRA de dominio técnico | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el propio Qwen3-8B: el adaptador no aporta mejora en modo cerrado y aporta una mejora marginal en Top-1 con RAG, con reducción de NLL. No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El idioma soportado es únicamente inglés; no hay soporte multilingüe documentado.
- El alcance declarado es estrictamente seguridad defensiva e ingeniería de sistemas; usos fuera de ese dominio no están cubiertos por el entrenamiento.
- En modo cerrado (sin recuperación FTS5) el adaptador no mejora el Top-1 del base (53.26% en ambos), por lo que el valor real depende del pipeline de recuperación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en producción.
- El recuento de parámetros no está verificado y el tamaño del repo es 0.0 GB; no debe inferirse VRAM ni tamaño de pesos a partir de esos campos.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales más allá de la licencia Apache-2.0.
- El adaptador requiere cargar el modelo base Qwen3-8B; la licencia y condiciones de uso del base deben verificarse por separado antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-superuser-os-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
