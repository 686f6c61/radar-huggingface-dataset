# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_296715a2

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo t5gemma, desarrollado por bisectgroup, especializado en generacion de moleculas representadas como cadenas SMILES. El checkpoint concreto tiene aproximadamente 30,8 millones de parametros (30.829.056 segun los metadatos del Hub) y se enmarca en la familia NovoMolGen, que emplea la parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`.

El modelo resuelve la tarea de generacion de moleculas validas y quimicamente plausibles a partir de representaciones textuales, un problema habitual en descubrimiento de farmacos y diseno molecular asistido por IA. Su relevancia actual radica en que demuestra el uso de arquitecturas encoder-decoder tipo T5/Gemma adaptadas al dominio quimico con tecnicas de escalado de parametrizacion (muP) que facilitan el escalado de hiperparametros entre tamanos.

El checkpoint corresponde a una variante "atomwise" con tokenizacion SMILES; la model card advierte de forma critica que el modelo debe cargarse mediante la utilidad `load_novomolgen` para aplicar correctamente el factor de escala muP de la capa de salida (`logit_mult = 384 / d_model`). En este checkpoint concreto `d_model = 384`, por lo que el multiplicador es 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5/Gemma) |
| Parametros totales | 30.829.056 (~30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada de la familia T5 y Gemma, orientada a tareas text2text. El checkpoint pertenece a la familia NovoMolGen y esta entrenado bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`. En muP, la capa de salida se escala como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint `d_model = 384`, de modo que el multiplicador efectivo es 1.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "atomwise" sugiere un esquema de tokenizacion SMILES a nivel de atomo, pero no se especifica el vocabulario ni el procedimiento exacto de tokenizacion. Como innovacion tecnica destacable, el uso de muP permite transferir hiperparametros optimos entre distintos anchos de modelo de la familia NovoMolGen.

## Capacidades

- Generacion de moleculas en formato SMILES (text2text).
- Modelado de lenguaje quimico especializado en el dominio molecular.
- Generacion condicionada a una entrada textual (encoder-decoder).
- Compatibilidad con la libreria `transformers` y con endpoints compatibles.
- Soporte de parametrizacion muP mediante la utilidad `load_novomolgen`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (dominio quimico en SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede producir cadenas SMILES a partir de prompts o representaciones de entrada, sirviendo como generador en pipelines de cribado virtual temprano.
- Aumento de datos quimicos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico: muestrear moleculas en regiones poco representadas de un dataset para analisis de diversidad estructural.
- Filtrado y priorizacion: combinado con modelos de propiedades, el generador propone candidatos que luego se filtran por reglas quimicas y scores predictivos.
- Investigacion en modelado de lenguaje quimico: servir como checkpoint base pequeno (30,8 M) para experimentos de muP, tokenizacion atomwise o fine-tuning en tareas especificas.
- Prototipado educativo y de bajo coste: al ser un modelo pequeno, permite experimentar con generacion molecular en entornos con recursos limitados.
- Integracion en pipelines text2text: al ser compatible con `transformers`, puede conectarse a flujos de generacion secuencial con otros modelos quimicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~30,8 M de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 120 MB de pesos, mas overhead de activaciones y contexto; en fp16/bf16, en torno a 60 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media (RTX 3060, T4) pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2-4 GB de VRAM, y tambien en CPU para inferencia de baja latencia.
- Opciones de despliegue: compatible con `transformers` (via `load_novomolgen`); no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI. El formato es safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen t5gemma 32m (este) | ~30,8 M | no disponible | Generacion molecular (SMILES) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no se inventan datos de alternativas.

## Limitaciones y advertencias

- Carga obligatoria con `load_novomolgen`: usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente sin aplicar el multiplicador muP produce logits con temperatura efectiva incorrecta en anchos `d_model != 384`. En este checkpoint concreto `d_model = 384` y `logit_mult = 1`, pero la model card insiste en cargar siempre via `load_novomolgen`.
- Riesgo de generar moleculas invalidas: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente incorrectas o quimicamente implausibles; se recomienda validacion con RDKit u otra herramienta.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que se desconocen sesgos hacia clases quimicas concretas.
- Dominio muy restringido: el modelo no es un asistente generalista; su uso fuera de generacion molecular no esta soportado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base t5gemma/Gemma de los que deriva la arquitectura.
- Idiomas: no aplica en sentido estricto; el dominio es SMILES, no lenguaje natural.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Checkpoint con muy pocas descargas y likes (1 descarga, 0 likes en el momento de la consulta), lo que sugiere escasa validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_296715a2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
