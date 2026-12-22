# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_39883018

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_39883018 es un checkpoint de un modelo de lenguaje quimico basado en la arquitectura t5gemma (una variante encoder-decoder de Gemma 2 adaptada al paradigma T5), desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque "atomwise" en el preprocesado y tokenizacion de las cadenas. Resuelve la tarea de generacion condicional de moleculas validas en formato SMILES, un problema central en diseno de farmacos y quimica computacional.

El checkpoint tiene 302.452.736 parametros totales (aproximadamente 300M) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia actual radica en que aplica parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que permite escalar el ancho del modelo sin reajustar hiperparametros, y en que expone un mecanismo de escalado del readout (logit_mult = 384 / d_model = 0.375 para este checkpoint) que debe aplicarse obligatoriamente para una inferencia correcta.

El modelo esta pensado para su uso mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los idiomas soportados (la tarea es quimica, no linguistica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, variante T5 de Gemma) |
| Parametros totales | 302.452.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de generacion de SMILES, no linguistica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| d_model | 1024 |
| d_base (muP) | 384 |
| logit_mult (muP) | 0.375 (384/1024) |
| Tamano del repo | 18.1 GB |
| Libreria | transformers |
| Pipeline | text2text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, un diseno encoder-decoder derivado de Gemma 2 que combina el paradigma seq2seq de T5 con los bloques transformer de Gemma. El checkpoint tiene un ancho de modelo d_model = 1024 y 302M de parametros totales. La tokenizacion y el preprocesado son "atomwise", es decir, orientados a atomos en las representaciones SMILES.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384. Esto implica que el readout de logits debe escalarse por el factor 384 / d_model = 0.375 para este checkpoint; de lo contrario, la temperatura efectiva de muestreo sera incorrecta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de cadenas SMILES validas a partir de una entrada condicional (tarea text2text-generation).
- Modelado de lenguaje quimico especializado en representaciones atomwise de moleculas.
- Generacion condicional (seq2seq): el encoder procesa la condicion y el decoder genera la molecula.
- Compatible con el ecosistema transformers y con endpoints compatibles.
- Soporte de parametrizacion muP con escalado de readout integrado via `load_novomolgen`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue.

## Casos de uso

- Diseno de farmacos generativo: el modelo genera moleculas candidatas en formato SMILES a partir de una condicion (por ejemplo, un prompt de propiedades deseadas), acelerando el cribado inicial en pipelines de descubrimiento de farmacos.
- Aumento de datos quimicos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico: muestrear moleculas diversas condicionadas a un scaffold o a una familia estructural concreta para analizar cobertura del espacio quimico.
- Integracion en pipelines de quimica computacional: al ser un modelo seq2seq de 300M, puede desplegarse en infraestructura modesta para generar candidatos en lote y filtrarlos posteriormente con RDKit u otras herramientas de validacion.
- Generacion condicional en entornos de investigacion: servir como componente generativo dentro de un bucle de optimizacion molecular (por ejemplo, optimizacion bayesiana de propiedades) donde el modelo propone y un oraculo evalua.
- Fine-tuning especifico de dominio: al estar bajo licencia Apache 2.0 y con 300M de parametros, es viable reentrenarlo o ajustarlo con datos propios de una familia quimica concreta.
- Educacion y prototipado en quimica computacional: modelo ligero para demostrar generacion de moleculas con transformers en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos (302M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, unos 2-4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos; en la practica, unos 1,5-3 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,3 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es mas que suficiente; tambien cabe en GPUs de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), y potencialmente vLLM/TGI si se exporta correctamente; no se documentan integraciones con llama.cpp u Ollama (formato safetensors, no GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo es un t5gemma de 300M, por lo que su categoria natural de comparacion son modelos encoder-decoder pequenos especializados en generacion de SMILES (por ejemplo, variantes de Chemformer o MolT5). No obstante, no se dispone de datos verificados para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m | 302M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo generativo de moleculas, puede producir cadenas SMILES sintacticamente incorrectas o quimicamente invalidas; es imprescindible validar con RDKit u otra herramienta antes de usar las moleculas.
- Escalado muP obligatorio: si se carga con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el factor logit_mult = 0.375, la temperatura efectiva de muestreo sera incorrecta y la calidad de las generaciones se degradara. Debe usarse `load_novomolgen`.
- Sesgos de dominio: el modelo refleja la distribucion del dataset de entrenamiento (no documentado), por lo que puede sobrerrepresentar ciertas familias quimicas y tener cobertura limitada en otras.
- Sin informacion de idiomas ni de contexto maximo: no se puede garantizar el comportamiento en prompts largos o en idiomas distintos del usado en entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del proyecto NovoMolGen y las dependencias (Gemma) por si hubiera restricciones adicionales no reflejadas en la model card.
- Repo de 18.1 GB: el checkpoint ocupa un espacio considerable en disco pese a tener solo 302M de parametros, probablemente por incluir multiples artefactos; verificar el contenido antes de descargar en entornos con almacenamiento limitado.
- Uso en produccion: no hay benchmarks publicados, por lo que no se recomienda su despliegue en produccion sin una evaluacion propia de validez quimica y diversidad de las moleculas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_39883018
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
