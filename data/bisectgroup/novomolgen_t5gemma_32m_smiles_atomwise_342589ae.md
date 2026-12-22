# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_342589ae

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_342589ae es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se construye sobre la arquitectura T5Gemma (un encoder-decoder derivado de Gemma 2 adaptado a la tarea text2text) y esta especializado en generacion de moleculas representadas como cadenas SMILES, segun indica el sufijo "smiles_atomwise".

El modelo cuenta con 30.829.056 parametros (aproximadamente 32M) y un tamano de repositorio de 1,9 GB, lo que sugiere pesos en safetensors con precision alta. Su proposito es servir como modelo base o preentrenado para tareas de generacion molecular y quimica computacional, un nicho donde los modelos de lenguaje generalistas rinden mal por la naturaleza altamente estructurada de las cadenas SMILES.

Un detalle tecnico relevante es que fue entrenado bajo parameterizacion muP (maximal-update parameterization) con anchura base d_base = 384. Para este checkpoint concreto d_model = 384, el multiplicador de lectura logit_mult = 384/384 = 1, por lo que no requiere correccion adicional en la salida, pero si se carga con modelos de distinta anchura habria que aplicar el escalado. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer derivado de Gemma 2) |
| Parametros totales | 30.829.056 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una variante encoder-decoder de Gemma 2 que combina el decodificador de Gemma 2 con un encoder simetrico entrenado desde cero. La tarea es text2text-generation, orientada a mapear descripciones o condiciones quimicas a cadenas SMILES (representacion lineal de moleculas). El sufijo "atomwise" sugiere que el tokenizador o el objetivo de entrenamiento opera a nivel de atomo dentro de la cadena SMILES, aunque la model card no detalla la composicion del dataset ni el numero de tokens de entrenamiento.

La innovacion tecnica destacable es el uso de parameterizacion muP con anchura base 384, que permite escalar hiperparametros de forma predecible al cambiar el tamano del modelo. Para este checkpoint, al coincidir d_model con d_base, el multiplicador de lectura es 1. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, y recomienda cargar mediante `load_novomolgen`, que instala el hook de escalado automaticamente. No se documentan datos sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto o condiciones (text2text).
- Modelado de lenguaje quimico especializado en representaciones atomwise de cadenas SMILES.
- Soporte de inferencia mediante la libreria transformers con la funcion `load_novomolgen` del paquete `src.utils.runtime`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues no aplicables: el dominio es notacion quimica, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede producir cadenas SMILES validas a partir de descripciones o condiciones, sirviendo como generador en pipelines de descubrimiento de farmacos donde se necesita explorar el espacio quimico antes de filtrar por propiedades.
- Aumento de datos en quimica computacional: al ser un modelo preentrenado de 32M, puede usarse para generar moleculas sinteticas que amplien datasets de entrenamiento de modelos predictivos de propiedades (logP, solubilidad, toxicidad).
- Fine-tuning para tareas especificas de diseno molecular: su tamano reducido permite reentrenarlo en una unica GPU consumer para tareas como generacion condicionada a una diana o a un scaffold concreto.
- Generacion atomwise para edicion de moleculas: el enfoque atomwise facilita tareas de modificacion local de estructuras, util en optimizacion de leads donde se cambian grupos funcionales manteniendo el nucleo.
- Integracion en pipelines de quimica automatizada: el modelo puede conectarse a herramientas de validacion (RDKit) para filtrar SMILES invalidos y alimentar sistemas de sintesis o simulacion.
- Modelo base para investigacion en modelos de lenguaje quimico: al ser un checkpoint preentrenado con licencia Apache 2.0, sirve como punto de partida para estudiar tecnicas de parameterizacion muP en dominios cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 120 MB solo para pesos (30,8M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: aproximadamente 62 MB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer sin problema, incluso en GPUs de gama baja o integradas.
- Opciones de despliegue: transformers con `load_novomolgen` (recomendado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera latencia de milisegundos por secuencia en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise | 30,8M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimico tipo ChemGPT / MolT5 | no disponible en la informacion | no disponible | variable | Hugging Face |
| Modelos generalistas pequenos (p. ej. T5-small) | ~60M | 512 tokens tipicos | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas de la misma categoria en la informacion proporcionada. La comparativa se limita a parametros y licencia; para benchmarks seria necesario consultar publicaciones del autor o evaluaciones independientes.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inverosimiles: al ser un modelo de lenguaje, puede producir cadenas sintacticamente plausibles pero no validas; se recomienda validar con RDKit u otra herramienta antes de usar en produccion.
- Sesgos derivados del dataset de entrenamiento: la distribucion de moleculas generadas reflejara la composicion del corpus, que no se documenta; puede estar sesgado hacia ciertas familias quimicas.
- Contexto maximo no documentado: se desconoce la longitud de contexto soportada, lo que limita el diseno de prompts largos.
- Advertencia critica de carga: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP; hay que usar `load_novomolgen`. Aunque para este checkpoint logit_mult = 1, ignorar el mecanismo puede romper la reproducibilidad si se cambia de anchura.
- Dependencia de codigo externo: la carga requiere la utilidad `src.utils.runtime` del proyecto NovoMolGen, no incluida en el repo de Hugging Face; el usuario debe obtenerla del repositorio del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar si el proyecto NovoMolGen impone terminos adicionales en su repositorio.
- Sin datos de benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de calidad de generacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_342589ae
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper de T5Gemma: no disponible en la informacion proporcionada
- Paper de muP (maximal-update parameterization): no disponible en la informacion proporcionada
- Demo o espacio: no disponible en la informacion proporcionada
