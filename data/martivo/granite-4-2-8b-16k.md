# martivo/granite-4.2-8b-16k

## Resumen

Granite 4.2 8B 16k es una conversión del modelo ibm-granite/granite-4.2-8b de IBM al formato RKLLM de Rockchip, publicada por el usuario martivo para su ejecución sobre la NPU del SoC RK3588 y RK3588S. No se trata de un modelo nuevo: es un derivado cuantizado en w8a8 que adapta un transformer denso de 8 mil millones de parámetros al runtime propietario librkllmrt.so y lo limita a una ventana de contexto de 16 384 tokens.

La relevancia de esta ficha es práctica: demuestra que un modelo de 8B puede ejecutarse en hardware de placa única de bajo consumo (Orange Pi 5 con 16 GB de RAM) a costa de un throughput muy reducido, de 2,9 tok/s en generación y unos 58 tok/s en prefill. El autor documenta el proceso de conversión, incluyendo el plegado del multiplicador de atención escalar característico de Granite en los pesos de q_proj y el reetiquetado del checkpoint como LlamaForCausalLM, porque Granite no figura en la lista de arquitecturas soportadas por Rockchip.

El modelo conserva las capacidades del base en inglés y tool calling, con licencia Apache-2.0, pero no se ha evaluado con benchmarks en su forma cuantizada. Su interés es, por tanto, el de una prueba de concepto reproducible para despliegue en NPU edge, no el de un modelo de propósito general para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Granite 4.2), reetiquetado como LlamaForCausalLM para RKLLM |
| Parametros totales | 8B (modelo base); fichero de 9 293 083 044 bytes |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16 384 tokens (límite del fichero); recomendado 8192 en placas de 16 GB |
| Tipos de cuantizacion | w8a8, algoritmo normal, nivel de optimización 1, hybrid rate 0, calibración por defecto del toolkit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | .rkllm (formato RKLLM de Rockchip); no safetensors ni GGUF |
| Toolkit / runtime | rkllm-toolkit 1.3.1, requiere librkllmrt.so 1.3.1 |
| Nucleos NPU | 3 |
| SHA-256 | 9cce637bf176323a7a759acd69168cbf966a2c4c11c4e7ed8c6348583ded2a64 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8B de la familia Granite 4.2 de IBM. La particularidad arquitectónica de Granite frente a un Llama estándar son los multiplicadores escalares por capa; en esta variante de 8B solo el attention_multiplier (1/128) difiere de 1. Para poder cargarlo en el runtime RKLLM, el autor plegó ese multiplicador dentro de los pesos de q_proj y reetiquetó el checkpoint como LlamaForCausalLM, usando el script fold_granite.py de oliver0804 con una modificación: los pesos rescalados de q_proj se mantienen en float32 porque el factor de escala del 8B (0,0884) no es potencia de dos y redondear a bf16 perdería precisión.

La verificación previa a la cuantización reporta una diferencia máxima de logits de 0,00003 y un 100 % de coincidencia en argmax frente al modelo original en transformers. La cuantización posterior es w8a8 con calibración por defecto del toolkit. No se documentan datos de entrenamiento propios: no hay fine-tuning, RLHF ni DPO en esta conversión, solo la cuantización del base. El chat template es ChatML y va embebido en el fichero; con thinking activado, el prompt termina con la etiqueta think de apertura y la salida contiene solo la de cierre.

## Capacidades

- Generación de texto en inglés, incluyendo prompts de administración de sistemas y tareas de shell.
- Tool calling en el formato propio del modelo: `<tool_call><function=name><parameter=arg>value</parameter></function></tool_call>`.
- Agentes de un solo paso y de varios pasos; probado como agente de shell con RKLLM-API-Server.
- Modo thinking disponible, aunque el autor lo probó mayoritariamente desactivado por la latencia.
- Razonamiento y código heredados del modelo base Granite 4.2 8B (no verificados en la versión cuantizada).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agente de administración de sistemas en placa única: el modelo, ejecutado como shell-tool agent con RKLLM-API-Server, permite encadenar llamadas a herramientas para inspeccionar estado del sistema o ejecutar comandos, aprovechando el soporte nativo de tool calling y su ventana de 8k en placas de 16 GB.
- Automatización de tareas de línea de comandos en entornos sin conectividad: al correr íntegramente en la NPU local, sirve para asistentes de terminal en dispositivos aislados donde no se puede enviar tráfico a la nube.
- Prototipado de aplicaciones edge con LLM: permite validar pipelines de inferencia en RK3588 antes de invertir en hardware mayor, con un coste de placa muy bajo y un fichero único de 9,3 GB.
- Evaluación de tool calling en hardware restringido: útil para estudiar cómo se degrada el formato de llamadas a herramientas bajo cuantización w8a8 y contexto limitado, comparándolo con el modelo base en transformers.
- Asistente local de consultas técnicas en inglés: con contexto de 8k y generación a 2,9 tok/s, encaja en respuestas cortas y bien acotadas sobre documentación o configuración de sistemas.
- Banco de pruebas de conversión RKLLM: el repositorio incluye el script de plegado en conversion/, lo que lo convierte en referencia para portar otros modelos con multiplicadores escalares al runtime de Rockchip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ejecutó ningún benchmark sobre el modelo cuantizado. Los únicos datos medidos son de rendimiento en hardware:

| Contexto | Memoria | Prefill | Generación | Tiempo de carga |
|---|---|---|---|---|
| 8192 | 9 976 MB | ~58 tok/s | 2,9 tok/s, bajando a 1,6 tok/s al llenarse el contexto | ~30 s |
| 16384 | No cabe con ~11,5 GB libres (proceso terminado por OOM) | No disponible | No disponible | No disponible |

Medido en una Orange Pi 5 (RK3588, 16 GB).

## Requisitos de hardware

- VRAM/RAM: unos 9 976 MB de memoria para contexto de 8192; con 16 384 tokens no cabe en una placa de 16 GB y el proceso se termina por OOM.
- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU de 3 núcleos; probado en Orange Pi 5 de 16 GB.
- GPU dedicadas: no aplica; el modelo está compilado para NPU Rockchip y no se ejecuta en A100, H100 ni RTX 4090.
- Consumer GPU: no soportado; el formato .rkllm es específico del runtime de Rockchip.
- Despliegue: runtime librkllmrt.so 1.3.1 y RKLLM-API-Server; el fichero model_config.json del repositorio configura contexto de 8192, thinking desactivado y los parámetros de muestreo para placas de 16 GB.
- Latencia y throughput: prefill de ~58 tok/s y generación de 2,9 tok/s decreciente hasta 1,6 tok/s; con thinking activado cada paso tarda minutos.
- Muestreo recomendado por IBM: temperature 1.0, top_p 0.95; probado por el autor con temperature 0.9, top_p 0.95, top_k 40 y repeat penalty 1.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martivo/granite-4.2-8b-16k | 8B | 16 384 (8k recomendado) | .rkllm, NPU RK3588 | Apache-2.0 | Hugging Face, 16 descargas |
| ibm-granite/granite-4.2-8b | 8B | No disponible en la informacion proporcionada | Safetensors, GPU/CPU | Apache-2.0 | Hugging Face (modelo base) |
| oliver0804/Granite-4.2-3B-RK3588-rkllm-w8a8 | 3B | No disponible en la informacion proporcionada | .rkllm, NPU RK3588 | Apache-2.0 (heredada) | Hugging Face |

La comparación con el base es la más directa: misma arquitectura y licencia, pero el base conserva precisión completa y no impone límite de 16k ni dependencia del runtime de Rockchip. Frente a la variante de 3B del mismo autor de script, el 8B ofrece más capacidad a cambio de no caber con 16k de contexto en una placa de 16 GB.

## Limitaciones y advertencias

- Solo probado en una placa (Orange Pi 5), en inglés y con prompts de administración de sistemas; la generalización a otros dominios no está verificada.
- Sin benchmarks sobre el modelo cuantizado: el rendimiento real en tareas de razonamiento, código o matemáticas es desconocido y puede degradarse respecto al base por la cuantización w8a8.
- Throughput muy bajo (2,9 tok/s decreciente a 1,6 tok/s) que hace impracticable el modo thinking en uso interactivo.
- El contexto de 16k no cabe en placas de 16 GB; hay que configurar max_context_len a 8192 en el runtime.
- La salida a veces continúa más allá del final del turno con un fragmento suelto.
- El formato de tool calling es específico; si se le piden llamadas en estilo JSON mezcla ambos formatos.
- Dependencia de versiones exactas del toolkit y runtime (1.3.1); otras versiones pueden no cargar el fichero.
- Licencia Apache-2.0 heredada, con pesos modificados (plegado de multiplicadores y cuantización a 8 bits); es una obra derivada de ibm-granite/granite-4.2-8b y debe conservarse la atribución.
- Idiomas: solo inglés declarado; no hay soporte verificado de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martivo/granite-4.2-8b-16k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Script de plegado de referencia: https://huggingface.co/oliver0804/Granite-4.2-3B-RK3588-rkllm-w8a8
- RKLLM-API-Server: https://github.com/martivo/RKLLM-API-Server
