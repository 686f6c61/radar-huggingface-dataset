# firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-RR-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B-Unbound-RR, publicado por el usuario firelzrd en Hugging Face. Se trata de una variante del modelo Qwen4-35B-A3B de Alibaba Cloud, pasada por el ajuste Unbound del laboratorio nokeep y modificada con una reduccion de repeticiones (RR) que desactiva las cabezas de atencion 9 y 12 de la ultima capa para mitigar los bucles de repeticion durante el razonamiento. El checkpoint esta empaquetado en el formato A-KF del motor QEngine, con expertos enrutados cuantizados a 4 bits sobre una rejilla no uniforme de 16 niveles y pesos densos en BF16 que el motor redondea a INT8 al cargar.

La relevancia de esta publicacion es doble. Por un lado, demuestra un flujo de cuantizacion GPTQ capa por capa especifico para arquitecturas MoE con rejillas de cuantizacion no uniformes, midiendo la degradacion frente al modelo BF16 con metricas de KL y acuerdo top-1. Por otro, el autor la marca explicitamente como "candidate": el diseno de archivos carga y responde correctamente en QEngine 2.1.0, pero el efecto sobre los bucles, la velocidad y la precision en tareas no se han medido en este checkpoint concreto.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35 000 millones de parametros totales, aproximadamente 3 000 millones activos por token, segun la nomenclatura A3B), si bien el autor advierte que el recuento de parametros no esta verificado. El contexto maximo configurado en el ejemplo de despliegue es de 262 144 tokens. La licencia es Apache-2.0, con la obligacion adicional de atribucion a nokeep cuando se ofrezca como servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), checkpoint A-KF para QEngine; no es una arquitectura de capas en bucle |
| Parametros totales | 35B (segun nomenclatura del nombre; no verificado por el autor) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | Hasta 262 144 tokens en el ejemplo de despliegue (--max-ctx 262144) |
| Tipos de cuantizacion | Expertos enrutados INT4 sobre rejilla "kf" de 16 niveles con una escala fp16 por grupo de 128; atencion, expertos compartidos y lm_head en BF16 (redondeados a INT8 por QEngine al cargar); tabla n-gram en INT8 |
| Idiomas soportados | No disponible (la model card no los enumera; el calibrado incluye texto en ingles y japones) |
| Licencia | Apache-2.0, con atribucion obligatoria a "Qwen4-35B-A3B-Unbound by nokeep" en servicios alojados |
| Formato de pesos | safetensors (checkpoint A-KF de QEngine), con ngram_int8.safetensors, token_rank.bin, expert_prior.bin y config.json |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos de Alibaba Cloud con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. Sobre esa base, nokeep aplico su ajuste Unbound (variante nokeep), y firelzrd anadio la modificacion RR: las cabezas de atencion 9 y 12 de la ultima capa quedan desactivadas, con las columnas de entrada de su o_proj puestas a cero, para reducir los bucles de repeticion durante el modo de razonamiento. No se trata de una arquitectura de capas en bucle pese a la etiqueta "loops" del nombre.

La cuantizacion se realizo con GPTQ capa por capa, con tamano de grupo 128, damping 0,01, sin act-order, escala igual a absmax/8 multiplicada por el mejor de seis factores y nivel mas cercano en la rejilla kf de 16 niveles leida del checkpoint A-KF publicado. Las activaciones se propagaron a traves de las capas ya cuantizadas y los pesos densos se redondearon a INT8 como hace QEngine. El conjunto de calibracion fueron 128 fragmentos de 2048 tokens de fuentes publicas: codigo de la biblioteca estandar de Python (35 %), glaiveai/glaive-function-calling-v2 (20 %), Wikipedia en ingles 20231101 (13 %), Wikipedia en japones 20231101 (12 %), GSM8K de entrenamiento (10 %) y databricks-dolly-15k-ja (10 %). No se mencionan datos sobre RLHF, DPO ni el volumen total de tokens de preentrenamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento (etiquetas think), segun la herencia del modelo base Qwen4.
- Capacidad multilingue por herencia del modelo base, aunque la model card no enumera idiomas concretos.
- Soporte de function calling y tool calling, evidenciado por el uso de glaive-function-calling-v2 en el calibrado y por la etiqueta correspondiente.
- Razonamiento matematico, con GSM8K presente en el conjunto de calibracion.
- Generacion de codigo, con el 35 % del calibrado proveniente de la biblioteca estandar de Python.
- Decodificacion especulativa mediante el modelo draft DFlash2 opcional (RadixArk/Qwen4-35B-A3B-Dflash2), que acelera la generacion.
- Tabla n-gram integrada (ngram_int8.safetensors) para tecnicas de decodificacion asistida por n-gramas.
- Vision desactivada en el despliegue de referencia (--vision 0); no se documenta soporte de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a su ventana de hasta 262 144 tokens, util para historiales extensos de tickets y documentacion de producto.
- Generacion de codigo en produccion: el calibrado con codigo de la biblioteca estandar de Python y el soporte de function calling permiten integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y revision de parches.
- Razonamiento matematico asistido: la presencia de GSM8K en el calibrado sugiere utilidad en resolucion de problemas aritmeticos paso a paso, con el modo de pensamiento activado.
- Agentes multi-paso con llamadas a herramientas: la tabla n-gram y el soporte de tool calling lo hacen adecuado para orquestacion de agentes que encadenan busquedas, calculos y escritura de archivos.
- Procesamiento de documentos largos en ingles y japones: el contexto de 262 144 tokens y el calibrado bilingue permiten resumir o extraer informacion de contratos, manuales y articulos extensos.
- Despliegue en infraestructura de dos GPUs de consumo: el ejemplo oficial con 2 x RTX 3090 en TP2 demuestra que el modelo cabe en hardware de gama alta de consumo, lo que facilita prototipado y entornos de investigacion con presupuesto limitado.
- Servicio de inferencia self-hosted con QEngine: el contenedor Docker oficial (ghcr.io/bpx03/qengine:2.1.0) permite levantar una API compatible en un puerto local con un solo comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion frente al modelo BF16, sobre 16 fragmentos reservados de 2048 tokens de una mezcla distinta de las mismas fuentes:

| Metrica | Valor |
|---|---|
| KL de siguiente token | 0,0949 |
| Acuerdo top-1 | 91,7 % |
| NLL de los tokens verdaderos (BF16) | 1,7265 |
| NLL de los tokens verdaderos (cuantizado) | 1,7262 |
| Error relativo de pesos de expertos por capa | 0,11-0,13 |

El autor advierte que estas cifras no son comparables con las de la model card del checkpoint A-KF, que usan otro texto y procedimiento. Tampoco se midieron el efecto sobre los bucles de repeticion, la velocidad ni la precision en tareas para este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 46,1 GB, y el autor advierte que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros.
- GPU recomendadas: el ejemplo oficial se probo con 2 x RTX 3090 en tensor parallel 2 (TP2) con DFlash2; es previsible que funcione en A100, H100 y otras GPUs con suficiente memoria, aunque no se documentan pruebas.
- Cabe en GPU de consumo: si, segun el ejemplo del autor con dos RTX 3090 (24 GB cada una).
- Opciones de despliegue: exclusivamente QEngine (version 1.7.3 o superior, probado en 2.1.0), solo CUDA, mediante la imagen Docker ghcr.io/bpx03/qengine:2.1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la velocidad no se midio en este checkpoint. El modelo draft DFlash2 es opcional pero acelera la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine | 35B totales / ~3B activos (no verificado) | 262 144 tokens | Expertos INT4 kf + densos BF16/INT8 | Apache-2.0 + atribucion nokeep | QEngine (CUDA) |
| firelzrd/Qwen4-35B-A3B-Unbound-RR | 35B totales / ~3B activos (no verificado) | No disponible | BF16 (referencia de calidad) | Apache-2.0 + atribucion nokeep | Cualquiera compatible con safetensors |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / ~3B activos (no verificado) | No disponible | Expertos INT4 kf + densos INT8 | Apache-2.0 | QEngine (CUDA) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (no verificado) | No disponible | BF16 original | Apache-2.0 | Multiples |

La comparativa se limita a la familia Qwen4-35B-A3B porque la informacion proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoria. No disponible para comparaciones de rendimiento con alternativas externas.

## Limitaciones y advertencias

- Estado "candidate": el autor no ha medido el efecto sobre los bucles de repeticion, la velocidad ni la precision en tareas de este checkpoint concreto.
- La modificacion RR desactiva dos cabezas de atencion de la ultima capa; puede degradar capacidades no evaluadas, especialmente en tareas que dependian de esas cabezas.
- El recuento de parametros (35B totales, ~3B activos) no esta verificado por el autor; no debe usarse para inferir VRAM ni tamano de pesos.
- El archivo expert_prior.bin es una copia del checkpoint A-KF y no se remidio para este modelo; solo afecta a los modos de ahorro de memoria.
- Dependencia exclusiva de QEngine (CUDA, version 1.7.3 o superior): no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Riesgo de alucinacion y sesgos: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B y el ajuste Unbound de nokeep.
- Idiomas soportados no enumerados; el calibrado solo cubre ingles y japones, por lo que el rendimiento en castellano no esta verificado.
- Restriccion de licencia: Apache-2.0 exige atribuir "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai cuando el modelo o un derivado se ofrezca como servicio alojado, API o parte de un producto.
- La vision esta desactivada en el despliegue de referencia (--vision 0); no se documenta soporte multimodal activo.
- El modelo draft DFlash2 no esta incluido en el repositorio y debe descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine
- Modelo base (BF16): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Checkpoint A-KF de referencia: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Motor QEngine: https://github.com/bpx03/QEngine
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- nokeep: https://nokeep.ai
- Discusion sobre la ablacion de cabezas: discussion #130 en Qwen/Qwen4-35B-A3B
