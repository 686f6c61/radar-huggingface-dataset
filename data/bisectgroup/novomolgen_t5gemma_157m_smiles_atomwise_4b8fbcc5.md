# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4b8fbcc5

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo `t5gemma` (arquitectura encoder-decoder derivada de Gemma) desarrollado por bisectgroup para generacion de moleculas representadas como cadenas SMILES. El checkpoint concreto, `NovoMolGen_t5gemma_157m_smiles_atomwise_4b8fbcc5`, contiene 156.052.992 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, con integracion directa en la libreria `transformers`.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse obligatoriamente por `logit_mult = 384 / d_model` (en este checkpoint, `d_model = 768`, por lo que el multiplicador es 0.5). Esta caracteristica es critica: usar `AutoModelForSeq2SeqLM` sin aplicar el escalado produce temperaturas efectivas incorrectas durante el muestreo.

Su relevancia radica en que ofrece un checkpoint compacto (157M) y abierto para generacion molecular atomwise en SMILES, con un patron de carga especifico (`load_novomolgen`) que instala el hook de escalado muP automaticamente. No hay datos publicados sobre longitud de contexto, idiomas soportados ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, derivado de Gemma) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `t5gemma`, una variante encoder-decoder basada en Gemma adaptada para tareas text2text-generation. El checkpoint tiene `d_model = 768` y 156M parametros totales, y se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esta parametrizacion permite transferir hiperparametros entre anchuras, pero exige aplicar el multiplicador de lectura `logit_mult = 384 / d_model` (0.5 en este caso) para obtener logits con temperatura efectiva correcta.

La tarea concreta es generacion molecular atomwise en representacion SMILES. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La carga correcta requiere el helper `load_novomolgen`, que instala el hook de escalado muP; el uso directo de clases `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce logits con temperatura efectiva incorrecta.

## Capacidades

- Generacion de moleculas en formato SMILES mediante decodificacion text2text.
- Generacion molecular atomwise (construccion token a token de la cadena SMILES).
- Modelo de lenguaje quimico preentrenado, orientado a tareas de diseno molecular.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Soporte de muP readout scaling mediante `load_novomolgen`.
- No se dispone de informacion sobre tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo thinking.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con RDKit para propiedades fisicoquimicas y reglas de Lipinski, acelerando la generacion de librerias virtuales.
- Exploracion atomwise de espacio quimico: al generar SMILES token a token, permite construir moleculas novedosas paso a paso y aplicar restricciones parciales durante la decodificacion.
- Fine-tuning para quimica especifica: al ser un checkpoint preentrenado de 157M con licencia Apache 2.0, puede adaptarse a dominios concretos (por ejemplo, inhibidores de una diana) con recursos de GPU limitados.
- Prototipado en investigacion academica: el tamano compacto permite experimentar con muP y arquitecturas t5gemma en entornos de laboratorio sin grandes clusters.
- Generacion condicionada en pipelines de optimizacion molecular: integrado como generador dentro de bucles de optimizacion (por ejemplo, genetic algorithms o Bayesian optimization) que proponen y evaluan moleculas iterativamente.
- Evaluacion comparativa de modelos quimicos: sirve como baseline abierto de 157M para comparar con modelos mayores en tareas de generacion SMILES.
- Integracion en servicios de inferencia: el formato safetensors y la compatibilidad con `transformers` permiten desplegarlo en endpoints compatibles sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3-0,4 GB solo para pesos (156M parametros), mas overhead de activaciones y cache; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para fine-tuning se recomienda al menos 8-16 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluidas integradas con suficiente memoria.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia generica de la categoria, cabria comparar con otros modelos de lenguaje quimico para generacion SMILES (por ejemplo, variantes de ChemGPT o MolT5), pero no se han aportado datos que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m | 156M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso incorrecto del escalado muP: cargar el modelo con `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model` produce logits con temperatura efectiva incorrecta. Es obligatorio usar `load_novomolgen`.
- Riesgo de generar SMILES invalidos: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente incorrectas o quimicamente inestables; se recomienda validacion con RDKit.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que se desconocen sesgos hacia clases quimicas concretas.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat de produccion: el codigo de carga (`src.utils.runtime.download_revision`, `load_novomolgen`) pertenece al repositorio del autor y no forma parte de `transformers`; su mantenimiento y estabilidad no estan garantizados.
- El checkpoint fue creado y actualizado el 2026-12-22, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4b8fbcc5
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
