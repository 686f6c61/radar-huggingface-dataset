# microsoft/Sico-GUI-0.8B

## Resumen

Sico-GUI-0.8B es un agente GUI multimodal para Android desarrollado por Microsoft dentro del proyecto Sico. Observa la pantalla del telefono a traves de capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta afinado a partir de Qwen3.5-0.8B mediante siete rondas de un proceso de coevolucion datos-modelo, un bucle cerrado en el que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteracion.

El modelo es un LM decoder-only multimodal (imagen + texto a texto) de 852.985.920 parametros con una ventana de contexto de 262.144 tokens. Forma parte de una familia de cuatro tamanos (0.8B, 2B, 4B y 9B) y se publica bajo licencia MIT, lo que facilita su integracion en productos comerciales. Su relevancia radica en que demuestra que un modelo de menos de mil millones de parametros, entrenado con datos sintetizados de forma iterativa, puede multiplicar por mas de dos la tasa de exito de su modelo base en tareas de control de Android.

La entrada combina la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos; la salida incluye un bloque de razonamiento, un resumen del paso y una llamada a herramienta con una accion JSON etiquetada en XML. El modelo esta entrenado contra un system prompt especifico del harness de Sico, por lo que su rendimiento optimo depende de usar esa plantilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto a texto) |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo oficial usa bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un transformer decoder-only multimodal que procesa imagenes y texto para generar texto. La entrada incluye la tarea del usuario, la captura de pantalla actual y resumenes de los pasos anteriores; la salida se estructura en un bloque de razonamiento, un resumen del paso y una llamada a herramienta con una accion JSON en etiquetas XML. El modelo base es Qwen3.5-0.8B y el afinado se realizo entre septiembre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 1,5 dias en total, repartidos en siete rondas.

La innovacion principal es el proceso de coevolucion datos-modelo. En cada ronda, un modelo mas potente explora el entorno y produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; de ahi se generan tareas de correccion y cobertura, ademas de datos de capacidad sintetizados para la siguiente ronda. En paralelo, el modelo se afina sobre el conjunto acumulado de ejemplos extraidos de las trayectorias. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control de interfaz Android: emite acciones estructuradas de tap, type, scroll, navigate y answer sobre la pantalla observada.
- Comprension visual de capturas de pantalla combinada con la tarea en lenguaje natural del usuario.
- Razonamiento multi-paso: mantiene resumenes de pasos previos para planificar la siguiente accion.
- Tool calling / function calling mediante bloques JSON etiquetados en XML.
- Modo de razonamiento activable (`enable_thinking`) en la plantilla de chat.
- Entrada multimodal con soporte de hasta 5 imagenes y 1 video por prompt en la configuracion de vLLM recomendada.
- Capacidad conversacional multi-turno dentro del bucle del agente.
- Soporte exclusivo de ingles.

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe una instruccion en lenguaje natural y opera la interfaz paso a paso, adecuado para pruebas de regresion de apps moviles donde se necesita ejecutar flujos completos sin intervencion humana.
- Asistencia a usuarios con movilidad reducida: traduce ordenes verbales o escritas en acciones concretas sobre el telefono, aprovechando la comprension de capturas para localizar los controles correctos.
- Pruebas end-to-end de aplicaciones: integrado en pipelines de QA, recorre pantallas y verifica estados, con la ventaja de que su tamano de 0,8B permite ejecutarlo en hardware modesto dentro de granjas de dispositivos.
- Agente embebido en el dispositivo: al caber en bf16 en una GPU consumer, puede desplegarse cerca del telefono o en un servidor de laboratorio para tareas de automatizacion de bajo coste.
- Generacion de datos de entrenamiento: el propio modelo puede explorar apps y producir trayectorias que alimenten la siguiente ronda de coevolucion, como hace el proyecto Sico.
- Extraccion estructurada de acciones para investigacion en agentes: su salida JSON etiquetada facilita el parseo y la evaluacion automatica en entornos tipo AndroidWorld.
- Prototipado rapido de asistentes moviles: gracias a la licencia MIT y al endpoint compatible con OpenAI de vLLM, se puede integrar en demos y productos internos sin friccion legal.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los 852.985.920 parametros ocupan aproximadamente 1,7 GB de pesos, mas overhead de activaciones y cache KV; con contexto largo la memoria crece de forma significativa.
- GPU recomendadas: el entrenamiento uso 8 x NVIDIA H20; para inferencia basta una GPU con memoria suficiente para 0,8B en bf16.
- Cabe en GPU consumer: si, en tarjetas como RTX 4090, RTX 4080 o superiores con al menos 8-16 GB de VRAM, especialmente si se limita `--max-model-len`.
- Despliegue: vLLM 0.24.0 con Transformers 5.12.1 es la configuracion oficial; expone un endpoint compatible con OpenAI en `http://localhost:8000/v1`. Tambien es compatible con la libreria transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-0.8B | 0,8B | 262.144 | 29,0% | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | Hugging Face |

No se dispone de datos de otros agentes GUI de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para Android; no cubre escritorio, iOS ni otros entornos sin reentrenamiento.
- Solo soporta ingles; el rendimiento en otros idiomas no esta validado.
- Depende de un system prompt especifico del harness de Sico (con `scale_factor=1000`); usarlo con otra plantilla puede degradar los resultados.
- Tasa de exito del 29,0% en AndroidWorld: sigue siendo un modelo pequeno con margen de error alto en tareas complejas.
- Riesgo de alucinacion en la interpretacion de capturas y en la seleccion de acciones, especialmente en pantallas densas o poco comunes.
- Posibles sesgos heredados del modelo base Qwen3.5-0.8B y de los datos sintetizados en el bucle de coevolucion; no se documentan evaluaciones de sesgo.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (vLLM, Transformers).
- El contexto de 262.144 tokens es amplio, pero la configuracion de vLLM recomendada limita `--max-model-len` a 65.536; con prompts muy largos la memoria y la latencia pueden crecer de forma no lineal.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de system prompt: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
