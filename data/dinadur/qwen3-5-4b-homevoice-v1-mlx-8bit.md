# dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-8bit

## Resumen

Qwen3.5-4B-HomeVoice-v1-MLX-8bit es una cuantizacion en 8 bits (formato affine de MLX, `group_size=64`) del modelo `dinadur/Qwen3.5-4B-HomeVoice-v1`, un fine-tune del base `Qwen/Qwen3.5-4B` orientado a asistentes de voz para domotica (Home Assistant). El autor, `dinadur`, lo distribuye en formato MLX para ejecucion local en Apple Silicon, con pesos safetensors y una licencia Apache 2.0.

El modelo hereda del base una arquitectura Qwen3.5 de 4B parametros y una ventana de contexto declarada en la configuracion de despliegue de hasta 131072 tokens (`--ctx-size 131072`). Su rasgo diferencial es el ajuste fino dual-schema para function calling y tool calling en entornos de hogar inteligente, pensado para respuestas habladas inmediatas con `reasoning_effort=none` y salida compatible con TTS Kokoro (82M, `kokoro-onnx`).

Es relevante porque demuestra que un modelo de 4B cuantizado a 8 bits (4,28 GiB en disco, 1,85 GiB de RSS en MLX) puede alcanzar un 96,5% de acierto combinado en tareas de voz y seleccion de herramientas frente al 85,5% del Qwen3.5-4B stock, manteniendo latencias de decenas de milisegundos en Mac Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia `qwen3_5`), no MoE |
| Parametros totales | 4B (heredados del base `Qwen/Qwen3.5-4B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 131072 tokens en la configuracion de referencia (`--ctx-size 131072`) |
| Tipos de cuantizacion | 8-bit affine MLX, `group_size=64`, 8,502 bpw efectivos (4,28 GiB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con 4B parametros, convertido a MLX mediante `mlx-lm` y cuantizado a 8 bits con cuantizacion affine de grupo 64, lo que produce 8,502 bits por peso efectivos y un peso en disco de 4,28 GiB. Se conserva el `chat_template.jinja` oficial de `Qwen/Qwen3.5-4B`.

El ajuste fino parte de `dinadur/Qwen3.5-4B-HomeVoice-v1`, un fine-tune "dual-schema" y no-thinking del Qwen3.5-4B stock, especializado en asistencia de voz para Home Assistant con soporte de function calling y tool calling y salida pensada para TTS Kokoro. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card remite a la ficha del modelo base para los detalles completos de entrenamiento y la comparativa entre cuantizaciones de 8, 6 y 4 bits.

## Capacidades

- Generacion de texto conversacional orientada a respuestas habladas breves e inmediatas.
- Function calling y tool calling con doble esquema (dual-schema), validado en escenarios con hasta 90 herramientas y contextos de unos 15K tokens.
- Razonamiento desactivable: la model card recomienda `reasoning_effort=none` o `enable_thinking=False` para respuestas instantaneas; el modelo es "non-thinking" por diseno.
- Integracion con Home Assistant y flujos de domotica (control de dispositivos, consultas de estado, acciones sobre entidades).
- Compatibilidad con TTS Kokoro 82M (`kokoro-onnx`) para sintesis de voz en el servidor/cliente de referencia.
- Soporte de contexto largo (hasta 131072 tokens configurados) con prefix caching en MLX.
- Capacidades multilingues limitadas al ingles.
- No se declara soporte de vision ni de audio de entrada en la informacion disponible.

## Casos de uso

- Asistente de voz domestico local: el modelo gestiona peticiones habladas ("enciende las luces del patio") con latencias de 0,3-0,45 s en Mac Studio y hasta 88,8 tokens/s en contextos largos, adecuado para respuestas por TTS Kokoro sin salida a la nube.
- Control de dispositivos via tool calling en Home Assistant: con 90 herramientas y 15K tokens de contexto alcanza 25/26 en el benchmark `hard2 xl`, lo que permite exponer un catalogo amplio de entidades y servicios al modelo.
- Automatizacion de rutinas del hogar multi-paso: el ajuste dual-schema permite encadenar consultas de estado y acciones sobre entidades en una misma conversacion.
- Evaluacion y prototipado en Apple Silicon: al ser un build MLX 8-bit con 1,85 GiB de RSS, permite probar el modelo en Mac con `mlx-serve` y `--prefix-cache-mem 8GB` sin GPU dedicada.
- Pipeline de voz extremo a extremo: combinado con `kokoro-onnx` (Kokoro 82M) como TTS, sirve como base para un asistente hablado completamente local en el hogar.
- Enrutado de intenciones y seleccion de herramientas: el benchmark `meta_eval` (deferred/skills) con 11/12 lo hace apto para decidir que skill o herramienta activar antes de ejecutar la accion.
- Atencion de consultas frecuentes con contexto largo: con hasta 131072 tokens de ventana puede mantener historial de conversacion y estado del hogar sin truncar.

## Benchmarks y rendimiento

Resultados publicados en la model card para Mac Studio con `mlx-serve 26.12.4` y `reasoning_effort=none`:

| Modelo | Disco | RSS | `voice` corto | `voice` largo (~12K) | `hard2` corto | `hard2` xl (~15K / 90 tools) | `meta_eval` | Combinado |
|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B stock (8-bit) | 4,2 GiB | 1,85 GiB | 46/54 (0,253 s) | 50/54 (0,310 s, 121,2 t/s) | 21/26 (0,245 s) | 21/26 (0,315 s, 133,2 t/s) | 9/12 (0,206 s) | 147/172 (85,5%) |
| HomeVoice-v1-MLX-8bit | 4,28 GiB | 1,85 GiB | 52/54 (0,321 s) | 54/54 (0,445 s, 88,8 t/s) | 24/26 (0,266 s) | 25/26 (0,329 s, 91,3 t/s) | 11/12 (0,238 s) | 166/172 (96,5%) |
| HomeVoice-v1-MLX-4bit | 2,28 GiB | 1,05 GiB | 52/54 (0,215 s) | 54/54 (0,350 s, 124,5 t/s) | 26/26 (0,196 s) | 25/26 (0,268 s, 130,5 t/s) | 12/13 (0,243 s) | 169/173 (97,7%) |

Nota de la model card: en `hard2 xl` el resultado funcional es 26/26; el unico fallo estricto de regex fue la respuesta `"Sorry, the patio string lights aren't responding."`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 4,28 GiB de pesos en disco y 1,85 GiB de RSS medidos en Mac Studio con `mlx-serve`; con `--prefix-cache-mem 8GB` el consumo de memoria crece segun el cache de prefijos configurado.
- GPU recomendadas: Apple Silicon (Mac Studio es la plataforma de referencia de los benchmarks). No hay datos publicados para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (el binario 4-bit ocupa 2,28 GiB y 1,05 GiB de RSS, opcion mas ligera).
- Opciones de despliegue: `mlx-serve` (referencia oficial de la model card, puerto 8084 en el ejemplo) y `mlx-lm` para conversion/carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este build MLX.
- Latencia y throughput: 0,321 s en `voice` corto, 0,445 s y 88,8 t/s en `voice` largo (~12K), 0,329 s y 91,3 t/s en `hard2 xl` (~15K / 90 tools), 0,238 s en `meta_eval`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (combinado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeVoice-v1-MLX-8bit | 4B | hasta 131072 tokens configurados | 166/172 (96,5%) | Apache 2.0 | MLX 8-bit, 4,28 GiB |
| HomeVoice-v1-MLX-4bit | 4B | hasta 131072 tokens configurados | 169/173 (97,7%) | Apache 2.0 | MLX 4-bit, 2,28 GiB |
| Qwen/Qwen3.5-4B stock (8-bit) | 4B | no disponible en la informacion | 147/172 (85,5%) | Apache 2.0 (base Qwen3.5) | MLX 8-bit, 4,2 GiB |

La comparativa se limita a las variantes del mismo fine-tune y al base stock, unicos datos publicados en la model card. No hay datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Modelo "non-thinking": si se activa el modo de razonamiento, la model card indica que se envie `reasoning_effort=none` o `enable_thinking=False` para respuestas habladas instantaneas; no se documenta el comportamiento con razonamiento activado.
- Es un fine-tune especializado en domotica y voz; su rendimiento fuera de ese dominio (codigo, matematicas, conocimiento general) no esta evaluado en la informacion disponible.
- Riesgo de alucinacion en tool calling: el benchmark `hard2 xl` muestra un fallo estricto de regex en la respuesta sobre las luces del patio, lo que indica que pueden generarse mensajes de error o confirmaciones que no reflejan el estado real del dispositivo.
- La cuantizacion a 8 bits introduce perdida frente al modelo base en precision, aunque en los benchmarks publicados mejora al stock 8-bit en las tareas evaluadas.
- Requiere entorno Apple Silicon con MLX; no hay build GGUF ni soporte documentado para CUDA/vLLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 y el fine-tune deben verificarse por separado para cumplir sus terminos.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 4B se toma del nombre del modelo y del base declarado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-8bit
- Modelo base del fine-tune: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- TTS Kokoro ONNX: https://github.com/thewh1teagle/kokoro-onnx
