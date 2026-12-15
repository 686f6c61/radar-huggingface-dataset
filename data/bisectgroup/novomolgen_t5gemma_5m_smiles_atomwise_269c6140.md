# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_269c6140

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_269c6140 es un checkpoint de un modelo de lenguaje quimico (chemical language model) preentrenado por bisectgroup, construido sobre la arquitectura t5gemma (encoder-decoder de la familia T5/Gemma) y orientado a la generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. Con 4.855.040 parametros totales y un ancho de modelo d_model = 160, es un modelo muy pequeno disenado para tareas de text2text-generation en el dominio de la quimica computacional.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que implica que la lectura de logits debe escalarse por logit_mult = 384 / d_model = 2.4. Esta es una caracteristica tecnica critica: no debe muestrearse directamente con AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP, sino a traves de la utilidad load_novomolgen que instala el hook de escalado.

Es relevante ahora porque los modelos de lenguaje quimico pequenos y especializados permiten generar y filtrar moleculas candidatas en pipelines de descubrimiento de farmacos con requisitos de computo muy bajos, y este checkpoint se distribuye con licencia Apache 2.0 y formato safetensors, facilitando su integracion en flujos de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5/Gemma), parametrizacion muP |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: cadenas SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia T5 combinada con componentes de Gemma, configurada como text2text-generation. El checkpoint tiene 4.855.040 parametros y un ancho de modelo d_model = 160, lo que lo situa en la categoria de modelos de 5M de parametros. La tokenizacion es atomwise sobre cadenas SMILES, es decir, los atomos y simbolos quimicos se tratan como unidades de tokenizacion especificas del dominio.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base d_base = 384. En muP, la escala de los logits de salida depende del ancho del modelo: logits = raw_logits * (384.0 / d_model). Para este checkpoint, logit_mult = 384 / 160 = 2.4. La model card advierte explicitamente de que muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar este multiplicador produce una temperatura efectiva incorrecta en anchos distintos de 384, por lo que debe cargarse mediante load_novomolgen, que instala automaticamente el hook de escalado del readout muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Generacion molecular condicionada (text2text-generation): el formato encoder-decoder permite tareas de transformacion entrada-salida sobre representaciones quimicas.
- Tokenizacion atomwise especifica para SMILES, adecuada para manipular atomos y enlaces como unidades.
- Capacidad de preentrenamiento reutilizable: la model card lo describe como checkpoint preentrenado de NovoMolGen, pensado como base para ajuste posterior.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribados virtuales, aprovechando su entrenamiento especifico en representaciones moleculares atomwise y su bajo coste computacional (5M de parametros).
- Filtrado y priorizacion de bibliotecas quimicas: al ser un modelo encoder-decoder de text2text-generation, puede usarse para transformar o normalizar representaciones SMILES dentro de pipelines de preprocesado de bibliotecas.
- Ajuste fino (fine-tuning) para tareas quimicas especificas: al ser un checkpoint preentrenado con licencia Apache 2.0, sirve como base para fine-tuning en propiedades objetivo (solubilidad, toxicidad, afinidad) con conjuntos de datos propios.
- Generacion condicionada en entornos de pocos recursos: con 4,85M de parametros y pesos safetensors de ~0,3 GB en el repositorio, puede ejecutarse en CPU o en GPUs consumer para experimentacion rapida.
- Prototipado de modelos de lenguaje quimico en investigacion: util para reproducir experimentos de muP y tokenizacion atomwise en SMILES sin necesidad de infraestructura de gran escala.
- Integracion en pipelines de transformers: al cargarse con la libreria transformers y la utilidad load_novomolgen, puede incorporarse a flujos existentes de generacion de texto especializado en quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.855.040 parametros en precision completa (fp32) los pesos ocupan aproximadamente 19,4 MB, y en fp16/bf16 aproximadamente 9,7 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 5M de parametros; tambien es viable en CPU.
- Opciones de despliegue: transformers con la utilidad load_novomolgen (obligatoria para aplicar el escalado muP del readout); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no disponible.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 2.4 produce una temperatura efectiva incorrecta; debe usarse load_novomolgen.
- Dominio muy restringido: el modelo esta especializado en cadenas SMILES con tokenizacion atomwise, no es un modelo de proposito general.
- Riesgo de alucinacion quimica: como modelo generativo de lenguaje, puede producir SMILES sintacticamente validos pero quimicamente inviables o no deseados; se requiere validacion quimica posterior.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card remite a utilidades del repositorio (src.utils.runtime) que no forman parte del paquete transformers estandar; conviene verificar la disponibilidad y el mantenimiento de esas utilidades antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_269c6140
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
