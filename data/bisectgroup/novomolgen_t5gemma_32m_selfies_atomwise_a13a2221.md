# bisectgroup/NovoMolGen_t5gemma_32m_selfies_atomwise_a13a2221

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico de tipo encoder-decoder basados en la arquitectura T5Gemma, desarrollada por bisectgroup para generación de moléculas. Este checkpoint concreto (`NovoMolGen_t5gemma_32m_selfies_atomwise_a13a2221`) tiene 34,4 millones de parámetros y está entrenado con representaciones SELFIES (SMILES auto-referenciados, una codificación de moléculas que garantiza validez sintáctica) en un esquema de tokenización "atomwise".

El modelo resuelve el problema de generar moléculas químicamente válidas mediante un enfoque de lenguaje natural sobre cadenas SELFIES, lo que permite aplicar técnicas estándar de modelado seq2seq a tareas de diseño molecular. Su relevancia radica en que demuestra la aplicación de parametrización muP (maximal-update parameterization) a modelos químicos, permitiendo transferir hiperparámetros entre anchuras de modelo sin reajuste.

La arquitectura T5Gemma combina un encoder y un decoder transformer con atención estándar, y el modelo se distribuye en formato safetensors con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parámetros totales | 34.403.328 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión del modelo (d_model) | 384 |
| Esquema de tokenización | atomwise sobre SELFIES |
| Parametrización | muP con d_base = 384, logit_mult = 1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, un diseño encoder-decoder basado en transformer con atención estándar. Con 34,4 millones de parámetros y una dimensión de modelo (`d_model`) de 384, se trata de un checkpoint compacto orientado a generación molecular. La tokenización emplea SELFIES con un esquema "atomwise", lo que permite representar moléculas como secuencias de tokens atómicos que garantizan validez sintáctica.

El entrenamiento se realizó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En este checkpoint concreto, `logit_mult = 384 / 384 = 1`, por lo que no es necesario aplicar escalado adicional en los logits. Para anchuras distintas sería obligatorio aplicar el multiplicador `384 / d_model` para mantener la temperatura efectiva correcta. La model card advierte explícitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el hook de escalado muP, y recomienda cargar el modelo mediante `load_novomolgen`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas representadas como cadenas SELFIES válidas sintácticamente.
- Modelado seq2seq sobre cadenas moleculares: permite tareas de conversión entre representaciones o generación condicionada.
- Tokenización atomwise sobre SELFIES, que asegura que las secuencias generadas cumplan las reglas de valencia química.
- Compatibilidad con el ecosistema `transformers` (pipeline text2text-generation) y con endpoints compatibles.
- Compatibilidad con parametrización muP para transferencia de hiperparámetros entre anchuras.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Generación de bibliotecas de moléculas para cribado virtual**: el modelo puede muestrear grandes conjuntos de SELFIES válidos que, tras conversión a SMILES, se usan como entrada a pipelines de docking o cribado virtual, aprovechando que la tokenización atomwise garantiza validez sintáctica.
- **Diseño molecular condicionado**: en tareas seq2seq, puede condicionarse la generación a una representación de entrada (por ejemplo, una propiedad o un fragmento) para producir moléculas con características deseadas.
- **Aumento de datos químicos**: generar moléculas sintéticamente válidas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, reduciendo el coste de obtener moléculas reales.
- **Exploración de espacio químico**: muestrear regiones del espacio de SELFIES para estudiar la diversidad estructural de las moléculas generadas y su relación con propiedades calculables.
- **Prototipado en investigación de modelos muP**: servir como checkpoint de referencia de 32M parámetros para validar la transferencia de hiperparámetros muP entre anchuras en modelos de dominio químico.
- **Integración en pipelines de quimioinformática**: al distribuirse en safetensors y ser compatible con `transformers`, puede integrarse en flujos existentes que conviertan SELFIES a RDKit u otras librerías para análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,4 millones de parámetros en fp32 serían aproximadamente 138 MB de pesos; en fp16 unos 69 MB; en int8 unos 34 MB. La VRAM total dependerá del tamaño de batch y de la longitud de secuencia, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo; RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU consumer sin problema, incluidas GPUs de gama baja y portátiles.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado por el autor para aplicar el escalado muP); no se documentan opciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 32m (este) | 34,4 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generación molecular comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (generación molecular con SELFIES/SMILES y parametrización muP) en la documentación proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador `logit_mult = 384 / d_model`; para este checkpoint es 1, pero el código de carga debe usar `load_novomolgen` para mantener la coherencia en anchuras distintas.
- **Dominio restringido**: el modelo está entrenado para química molecular (SELFIES), no para lenguaje natural; no se han documentado idiomas soportados ni capacidades conversacionales.
- **Riesgo de alucinación química**: aunque SELFIES garantiza validez sintáctica, las moléculas generadas pueden ser químicamente inestables, no sintetizables o irrelevantes para el objetivo, por lo que requieren validación posterior con herramientas como RDKit.
- **Sin benchmarks publicados**: no hay datos de rendimiento que permitan comparar objetivamente con alternativas.
- **Licencia Apache 2.0**: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de notificación de cambios.
- **Tamaño reducido**: con 34,4 M de parámetros, la capacidad de modelado es limitada en comparación con modelos de mayor escala; puede no capturar patrones químicos complejos.
- **Sin documentación de dataset ni entrenamiento**: no se conoce la composición de datos, el número de tokens ni si hubo ajuste fino con RLHF/DPO, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_selfies_atomwise_a13a2221
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
