# eschatialabs/Deixis-0.8B

## Resumen

Deixis-0.8B es un modelo de vision-lenguaje de pequeno tamano (852.985.920 parametros) desarrollado por Eschatia Labs, especializado en GUI grounding: dado un screenshot y una instruccion en lenguaje natural, devuelve una accion concreta sobre la pantalla (click, caja delimitadora, arrastre o rechazo cuando el objetivo no existe). Es un fine-tune de Hcompany/Holo-3.1-0.8B, con arquitectura de la familia Qwen3.5 segun las etiquetas del repositorio, orientado a agentes de computer-use, automatizacion de navegador, RPA y testing de interfaces.

Su relevancia actual reside en que ofrece una alternativa abierta (Apache-2.0) y ejecutable en dispositivo, incluso en navegador, para una tarea donde los modelos capaces suelen superar los 4B-32B de parametros. El modelo responde en un formato JSON estricto sobre una rejilla normalizada de 0 a 1.000, lo que simplifica su integracion en pipelines de agentes. Soporta seis idiomas (ingles, turco, aleman, japones, coreano y chino) y se publica junto con el benchmark DeixisBench y el codigo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; distribucion via Ollama, LM Studio y Docker Hub sugiere cuantizaciones GGUF |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de), japones (ja), coreano (ko), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Deixis-0.8B es un fine-tune de Hcompany/Holo-3.1-0.8B, un modelo de vision-lenguaje de 0,85B de parametros. Las etiquetas del repositorio lo asocian a la arquitectura `qwen3_5`, aunque la model card no detalla la configuracion interna (capas, atencion, resolucion de imagen). El pipeline declarado es `image-text-to-text` y el modelo procesa pares screenshot-instruccion para emitir un unico objeto JSON con coordenadas normalizadas en una rejilla de 0 a 1.000.

El entrenamiento se realizo sobre pantallas en ingles, turco y aleman, segun indica la propia model card; las mejoras observadas en japones, coreano y chino se atribuyen a transferencia. Frente a su modelo base, Deixis-0.8B eleva la precision de click del 30,6% al 44,5%, el box IoU50 del 1,3% al 29,8%, la precision de arrastre del 9,0% al 31,7% y el rechazo de objetivos ausentes del 20,8% al 63,3%, reduciendo ademas los falsos rechazos del 24,9% al 5,5%. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- GUI grounding multimodal: recibe una captura de pantalla y una instruccion y devuelve un objeto JSON con cuatro formas de respuesta posibles: click (`{"x": ..., "y": ...}`), caja (`{"box": [x1, y1, x2, y2]}`), arrastre (`{"start": {...}, "end": {...}}`) y rechazo (`{"not_found": true}`).
- Coordenadas normalizadas: todas las respuestas usan una rejilla de 0 a 1.000 sobre la captura, convertible a pixeles multiplicando por ancho/1000 y alto/1000.
- Capacidad de rechazo: el modelo esta entrenado para indicar cuando el objetivo solicitado no aparece en la pantalla, con una tasa de falsos rechazos del 5,5% segun el autor.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Soporte para agentes de computer-use: pensado para integrarse en bucles de accion donde un orquestador decide y Deixis localiza el control.
- Ejecucion en dispositivo: el modelo de 0,8B esta disenado para correr en un unico GPU de consumo e incluso en el navegador, segun la model card.
- No se documenta soporte de tool calling ni function calling en el sentido de APIs estructuradas de herramientas; la salida estructurada es el propio JSON de grounding.

## Casos de uso

- Automatizacion de escritorio y RPA: un orquestador captura la pantalla y envia instrucciones como "pulsa Guardar" o "arrastra el archivo X a la carpeta Y"; Deixis devuelve las coordenadas exactas para que el controlador ejecute la accion. Es adecuado por su baja huella de memoria y su capacidad de rechazo cuando el control no esta visible.
- Agentes de navegador web: integrado en un bucle de agente que navega por paginas, Deixis localiza enlaces, botones y campos de formulario a partir de la captura, complementando o sustituyendo al arbol de accesibilidad cuando este no expone el objetivo.
- Testing de interfaces (UI testing): generacion automatica de acciones sobre capturas para validar flujos de usuario en aplicaciones de escritorio o web, con la ventaja de que el modelo devuelve cajas delimitadoras utiles para aserciones visuales.
- Accesibilidad: asistencia a usuarios con dificultades motoras o visuales que dictan una instruccion en lenguaje natural y reciben la localizacion del control en pantalla, con soporte en seis idiomas.
- Automatizacion local y air-gapped: despliegue en maquinas sin conexion o con memoria limitada, donde no es viable enviar capturas a APIs en la nube por motivos de privacidad o cumplimiento.
- Asistente de escritorio integrado en el navegador: la model card indica que el 0,8B esta pensado para ejecutarse en el navegador, lo que habilita extensiones o aplicaciones web que localizan controles sin backend.
- Automatizacion de hojas de calculo y editores: la model card muestra ejemplos de click en botones de guardar, seleccion de celdas y arrastre de pestanas en hojas de calculo, escenarios frecuentes en tareas administrativas repetitivas.

## Benchmarks y rendimiento

Resultados declarados por el autor en DeixisBench test v2 (dataset `eschatialabs/DeixisBench`, split `test`). Los valores no estan verificados de forma independiente (`verified: false`):

| Metrica | Valor |
|---|---|
| Click accuracy (con prompt de rechazo) | 44,5% |
| Box IoU50 | 29,8% |
| Drag accuracy | 31,7% |
| Rechazo de objetivos ausentes | 63,3% |
| Falsos rechazos sobre objetivos presentes (menor es mejor) | 5,5% |

La model card tambien menciona comparaciones del modelo hermano Deixis-4B frente a nueve modelos externos (entre ellos Qwen3-VL-4B y dos variantes de UI-Venus-1.5), pero no se proporcionan en la informacion disponible las cifras completas de esos modelos comparados ni resultados de Deixis-0.8B frente a ellos.

## Requisitos de hardware

- VRAM estimada: con 852.985.920 parametros, en precision completa (fp16/bf16) el peso ocupa aproximadamente 1,7 GB; en cuantizacion de 8 bits alrededor de 0,9 GB y en 4 bits alrededor de 0,5 GB, a lo que hay que sumar la memoria del codificador visual y del procesamiento de imagen (no detallada en la model card).
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4 GB de VRAM deberia ser suficiente en cuantizacion; no se publican requisitos oficiales por modelo de GPU.
- Cabe en GPU de consumo: si, es uno de los objetivos declarados del modelo ("small enough to run on one consumer GPU"). Tambien se indica que la variante 0,8B esta pensada para ejecutarse en el navegador.
- Opciones de despliegue: `transformers` (libreria declarada), Ollama (`ollama.com/mertkayacs/deixis-0.8b`), LM Studio (`lmstudio.ai/mertkayaai/deixis-0.8b`), Docker Hub (`hub.docker.com/r/mertkayacs/deixis-0.8b`) y ModelScope (`modelscope.ai/models/mertkayaai/Deixis-0.8B`). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B | 852.985.920 | No disponible | GUI grounding, 4 formas de respuesta, 6 idiomas | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B | No disponible en esta ficha | No disponible | GUI grounding, mismo esquema de respuesta | Apache-2.0 (segun la model card del proyecto) | Hugging Face |
| Holo-3.1-0.8B (modelo base) | No disponible en esta ficha | No disponible | Vision-lenguaje general | No disponible en esta ficha | Hugging Face |
| Qwen3-VL-4B | No disponible en esta ficha | No disponible | Vision-lenguaje general | No disponible en esta ficha | No disponible en esta ficha |

La model card cita comparaciones de Deixis-4B con Qwen3-VL-4B y UI-Venus-1.5 en DeixisBench, pero no se incluyen en la informacion disponible los datos completos de esos modelos para Deixis-0.8B.

## Limitaciones y advertencias

- Entrenamiento limitado en idiomas: las pantallas de entrenamiento son solo en ingles, turco y aleman; el rendimiento en japones, coreano y chino depende de transferencia y no de datos especificos, segun reconoce el autor.
- Precision moderada: la precision de click del 44,5% y el box IoU50 del 29,8% implican que una fraccion significativa de acciones puede ser incorrecta; en produccion conviene acompanar el modelo con verificacion posterior o un orquestador que valide el estado de la pantalla.
- Riesgo de alucinacion de coordenadas: como todo modelo de grounding, puede devolver una posicion plausible aunque el objetivo no exista; el mecanismo de rechazo reduce el problema (63,3% de rechazo en ausentes) pero no lo elimina.
- Falsos rechazos: un 5,5% de objetivos presentes se rechazan, lo que puede bloquear flujos automatizados.
- Longitud de contexto no documentada: se desconoce cuantas imagenes o instrucciones puede manejar en una misma conversacion, lo que limita el diseno de agentes multi-paso.
- Licencia Apache-2.0: permite uso comercial, pero el benchmark DeixisBench se distribuye bajo CC BY 4.0, con obligacion de atribucion.
- Verificacion de benchmarks: los resultados del model-index tienen `verified: false`, es decir, son declarados por el autor y no han sido validados de forma independiente.
- Modelo pequeno: al tratarse de 0,85B de parametros, no debe esperarse razonamiento complejo ni comprension de interfaces muy densas o con texto muy pequeno; la model card no documenta resolucion maxima de imagen soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (ICAIIC 2027 submission): https://deixisai.com/research
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
