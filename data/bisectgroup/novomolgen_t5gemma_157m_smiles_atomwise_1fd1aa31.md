# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_1fd1aa31

## Resumen

NovoMolGen es un modelo de lenguaje quimico basado en la arquitectura T5Gemma (encoder-decoder transformer) desarrollado por bisectgroup. El checkpoint concreto `NovoMolGen_t5gemma_157m_smiles_atomwise_1fd1aa31` esta especializado en generacion de moleculas en representacion SMILES, con un esquema de tokenizacion atomwise. Cuenta con 156.052.992 parametros y esta publicado bajo licencia Apache 2.0 en Hugging Face.

El modelo resuelve el problema de la generacion y manipulacion de moleculas validas mediante modelado de lenguaje sobre cadenas SMILES. Es relevante para pipelines de descubrimiento de farmacos, diseno molecular generativo y tareas de quimioinformatica donde se necesita un modelo ligero que pueda ejecutarse en hardware modesto.

Una particularidad tecnica importante es que se entreno bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Para este checkpoint (`d_model = 768`) el multiplicador de lectura es `logit_mult = 384 / 768 = 0.5`, por lo que no debe muestrearse directamente con `AutoModelForSeq2SeqLM` sin aplicar dicha escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, un transformer encoder-decoder que combina el diseno de T5 con componentes de Gemma. El checkpoint esta especializado en generacion molecular con representacion SMILES y tokenizacion atomwise. El ancho del modelo es `d_model = 768`, coherente con los ~156M de parametros reportados en los metadatos del Hub.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esto implica que la capa de lectura (readout) debe escalarse con `logit_mult = 384 / d_model = 0.5` para este checkpoint. El autor proporciona la funcion `load_novomolgen` que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto de entrada (text2text-generation).
- Tokenizacion atomwise especifica para quimica.
- Modelado de lenguaje sobre cadenas SMILES con arquitectura encoder-decoder.
- Capacidad de condicionamiento mediante prompts textuales (segun el pipeline text2text-generation declarado).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo recibe una descripcion textual y produce cadenas SMILES que pueden filtrarse posteriormente con RDKit para validar valencia, aromaticidad y reglas de Lipinski.
- Exploracion de espacio quimico en investigacion preclinica: dado su tamano de ~156M parametros, puede ejecutarse en GPU consumer para generar grandes lotes de moleculas y priorizar subconjuntos antes de simulaciones costosas.
- Aumento de datos para modelos de prediccion de propiedades: se pueden generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos downstream (ADMET, toxicidad, solubilidad).
- Filtrado y priorizacion de librerias quimicas: el modelo puede puntuar o completar fragmentos SMILES en tareas de diseno basado en fragmentos.
- Prototipado rapido en quimioinformatica: integrable via `transformers` y `safetensors`, adecuado para experimentos academicos donde no se dispone de GPU de gran memoria.
- Educacion e investigacion en modelado de lenguaje aplicado a quimica: sirve como referencia reproducible de un LM quimico entrenado con muP, util para estudiar el efecto de la parameterizacion en el muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,62 GB solo de pesos (156M × 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB en fp32 para lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 0,31 GB de pesos; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en int8: aproximadamente 0,16 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para generacion masiva en lote.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP); no se documentan recetas especificas para vLLM, llama.cpp, Ollama ni TGI. Dado el formato safetensors, la via natural es `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise_1fd1aa31 | 156M | no disponible | Generacion molecular SMILES | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables de generacion molecular SMILES | no disponible | no disponible | Generacion molecular | no disponible | no disponible |

No se dispone de informacion suficiente en la fuente proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / 768 = 0.5`) produce una temperatura efectiva incorrecta. Es obligatorio usar `load_novomolgen`.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: como todo LM generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con RDKit en produccion.
- No se especifican idiomas soportados; el modelo es de dominio quimico y su uso linguistico general no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las moleculas generadas.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El tamano del repositorio (6,2 GB) es notablemente superior al de los pesos en safetensors, lo que sugiere la inclusion de otros artefactos (posiblemente checkpoints intermedios u optimizadores); conviene revisar los archivos antes de descargar.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_1fd1aa31
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
