# dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-4bit

## Resumen

Qwen3.5-4B-HomeVoice-v1-MLX-4bit es una version pre-cuantizada a 4 bits en formato MLX del modelo dinadur/Qwen3.5-4B-HomeVoice-v1, un fine-tune de Qwen/Qwen3.5-4B orientado a asistentes de voz para domotica local (Home Assistant). Lo publica el usuario dinadur y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm, con un peso en disco de 2,28 GiB (4,503 bits efectivos por peso, group_size=64, cuantizacion afin).

El modelo deriva de un Qwen3.5-4B de 4.000 millones de parametros aproximadamente (segun la nomenclatura del modelo base; el recuento de parametros no esta verificado en la ficha de Hugging Face). Se presenta como un fine-tune "non-thinking" con doble esquema (dual-schema) especializado en function calling y tool calling para control de dispositivos del hogar, con soporte para integracion con Kokoro TTS (82M, kokoro-onnx) en el pipeline de voz.

Su relevancia radica en que, segun los benchmarks declarados por el autor en Mac Studio, supera al Qwen/Qwen3.5-4B original en 8 bits en tareas de voz y de seleccion de herramientas (169/173 frente a 147/172, un 97,7 % frente a un 85,5 %), con la mitad de tamano en disco (2,28 GiB frente a 4,2 GiB) y menor uso de memoria residente (1,05 GiB frente a 1,85 GiB). Esta disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; no se detalla en la informacion disponible) |
| Parametros totales | No disponible (el modelo base se denomina Qwen3.5-4B; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de despliegue con --ctx-size) |
| Tipos de cuantizacion | 4-bit affine, group_size=64, 4,503 bits efectivos por peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un fine-tune de Qwen/Qwen3.5-4B con dos esquemas de entrenamiento (dual-schema) orientado a asistentes de voz para el hogar, con enfasis en function calling y tool calling. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion MLX de 4 bits con group_size=64, que reduce el peso en disco a 2,28 GiB (4,503 bpw efectivos) manteniendo la plantilla de chat oficial (chat_template.jinja) de Qwen/Qwen3.5-4B. El modelo se describe como "non-thinking": el autor recomienda enviar reasoning_effort=none (o enable_thinking=False) para obtener respuestas habladas inmediatas. El pipeline completo documentado incluye un servidor y cliente TTS basado en Kokoro 82M (kokoro-onnx), aunque ese componente no forma parte del repositorio de este modelo.

## Capacidades

- Generacion de texto conversacional en ingles orientada a asistentes de voz.
- Function calling y tool calling: seleccion de herramientas y generacion de llamadas estructuradas para control de dispositivos del hogar (segun los benchmarks, 90 herramientas simultaneas en el test hard2 xl).
- Razonamiento multi-paso y agentes: el benchmark meta_eval evalua habilidades diferidas y de seleccion de skills (12/13 en este modelo).
- Modo no-thinking por defecto para respuestas instantaneas; el modelo base soporta etiquetas think pero el autor recomienda desactivarlas.
- Capacidades multilingues limitadas al ingles.
- No se indica soporte de vision ni audio nativo; la voz se gestiona mediante un TTS externo (Kokoro 82M).

## Casos de uso

- Control de domotica por voz en local: el modelo traduce ordenes habladas en llamadas a herramientas de Home Assistant (encender luces, ajustar termostatos, activar escenas), con latencia de ~0,2 s por respuesta corta en Mac Studio.
- Asistente de voz conversacional multi-turno: con una ventana de 131.072 tokens puede mantener contexto extenso de conversacion y de estado de la casa sin perder el hilo.
- Seleccion de herramientas con catalogos grandes: el benchmark hard2 xl (90 herramientas, ~15K tokens de contexto) demuestra que puede elegir la herramienta correcta entre decenas de entidades del hogar (25/26 funcionales).
- Integracion en pipelines de automatizacion: al soportar tool calling puede conectarse a APIs locales de domotica y ejecutar acciones encadenadas (multi-step) como "apaga las luces y baja la persiana".
- Despliegue en Mac Studio o Mac con Apple Silicon: el peso de 2,28 GiB y 1,05 GiB de RSS permiten ejecutarlo junto a otros servicios locales sin agotar memoria.
- Prototipado de asistentes de voz con Kokoro TTS: el autor documenta un servidor y cliente kokoro-onnx para el pipeline completo de voz a texto y texto a voz.
- Evaluacion de fine-tunes para agentes: util como referencia de como un fine-tune de 4B mejora la tasa de exito en seleccion de herramientas frente al modelo base cuantizado a 8 bits.

## Benchmarks y rendimiento

Resultados declarados por el autor en Mac Studio con mlx-serve 26.12.4 y reasoning_effort=none:

| Modelo | Disco | RSS | voice short | voice long (~12K) | hard2 short | hard2 xl (~15K / 90 tools) | meta_eval | Combinado |
|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B stock (8-bit) | 4,2 GiB | 1,85 GiB | 46/54 (0,253 s) | 50/54 (0,310 s, 121,2 t/s) | 21/26 (0,245 s) | 21/26 (0,315 s, 133,2 t/s) | 9/12 (0,206 s) | 147/172 (85,5 %) |
| HomeVoice-v1-MLX-4bit | 2,28 GiB | 1,05 GiB | 52/54 (0,215 s) | 54/54 (0,350 s, 124,5 t/s) | 26/26 (0,196 s) | 25/26 (0,268 s, 130,5 t/s) | 12/13 (0,243 s) | 169/173 (97,7 %) |

Nota del autor: en hard2 xl el resultado funcional es 26/26; el unico fallo estricto de regex fue la frase "Sorry, the patio string lights aren't responding.". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,28 GiB en disco y 1,05 GiB de RSS en el benchmark del autor; el contexto largo (131.072 tokens) requiere memoria adicional para la cache KV.
- Hardware objetivo: Apple Silicon (Mac Studio, Mac con chip M). El formato MLX no esta pensado para GPU NVIDIA.
- No cabe en GPU consumer NVIDIA en formato MLX; para otros formatos habria que convertir el modelo, lo que no se documenta en la informacion disponible.
- Despliegue: mlx-serve (ejemplo del autor: `mlx-serve --serve --model dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-4bit --host 127.0.0.1 --port 8084 --ctx-size 131072 --prefix-cache-mem 8GB`) y mlx-lm para conversion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: 0,196-0,350 s por respuesta en los tests del autor, con 124,5-130,5 tokens por segundo en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (combinado, benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeVoice-v1-MLX-4bit (este) | ~4B (sin verificar) | 131.072 | 169/173 (97,7 %) | Apache 2.0 | Hugging Face, formato MLX 4-bit |
| Qwen/Qwen3.5-4B stock (8-bit) | ~4B | No disponible | 147/172 (85,5 %) | Apache 2.0 (segun modelo base) | Hugging Face, 8-bit |
| dinadur/Qwen3.5-4B-HomeVoice-v1 (base del fine-tune) | ~4B (sin verificar) | No disponible | No disponible (el autor remite a su model card para comparativas 8/6/4-bit) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en la seleccion de herramientas y en la generacion de respuestas: el propio benchmark muestra un fallo de regex en hard2 xl y 1 fallo en meta_eval.
- El recuento de parametros no esta verificado en Hugging Face; el tamano de 4B procede solo de la nomenclatura del modelo base.
- Formato MLX exclusivo para Apple Silicon; no es directamente desplegable en GPU NVIDIA sin conversion.
- El modelo esta disenado como "non-thinking": si se activa el razonamiento con etiquetas think, la latencia aumenta y puede degradar la experiencia de voz.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- El pipeline de voz completo depende de un TTS externo (Kokoro 82M, kokoro-onnx) que no forma parte de este repositorio.
- Modelo con muy pocas descargas (18) y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-4bit
- Modelo base del fine-tune: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
