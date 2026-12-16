# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_113f96bc

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, diseñado para la generación de moléculas representadas como cadenas SMILES. Con 31.928.064 parámetros y una anchura de modelo (`d_model`) de 384, se trata de un checkpoint compacto orientado a tareas de química computacional, en particular la generación atomwise de estructuras moleculares válidas.

El modelo se entrena bajo parametrización de actualización máxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar la anchura del modelo sin reajustar hiperparámetros de entrenamiento. Esta característica técnica es central: el readout de logits debe escalarse con el factor `logit_mult = 384 / d_model` (que en este checkpoint concreto es 1) para mantener una temperatura efectiva correcta al muestrear.

Su relevancia radica en ofrecer un modelo pequeño (0,1 GB en el repositorio) y de licencia Apache 2.0 para generación molecular, utilizable en pipelines de descubrimiento de fármacos y diseño de materiales, con compatibilidad con la librería `transformers` y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (text-generation) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (dominio: química / SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 de tipo decoder-only causal para generación de texto, aplicada al dominio químico con representaciones SMILES. El checkpoint tiene 31.928.064 parámetros y una anchura `d_model = 384`. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, de modo que el readout de logits se escala como `logits = raw_logits * (384.0 / d_model)`; en este checkpoint el multiplicador es exactamente 1.

La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP, ya que en anchuras distintas de 384 los logits tendrían una temperatura efectiva incorrecta. El cargador recomendado es `load_novomolgen`, que instala automáticamente el hook de escalado del readout muP. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico, específicamente generación de moléculas en formato SMILES.
- Generación atomwise de estructuras moleculares (según el identificador del checkpoint).
- Compatibilidad con la librería `transformers` y con text-generation-inference (TGI) y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingües ni de visión o audio.
- Capacidad de escalado de anchura mediante muP (aunque este checkpoint concreto está entrenado a `d_model = 384`).

## Casos de uso

- Generación de moléculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES válidas que se convierten a estructuras moleculares para su posterior evaluación con docking o modelos de propiedades, gracias a su entrenamiento específico en química.
- Aumento de datos en pipelines de química computacional: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de predicción de propiedades, aprovechando el bajo coste de inferencia de un modelo de 32 M de parámetros.
- Exploración de espacio químico en búsqueda de nuevos materiales o compuestos: muestrear variantes estructurales alrededor de scaffolds conocidos mediante prompts SMILES parciales.
- Integración en entornos de desarrollo con `transformers` y TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generación molecular dentro de una plataforma interna.
- Prototipado e investigación académica: su licencia Apache 2.0 y su tamaño reducido (0,1 GB) lo hacen adecuado para experimentos reproducibles en entornos con recursos limitados.
- Base para fine-tuning específico de dominio: el checkpoint preentrenado puede servir como punto de partida para ajustar el modelo a familias químicas concretas o a tareas de generación condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 31,9 M de parámetros en FP32 ocupa aproximadamente 128 MB de pesos; en FP16/BF16, unos 64 MB. La VRAM total dependerá de la longitud de secuencia y del tamaño de lote, pero es del orden de cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también puede ejecutarse en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI) y endpoints compatibles. No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían modelos de lenguaje químico para generación SMILES de tamaño similar, pero no se aportan datos que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32m | 31,9 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP produce logits con temperatura efectiva incorrecta en anchuras distintas de 384; debe usarse `load_novomolgen`.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio químico entrenado con datos posiblemente sesgados hacia ciertas familias moleculares, la generación puede favorecer esos sesgos.
- Riesgo de alucinación: como modelo generativo, puede producir cadenas SMILES sintácticamente inválidas o químicamente inestables; se recomienda validación con herramientas de quimioinformática (por ejemplo, RDKit).
- Longitud de contexto e idiomas soportados no disponibles; el dominio efectivo es SMILES, no lenguaje natural general.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero deben cumplirse las condiciones de la licencia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad; conviene evaluar su calidad antes de usarlo en producción.
- No se documentan detalles de entrenamiento (tokens, dataset, RLHF), lo que dificulta evaluar su robustez y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_113f96bc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
