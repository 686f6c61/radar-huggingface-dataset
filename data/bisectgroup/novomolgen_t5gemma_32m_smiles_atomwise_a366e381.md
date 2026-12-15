# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_a366e381

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_a366e381 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura t5gemma (encoder-decoder derivada de Gemma) y esta especializado en generacion de moleculas representadas como cadenas SMILES mediante tokenizacion atomwise. El modelo tiene 30.829.056 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles a partir de representaciones textuales, una tarea central en descubrimiento de farmacos y diseno molecular asistido por computacion. Su relevancia actual radica en que combina una arquitectura transformer moderna con un esquema de parametrizacion muP (maximal-update parameterization) con ancho base d_model = 384, lo que permite escalar el checkpoint a distintos anchos manteniendo el comportamiento de entrenamiento.

El checkpoint corresponde a una ejecucion concreta identificada por el sufijo a366e381, con 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que es un artefacto de investigacion reciente mas que un modelo ampliamente adoptado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma orientada a tareas text2text-generation. El checkpoint esta especializado en la tarea de generacion molecular con representacion SMILES y tokenizacion atomwise, es decir, el vocabulario se construye a nivel de atomo en lugar de a nivel de subcadena generica. El ancho del modelo es d_model = 384, coherente con el esquema muP utilizado en toda la familia NovoMolGen.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base d_base = 384. Bajo este esquema, la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador de lectura es 1. El model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits seria incorrecta. La carga correcta debe hacerse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de representaciones textuales (tarea text2text-generation).
- Tokenizacion atomwise, adecuada para preservar la estructura atomica de las moleculas durante la generacion.
- Modelo especializado en quimica computacional y diseno molecular.
- Compatible con la libreria transformers y con endpoints del Hub (tag endpoints_compatible).
- Soporte de parametrizacion muP con escalado de lectura configurable segun el ancho del modelo.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking o vision.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para validar validez sintactica y propiedades fisicoquimicas.
- Exploracion de espacio quimico en investigacion academica: permite muestrear moleculas novedosas a partir de prompts textuales, util para generar librerias iniciales en estudios de cribado virtual.
- Aumento de datos para modelos predictivos de propiedades moleculares: las moleculas generadas pueden etiquetarse con propiedades calculadas y usarse para ampliar datasets de entrenamiento de modelos downstream.
- Diseno de moleculas condicionado por descripcion textual: al ser un modelo text2text, puede recibir descripciones de propiedades deseadas y generar candidatos coherentes con el prompt.
- Integracion en herramientas de quimica asistida por IA: el checkpoint puede cargarse via `load_novomolgen` dentro de un servicio de generacion molecular con control de temperatura efectiva mediante el escalado muP.
- Experimentacion con escalado muP: al estar entrenado bajo muP con d_base = 384, sirve como referencia para estudiar el comportamiento de checkpoints de distintos anchos y validar el escalado de logits.
- Generacion de moleculas para validacion de pipelines de quimioinformatica: util como fuente controlada de SMILES para probar parsers, validadores y motores de busqueda estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 120 MB solo para pesos (30,8 M parametros x 4 bytes), mas overhead de activaciones y del encoder-decoder; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 62 MB para pesos, con overhead adicional de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y tambien en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), con posibilidad de exportacion a otros runtimes; no se dispone de informacion sobre soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_a366e381 | 30,8 M | no disponible | Generacion molecular SMILES | Apache 2.0 | Hugging Face (0 descargas) |
| Modelos de generacion molecular basados en transformer (p. ej. ChemGPT, MolT5) | no disponible en la informacion proporcionada | no disponible | Generacion molecular | variable | Hugging Face |
| Modelos t5gemma base de Google | no disponible en la informacion proporcionada | no disponible | Text2text general | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El model card advierte de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP; hacerlo en anchos distintos de 384 produce una temperatura efectiva incorrecta en los logits.
- Es obligatorio cargar el modelo mediante `load_novomolgen` para que se instale el hook de escalado de lectura muP.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion quimica (generacion de SMILES invalidos) ni limitaciones de contexto o idioma.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad; conviene realizar validacion propia antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se dispone de informacion sobre patentes o restricciones adicionales del dataset de entrenamiento.
- No se dispone de informacion sobre la validez quimica de las moleculas generadas; se recomienda filtrar con RDKit u otras herramientas antes de cualquier uso downstream.
- El identificador de ejecucion (a366e381) indica un checkpoint concreto de una familia; no se garantiza compatibilidad con otras versiones de NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_a366e381
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
