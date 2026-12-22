# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_0cbc713d

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_0cbc713d es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 con 158.240.256 parametros y esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque atomwise. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con text-generation-inference y endpoints.

Su relevancia actual radica en que aplica parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que permite escalar el modelo a distintas anchuras manteniendo el comportamiento de entrenamiento. Para este checkpoint, con d_model = 768, el multiplicador de lectura muP es logit_mult = 384 / 768 = 0.5, un detalle critico que debe aplicarse al muestrear para no alterar la temperatura efectiva de los logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con d_model = 768. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que implica que los logits deben escalarse mediante logit_mult = 384 / d_model = 0.5 en este checkpoint. La model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que de lo contrario la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384.

La carga correcta se realiza mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en quimica: produce cadenas SMILES que representan moleculas.
- Generacion de moleculas con enfoque atomwise.
- Modelo de lenguaje quimico preentrenado (chemical language model).
- Compatible con text-generation-inference y endpoints.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas: el modelo produce cadenas SMILES validas que pueden filtrarse y evaluarse en pipelines de descubrimiento de farmacos.
- Exploracion de espacio quimico: muestrear moleculas variadas para ampliar librerias virtuales antes de simulaciones de docking o cribado.
- Preentrenamiento y ajuste fino en quimica computacional: usar el checkpoint como base para tareas downstream como prediccion de propiedades o generacion condicionada.
- Generacion de datos sinteticos para entrenar modelos de propiedad molecular: producir SMILES etiquetables para aumentar datasets escasos.
- Integracion en pipelines de text-generation-inference: desplegar el modelo como endpoint compatible para servicios internos de generacion molecular.
- Investigacion en parametrizacion muP: estudiar el escalado de modelos quimicos a distintas anchuras manteniendo coherencia de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 158.240.256 parametros, en fp16 rondaria los 0,3 GB de pesos, aunque el tamano del repo es de 9,5 GB (posiblemente por incluir multiples artefactos o revisiones).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: por el numero de parametros, es plausible en GPUs consumer, pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers, text-generation-inference y endpoints; la carga debe hacerse via load_novomolgen para aplicar el escalado muP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion.

## Limitaciones y advertencias

- Critico: no muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP (logit_mult = 384 / 768 = 0.5); de lo contrario la temperatura efectiva de los logits sera incorrecta.
- Debe cargarse mediante load_novomolgen para instalar el hook de escalado muP.
- Modelo de dominio quimico: no se documentan capacidades generales de lenguaje, multilingues ni de razonamiento.
- Riesgo de generar SMILES invalidos o moleculas no sintetizables; se recomienda validacion quimica posterior.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia.
- No se dispone de informacion sobre sesgos, longitud de contexto ni datos de entrenamiento.
- El tamano del repo (9,5 GB) es notablemente superior al de los pesos del modelo, por lo que conviene revisar los artefactos incluidos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_0cbc713d
