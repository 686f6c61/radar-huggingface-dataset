# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_3e1ec2f7

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico desarrollada por bisectgroup, orientada a la generación de moléculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_32m_smiles_atomwise_3e1ec2f7`, se basa en la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado al paradigma T5) con aproximadamente 30,8 millones de parámetros y una anchura de modelo (`d_model`) de 384.

El modelo resuelve la tarea de text2text-generation aplicada a química computacional: dado un contexto o prefijo, genera representaciones SMILES de moléculas válidas. Su interés técnico radica en que se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite escalar la anchura del modelo sin reajustar hiperparámetros de forma manual.

Es relevante ahora porque demuestra la aplicación de modelos tipo T5/Gemma de tamaño reducido (32M) a dominios científicos especializados, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integración en pipelines de descubrimiento de fármacos y diseño molecular generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma) |
| Parámetros totales | 30.829.056 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (dominio químico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder que adapta el bloque de Gemma al esquema de T5, con `d_model = 384` y 30,8M de parámetros totales. Está especializado en generación de texto molecular (SMILES) en modo atomwise, según indica el identificador del checkpoint.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, aplicando una escala de lectura (`logit_mult = 384 / d_model`). Para este checkpoint, al coincidir `d_model = 384`, el multiplicador es 1. El autor advierte explícitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits sería incorrecta. La carga correcta se realiza mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en formato SMILES para representación de moléculas.
- Generación molecular atomwise (construcción de moléculas átomo a átomo según el identificador del checkpoint).
- Tarea text2text-generation (encoder-decoder).
- Soporte de escalado muP para ajustar la anchura del modelo sin reentrenar hiperparámetros.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Diseño molecular generativo en descubrimiento de fármacos: el modelo genera cadenas SMILES válidas a partir de un contexto, útil para proponer candidatos moleculares en fases tempranas de screening virtual.
- Aumento de datos químicos: generar moléculas sintéticas en formato SMILES para ampliar datasets de entrenamiento de otros modelos predictivos de propiedades (ADMET, toxicidad).
- Exploración de espacio químico: muestrear moléculas condicionadas por prefijos para explorar regiones del espacio químico no cubiertas por bases de datos existentes.
- Integración en pipelines de quimioinformática: al ser un modelo t5gemma de 32M con pesos safetensors y licencia Apache 2.0, puede desplegarse en entornos con recursos limitados para tareas de generación molecular dentro de flujos automatizados.
- Filtrado y priorización de candidatos: generar variantes estructurales de moléculas líder para análisis posterior con herramientas de docking o simulación molecular.
- Investigación en modelos de lenguaje científico: servir como checkpoint de referencia para estudiar el efecto del escalado muP en dominios especializados con modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 123 MB de pesos; en fp16/bf16 unos 62 MB. La VRAM total depende del tamaño de batch y de la longitud de secuencia, pero es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GPUs como RTX 3060, RTX 4090, así como en A100, H100 o incluso en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` (utilidad propia del proyecto) sobre `torch.device("cuda")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser t5gemma con hook muP personalizado, el despliegue estándar requeriría aplicar manualmente el escalado de lectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información suficiente sobre modelos comparables en la misma categoría (modelos de lenguaje químico para generación de SMILES) en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos o moléculas químicamente inestables; no se documenta validación química en la model card.
- Advertencia crítica del autor: no muestrear directamente con `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model`), o la temperatura efectiva de los logits será incorrecta en anchuras distintas de 384.
- Requiere cargar mediante `load_novomolgen` para instalar el hook de escalado de lectura muP; el uso con APIs estándar de transformers puede producir resultados incorrectos.
- No se documentan sesgos conocidos, limitaciones de contexto ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del proyecto NovoMolGen.
- El checkpoint tiene 0 descargas y 1 like en el Hub, lo que sugiere que es un modelo reciente o poco validado por la comunidad; se recomienda validación propia antes de uso en producción.
- No se documenta el pipeline de inferencia ni el tokenizador SMILES asociado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_3e1ec2f7
