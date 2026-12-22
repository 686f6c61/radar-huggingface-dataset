# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_d71db871

## Resumen

NovoMolGen_qwen3_300m_smiles_atomwise_d71db871 es un checkpoint de modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 298,4 millones de parametros, especializado en generacion de moleculas representadas en formato SMILES mediante tokenizacion atomwise, es decir, token a nivel de atomo.

El modelo esta disenado para tareas de generacion molecular y quimica computacional, y su relevancia actual radica en que aplica parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con un ancho base de 384, lo que permite escalar el ancho del modelo manteniendo hiperparametros de entrenamiento consistentes. La licencia Apache 2.0 facilita su uso comercial e investigador.

El checkpoint tiene un tamano de repositorio de 17,9 GB, lo que sugiere la presencia de multiples artefactos ademas de los pesos en safetensors. No se dispone de informacion sobre idiomas soportados ni sobre el dataset de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3, entrenada con muP |
| Parametros totales | 298.415.360 (~298,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| d_model | 1024 |
| d_base (muP) | 384 |
| logit_mult | 0.375 (384 / 1024) |
| Tokenizacion | atomwise (a nivel de atomo) sobre SMILES |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, adaptado a generacion molecular. Emplea una tokenizacion atomwise sobre cadenas SMILES, lo que significa que la unidad de tokenizacion son atomos y no subpalabras BPE convencionales. El checkpoint se entreno bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, y este checkpoint concreto tiene `d_model = 1024`, por lo que la escala de lectura de logits debe multiplicarse por `logit_mult = 384 / 1024 = 0.375`.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que los logits en anchos distintos de 384 tendrian una temperatura efectiva incorrecta. La carga correcta se realiza mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO u otras tecnicas de ajuste por preferencias.

## Capacidades

- Generacion de texto especializado en quimica y moleculas.
- Generacion de moleculas en formato SMILES con tokenizacion atomwise.
- Modelado de lenguaje causal para secuencias moleculares.
- Soporte de `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- Compatibilidad con la libreria `transformers`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues (los idiomas figuran como no disponibles).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES atomicas para proponer estructuras quimicas nuevas que despues se filtran con herramientas de quimioinformatica y docking.
- Filtrado y priorizacion de librerias quimicas: dado un conjunto de SMILES, el modelo puede puntuar secuencias y ayudar a priorizar compuestos con mayor plausibilidad estructural.
- Aumento de datos en quimica computacional: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Optimizacion de moleculas guiada: generacion condicionada por prefijos SMILES para explorar variantes de un esqueleto molecular concreto.
- Investigacion en modelos de lenguaje quimico con muP: el checkpoint sirve como referencia para estudiar el escalado de ancho y la transferencia de hiperparametros en modelos de lenguaje de dominio cientifico.
- Integracion en pipelines de quimica generativa: al ser compatible con `text-generation-inference` y `transformers`, puede desplegarse como servicio de generacion de SMILES dentro de flujos automatizados de diseno molecular.
- Docencia y experimentacion academica: por su tamano moderado (298 M de parametros) y licencia Apache 2.0, es adecuado para laboratorios que quieran reproducir experimentos de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 298,4 M de parametros, en pesos de 16 bits el modelo ocupa aproximadamente 0,6 GB, y en 8 bits alrededor de 0,3 GB, sin contar el overhead de activaciones y del contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, y tambien en A100, H100, L4 o T4.
- Cabe en consumer GPU: si, por el tamano de parametros, aunque el repo completo ocupa 17,9 GB y puede requerir espacio en disco considerable.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor), `text-generation-inference` segun los tags, y endpoints compatibles del Hub. No se documentan soportes de llama.cpp, Ollama, vLLM ni TGI con pasos especificos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas. A continuacion se listan modelos de la misma categoria (generacion molecular con modelos de lenguaje) a modo orientativo, indicando solo lo que se conoce de forma general:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_300m (este) | 298,4 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular basadas en transformers | no disponible | no disponible | no disponible | no disponible |

No disponible informacion suficiente para una comparativa detallada con modelos concretos.

## Limitaciones y advertencias

- El uso incorrecto del escalado muP de lectura de logits produce temperaturas efectivas erroneas y muestreos invalidos. Es obligatorio cargar con `load_novomolgen`.
- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir cadenas SMILES sintacticamente validas pero quimicamente invalidas o no sintetizables; se recomienda validacion con RDKit u otras herramientas.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado con datos posiblemente sesgados hacia ciertas clases de compuestos, la diversidad quimica generada puede estar sesgada.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines con moleculas grandes o multiples moleculas por secuencia.
- No se documentan idiomas soportados; el modelo esta orientado a SMILES y no a texto natural multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad o seguridad de las moleculas generadas.
- El checkpoint tiene solo 24 descargas y 0 likes en el Hub, por lo que la validacion comunitaria es practicamente inexistente.
- El repositorio ocupa 17,9 GB, lo que puede ser un inconveniente para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_d71db871
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
