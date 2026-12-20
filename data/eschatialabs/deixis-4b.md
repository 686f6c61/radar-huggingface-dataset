# eschatialabs/Deixis-4B

## Resumen

Deixis-4B es un modelo de vision-lenguaje (VLM) de 4.539 millones de parametros desarrollado por Eschatia Labs, disenado especificamente para GUI grounding: dada una captura de pantalla y una instruccion en lenguaje natural, devuelve la coordenada de un clic, una caja delimitadora, una accion de arrastre o una respuesta de rechazo (`{"not_found": true}`) cuando el objetivo no esta presente. Se construye como un fine-tuning de Hcompany/Holo-3.1-4B (arquitectura etiquetada como qwen3_5) y se distribuye bajo licencia Apache-2.0.

El modelo resuelve un problema concreto en agentes de computer-use: cuando el arbol de accesibilidad de un sistema operativo no expone un control, el agente necesita "ver" la pantalla y localizar el elemento. Deixis-4B esta pensado para ejecutarse en una sola GPU de consumo, con una variante hermana Deixis-0.8B orientada a ejecucion en navegador. Destaca por su capacidad de rechazo calibrada (70.6% de objetivos ausentes rechazados con solo 5.1% de falsos rechazos) y por su cobertura multilingue en seis idiomas (ingles, turco, aleman, japones, coreano y chino).

La relevancia actual radica en que combina tres factores poco frecuentes en modelos pequenos de grounding: precision competitiva frente a modelos de hasta 32B en tareas de caja y arrastre, una tasa de falsos rechazos muy inferior a la de alternativas como Qwen3-VL-4B, y un ecosistema completo (pesos, codigo, receta de entrenamiento y benchmark DeixisBench) bajo licencias permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (fine-tuning de Hcompany/Holo-3.1-4B) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de), japones (ja), coreano (ko), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Deixis-4B es un fine-tuning de Hcompany/Holo-3.1-4B, un modelo de vision-lenguaje etiquetado con la arquitectura qwen3_5 en los metadatos del Hub. El modelo procesa pares imagen-texto (pipeline `image-text-to-text`) y genera respuestas estructuradas en JSON sobre una rejilla normalizada de 0 a 1.000, donde las coordenadas se convierten a pixeles multiplicando por ancho/1000 y alto/1000. Las cuatro formas de respuesta son clic, caja, arrastre y rechazo.

El entrenamiento se realizo sobre capturas de pantalla en ingles, turco y aleman exclusivamente. Las mejoras observadas en japones, coreano y chino (de 3,5 puntos en chino a 10,1 puntos en coreano en precision de clic) son por tanto transferencia desde los idiomas de entrenamiento, no exposicion directa. Respecto al modelo base, el fine-tuning eleva el rechazo de objetivos ausentes del 6,7% al 70,6%, la caja IoU50 del 13,7% al 46,0%, la precision de arrastre del 12,7% al 37,0% y la precision de clic del 49,3% al 55,3%. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla mediante clic, caja delimitadora o arrastre.
- Formato de salida estructurado: respuestas JSON sobre rejilla 0-1.000 con cuatro formas (click, box, drag, refusal).
- Rechazo calibrado: devuelve `{"not_found": true}` cuando el objetivo no esta visible, con 70,6% de rechazo correcto en objetivos ausentes.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Computer-use y agentes GUI: pensado para integrarse en agentes de automatizacion de interfaz.
- Integracion con herramientas: disponible en Ollama, LM Studio, Docker Hub y ModelScope, ademas de transformers.
- Uso en localdive: integrado como componente de vision en el agente local open source localdive.
- Modelo pequeno para edge/on-device: 4,54B parametros, ejecutable en una GPU de consumo.

## Casos de uso

- Agentes de computer-use en escritorio: cuando el arbol de accesibilidad no expone un control, el agente envia una captura al modelo y recibe coordenadas de clic para interactuar con el elemento. Su rechazo calibrado evita acciones erroneas sobre objetivos inexistentes.
- Automatizacion de pruebas de interfaz (UI testing): el modelo localiza botones, campos y etiquetas por descripcion textual, permitiendo generar o reparar selectores visuales en pipelines de pruebas end-to-end.
- Automatizacion robótica de procesos (RPA): localizacion de campos en aplicaciones legacy sin API, usando cajas delimitadoras para extraer o rellenar datos.
- Agentes de navegador web: grounding de elementos en paginas renderizadas como imagen, util cuando el DOM es dinamico o esta ofuscado.
- Accesibilidad: asistencia a usuarios con discapacidad visual mediante localizacion de controles descritos en lenguaje natural sobre la pantalla.
- Asistente de edicion en local: integrado en aplicaciones de escritorio (como localdive) para apuntar a controles sin enviar capturas a la nube.
- Arrastre y reorganizacion en interfaces: la precision de arrastre del 37,0% permite tareas como mover archivos, pestanas o elementos entre paneles.

## Benchmarks y rendimiento

Resultados declarados por el autor en DeixisBench test v2 (split test del dataset eschatialabs/DeixisBench). No verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 55,3% |
| Box IoU50 | 46,0% |
| Drag accuracy | 37,0% |
| Absent targets refused | 70,6% |
| Present targets refused (false refusal, menor es mejor) | 5,1% |

Segun la model card, en un subconjunto compartido de DeixisBench el modelo alcanza 46,2% de box IoU50 y 37,0% de drag accuracy, los mejores de nueve modelos comparados (incluidos modelos de hasta 32B), y rechaza 70,6% de objetivos ausentes con 4,3% de falsos rechazos, frente a Qwen3-VL-4B que rechaza 73,9% con 34,2% de falsos rechazos. Dos modelos UI-Venus-1.5 superan a Deixis-4B en precision de clic.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 4,54B en precision completa (bf16) se situa alrededor de 9-10 GB, y en cuantizaciones de 8 y 4 bits por debajo de 6 GB y 3-4 GB respectivamente (estimacion orientativa, no declarada por el autor).
- GPU recomendadas: el autor indica que cabe en una sola GPU de consumo; no especifica modelos concretos.
- Cabe en GPU de consumo: si, segun la model card.
- Opciones de despliegue: transformers (libreria principal), Ollama, LM Studio, Docker Hub y ModelScope. No se mencionan vLLM, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Box IoU50 | Drag accuracy | Rechazo de ausentes | Falsos rechazos | Licencia |
|---|---|---|---|---|---|---|---|
| Deixis-4B | 4,54B | No disponible | 46,0% | 37,0% | 70,6% | 5,1% | Apache-2.0 |
| Qwen3-VL-4B | ~4B | No disponible | No disponible | No disponible | 73,9% | 34,2% | No disponible |
| UI-Venus-1.5 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Segun la model card, Deixis-4B obtiene las mejores puntuaciones de caja y arrastre de nueve modelos comparados, incluidos modelos de hasta 32B. Dos modelos UI-Venus-1.5 superan a Deixis-4B en precision de clic. No se dispone de datos detallados del resto de comparadores en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- El entrenamiento solo cubrio capturas en ingles, turco y aleman; el rendimiento en japones, coreano y chino depende de transferencia y puede ser menos robusto.
- La precision de arrastre (37,0%) es baja en terminos absolutos, lo que limita su uso en tareas de arrastre sin verificacion posterior.
- La precision de clic (55,3%) queda por debajo de dos modelos UI-Venus-1.5, por lo que no es la mejor opcion para tareas dominadas por clics.
- Riesgo de alucinacion de coordenadas en interfaces muy densas o con elementos visualmente ambiguos; el rechazo calibrado mitiga pero no elimina este riesgo.
- No se detalla la longitud de contexto soportada, lo que impide planificar conversaciones multi-turno largas o capturas de muy alta resolucion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Hcompany/Holo-3.1-4B puede tener condiciones propias que conviene revisar antes de produccion.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Modelo hermano Deixis-0.8B: https://huggingface.co/eschatialabs/Deixis-0.8B
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (ICAIIC 2027 submission): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Ollama: https://ollama.com/mertkayacs/deixis-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
