# mangaba-ai/Mangaba-Zero-Ferramentas-14B

## Resumen

Mangaba-Zero-Ferramentas-14B es un adaptador LoRA de la familIa Mangaba AI, construido sobre el modelo base Qwen/Qwen3-14B. Su proposito concreto es especializar al modelo en la llamada de herramientas (tool calling / function calling): elegir la funcion correcta, rellenar los argumentos con exactitud y abstenerse de invocar herramienta cuando la peticion no la requiere. El adaptador ha sido entrenado por Mangaba AI (Brasil) mediante SFT con LoRA.

Es relevante porque aborda uno de los fallos mas frecuentes en pipelines de agentes: la llamada espurea o el relleno incorrecto de argumentos. El autor reporta mejoras medibles frente al modelo base en un conjunto de evaluacion propio (30 casos de llamada con herramienta y 15 casos sin herramienta adecuada, fuera de entrenamiento), pasando de 97% a 100% en seleccion de herramienta correcta y de 80% a 90% en llamada exacta, manteniendo el 100% de abstencion correcta.

El adaptador se publica como PEFT (repo de 0,1 GB), con licencia Apache-2.0, soporte para portugues y ingles, y esta pensado para despliegue on-premises en infraestructura brasileña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-14B (transformer denso) |
| Parametros totales | 14B (corresponden al modelo base Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento; aplicable cuantizacion del base no documentada) |
| Idiomas soportados | pt, en (portugues e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |
| Modelo base | Qwen/Qwen3-14B |
| Hiperparametros LoRA | r=16, alpha=32, lr=1e-4, 1 epoca |
| Dataset de entrenamiento | mangaba-ai/mangaba-ferramentas-sft |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado al transformer denso Qwen3-14B. No redefine la arquitectura base: la especializacion se limita a los rangos de adaptacion con r=16 y alpha=32, entrenados durante una unica epoca con tasa de aprendizaje 1e-4. El entrenamiento se realizo por SFT en dos GPUs NVIDIA L40S en Brasil.

Los datos de entrenamiento son abiertos y de terceros: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). El autor declara que no se ha usado dato de cliente alguno. El conjunto xLAM irrelevance resulta clave para la tarea de abstencion: entrena al modelo a no invocar herramientas en peticiones que no las requieren. El pipeline de evaluacion reporta tres metricas: seleccion de la herramienta correcta, llamada exacta (argumentos incluidos) y abstencion correcta cuando procede, medidas sobre 30 casos con herramienta y 15 sin herramienta adecuada fuera del conjunto de entrenamiento.

## Capacidades

- Generacion de texto conversacional en portugues (pt-br) e ingles.
- Llamada de herramientas (tool calling) y function calling: seleccion de funcion y rellenado de argumentos.
- Capacidad de abstencion: no invocar herramienta cuando la peticion no la requiere.
- Razonamiento en multiples pasos orientado a agentes, heredado del modelo Qwen3-14B base.
- Generacion de codigo como capacidad heredada de Qwen3-14B (no es la especializacion del adaptador).
- Modo de razonamiento del base mediante etiquetas think (heredado; el adaptador no documenta cambios).
- Multilingue: portugues e ingles documentados.

## Casos de uso

- Orquestacion de agentes con LLM en produccion: el adaptador mejora la precision de seleccion de herramienta y el relleno de argumentos, reduciendo llamadas erroneas en flujos de agentes multi-paso. Adecuado por su especializacion explicita en function calling.
- Automatizacion de back-office con herramientas internas: sobre Qwen3-14B permite enrutar peticiones hacia APIs de CRM, ERP o calendario, con el beneficio de abstencion cuando el usuario plantea una pregunta que no requiere accion.
- Atencion al cliente en portugues de Brasil: conversaciones multi-turno en pt-br con derivacion a herramientas (consulta de pedido, ticket, estado de cuenta) sobre infraestructura on-premises en Brasil, alineado con el posicionamiento de IA soberana del autor.
- Pipelines RAG con re-ranking por herramienta: cuando el sistema dispone de varias funciones de recuperacion, el adaptador decide cual invocar y con que query, y no invoca ninguna si la consulta se responde con contexto ya recuperado.
- Control de dispositivos o sistemas IoT con comandos en linguaje natural: traduccion de ordenes a llamadas de funcion con argumentos estructurados, con proteccion frente a ejecuciones espurias gracias a la alta tasa de abstencion.
- Evaluacion y benchmark de function calling: el adaptador sirve como referencia para medir el impacto de un SFT ligero (una epoca, LoRA r=16) sobre la precision de tool calling respecto del base Qwen3-14B.
- Despliegue regulado con requisitos de datos en territory: al poder ejecutarse on-premises con el base Qwen3-14B y un adaptador de 0,1 GB, encaja en escenarios que exigen residencia de datos en Brasil y licencia permisiva (Apache-2.0).

## Benchmarks y rendimiento

El autor publica una evaluacion propia de llamada de herramientas (30 casos con herramienta y 15 casos sin herramienta adecuada, fuera de entrenamiento). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible.

| Metrica | Qwen3-14B original | Adaptador ajustado |
|---|---|---|
| Herramienta correcta | 97% | 100% |
| Llamada exacta | 80% | 90% |
| No llamo cuando no debia | 100% | 100% |

Nota: la evaluacion es de tamano reducido (45 casos) y de construccion propia del autor; no es comparable directamente con BFCL ni con otras suites publicas de function calling.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB y se usa junto con el modelo base Qwen3-14B; los requisitos reales los marca el base.
- Inferencia en precision completa (BF16) de un base de 14B: del orden de 28-30 GB de VRAM solo en pesos, mas memoria para KV cache; encaja en A100 40/80 GB, H100, L40S o similares.
- En consumer GPU: con cuantizacion de 4 bits (por ejemplo, GGUF Q4_K_M o AWQ) el base de 14B ronda 8-10 GB, por lo que cabe en RTX 4090 (24 GB) y, con margen justo, en RTX 3090. En GPUs de 12-16 GB solo con cuantizaciones agresivas (3-4 bits) y contextos cortos.
- El adaptador se distribuye como PEFT: la carga requiere transformers + peft y fusionar el LoRA sobre el base para usar formatos estandar.
- Opciones de despliegue: transformers con peft, fusion y exportacion a vLLM o TGI; para llama.cpp/Ollama/GGUF es necesario fusionar primero el adaptador sobre el base y cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se hizo en 2x L40S, pero el autor no publica cifras de inferencia.
- Nota importante: la model card no documenta si existen exportaciones GGUF con el adaptador ya aplicado; se distribuye solo el adaptador.

## Comparativa con modelos similares

| Modelo | Base / tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Zero-Ferramentas-14B | LoRA sobre Qwen3-14B | 14B (base) | no disponible | Apache-2.0 | HF (repo PEFT, 0,1 GB) |
| Qwen/Qwen3-14B | Denso, sin adaptador | 14B | no disponible en esta ficha | Apache-2.0 | HF |
| Hermes function-calling (base de datos) | Referencia de datos, no modelo | no aplica | no aplica | Apache-2.0 (dataset) | HF |
| xLAM function-calling | Datos y modelos de function calling de Salesforce | no disponible | no disponible | CC-BY-4.0 (dataset) | HF |

No se dispone de datos de comparacion con modelos LoRA equivalentes de tool calling en la informacion proporcionada. Comparacion relevante disponible: frente al base Qwen3-14B, el adaptador sube la llamada exacta del 80% al 90% y la seleccion correcta del 97% al 100%, sin degradar la abstencion (100% en ambos) en la evaluacion del autor.

## Limitaciones y advertencias

- Evaluacion pequena: 45 casos en total, de elaboracion propia y fuera de entrenamiento; no hay validacion independiente ni resultados en suites estandar de function calling.
- Idiomas: solo se documentan portugues e ingles; el comportamiento en otras lenguas es desconocido.
- No se documenta la longitud de contexto efectiva del modelo ajustado; conviene verificar en el base Qwen3-14B antes de disenar pipelines con ventanas largas.
- Riesgo de alucinacion: aunque la metrica de abstencion es 100% en el conjunto del autor, no hay garantia de que se mantenga fuera de la distribucion de entrenamiento; en produccion deberian anadirse validaciones de esquema de argumentos.
- Sesgos: los datos provienen de conjuntos publicos (Hermes, xLAM) sin evaluacion de sesgo documentada por el autor.
- Licencia: Apache-2.0 en el adaptador, pero los datos de entrenamiento incluyen xLAM bajo CC-BY-4.0, que exige atribucion en derivados; revisar obligaciones de atribucion antes de redistribuir.
- Propiedad intelectual: el autor declara titularidad del ajuste y los pesos resultantes a nombre de Mangaba AI Tecnologia Ltda (CNPJ 70.775.230/0001-08) y del fundador Dheiver Santos, con cesion a la empresa.
- Muy pocas descargas (68) y 0 likes en la fecha de consulta: adopcion reducida, sin evidencia de uso en produccion por terceros.
- No es un modelo autonomo: requiere cargar y fusionar el base Qwen3-14B, con las obligaciones de licencia de este.
- El adaptador no documenta si se han mantenido las capacidades generales del base tras el SFT de una epoca; conviene evaluar regresion en tareas generales antes de sustituir al base en produccion.
- Los literales de razonamiento del base (etiquetas think) no se documentan como modificados por el adaptador; si se despliega en un framework que interpreta dichas etiquetas, verificar compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Zero-Ferramentas-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Coleccion de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Organizacion Mangaba AI: https://huggingface.co/mangaba-ai
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Sitio del autor: https://www.mangaba.ia.br
- Imagen de cabecera: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-agt.png
- Papers y blogs adicionales: no disponibles en la informacion proporcionada.
