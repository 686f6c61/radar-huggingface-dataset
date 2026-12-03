# addiesam/Qwen-DeepONet-Drafter-preview

## Resumen

Qwen-DeepONet-Drafter-preview es un modelo "drafter" para decodificacion especulativa, desarrollado por el usuario addiesam. No es un modelo de lenguaje generativo autonomo, sino una red compacta que predice los siguientes 7 tokens a partir de los estados ocultos que ya ha calculado el modelo objetivo, de modo que el modelo grande pueda verificar varias propuestas en una sola pasada. Su proposito es acelerar la inferencia de modelos Qwen sin alterar la salida final.

La innovacion principal es que se trata de un drafter generalizado: un unico conjunto de pesos (un nucleo compartido mas adaptadores finos por modelo) sirve para tres modelos objetivo distintos, Qwen3.5-0.8B, Qwen3.5-9B y Qwen3.8-27B. Frente al enfoque habitual de entrenar un drafter pequeno por cada modelo, esto reduce el coste de almacenamiento y de mantenimiento. El autor lo presenta como el primer drafter de decodificacion especulativa entrenado con DeepONet del que tiene constancia.

El modelo tiene 70.542.592 parametros (unos 70,5 millones) y el repositorio ocupa aproximadamente 0,1 GB. Se distribuye bajo licencia Apache 2.0 y solo en formato safetensors. Es una version preview: el entrenamiento no esta finalizado y el propio autor advierte que no es el drafter mas rapido disponible, sino que sus ventajas son el tamano reducido y la reutilizacion de una misma carpeta para varios modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red compacta tipo DeepONet (nucleo compartido + adaptadores por modelo) que lee estados ocultos del modelo objetivo y predice 7 tokens por paso |
| Parametros totales | 70.542.592 (aproximadamente 70,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible de forma oficial; los datos de entrenamiento incluyen principalmente salida de Cline (codigo y agente) con algo de cantonés y mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, vocab.safetensors, config.json) |

## Arquitectura y entrenamiento

El drafter no es un transformer autoregresivo convencional. Es una red compacta inspirada en DeepONet que consume los estados ocultos que el modelo objetivo ya ha computado y, en un solo paso, emite una prediccion de los 7 tokens siguientes. La arquitectura se divide en dos componentes: un nucleo compartido que ha aprendido como continuan el texto los modelos Qwen, y un adaptador fino por cada modelo soportado, que conecta ese nucleo con el modelo objetivo concreto. Todos los adaptadores conviven en la misma carpeta y el motor de inferencia selecciona el que corresponde al modelo servido. Anadir soporte para un nuevo modelo Qwen implica entrenar un adaptador pequeno, no un drafter completo.

El entrenamiento se realizo sobre datos fuera de muestra generados por el motor QVB8 Inference Engine, a partir de las propias salidas de los modelos objetivo. El grueso del corpus son conversaciones de agente de tipo Cline (codigo y tool calls), con una proporcion menor de texto en cantonés y mandarin. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un drafter, el objetivo de entrenamiento es la prediccion de tokens y no el alineamiento. El coste de cada paso de drafting es de aproximadamente 3 ms, segun el autor.

## Capacidades

- Prediccion especulativa de los 7 tokens siguientes en un solo paso, a partir de los estados ocultos del modelo objetivo.
- Aceleracion de la decodificacion de tres modelos objetivo: Qwen3.5-0.8B, Qwen3.5-9B y Qwen3.8-27B, con una unica carpeta de pesos.
- Salida sin perdida (lossless): el modelo objetivo verifica cada token propuesto, de modo que el resultado es identico al de la decodificacion normal.
- Compatibilidad con drafting por n-gram: puede usarse solo o combinado con el drafter n-gram (`--drafter n-gram_with_deeponet`).
- Orientado a agentes de codigo: el entrenamiento se basa mayoritariamente en salidas de Cline, por lo que el rendimiento es mejor en codigo y tool calls.
- Rechazo explicito de modelos no soportados al arrancar, con mensaje claro.
- No genera texto de forma autonoma, no razona, no tiene vision ni audio y no soporta tool calling por si mismo: todas esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia Qwen: apuntar el motor QVB8 al modelo objetivo y a la carpeta del drafter para reducir la latencia de decodificacion en produccion, con una mejora de hasta 1,75x en el caso de 9B segun las pruebas del autor.
- Asistentes de codigo integrados en IDE: al estar entrenado con salidas de Cline, el drafter rinde especialmente bien en la generacion de codigo y en llamadas a herramientas, que es el escenario tipico de un agente de programacion.
- Despliegue multi-modelo con un solo artefacto: entornos que sirven simultaneamente el 0.8B, el 9B y el 27B pueden usar la misma carpeta de drafter, simplificando el empaquetado y el versionado de artefactos.
- Reduccion de coste en autocompletado de codigo: para el modelo pequeno (0.8B), la combinacion de n-gram y DeepONet alcanza 68,2 tokens/s frente a 50,8 en decodificacion normal, util en escenarios de autocompletado de baja latencia.
- Pipelines de agentes con muchas tool calls: la prediccion de tokens es mas fiable cuando el siguiente token es predecible, como ocurre en JSON estructurado y llamadas a funciones, lo que encaja con flujos de agente multi-paso.
- Experimentacion e investigacion en decodificacion especulativa: sirve como referencia para estudiar drafters generalizados que comparten nucleo entre varios modelos objetivo y para comparar con drafters dedicados.
- Servicio de inferencia con restricciones de memoria: con 141 MB en total para todos los modelos, el drafter anade muy poco peso al despliegue del modelo objetivo.

## Benchmarks y rendimiento

El autor publica mediciones de tokens por segundo sobre 30 peticiones grabadas de agente de codigo (Cline), decodificacion greedy y una ejecucion por caso, en una DGX Spark con el motor QVB8. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un generador autonomo.

| Modelo objetivo | Sin drafter | Solo n-gram | Solo DeepONet | n-gram + DeepONet |
|---|---|---|---|---|
| Qwen3.5-0.8B | 50,8 tok/s | 57,0 (1,12x) | 58,3 (1,15x) | 68,2 (1,34x) |
| Qwen3.5-9B | 13,1 tok/s | 17,4 (1,33x) | 21,2 (1,62x) | 22,9 (1,75x) |
| Qwen3.8-27B | 5,2 tok/s | 6,0 (1,15x) | 6,9 (1,33x) | 7,2 (1,38x) |

El coste del drafting es de aproximadamente 3 ms por paso. El autor indica que en el modelo de 27B un drafter dedicado DFlash es mas rapido, mientras que en el 9B este drafter fue superior en su prueba.

## Requisitos de hardware

- El drafter en si es muy ligero: 141 MB en total para los tres modelos, por lo que su huella de memoria es despreciable frente al modelo objetivo.
- La VRAM necesaria la determina el modelo objetivo, no el drafter. Para el 0.8B cabe en cualquier GPU de consumo; el 9B requiere GPUs de consumo de gama alta o profesionales; el 27B exige GPUs de datacenter.
- El unico motor de inferencia soportado segun la informacion disponible es QVB8 Inference Engine v1.5.0 o superior. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Las mediciones publicadas se realizaron en una DGX Spark; no hay datos de latencia o throughput en otras GPU (A100, H100, RTX 4090).
- El rendimiento depende del contenido: la ganancia es mayor en codigo y tool calls y menor en texto libre en cantonés y mandarin.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Modelos objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-DeepONet-Drafter-preview | Drafter generalizado (DeepONet) | 70,5 M | 3 (0.8B, 9B, 27B) | Apache 2.0 | Hugging Face, requiere QVB8 |
| Drafter dedicado DFlash | Drafter especifico | No disponible | 1 (Qwen3.8-27B, segun el autor) | No disponible | No disponible |
| Drafter n-gram | Drafter basado en coincidencias | No aplica (sin pesos) | Generico | No disponible | Integrado en QVB8 |
| Drafter pequeno por modelo (enfoque habitual) | Modelo pequeno o copia parcial del objetivo | No disponible | 1 por drafter | Variable | Variable |

No se dispone de datos publicos de parametros, contexto ni rendimiento de los drafters alternativos mencionados; la comparacion se limita al tipo de enfoque y a los resultados de velocidad recogidos en la model card.

## Limitaciones y advertencias

- Es una version preview: el entrenamiento no esta finalizado y los resultados cambiaran en versiones posteriores.
- No modifica las respuestas del modelo objetivo; solo acelera la decodificacion. No corrige sesgos ni alucinaciones del modelo grande.
- La ganancia varia segun el contenido: menor en texto libre en cantonés y mandarin que en codigo y tool calls.
- No es el drafter mas rapido: en el 27B un DFlash dedicado es superior segun el autor.
- Las cifras de velocidad provienen de una sola maquina (DGX Spark) y un unico conjunto de peticiones; los resultados en otros entornos diferiran.
- Dependencia de un motor propietario del autor (QVB8 v1.5.0 o superior); no hay soporte documentado para otros runtimes.
- Solo admite los tres modelos listados; cualquier otro se rechaza al arrancar.
- No se documentan sesgos especificos, pero al entrenarse mayoritariamente con salidas de Cline el comportamiento esta sesgado hacia codigo y conversaciones de agente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de QVB8 y de los modelos Qwen objetivo antes de desplegar en produccion.
- No hay informacion sobre cuantizacion ni sobre longitud de contexto soportada por el drafter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/addiesam/Qwen-DeepONet-Drafter-preview
- Motor de inferencia QVB8: https://github.com/addiesam/qvb8
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
