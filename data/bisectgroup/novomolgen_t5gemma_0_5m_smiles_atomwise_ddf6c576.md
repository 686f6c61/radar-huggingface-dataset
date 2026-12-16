# bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_ddf6c576

## Resumen

NovoMolGen_t5gemma_0_5m_smiles_atomwise_ddf6c576 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, desarrollado por el grupo bisectgroup dentro del proyecto NovoMolGen. El modelo se especializa en generacion de moleculas representadas como cadenas SMILES, con un enfoque atomwise, y esta disenado para tareas de text2text-generation en el dominio de la quimica computacional.

El checkpoint tiene un tamano de parametros completo de 485.248 (aproximadamente 0,5 millones), lo que lo situa en la categoria de modelos ultraligeros. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, compatible con la libreria transformers. Su relevancia radica en ser un ejemplo de modelo de dominio especifico entrenado bajo parametrizacion muP (maximal-update parameterization), una tecnica que permite transferir hiperparametros entre anchos de modelo.

La informacion publicada es muy limitada: no se detallan la longitud de contexto, los idiomas soportados, el dataset de entrenamiento ni resultados de benchmarks. El checkpoint se creo y actualizo el 16 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 485.248 (aproximadamente 0,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia T5 adaptada con componentes de Gemma. El checkpoint esta configurado con un ancho de modelo `d_model = 64`, muy inferior al ancho base `d_base = 384` empleado durante el entrenamiento bajo muP. Esta diferencia implica que la lectura de logits debe escalarse con un multiplicador `logit_mult = 384 / 64 = 6` para preservar la temperatura efectiva correcta durante la inferencia.

El entrenamiento se realizo bajo maximal-update parameterization (muP), una tecnica que permite reutilizar hiperparametros optimos (learning rate, inicializacion, escalado de logits) al cambiar el ancho del modelo. La model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante text2text-generation.
- Modelado atomwise, orientado a la generacion y manipulacion de estructuras moleculares a nivel de atomo.
- Compatible con la libreria transformers y con endpoints compatibles del Hub.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede producir cadenas SMILES validas a partir de prompts de texto, sirviendo como generador rapido de estructuras candidatas en fases tempranas de cribado virtual.
- Aumento de datos para quimica computacional: al ser un modelo ultraligero (0,5 M de parametros), permite generar grandes volumenes de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Filtrado y pre-cribado de espacios quimicos: integrado en pipelines de generacion masiva, puede explorar regiones del espacio quimico a bajo coste computacional antes de aplicar simulaciones costosas (DFT, docking).
- Educacion e investigacion en modelado de lenguaje quimico: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para experimentos academicos sobre tokenizacion atomwise y parametrizacion muP.
- Integracion en entornos con recursos muy limitados: al requerir apenas unos pocos MB de memoria, puede desplegarse en CPU o en GPUs de gama baja para tareas de generacion de bajo throughput.
- Prototipado de pipelines text2text en quimica: sirve como base para validar arquitecturas encoder-decoder en tareas de traduccion entre descripciones textuales y representaciones SMILES antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (aproximadamente 0,5 M de parametros, unos 2 MB en fp32); el consumo real vendra dominado por el overhead del runtime de transformers.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (carga via `load_novomolgen` con el hook muP); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de generacion molecular atomwise con arquitectura t5gemma y parametrizacion muP para establecer una comparativa rigurosa. Como referencia de categoria, existen modelos de generacion de moleculas basados en transformers (por ejemplo, ChemGPT o MolT5), pero no se han proporcionado datos de sus especificaciones en la informacion disponible para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_0_5m | 485.248 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de forma critica que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 6` para `d_model = 64`); hacerlo produce una temperatura efectiva incorrecta en los logits.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en generacion molecular existe el riesgo inherente de producir SMILES invalidos o estructuras quimicamente inestables, que debe filtrarse en produccion.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial con atribucion y sin garantia; no se declaran restricciones adicionales.
- Caveats para produccion: el checkpoint no registra descargas ni likes y la documentacion es minima; se recomienda validar la calidad de las moleculas generadas antes de cualquier uso real. El codigo de carga (`src.utils.runtime`) no forma parte del repositorio del modelo y debe obtenerse del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_ddf6c576
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
