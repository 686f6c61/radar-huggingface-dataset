# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_d76e325d

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_d76e325d es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo basado en la arquitectura Qwen3 con 158.240.256 parametros totales, disenado especificamente para generacion de moleculas representadas como cadenas SMILES (representacion lineal de estructuras quimicas). El sufijo "atomwise" indica que el entrenamiento emplea una tokenizacion o formulacion atomo a atomo de las cadenas SMILES, y el identificador "d76e325d" corresponde a un hash de configuracion o ejecucion concreta.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers, text-generation-inference y endpoints compatibles. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que introduce un requisito critico de escalado del readout: para este checkpoint con d_model = 768, el multiplicador de logits es logit_mult = 384/768 = 0.5. Esto implica que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta.

El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de 7.0 GB, lo que sugiere la presencia de multiples artefactos o pesos en el repositorio ademas del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3 (familia qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (muP) | 0.5 (384 / 768) |
| Libreria | transformers |
| Tamano del repositorio | 7.0 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con una dimension de modelo (d_model) de 768 y 158.240.256 parametros totales. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de aprendizaje entre distintos anchos de modelo. Como consecuencia, el readout de logits debe escalarse por el factor 384/d_model, que en este checkpoint es 0.5.

El modelo esta especializado en generacion de moleculas en notacion SMILES con un enfoque "atomwise" (atomo a atomo), lo que indica que la tokenizacion y el objetivo de entrenamiento operan a nivel de atomos individuales de la estructura molecular en lugar de a nivel de fragmentos o subestructuras. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en notacion SMILES con tokenizacion atomo a atomo.
- Modelado de lenguaje quimico de dominio especifico (no es un modelo de lenguaje natural general).
- Compatible con el ecosistema transformers, text-generation-inference y endpoints compatibles.
- Carga mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP del readout.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingue.
- No se documentan capacidades de vision, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion molecular atomo a atomo.
- Exploracion de espacio quimico en pipelines de diseno generativo: integrado en un bucle de generacion y filtrado donde se generan moleculas y se evaluan propiedades con predictores externos (docking, ADMET, QSAR).
- Aumento de datos para modelos de prediccion de propiedades: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos downstream de propiedad molecular.
- Generacion condicionada por prefijo en tareas de optimizacion molecular: dado un prefijo SMILES o una subestructura, completar el resto de la cadena para producir analogos quimicos.
- Prototipado rapido de modelos de lenguaje quimico en investigacion: servir como checkpoint base para fine-tuning en tareas especificas de quimica computacional.
- Integracion en servicios de inferencia de texto: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generacion de SMILES en una plataforma de model serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158.240.256 parametros, en precision fp32 se requieren aproximadamente 633 MB solo de pesos; en fp16/bf16 aproximadamente 317 MB; en cuantizacion de 8 bits aproximadamente 158 MB; en 4 bits aproximadamente 79 MB. A esto hay que anadir la memoria del contexto y de activaciones, que depende de la longitud de secuencia (no disponible).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100), incluso en fp32.
- Cabe en consumer GPU: si, en todas las GPU consumer con al menos 2-4 GB de VRAM efectiva, dado el reducido tamano del modelo.
- Opciones de despliegue: transformers (con la funcion `load_novomolgen` que aplica el escalado muP), text-generation-inference, endpoints compatibles. No se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de modelos de lenguaje quimico para generacion de SMILES, pero no se han facilitado datos de rendimiento ni de alternativas concretas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_d76e325d | 158.240.256 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de muP: no debe muestrearse directamente con AutoModelForCausalLM ni AutoModelForSeq2SeqLM sin aplicar el multiplicador de logits logit_mult = 384/d_model = 0.5. Hacerlo produce una temperatura efectiva incorrecta en los logits. Es obligatorio cargar mediante `load_novomolgen`.
- El modelo es de dominio quimico (SMILES); no debe esperarse comportamiento competente en lenguaje natural general.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o estructuras quimicamente inestables; se requiere validacion con quimioinformatica (p. ej., RDKit) en cualquier pipeline de produccion.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio especifico entrenado sobre un dataset quimico no publico, puede reflejar sesgos de la distribucion de moleculas del conjunto de entrenamiento.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en secuencias SMILES muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no obstante, el autor no documenta condiciones adicionales.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado en 2026-12-15, por lo que su validacion por la comunidad es practicamente inexistente.
- El tamano del repositorio (7.0 GB) es desproporcionado respecto a los 158M parametros, lo que sugiere artefactos adicionales no documentados; conviene revisar el contenido del repositorio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_d76e325d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
