# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_9a09e308

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado por bisectgroup basado en la arquitectura t5gemma, disenado para la generacion de moleculas representadas en formato SMILES. El checkpoint concreto, identificado como `NovoMolGen_t5gemma_32m_smiles_atomwise_9a09e308`, cuenta con aproximadamente 30,8 millones de parametros y esta orientado a tareas de generacion texto-a-texto en el dominio de la quimica computacional.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con una anchura base de 384, lo que permite escalar hiperparametros de forma consistente entre distintos tamanos de checkpoint. Es relevante porque forma parte de una familia de modelos quimicos preentrenados que pueden ajustarse para tareas como diseno molecular, prediccion de propiedades o generacion condicionada de compuestos.

La licencia Apache 2.0 y el formato safetensors estandar de transformers facilitan su integracion en pipelines existentes, aunque su uso requiere cargar el modelo mediante la funcion `load_novomolgen` del repositorio del autor para aplicar correctamente el escalado de lectura muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, familia Gemma adaptada a T5) |
| Parametros totales | 30.829.056 (aprox. 30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / notacion quimica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una adaptacion de la familia Gemma al esquema encoder-decoder de T5, orientada a tareas de generacion texto-a-texto. Con 30,8 millones de parametros y una dimension de modelo (`d_model`) de 384, se trata de un checkpoint compacto dentro de la familia NovoMolGen.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. En muP, la escala de los logits de salida se multiplica por `384 / d_model`; para este checkpoint, al coincidir `d_model` con la anchura base, el multiplicador es 1. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. El numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de texto (pipeline text2text-generation).
- Modelado de lenguaje quimico en modo atomwise, segun el identificador del checkpoint.
- Preentrenamiento base ajustable (fine-tuning) para tareas quimicas especificas.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el dominio es notacion quimica SMILES.

## Casos de uso

- Generacion de moleculas candidatas: dado un prompt textual con restricciones quimicas, el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica para seleccionar compuestos validos.
- Ajuste fino para diseno molecular condicionado: al ser un checkpoint preentrenado de ~30,8 M de parametros, puede ajustarse con datasets propios para tareas como generacion condicionada a propiedades (logP, peso molecular, etc.).
- Aumento de datos en pipelines de descubrimiento de farmacos: generar moleculas sinteticas para ampliar conjuntos de entrenamiento de modelos predictivos de actividad o toxicidad.
- Prototipado rapido en entornos con recursos limitados: su tamano compacto permite experimentar en una unica GPU de consumo, lo que facilita iteraciones de investigacion en quimica computacional.
- Integracion en servicios de generacion molecular via endpoints de Hugging Face: al estar marcado como `endpoints_compatible`, puede desplegarse como endpoint gestionado para demos o pruebas internas.
- Investigacion sobre parametrizacion muP: el checkpoint sirve como referencia para estudiar el escalado de hiperparametros en modelos quimicos de distintos tamanos dentro de la familia NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~30,8 M de parametros en safetensors, la inferencia en precision completa (fp32) requiere del orden de 120 MB de pesos; en fp16/bf16, aproximadamente 60 MB. La model card no proporciona cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (por ejemplo, GTX 1060 o superiores) gracias a su tamano reducido.
- Opciones de despliegue: la model card indica cargar mediante `load_novomolgen` del repositorio del autor (`src.utils.runtime`), que instala el hook de escalado muP. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, la familia NovoMolGen incluye otros checkpoints de distinta anchura bajo la misma parametrizacion muP, pero no se aportan cifras que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_9a09e308 | ~30,8 M | no disponible | apache-2.0 | Hugging Face |
| Otros checkpoints NovoMolGen | no disponible | no disponible | apache-2.0 (segun familia) | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inconsistentes; se recomienda validacion posterior con herramientas como RDKit.
- Requisito critico de carga: no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`384 / d_model`); en este checkpoint el multiplicador es 1, pero en otros de la familia puede no serlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el modelo esta especializado en notacion SMILES y no se documentan capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveat para produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta evaluaciones ni validaciones exhaustivas; se recomienda evaluar antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_9a09e308
- Repositorio del autor (referenciado en la model card para `load_novomolgen`): no disponible como URL explicita en la informacion proporcionada.
- Paper, blog o demo: no disponibles en la informacion proporcionada.
