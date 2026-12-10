# jbrashear/jebadiah-4b-v0

## Resumen

Jebadiah 4B v0 es un adaptador LoRA publicado por Jason Brashear (inicialmente bajo el namespace `jbrashear` y posteriormente movido a la organizacion `frontier-infra`) sobre el modelo base `Qwen/Qwen3.5-4B-Base`. No es un modelo generativo al uso: se trata de un modelo de decision de estilo "System One" que responde a preguntas tipadas devolviendo una distribucion de probabilidad sobre las etiquetas de opcion en lugar de texto libre. Soporta tres tipos de pregunta: `choice` (elegir una entre N opciones), `noul` (afirmacion si/no devuelta como P(yes)) y `score` (situar un estado en una rubrica ordenada).

El modelo se entrena y sirve mediante AINode, la infraestructura del mismo autor, que expone las rutas `/v1/decide` y `/v1/systemone` sobre GPU NVIDIA. El entrenamiento se realizo en una sola H100 PCIe durante 39 minutos, con una epoca sobre 11.072 preguntas publicas, y el repositorio ocupa 0,2 GB al contener unicamente los pesos del adaptador PEFT.

Es relevante por su enfoque poco habitual: en lugar de competir en generacion de texto, ataca el problema de la calibracion de decisiones y la salida estructurada con probabilidades interpretables. No obstante, esta es una version antigua (v0) y el propio autor recomienda usar versiones posteriores (v1, v2.1 o la familia 9B/27B) para trabajo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B-Base |
| Parametros totales | 4B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este adaptador; existen builds GGUF y MLX de otras versiones de la familia |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3.5-4B-Base` (revision fijada `1001bb4d`), un transformer decoder-only de 4.000 millones de parametros. La innovacion no esta en la arquitectura del backbone sino en la cabeza de decision: el modelo lee un unico logit por pregunta y lo transforma en una probabilidad sobre las etiquetas de opcion, con temperaturas de calibracion por tipo de pregunta definidas en `temperatures.json`. El entrenamiento consistio en una epoca sobre 11.072 preguntas publicas del dataset `LocalLLaMA/typed-decisions`, completada en 39 minutos sobre una H100 PCIe.

El pipeline de serving aplica las temperaturas por tipo en la ruta (AINode 0.5.32 en adelante); las versiones anteriores del nodo devuelven la distribucion sin temperar, lo que afecta a la calibracion reportada. El autor indica que v1 incorpora datos de entrenamiento con rubricas humanas y una correccion del tratamiento ordinal en las preguntas de tipo `score`, lo que sugiere que esa parte era deficiente en v0. No se detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO; el enfasis esta en el ajuste supervisado sobre preguntas tipadas.

## Capacidades

- Clasificacion y decision tipada en tres modalidades: `choice` (seleccion entre N opciones), `noul` (probabilidad de si/no) y `score` (posicion en rubrica ordenada).
- Salida de probabilidades calibradas por tipo de pregunta cuando se aplican las temperaturas incluidas.
- Lectura de un unico logit por pregunta, lo que reduce coste de inferencia frente a generacion autoregresiva.
- Integracion con las rutas `/v1/decide` y `/v1/systemone` de AINode sobre GPU NVIDIA.
- Soporte de function calling o tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de un solo paso ("System One").
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: calibracion por temperatura, salida estructurada de decisiones, modo `calibration: raw` para obtener la distribucion sin temperar.

## Casos de uso

- Triaje de tickets de soporte: formular cada incidencia como una pregunta `choice` entre categorias predefinidas y usar la probabilidad como umbral de derivacion automatica o escalado a un humano cuando la confianza sea baja.
- Moderacion de contenido binaria: plantear cada pieza como un `noul` ("¿infringe la politica X?") y aprovechar la probabilidad calibrada para fijar umbrales operativos ajustables sin reentrenar.
- Enrutamiento de intenciones en asistentes conversacionales: clasificar la intencion del usuario entre un conjunto cerrado de acciones y usar la distribucion para decidir si se responde o se pide aclaracion.
- Evaluacion de calidad en pipelines de datos: puntuar pares pregunta-respuesta con el tipo `score` sobre una rubrica ordenada, obteniendo una senal ordinal reutilizable para filtrado.
- Verificacion de afirmaciones en dominios cientificos: el tipo `noul` sobre literatura biomedica, con el resultado reportado de 87,7 de exactitud en PubMedQA, permite un primer filtro barato antes de revision experta.
- Clasificacion de transacciones bancarias: las 77 clases de Banking77 encajan en el tipo `choice`, con 68,7 de exactitud reportada, util para etiquetado asistido con revision humana en los casos de baja confianza.
- Investigacion sobre calibracion: servir como punto de comparacion reproducible para estudiar la relacion entre temperatura, exactitud y score de decision en modelos de 4B.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por un tercero):

| Evaluacion | Tarea | Metrica | Valor |
|---|---|---|---|
| Jevals suite 0.1.0, PubMedQA (noul) | Clasificacion de decisiones tipadas | Exactitud | 87,7 |
| Jevals suite 0.1.0, PubMedQA (noul) | Clasificacion de decisiones tipadas | Decision score Jevals | 62,0 |
| Jevals suite 0.1.0, Banking77 (choice, 77 clases) | Clasificacion de decisiones tipadas | Exactitud | 68,7 |
| Jevals suite 0.1.0, Banking77 (choice, 77 clases) | Clasificacion de decisiones tipadas | Decision score Jevals | 53,8 |
| Nimble public human-labelled subsets (13) | Clasificacion de decisiones tipadas | Exactitud macro | 73,0 |

El autor senala explicitamente que el modelo de 4B no se ha ejecutado en JevBench v1.4.2 ni en el Decision Index 0.2.1, por lo que no hay cifras comparables de familia para este tamano. Las cifras de 27B (54,67 en Decision Index, 0,866 en JevBench) y 9B v2 (0,818 en JevBench) corresponden a otras versiones y no deben atribuirse a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB, pero requiere cargar el modelo base de 4B. En fp16 serian aproximadamente 8 GB de pesos, mas overhead de activaciones y KV cache; con cuantizacion de 4 bits el conjunto puede bajar a unos 3-4 GB, aunque no se publican cuantizaciones de este adaptador concreto.
- GPU recomendadas: el autor entreno en una H100 PCIe; para inferencia, cualquier GPU NVIDIA con suficiente VRAM para el base de 4B (A100, H100, L40S, RTX 4090, RTX 3090).
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, 3090, 4080 y tarjetas con 8 GB o mas si se cuantiza el base; no confirmado por el autor para este adaptador.
- Opciones de despliegue: transformers con PEFT (via oficial de este repositorio), servidor AINode con rutas `/v1/decide` y `/v1/systemone`. El autor menciona llama.cpp, Ollama, LM Studio y MLX para builds GGUF/MLX de otras versiones de la familia, no para este adaptador.
- Latencia y throughput: no disponibles. La model card solo indica que se lee un logit por pregunta, lo que en principio abarata la inferencia frente a generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jebadiah 4B v0 (este) | 4B + LoRA | no disponible | Decision tipada con probabilidades calibradas | apache-2.0 | Adaptador PEFT en HF |
| Jebadiah 4B v2 | 4B + LoRA | no disponible | Igual, con datos de rubrica humana y correccion ordinal | apache-2.0 | Pesos completos, GGUF y MLX en HF |
| Jebadiah 9B v2 | 9B | no disponible | Igual, mayor escala | apache-2.0 | GGUF, MLX y pesos completos en HF |
| Jebadiah 27B | 27B | no disponible | Igual, mayor escala | apache-2.0 | Pesos completos, MLX en HF |

No se dispone de comparacion con clasificadores dedicados de terceros (por ejemplo, modelos de sentence classification o NLI) en la informacion proporcionada; las alternativas mas directas son las versiones posteriores del mismo autor, que el propio README recomienda por encima de este v0.

## Limitaciones y advertencias

- Version obsoleta: el autor recomienda explicitamente usar v1, v2 o v2.1 para trabajo nuevo; v0 es una version fija que no se actualizara.
- Solo ingles: la model card declara unicamente `en`, sin garantias en otros idiomas.
- Ambito restringido: no es un modelo generativo; no produce texto, solo distribuciones sobre etiquetas. No sirve para chat, redaccion ni codigo.
- Calibracion dependiente del servidor: las cifras calibradas requieren aplicar `temperatures.json`; un nodo AINode anterior a 0.5.32 devuelve la distribucion sin temperar y los numeros no seran reproducibles.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden de la propia evaluacion del autor.
- Sin datos de contexto: no se publica la longitud de contexto soportada, lo que impide planificar casos con documentos largos.
- Riesgo de error en clases poco representadas: la exactitud de 68,7 en Banking77 con 77 clases sugiere confusiones relevantes en un problema de gran cardinalidad; en produccion conviene umbral de confianza y revision humana.
- El 4B no ha sido evaluado en JevBench ni en el Decision Index, por lo que no hay comparacion directa con las versiones 9B y 27B.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse tambien la licencia del modelo base Qwen3.5-4B-Base antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jbrashear/jebadiah-4b-v0
- Version v1 del 4B: https://huggingface.co/frontier-infra/jebadiah-4b-v1
- Version v2 del 4B: https://huggingface.co/frontier-infra/jebadiah-4b-v2
- Build MLX del 4B v2: https://huggingface.co/frontier-infra/jebadiah-4b-v2-MLX
- Hermano 9B v0: https://huggingface.co/frontier-infra/jebadiah-9b-v0
- GGUF 9B v2.1: https://huggingface.co/frontier-infra/jebadiah-9b-v2-1-GGUF
- GGUF 9B v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2-GGUF
- MLX 9B v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2-MLX
- Modelo 27B: https://huggingface.co/frontier-infra/jebadiah-27b
- MLX 27B: https://huggingface.co/frontier-infra/jebadiah-27b-MLX
- Playground en navegador: https://huggingface.co/spaces/frontier-infra/jebadiah-playground
- Decision Index 0.2.1: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Registro de ejecuciones del Decision Index: https://huggingface.co/datasets/frontier-infra/jebadiah-decision-index-results/tree/main/runs/jebadiah-27b-1c0d794f
- Coleccion de la familia: https://huggingface.co/collections/frontier-infra/jebadiah-open-system-one-decision-models-6ab80765ddd3fa0b3eba5213
- Repositorio GitHub con detalles de JevBench: https://github.com/getainode/jebadiah#where-we-stand-on-jevbench
- Sitio del proyecto: https://jebadiah.ai
- Espejo en ModelScope: https://www.modelscope.ai/profile/JasonBrashear
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
