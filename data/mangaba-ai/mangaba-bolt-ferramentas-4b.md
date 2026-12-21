# mangaba-ai/Mangaba-Bolt-Ferramentas-4B

## Resumen

Mangaba-Bolt-Ferramentas-4B es un adaptador LoRA de la serie de agentes y llamada de herramientas de Mangaba AI, construido sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. Su objetivo concreto es que el modelo elija la funcion correcta, rellene los argumentos con exactitud y, cuando la peticion no requiere ninguna herramienta, no invoque nada. El adaptador se publica en formato PEFT (safetensors) y ocupa aproximadamente 0,2 GB en el repositorio.

El ajuste se realizo con SFT y LoRA (r=16, alpha=32, learning rate 1e-4) durante una epoca sobre 2 GPU L40S, empleando datos abiertos de function calling: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). No se usaron datos de clientes. El modelo esta orientado a portugues de Brasil e ingles, y su relevancia actual radica en que mejora la tasa de rechazo correcto de llamadas innecesarias (de 94% a 100%) sin degradar la exactitud de la llamada, un punto critico en pipelines de agentes en produccion.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NVIDIA Nemotron-3.5-Bolt-E4B) con adaptador LoRA acoplado |
| Parametros totales | No disponible (el adaptador pesa ~0,2 GB; el modelo base es de clase 4B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | OpenMDW 1.1 (licencia del modelo base; el adaptador se publica bajo la misma licencia "other" enlazada a OpenMDW 1.1) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32) aplicado sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, que pertenece a la familia Nemotron 3.5 Bolt de NVIDIA. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, mecanismos de atencion lineal o decodificacion especulativa), por lo que esos datos no estan disponibles en la informacion proporcionada.

El entrenamiento consistio en SFT con LoRA durante una epoca, con learning rate 1e-4, ejecutado en 2 GPU NVIDIA L40S en Brasil. Los datos de entrenamiento son abiertos y provienen de tres fuentes: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0), publicados como dataset mangaba-ai/mangaba-ferramentas-sft. La innovacion destacable es el enfasis explicito en la clase negativa (casos en los que no hay herramienta adecuada), lo que se refleja en la metrica de "no llamar cuando no se debe", que pasa del 94% en el modelo original al 100% en el ajustado.

## Capacidades

- Llamada de funciones y herramientas (tool calling / function calling): seleccion de la funcion correcta y generacion de argumentos.
- Rechazo correcto de llamadas: el modelo no invoca ninguna herramienta cuando la peticion no lo requiere.
- Razonamiento multi-paso orientado a agentes: el caso de uso declarado es el de agentes y pipelines de llamada de herramientas.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingues limitadas a portugues (pt, pt-BR) e ingles (en).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en portugues de Brasil: el modelo puede decidir si la consulta del usuario requiere consultar una API interna (estado de pedido, saldo, ticket) o responder directamente, gracias a su 100% de rechazo correcto en peticiones sin herramienta adecuada, lo que evita llamadas innecesarias y reduce coste y latencia.
- Orquestacion de agentes en produccion: al integrarse sobre el modelo base Nemotron 3.5 Bolt, el adaptador actua como capa de enrutamiento de herramientas en un agente que encadena llamadas a distintas APIs; es adecuado porque mantiene el 87% de exactitud en la llamada y mejora la selectividad.
- Automatizacion de back-office en empresas brasilenas: extraccion de argumentos estructurados (fechas, identificadores, importes) a partir de texto libre para rellenar formularios o lanzar operaciones en sistemas ERP/CRM, aprovechando el soporte de pt-BR.
- Asistentes de codigo con acceso a herramientas: el modelo puede decidir cuando invocar funciones como ejecutar tests, consultar documentacion o abrir un issue, y abstenerse cuando la pregunta es puramente conceptual.
- Pipelines de atencion en ingles y portugues: entornos bilingues donde el mismo adaptador debe gestionar peticiones en ambos idiomas, por ejemplo soporte tecnico en una empresa con clientes en Brasil y en mercados angloparlantes.
- Evaluacion y benchmarking de function calling: el adaptador sirve como referencia para medir la mejora de la tasa de rechazo correcto sobre el modelo base en conjuntos de prueba fuera de entrenamiento (100 casos con llamada y 50 sin herramienta adecuada).

## Benchmarks y rendimiento

La model card reporta una evaluacion propia sobre 150 casos fuera de entrenamiento (100 casos de llamada y 50 casos sin herramienta adecuada):

| Metrica | Modelo original | Modelo ajustado |
|---|---|---|
| Herramienta correcta | 99% | 100% |
| Llamada exacta | 87% | 87% |
| No llamo cuando no debia | 94% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa ~0,2 GB y debe cargarse junto con el modelo base de clase 4B en BF16, que por tamano requiere del orden de 8-10 GB de VRAM en BF16 (estimacion orientativa no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA L40S; para inferencia del modelo base de 4B son adecuadas GPU de 16 GB o superiores (RTX 4090, L40S, A100, H100).
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y en GPU de 16 GB con cuantizacion del modelo base; no se documentan requisitos minimos exactos.
- Opciones de despliegue: al ser un adaptador PEFT/LoRA, debe cargarse con la libreria `peft` sobre el modelo base; no se documentan conversiones a GGUF ni compatibilidad con llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo se compara en la propia model card contra su modelo base (NVIDIA Nemotron-3.5-Bolt-E4B-BF16), con los resultados de la tabla de benchmarks. No se han documentado comparaciones con otros adaptadores de function calling (por ejemplo, variantes de Hermes o xLAM) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets abiertos de function calling en ingles y portugues, el comportamiento fuera de esos dominios no esta caracterizado.
- Riesgo de alucinacion: el modelo puede generar argumentos plausibles pero incorrectos en llamadas a funciones; la exactitud de la llamada se mantiene en 87%, por lo que uno de cada ocho casos aproximados puede fallar en los argumentos.
- Limitaciones de contexto e idioma: solo se declaran portugues (pt, pt-BR) e ingles; no hay datos sobre longitud de contexto maxima ni sobre rendimiento en otros idiomas.
- Restricciones de licencia: el adaptador se publica bajo OpenMDW 1.1, la misma licencia del modelo base; deben revisarse los terminos de OpenMDW 1.1 para uso comercial. La model card declara que el ajuste y los pesos resultantes son propiedad intelectual de Mangaba AI, con titularidad registrada a nombre del fundador (Dheiver Santos) hasta la constitucion del CNPJ.
- Caveats para produccion: el modelo es un adaptador LoRA, no un modelo autonomo; requiere cargar el modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16 y la libreria `peft`. La evaluacion reportada (150 casos) es pequena y de elaboracion propia, sin benchmarks estandar ni evaluacion por terceros. El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.
- El modelo base pertenece a NVIDIA y sigue su licencia; cualquier uso debe cumplir simultaneamente las condiciones del modelo base y del adaptador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mangaba-ai/Mangaba-Bolt-Ferramentas-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Coleccion de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor: https://www.mangaba.ia.br
- Perfil del autor en Hugging Face: https://huggingface.co/mangaba-ai
