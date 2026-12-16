# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_eadc0b8c

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_eadc0b8c es un checkpoint preentrenado de la familia NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder derivada de Gemma 2 adaptada a seq2seq) y publicado por bisectgroup. Su proposito es la generacion de moleculas representadas como cadenas SMILES, en concreto con una tokenizacion atom-wise, un enfoque habitual en modelos de lenguaje quimico para reducir la fragmentacion de tokens y mejorar la validez sintactica de las moleculas generadas.

El modelo tiene 30.829.056 parametros (aproximadamente 31 millones) y una anchura de modelo (d_model) de 384, lo que lo situa en el rango de los modelos pequenos optimizados para entrenamiento e inferencia eficientes. Se entrena bajo maximal-update parameterization (muP) con una anchura base d_base = 384, una tecnica de escalado de hiperparametros que permite transferir ajustes de tasa de aprendizaje entre anchuras de modelo. Para este checkpoint concreto, el multiplicador de readout muP es 384/384 = 1, por lo que la escala de logits no se altera, aunque el codigo de carga debe aplicarlo igualmente para mantener consistencia con el resto de la familia.

Es relevante ahora porque representa un ejemplo de modelo de dominio especifico (quimica) de bajo coste computacional, entrenado con parametrizacion muP y distribuido en formato safetensors bajo licencia Apache 2.0, lo que facilita su reutilizacion y fine-tuning en pipelines de diseno molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, derivada de Gemma 2 adaptada a seq2seq) |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder construida a partir de Gemma 2 y adaptada a tareas de generacion texto-a-texto (text2text-generation). La anchura del modelo es d_model = 384, coherente con el total de 30,8 millones de parametros. La tokenizacion es atom-wise sobre cadenas SMILES, lo que implica que los atomos y simbolos quimicos se representan de forma granular en lugar de agruparse en tokens arbitrarios.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384. En muP, la escala de los logits se ajusta mediante el factor logit_mult = 384 / d_model; para este checkpoint, al coincidir d_model con d_base, el multiplicador es 1. El autor advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES mediante tokenizacion atom-wise.
- Generacion texto-a-texto (text2text-generation) con arquitectura encoder-decoder.
- Modelado de lenguaje quimico de dominio especifico (chemistry, molecular-generation).
- Compatibilidad con la libreria transformers y con endpoints compatibles (endpoints_compatible).
- Soporte de parametrizacion muP con hook de escalado de readout integrado en load_novomolgen.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documentan capacidades multilingues; el modelo opera sobre representaciones SMILES, no sobre lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas a partir de un contexto o prefijo, sirviendo como generador de propuestas en fases tempranas de screening virtual.
- Aumento de datos quimicos: dado que es un modelo de lenguaje quimico preentrenado, puede generar variantes de moleculas para ampliar conjuntos de datos de entrenamiento en tareas de prediccion de propiedades.
- Fine-tuning para optimizacion molecular: al ser un checkpoint preentrenado de 31 millones de parametros, es viable ajustarlo con datos especificos de una familia quimica o de una propiedad objetivo (solubilidad, toxicidad, afinidad) en hardware modesto.
- Exploracion de espacio quimico condicionada: el formato encoder-decoder permite condicionar la generacion a una representacion de entrada (por ejemplo, un scafold o una descripcion estructural) para producir moleculas derivadas.
- Integracion en pipelines de diseno generativo: el modelo puede actuar como modulo generador dentro de un flujo que combine generacion, filtrado por propiedades calculadas y validacion sintactica de SMILES.
- Investigacion en tokenizacion atom-wise: el checkpoint sirve como referencia para estudiar el efecto de la tokenizacion atom-wise frente a tokenizaciones BPE o basadas en fragmentos en la validez y diversidad de las moleculas generadas.
- Experimentos de escalado con muP: al estar entrenado bajo muP con d_base = 384, es util para validar tecnicas de transferencia de hiperparametros entre anchuras de modelo en el dominio quimico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8 millones de parametros, en precision fp32 los pesos ocupan aproximadamente 123 MB; en fp16/bf16, unos 62 MB; en int8, unos 31 MB. La VRAM real dependera de la longitud de contexto y del tamano de lote, no disponibles.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia en fp16; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: la model card indica carga mediante load_novomolgen (utilidad propia del proyecto) sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos de lenguaje quimico de ~30 millones de parametros basados en t5gemma con tokenizacion atom-wise, pero no se han facilitado alternativas concretas con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Riesgo de generar moleculas invalidas sintacticamente: como todo modelo de lenguaje quimico, la salida en SMILES debe validarse con un parser quimico antes de su uso.
- Advertencia critica de muestreo: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP; para este checkpoint el multiplicador es 1, pero la carga debe hacerse via load_novomolgen para mantener la consistencia con la familia.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos del dataset de entrenamiento hacia ciertas familias de moleculas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no es multilingue en el sentido habitual, ya que opera sobre SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un uso limitado o reciente; no hay benchmarks publicados que respalden su rendimiento frente a alternativas.
- Dependencia de codigo externo: la carga requiere utilidades del proyecto (src.utils.runtime, load_novomolgen) que no forman parte del repositorio del modelo en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_eadc0b8c
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
