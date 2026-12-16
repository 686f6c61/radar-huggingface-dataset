# bisectgroup/NovoMolGen_t5gemma_5m_smiles_gpe_d810b7fb

## Resumen

NovoMolGen_t5gemma_5m_smiles_gpe_d810b7fb es un checkpoint de un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por el grupo bisectgroup. Se basa en la arquitectura t5gemma (encoder-decoder derivada de Gemma adaptada a la familia T5) y está especializado en generación de moléculas representadas como cadenas SMILES, orientado a tareas de diseño molecular y química computacional.

El modelo tiene 5.132.480 parámetros totales (aproximadamente 5 millones) y un ancho de modelo `d_model = 160`. Se entrenó bajo parametrización de actualización máxima (muP) con ancho base `d_base = 384`, lo que implica que la lectura de logits requiere un multiplicador específico (`logit_mult = 384 / 160 = 2.4`) para obtener una temperatura efectiva correcta en muestreo.

Es relevante porque los modelos especializados de química en tamaños muy reducidos permiten experimentación rápida, ajuste fino económico y despliegue en entornos con recursos limitados, y este checkpoint sirve como punto de partida preentrenado para tareas posteriores de generación molecular. Se distribuye con licencia Apache 2.0 y formato safetensors bajo la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo transformador, derivada de Gemma adaptada a T5) |
| Parametros totales | 5.132.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | no disponibles (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (d_model) | 160 |
| Multiplicador muP de lectura | 2.4 (384 / 160) |
| Tamano del repositorio | 0.3 GB |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder que adapta el bloque de atención y normalización de la familia Gemma al esquema seq2seq de T5. Con 5,13 millones de parámetros y `d_model = 160`, es un modelo muy compacto orientado a modelado de lenguaje químico sobre representaciones SMILES, no a texto general.

El entrenamiento se realizó bajo parametrización de actualización máxima (muP) con ancho base `d_base = 384`. La consecuencia técnica clave es que los logits deben escalarse por `384 / d_model` (en este caso 2.4) para preservar la temperatura efectiva de muestreo. El autor advierte explícitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico, concretamente generación de moléculas en formato SMILES.
- Modelado seq2seq (text2text-generation) mediante la arquitectura t5gemma.
- Punto de partida preentrenado para ajuste fino en tareas de diseño y generación molecular.
- Compatible con la librería transformers y con endpoints compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (dominio químico, no lenguaje natural).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de moléculas candidatas en cribado virtual: el modelo puede producir cadenas SMILES válidas como punto de partida para pipelines de descubrimiento de fármacos, filtrando después por propiedades fisicoquímicas calculadas.
- Ajuste fino para objetivos químicos específicos: al ser un checkpoint preentrenado de 5 millones de parámetros, es económico reentrenarlo con datasets propietarios de moléculas con propiedades deseadas (por ejemplo, solubilidad o afinidad).
- Exploración de espacio químico en investigación académica: su tamaño reducido permite ejecutar experimentos de generación masiva en GPU de consumo para estudiar distribuciones de moléculas generadas.
- Prototipado de modelos de lenguaje químico: sirve como referencia para comparar arquitecturas t5gemma frente a otros enfoques en tareas de modelado SMILES.
- Generación condicionada en pipelines seq2seq: al ser un modelo encoder-decoder, puede adaptarse a tareas de transformación de una representación química a otra (por ejemplo, SMILES a otra codificación) mediante ajuste fino.
- Docencia y experimentación en muP: el checkpoint ilustra el uso de parametrización de actualización máxima con escalado de lectura, útil para estudiar cómo el ancho del modelo afecta la temperatura efectiva de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,13 millones de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 20,5 MB; en fp16/bf16, unos 10,3 MB. La VRAM total depende del tamaño de lote y de la longitud de secuencia, pero es del orden de cientos de MB como máximo.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, GPUs de gama media e incluso en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook muP), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura y formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_gpe_d810b7fb | 5,13 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la misma categoría (modelos de lenguaje químico de tamaño reducido basados en t5gemma) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas que no correspondan a moléculas químicamente válidas; es necesario validar la salida con herramientas de química computacional.
- Sesgos conocidos: no disponibles; el modelo refleja la distribución del dataset de entrenamiento, que no se documenta.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y el modelo está especializado en química, no en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y del autor.
- Caveat crítico de producción: no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP de lectura (`logit_mult = 2.4`); hacerlo produce una temperatura efectiva incorrecta. Cargar siempre mediante `load_novomolgen`.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado ampliamente por la comunidad.
- No se documentan datos de entrenamiento, número de tokens ni procedimiento de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_gpe_d810b7fb
- Repositorio del proyecto NovoMolGen: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
