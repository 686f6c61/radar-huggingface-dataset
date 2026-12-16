# MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX, `group_size=64`, 4.500 bits por peso, 4.5 GB) del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16 de NVIDIA. No es un LLM conversacional: es un modelo de decision, clasificacion y enrutamiento de atencion bidireccional (`is_causal: false`) que evalua preguntas estructuradas sobre un estado dado y devuelve probabilidades por criterio. Esta cuantizacion la publica el usuario MrKingLollipop e incluye un runner MLX independiente (`nemotron_decision_mlx.py`) que implementa la atencion bidireccional fiel al checkpoint original.

La relevancia practica de esta ficha es doble: por un lado, permite ejecutar en portatiles y equipos con Apple Silicon un modelo de decision de 8B parametros que en BF16 ocuparia varias veces mas memoria; por otro lado, advierte de un detalle critico de compatibilidad: `mlx-lm` estandar ejecuta la arquitectura `ministral3` con atencion causal, lo que produce logits incorrectos en este checkpoint. Es necesario usar el runner incluido para obtener resultados fieles.

El modelo base desciende de NVIDIA Nemotron-Labs-Diffusion-8B y de Ministral-3-8B-Instruct-2512-BF16, y esta orientado a tareas de clasificacion, structured output y evaluacion de criterios multiples sobre un contexto compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (`is_causal: false`), derivada de `ministral3`; no generativa |
| Parametros totales | 8B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (`group_size=64`, 4.500 bits/peso); existe variante 8-bit (`g64`) del mismo autor |
| Idiomas soportados | Ingles y multilingue |
| Licencia | OpenMDW License Agreement 1.1 |
| Formato de pesos | MLX safetensors (con `custom_code`, requiere runner propio) |

## Arquitectura y entrenamiento

El modelo base es un transformer bidireccional de 8B parametros con atencion no causal, disenado para emitir decisiones y probabilidades sobre preguntas definidas por criterios, no para generar texto libre. Incorpora dos tokens especiales relevantes: `<SPECIAL_100>` como token de lectura (readout) y `<SPECIAL_101>` como separador de estado. El checkpoint conserva `mask_token_id: 100`, `state_end_token_id: 101`, `decision.json` y `decision_template.jinja`, lo que indica un protocolo de entrada estructurado con un bloque de estado y uno o varios bloques de pregunta.

La cuantizacion se realizo con `mlx_lm.convert` (`q_bits=4`, `q_group_size=64`) directamente desde el BF16 de NVIDIA. El autor reporta una deriva de probabilidad de aproximadamente 0.0002 frente a BF16 (0.9977 frente a 0.9975 en la comprobacion de cordura) y una paridad numerica de RoPE inferior a 5e-6 respecto a `mx.fast.rope`. El runner incluido implementa atencion bidireccional, escalado de atencion YaRN y Llama-4, y extraccion de lectura mediante `<SPECIAL_100>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas con criterios definidos (tipos como `noul` o `choice`) devolviendo probabilidades por opcion.
- Evaluacion multi-pregunta sobre un mismo estado: permite plantear varias preguntas sobre un contexto compartido en una o varias pasadas.
- Tres modos de atencion: `state_sees_own_question` (precision maxima, una pasada por pregunta), `state_sees_no_questions` (modo rendimiento, codifica el estado una vez) y `state_sees_all_questions` (pasada empaquetada con preguntas aisladas entre si).
- Structured output: el resultado se ajusta al esquema de preguntas y criterios definido en la peticion.
- Soporte multilingue segun la model card (ingles y multilingue).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni vision.

## Casos de uso

- Revision de codigo automatizada: el modelo evalua un diff como estado y responde preguntas como "introduce un bug" y "severidad", devolviendo probabilidades por criterio. Encaja en pipelines de CI/CD donde se necesita una senal numerica y no una explicacion generada.
- Enrutamiento de peticiones: dado un estado (por ejemplo, una consulta o un documento), el modelo clasifica la categoria o el destino adecuado entre opciones predefinidas, util como router en sistemas multi-modelo.
- Moderacion de contenido: clasificacion de textos o mensajes contra criterios de politica con umbrales de probabilidad, aprovechando el formato de criterios estructurados.
- Clasificacion documental: asignacion de etiquetas a documentos o tickets con varias preguntas simultaneas sobre el mismo texto, usando el modo de rendimiento para reducir latencia.
- Evaluacion de calidad de respuestas: dado un par pregunta-respuesta como estado, decidir si la respuesta es correcta, si alucina o si es relevante, como componente de un pipeline de evaluacion automatica.
- Decisiones de seguridad en aplicaciones: comprobaciones de permisos o riesgos sobre fragmentos de codigo o configuracion, como el ejemplo de la model card sobre `check_admin`.
- Ejecucion local en Apple Silicon: despliegue en portatiles Mac para tareas de clasificacion sin depender de la nube, gracias a los 4.5 GB del checkpoint en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos medidos que aporta el autor son de verificacion tecnica en Apple M5 Max:

| Metrica | Valor |
|---|---|
| Paridad numerica RoPE vs `mx.fast.rope` | < 5e-6 de diferencia absoluta maxima |
| Latencia de cordura (2 preguntas, 336-465 tokens) | ~114-116 ms en modo empaquetado; ~230-333 ms en modo precision |
| Deriva de probabilidad vs BF16 | ~0.0002 (0.9977 vs 0.9975) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4.5 GB de pesos en 4 bits; el repo ocupa 4.8 GB. Existe variante 8-bit de 8.4 GB.
- Plataforma objetivo: Apple Silicon con MLX (medido en Apple M5 Max). No se documenta soporte para GPU NVIDIA ni para CUDA.
- Cabe en equipos consumer Apple Silicon con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para margen.
- Opciones de despliegue: MLX con el runner incluido `nemotron_decision_mlx.py` (obligatorio para atencion bidireccional fiel). `mlx-lm` estandar produce logits incorrectos porque aplica atencion causal. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~114-116 ms en modo rendimiento y ~230-333 ms en modo precision para 2 preguntas de 336-465 tokens en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit (esta ficha) | 8B | No disponible | Decision bidireccional, 4-bit MLX | OpenMDW 1.1 | Hugging Face, solo Apple Silicon |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B | No disponible | Decision bidireccional, BF16 | OpenMDW 1.1 | Hugging Face, upstream |
| NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit | 8B | No disponible | Decision bidireccional, 8-bit MLX | OpenMDW 1.1 | Hugging Face, mismo autor |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | No disponible | LLM generativo causal | No disponible en esta busqueda | Hugging Face, linaje del modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la deriva de probabilidad frente a BF16 reportada por el autor.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse como chat ni para generar texto.
- Incompatibilidad con `mlx-lm` estandar: ejecutar el checkpoint con atencion causal produce logits incorrectos; es imprescindible el runner incluido.
- Solo Apple Silicon: no hay soporte documentado para CUDA, ROCm ni CPU generica.
- Deriva de cuantizacion: ~0.0002 de probabilidad frente a BF16; aceptable para la mayoria de usos, pero a considerar en umbrales muy ajustados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios fuera de la distribucion de entrenamiento; no hay datos de calibracion publicados.
- Sesgos: el autor incluye los archivos `bias.md`, `explainability.md`, `privacy.md` y `safety.md` del modelo base, pero su contenido no esta disponible en la informacion proporcionada.
- Licencia OpenMDW 1.1: permite uso comercial segun los terminos de la licencia, pero deben revisarse las condiciones exactas en el archivo `LICENSE` incluido.
- Contexto maximo no documentado: no se conoce la longitud de ventana soportada.
- Recuento de parametros no verificado por Hugging Face; el tamano de 8B proviene del nombre del modelo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Linaje Nemotron-Labs-Diffusion-8B: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Linaje Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
