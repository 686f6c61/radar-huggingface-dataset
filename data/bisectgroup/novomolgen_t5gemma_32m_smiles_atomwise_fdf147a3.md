# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_fdf147a3

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_fdf147a3 es un checkpoint preentrenado de un modelo de lenguaje quimico ("chemical language model") del proyecto NovoMolGen, publicado por bisectgroup. Se basa en la arquitectura t5gemma (una variante encoder-decoder derivada de Gemma 2 adaptada al paradigma T5) y esta especializado en generacion de moleculas representadas como cadenas SMILES, con un esquema de tokenizacion "atomwise" orientado a atomos.

El modelo cuenta con 30.829.056 parametros de pesos completos segun los metadatos del Hub, lo que lo situa en la categoria de modelos muy pequenos (32M, como indica el nombre del checkpoint). Esta disenado para tareas de text2text-generation en el dominio de la quimica computacional, concretamente la generacion y manipulacion de moleculas. Su relevancia radica en que aplica parametrizacion muP (maximal-update parametrization) con ancho base d_base = 384, una tecnica que permite escalar hiperparametros de forma controlada entre distintos tamanos de modelo.

El checkpoint se distribuye bajo licencia Apache 2.0, en formato safetensors, y esta pensado para cargarse mediante la utilidad `load_novomolgen` del proyecto, que instala automaticamente el hook de escalado de logits requerido por muP. No se dispone de informacion publicada sobre volumen de descargas, likes ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma 2) |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: notacion SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, que combina el diseno encoder-decoder de T5 con los bloques de atencion y las innovaciones de Gemma 2 (atencion con ventana deslizante y atencion global alternadas, RoPE, normalizacion RMSNorm). El checkpoint tiene 30,8 millones de parametros y un ancho de modelo d_model = 384, que coincide con el ancho base d_base usado en la parametrizacion muP.

Un aspecto tecnico critico es que todos los modelos NovoMolGen se entrenan bajo maximal-update parameterization (muP), con la regla de escalado de logits `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, al tener d_model = 384, el multiplicador `logit_mult` es 1. El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchos distintos de 384 los logits tendrian una temperatura efectiva incorrecta. La carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Tokenizacion atomwise: el esquema de tokenizacion esta orientado a atomos, lo que facilita la manipulacion de estructuras moleculares a nivel de atomo.
- Pipeline text2text-generation: el modelo sigue el paradigma encoder-decoder de T5, adecuado para tareas de transformacion secuencia a secuencia.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de parametrizacion muP para escalado controlado de hiperparametros.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se dispone de informacion sobre modos especiales (thinking mode, vision, audio).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede generar cadenas SMILES validas como punto de partida para cribados virtuales, aprovechando su entrenamiento especifico en notacion molecular.
- Optimizacion de leads: dado un SMILES de entrada, el modelo encoder-decoder puede transformarlo en variantes estructurales mediante tareas seq2seq, util para explorar el espacio quimico alrededor de un compuesto activo.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de ADMET.
- Filtrado y normalizacion de SMILES: el modelo puede usarse para reescribir o estandarizar representaciones SMILES en pipelines de preprocesamiento de datos quimicos.
- Exploracion de espacio quimico en entornos de bajo recurso: con solo 32M de parametros, el modelo es adecuado para despliegue en entornos con GPU consumer o incluso CPU, facilitando prototipado rapido en laboratorios academicos.
- Integracion en pipelines de generacion condicionada: al ser un modelo text2text, puede adaptarse a tareas de traduccion entre representaciones (por ejemplo, de descripcion textual a SMILES) si se dispone de los datos de ajuste adecuados.
- Investigacion en parametrizacion muP: el checkpoint sirve como referencia para estudiar el escalado de hiperparametros en modelos pequenos de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8M de parametros, en fp32 el modelo ocupa aproximadamente 123 MB de pesos; en fp16/bf16 unos 62 MB. La VRAM total dependera del tamano de lote y de la longitud de contexto, pero es previsible que quepa holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo puede ejecutarse en RTX 3060, RTX 4090, A100, H100 o incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` del proyecto NovoMolGen (utilidad `src.utils.runtime`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo encoder-decoder de transformers, es compatible con la libreria transformers estandar, pero debe respetarse el hook de escalado muP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los modelos de lenguaje quimico de dominio especifico (como ChemGPT, MolT5 o variantes de t5chem) son candidatos naturales a comparar, pero no se han aportado datos de parametros, contexto, rendimiento ni licencia de esos modelos en la informacion disponible, por lo que no se incluye una tabla comparativa con cifras.

## Limitaciones y advertencias

- Riesgo de escalado incorrecto de logits: si se carga el modelo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model`), la temperatura efectiva de muestreo sera incorrecta. Para este checkpoint concreto d_model = 384, el multiplicador es 1, pero el autor recomienda usar siempre `load_novomolgen`.
- Dominio restringido: el modelo esta entrenado para notacion SMILES y generacion molecular; no se debe esperar un comportamiento generalista fuera de ese dominio.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en generacion molecular, el riesgo relevante es la produccion de SMILES sintacticamente invalidos o quimicamente inestables, que debe filtrarse en produccion.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que es un artefacto reciente o de investigacion sin validacion comunitaria extensa. Se recomienda validar la calidad de las moleculas generadas antes de su uso en pipelines reales.
- No se documenta el proceso de entrenamiento, los datos utilizados ni la evaluacion, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_fdf147a3
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
