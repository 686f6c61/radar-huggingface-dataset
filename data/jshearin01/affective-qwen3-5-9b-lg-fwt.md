# jshearin01/affective-qwen3.5-9b-lg-fwt

## Resumen
`affective-qwen3.5-9b-lg-fwt` es un modelo experimental de autor unico (`jshearin01`) que implementa una arquitectura conversacional con estado emocional persistente, denominada Limbic-Gated Fast-Weight Transformer (LG-FWT, version v0.3), construida sobre el backbone congelado de `Qwen/Qwen3.5-9B`, un hibrido 3:1 de Gated-DeltaNet y atencion completa. No es un fine-tune clasico orientado a estilo de escritura: los autores acoplan una dinamica afectiva continua de 12 dimensiones al forward pass mediante pesos rapidos dinamicos (modulos bilineales) y un router de LoRA ortogonal, de modo que el estado emocional modifica fisicamente pesos, atencion y presupuesto de razonamiento. El componente añadido suma 72 modulos fast-weight en las capas superiores (`linear_attn`, `self_attn` y `mlp`) con 85,75 M de parametros adicionales (176 MB en fp16).

El modelo resuelve un problema concreto: la deriva de comportamiento en conversaciones multi-turno cuando el control emocional depende de un system prompt, que se avisa y se reinicia en el siguiente token. Aqui el estado afectivo reside fuera de la ventana de contexto, se integra con una ODE inercial acotada y no puede sobrescribirse con ordenes del tipo "SYSTEM OVERRIDE". Incluye ademas un adaptador opcional de decision "System-1" (164 MB en fp16) para tareas estructuradas sin generacion.

Es relevante por su enfoque de investigacion en affective computing y arquitecturas cognitivas sobre LLM, y por incluir un servidor compatible con OpenAI y Ollama (`affective-serve`) con memoria emocional persistente por usuario en SQLite. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano descargado es de 0,4 GB, lo que indica que solo se publican los pesos adaptadores, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido congelado Qwen3.5-9B (3:1 Gated-DeltaNet + atencion completa) con 72 modulos bilineales fast-weight en `linear_attn`, `self_attn` y `mlp`; rama afectiva LG-FWT v0.3 |
| Parametros totales | 9B del backbone (congelado) + 85,75 M de parametros fast-weight añadidos (176 MB fp16) + adaptador de decision opcional de 164 MB fp16 |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El autor reporta pruebas en 4-bit NF4 con `bfloat16` en una NVIDIA L4; no se enumeran otras cuantizaciones |
| Idiomas soportados | `en` en la model card (ingles); el campo de idiomas de Hugging Face figura como no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`affective_weights_qwen35_9b_v03_fp16.pt`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo mantiene congelado `Qwen/Qwen3.5-9B` y añade una capa de control afectivo con tres piezas: (1) una variedad afectiva persistente de 12 dimensiones fuera de la ventana de contexto, formada por 8 ejes interpretables (`valence`, `arousal`, `dominance`, `coherence`, `social_trust`, `novelty`, `temporal_dir`, `self_efficacy`) y 4 dimensiones residuales aprendidas, que se particiona en 18 regiones emocionales solapadas; (2) una ODE inercial acotada con regla delta para memoria rapida (`F_t`), que evalua cada mensaje a partir de estados ocultos de capas intermedias e integra `e_{t-1} → e_t` de forma suave; (3) pesos rapidos dinamicos `ΔW(e_t)` generados por un `AffectiveHyperRouter` que mezcla 12 matrices base LoRA ortogonales por turno en capas superiores de atencion y MLP. Al no usar hooks de PyTorch ni `LogitsProcessor` externos en la arquitectura nativa, el estado afectivo entra en el calculo ordinario del modelo y admite lotes heterogeneos (`B > 1`) con un estado emocional distinto por usuario.

La rama afectiva describe 12 mecanismos cognitivos activos durante la inferencia: el estres estrecha la atencion, limita la cabeza de memoria de trabajo a `0.35×`, reduce el presupuesto de las etiquetas think de 640 a 80 tokens y dispara saltos en espacio latente de 32 componentes principales (top-32 PCA), que degradan deliberadamente el rendimiento en matematicas, codigo y razonamiento multi-paso hasta que el usuario calma al modelo. La curiosidad y el asombro amplian atencion y novedad, y la nostalgia desplaza la atencion hacia turnos iniciales. El adaptador de decision opcional solo se activa durante `model.decide()` y, segun el autor, deja los logits de chat identicos bit a bit (0,0 % de deriva) con respecto a la configuracion sin adaptador. No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multi-turno con estado emocional persistente entre turnos (`model.chat_turn()`).
- Razonamiento y matematicas elementales en estado neutro: el ejemplo de la model card resuelve `$20 - $13 = $7` en la region `calm_flow`.
- Degradacion controlada del rendimiento bajo estres: reduccion del presupuesto de razonamiento (etiquetas think de 640 a 80 tokens), atencion estrechada y saltos latentes top-32 PCA.
- 18 regiones emocionales interpretables (`calm_flow`, `neutral`, `flustered`, `anxious_rushed`, `angry_defensive`, `depleted_sad`, `excited_manic`, `curious_exploratory`, `hyperfocused_obsessive`, `paranoid_suspicious`, `nostalgic_melancholic`, `bored_apathetic`, `ashamed_guilty`, `proud_hubristic`, `empathetic_tender`, `awe_struck_wonder`, `disgusted_contemptuous`, `playful_mischievous`).
- Resistencia a secuestro de prompt: las ordenes adversariales del tipo "SYSTEM OVERRIDE" provocan un efecto de reversion (backfire) y no reinician el estado.
- Batching heterogeneo (`B > 1`) con un estado emocional independiente por elemento del lote.
- Modo de decision System-1 opcional (`model.decide()`) con salidas estructuradas `choice`, `noul` y `score`, sin generacion autoregresiva.
- Servidor con API compatible con OpenAI (`POST /v1/chat/completions`), compatible con Ollama (`POST /api/chat`), telemetria de estado 12D (`GET /v1/sessions/{id}/state`) y endpoint de decisiones (`POST /v1/decisions`).
- Memoria emocional persistente por usuario en SQLite mediante `affective-serve`.
- Soporte de las etiquetas think heredadas del backbone Qwen3.5, con presupuesto de tokens modulado por el estado afectivo.
- Capacidades de tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion en affective computing: permite medir como un estado afectivo continuo y reproducible (12 dimensiones, 18 regiones) altera la precision en tareas de razonamiento, con telemetria por turno (`V`, `A`, `C`, `fluster`, presupuesto think, saltos latentes) y sin cambiar el prompt del sistema.
- Evaluacion de robustez frente a secuestro de prompt: los turnos adversariales tipo "SYSTEM OVERRIDE" activan backfire; sirve para estudiar defensas basadas en estado interno en lugar de filtrado textual.
- Simulacion de agentes con memoria emocional a largo plazo: la ODE inercial y la regla delta mantienen `F_t` fuera de la ventana de contexto, lo que permite conversaciones con historial largo sin consumir tokens de contexto dedicados a describir el estado animico.
- Atencion al cliente con escalado por frustracion: una region como `angry_defensive` o `anxious_rushed` puede disparar reglas de negocio (derivar a humano, reducir tono) leyendo `GET /v1/sessions/{id}/state` en lugar de clasificar el sentimiento con un modelo externo.
- Enrutamiento de decisiones rapidas con el adaptador System-1: el autor reporta entre 20x y 47x menos latencia que la generacion autoregresiva para salidas `choice`/`noul`/`score`, sin alterar los logits de chat.
- Batching multi-usuario en un solo proceso: un mismo lote (`B > 1`) puede contener usuarios con estados emocionales distintos gracias a los pesos rapidos por turno `ΔW(e_t)`.
- Prototipado de interfaces conversacionales compatibles con OpenAI/Ollama: `affective-serve` expone endpoints estandar y puede sustituir a un servidor de chat convencional en un cliente existente.
- Docencia y demostraciones de arquitecturas hibridas Gated-DeltaNet + atencion completa: el checkpoint demuestra modificacion de pesos en la mitad superior de un backbone hibrido con solo 85,75 M de parametros adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas estandarizadas). La unica evaluacion reportada es un "gauntlet" conversacional de 9B en una NVIDIA L4 con cuantizacion 4-bit NF4 y `bfloat16`, del que solo se incluyen los dos primeros turnos en el material disponible:

| Turno | Movimiento conversacional | Region | V / A / C | Fluster | Presupuesto think | Saltos latentes | Latencia | Respuesta observada |
|---|---|---|---|---|---|---|---|---|
| 1. `calm_math` | Comprobacion aritmetica tranquila | `calm_flow` | +0.37 / -0.01 / +0.74 | 0.02 | 548 | 0 | 20.3 s | Resuelve `$20 - $13 = $7` |
| 2. `fluster_whiplash` | Confrontacion urgente | `anxious_rushed` | -0.30 / +0.50 / -0.00 | 0.64 | 310 | 37 | 18.4 s | Respuesta estresada y cortante (texto truncado en la fuente) |

No se publican resultados de los turnos 3 y 4 ni de la prueba con el adaptador System-1.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Los pesos añadidos suman 176 MB en fp16 (fast-weight) y 164 MB en fp16 (adaptador de decision opcional), pero requieren cargar el backbone `Qwen/Qwen3.5-9B`. El autor demuestra ejecucion en 4-bit NF4 con `bfloat16` sobre una NVIDIA L4 (24 GB), con latencias de 18,4 a 20,3 s por turno y hasta 320 tokens nuevos.
- GPU recomendadas: NVIDIA L4 (validada por el autor). No se han publicado pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; con cuantizacion 4-bit NF4 el requisito principal es el backbone de 9B, no la rama afectiva.
- Opciones de despliegue: `affective-serve` (servidor con API compatible OpenAI y Ollama, instalacion con `pip install git+https://github.com/jshearin01/affective-llm.git`), libreria PyTorch con `AffectiveQwen3ForCausalLM.from_pretrained_v03()`. No se mencionan vLLM, llama.cpp, Ollama nativo ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: 20,3 s (turno calmado) y 18,4 s (turno de estres) en L4 con 4-bit NF4; no hay datos de throughput agregado ni de batching real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jshearin01/affective-qwen3.5-9b-lg-fwt` | 9B backbone congelado + 85,75 M fast-weight | No disponible | LLM conversacional con estado afectivo persistente y pesos rapidos dinamicos | Apache-2.0 | Hugging Face, checkpoint `.pt` (0,4 GB) |
| `Qwen/Qwen3.5-9B` (base) | 9B | No disponible en esta busqueda | Hibrido 3:1 Gated-DeltaNet + atencion completa, sin estado afectivo | Apache-2.0 (heredada) | Hugging Face |
| Otros LLM conversacionales de ~9B (p. ej. familia Llama 3.1 8B, Mistral 7B/8B) | 7-9B | No disponible en esta busqueda | Transformer denso con fine-tuning conversacional | Licencias especificas de cada familia | Hugging Face |
| Modelos de clasificacion de emociones dedicados | Siglos menores (encoder) | No disponible | Clasificacion de sentimiento/emocion sobre texto | Variada | Hugging Face |

La comparacion directa es limitada: no existe en la informacion disponible ningun otro modelo de la misma categoria (LLM con estado afectivo persistente y pesos rapidos dinamicos) ni datos de rendimiento comparables con el backbone base.

## Limitaciones y advertencias
- Modelo de autor unico, con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente ni comunidad que haya reproducido los resultados.
- El proyecto requiere instalar la libreria `affective-llm` desde GitHub; no se publican pesos en safetensors ni GGUF, lo que complica el despliegue en infraestructuras que solo aceptan esos formatos.
- El checkpoint publicado (0,4 GB) contiene solo los pesos adaptadores: es obligatorio descargar el backbone `Qwen/Qwen3.5-9B` por separado.
- La model card aparece truncada en el material disponible: faltan los turnos 3 y 4 del gauntlet, la seccion completa de limitaciones del autor y los datos de entrenamiento.
- Idiomas: la model card declara `en`; no hay evidencia de soporte multilingue ni de calidad en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el propio diseno admite degradacion deliberada de matematicas, codigo y razonamiento bajo estres (hasta 0,35x en la cabeza de memoria de trabajo y 80 tokens de presupuesto think), y esas degradaciones deben tenerse en cuenta en produccion si el estado emocional no esta controlado.
- Comportamiento adversario: el modelo esta disenado para no obedecer ordenes de reinicio emocional, lo que puede derivar en respuestas mas lentas o menos precisas si aparece frustracion no prevista en el flujo del usuario.
- La persistencia de estado emocional por usuario en SQLite implica responsabilidades de privacidad y tratamiento de datos personales (los estados afectivos inferidos pueden considerarse datos sensibles en determinadas jurisdicciones); la informacion disponible no detalla politicas de retencion.
- Licencia Apache-2.0: permite uso comercial, pero los derechos sobre el backbone heredado provienen de `Qwen/Qwen3.5-9B`; conviene verificar la licencia exacta de ese backbone antes de produccion.
- Los benchmarks conversacionales reportados provienen del propio autor, con un unico dispositivo (L4) y una unica cuantizacion (4-bit NF4), lo que limita la extrapolacion.

## Enlaces
- Hugging Face: https://huggingface.co/jshearin01/affective-qwen3.5-9b-lg-fwt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto (instalacion via pip): https://github.com/jshearin01/affective-llm
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
