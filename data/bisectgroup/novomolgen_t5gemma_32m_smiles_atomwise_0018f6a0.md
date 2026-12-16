# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_0018f6a0

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_0018f6a0 es un checkpoint de modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion texto-a-texto basado en la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado al paradigma T5) con 30.829.056 parametros totales, especializado en generacion de moleculas representadas en formato SMILES con un enfoque atomwise.

El modelo se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema Hugging Face mediante la libreria transformers. Su relevancia practica reside en que esta entrenado bajo maximal-update parameterization (muP) con ancho base d_base = 384, lo que permite escalar el ancho del modelo manteniendo hiperparametros de entrenamiento estables. Para este checkpoint concreto (d_model = 384), el multiplicador de readout es logit_mult = 384 / 384 = 1, por lo que la temperatura efectiva no se altera.

Es un modelo de nicho orientado a quimioinformatica y descubrimiento de farmacos, no un modelo de proposito general: su uso previsto es la generacion y manipulacion de moleculas en notacion SMILES dentro de pipelines de diseno molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma), parametrizacion muP con d_base = 384 |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: notacion SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder que adapta los bloques de Gemma al esquema T5 para tareas de generacion texto-a-texto. El checkpoint tiene 30.829.056 parametros y un ancho de modelo d_model = 384. Se entrena bajo maximal-update parameterization (muP) con ancho base d_base = 384, de modo que la logica de readout aplica un multiplicador logit_mult = 384 / d_model; en este caso concreto, al coincidir d_model con d_base, dicho multiplicador vale 1.

La model card advierte de forma explicita de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout de muP, ya que en anchos d_model distintos de 384 la temperatura efectiva de los logits seria incorrecta. El procedimiento recomendado es cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de readout. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES en modo texto-a-texto.
- Modelado atomwise, orientado a la construccion incremental de moleculas atomo a atomo.
- Generacion condicionada (encoder-decoder), adecuada para tareas de traduccion entre representaciones o generacion guiada.
- Compatible con el ecosistema transformers y con endpoints compatibles segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio especializado en quimica).
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en quimica atomwise.
- Aumento de datos quimicos: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico: muestrear moleculas condicionadas a prefijos o plantillas SMILES para explorar regiones del espacio quimico no cubiertas por bases de datos existentes.
- Integracion en pipelines de generacion guiada: al ser encoder-decoder, puede condicionarse a representaciones de entrada para tareas de traduccion entre formatos moleculares o generacion dirigida a un scaffold.
- Prototipado rapido en investigacion: con 30,8 millones de parametros es ligero suficiente para experimentar en una unica GPU, lo que facilita iteraciones en laboratorios con recursos limitados.
- Filtrado y priorizacion de candidatos: combinado con modelos de prediccion de propiedades, el modelo genera bibliotecas moleculares que luego se filtran por criterios farmacologicos.
- Educacion y demostraciones de quimioinformatica generativa: su tamano reducido y su licencia permisiva lo hacen apto para entornos docentes y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8 millones de parametros, el modelo en precision completa (fp32) ocupa aproximadamente 123 MB de pesos; en fp16/bf16, unos 62 MB. La VRAM total dependera de la longitud de secuencia y del tamano de lote, pero es holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPU de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga mediante load_novomolgen segun la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existirian otros modelos generativos de moleculas (por ejemplo, variantes de ChemGPT o modelos SMILES basados en transformers), pero no se aportan datos verificables para establecer una comparativa con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos quimicos, puede reflejar los sesgos de las bases de datos de moleculas utilizadas.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas de quimioinformatica (RDKit u similares).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta especializado en notacion SMILES y no en lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveat critico de produccion: es obligatorio aplicar el multiplicador de readout de muP (logit_mult = 384 / d_model). Aunque en este checkpoint vale 1, cargar el modelo sin load_novomolgen puede provocar temperaturas efectivas incorrectas en anchos distintos, y la model card desaconseja el muestreo directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM.
- El codigo de carga hace referencia a modulos internos (src.utils.runtime, load_novomolgen) que no forman parte del paquete transformers estandar; es necesario disponer de ese codigo auxiliar para un uso correcto.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_0018f6a0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
