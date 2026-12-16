# bisectgroup/NovoMolGen_t5gemma_157m_safe_atomwise_588db2ce

## Resumen

NovoMolGen_t5gemma_157m_safe_atomwise_588db2ce es un modelo de lenguaje quimico preentrenado de tipo t5gemma, desarrollado por bisectgroup dentro del proyecto NovoMolGen. Está orientado a la generación de moléculas (text2text-generation) mediante representaciones tipo SMILES o cadenas de átomos seguras ("safe atomwise"), es decir, secuencias de átomos que se traducen a moléculas válidas. Con 156.052.992 parámetros (~157M), se posiciona como un modelo compacto para tareas de química computacional y descubrimiento de fármacos asistido por IA.

El checkpoint se entrenó bajo maximal-update parameterization (muP) con anchura base `d_base = 384` y `d_model = 768`, lo que implica un factor de escala de logits `logit_mult = 384 / 768 = 0.5`. Este detalle es crítico: la model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva sería incorrecta. Se debe cargar mediante `load_novomolgen`, que instala el hook de escalado automáticamente.

Es relevante ahora porque demuestra la aplicación de técnicas de parametrización muP a modelos de dominio específico (química) de tamaño reducido, con licencia Apache 2.0 y formato safetensors compatible con transformers, lo que facilita su integración en pipelines de generación molecular sin depender de modelos de cientos de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer t5gemma (encoder-decoder, text2text-generation) |
| Parametros totales | 156.052.992 (~157M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Factor de escala de logits (logit_mult) | 0.5 (384 / 768) |
| Tamano del repositorio | 6.2 GB |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante de encoder-decoder basada en la familia Gemma adaptada al esquema T5 para tareas de generación texto-a-texto. Con 156M de parámetros y `d_model = 768`, es un modelo compacto pensado para generación molecular especializada. El entrenamiento se realizó bajo maximal-update parameterization (muP), una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo y estabilizar el entrenamiento a distintas escalas. En concreto, la anchura base de referencia es `d_base = 384`, y para este checkpoint con `d_model = 768` el factor de lectura es `logit_mult = 0.5`.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el esquema exacto de "safe atomwise": el nombre del checkpoint sugiere una representación atomwise con restricciones de seguridad (probablemente para garantizar validez química de las moléculas generadas), pero no se documenta el mecanismo concreto. La innovación técnica destacable es el uso de muP con hook de escalado de logits, que debe respetarse en inferencia para no degradar la calidad de las muestras.

## Capacidades

- Generación de moléculas en formato de secuencias de átomos ("atomwise") a partir de texto o representaciones de entrada.
- Tareas de text2text-generation propias de un modelo encoder-decoder.
- Generación condicionada con restricciones de seguridad química ("safe atomwise"), orientada a producir moléculas válidas.
- Compatibilidad con la librería transformers y con endpoints compatibles (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingües ni de visión, audio o modalidades distintas del texto.
- No se documentan capacidades de código ni matemáticas generales.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede producir secuencias atomwise que se convierten en moléculas válidas para cribado virtual, aprovechando su entrenamiento específico en química y su representación "safe atomwise".
- Diseño de fármacos asistido por IA: integrado en pipelines de descubrimiento temprano, el modelo genera estructuras candidatas condicionadas a una descripción textual, reduciendo el espacio de búsqueda antes de la validación in silico.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de predicción de actividad o toxicidad.
- Exploración de espacio químico en investigación académica: con 157M de parámetros y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados.
- Integración en servicios de generación molecular vía API: al ser compatible con endpoints y transformers, puede desplegarse como microservicio de generación de moléculas dentro de una plataforma de química computacional.
- Filtrado y priorización de candidatos: combinado con modelos de docking o propiedades ADMET, el modelo genera variantes de una molécula semilla para explorar análogos cercanos.
- Prototipado de modelos muP en dominio específico: sirve como referencia para investigadores que quieran aplicar muP a modelos pequeños de dominio (química, biología, materiales) y comparar escalado de logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos (156M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB de pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en int8: aproximadamente 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100, H100 funcionan sin problema. También es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), y potencialmente vLLM, TGI o llama.cpp si se convierte a los formatos soportados, aunque la model card solo documenta la carga vía `load_novomolgen` y transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (157M), se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_safe_atomwise_588db2ce | 156M | no disponible | Química / generación molecular | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos químicos tipo ChemGPT / MolT5 (referencia) | variable (decenas a cientos de M) | no disponible | Química / generación molecular | variable | Hugging Face / literatura |
| Modelos t5gemma base (referencia) | variable | no disponible | Texto general | Apache 2.0 / Gemma terms | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas en la información proporcionada para establecer una comparación rigurosa con alternativas concretas. La comparativa anterior es cualitativa y se basa en categorías conocidas del ecosistema, no en mediciones del checkpoint.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / 768 = 0.5`; de lo contrario, la temperatura efectiva de los logits será incorrecta y la calidad de las muestras se degradará.
- Carga recomendada: utilizar `load_novomolgen`, que instala el hook de escalado automáticamente; la model card no documenta una alternativa sin ese hook.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de dominio químico, puede reflejar sesgos de los datasets de entrenamiento (por ejemplo, sesgo hacia ciertas familias de moléculas).
- Riesgo de alucinación: no documentado; en generación molecular, el riesgo se traduce en moléculas inválidas o no sintetizables, mitigado parcialmente por el esquema "safe atomwise".
- Limitaciones de contexto e idioma: no disponibles; no se documenta la longitud máxima de secuencia ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio ocupa 6.2 GB pese a tener solo 157M de parámetros, lo que sugiere artefactos adicionales (checkpoints, optimizador, tokenizer o datasets) que deben revisarse antes de desplegar; el pipeline no está definido en el Hub; no hay benchmarks publicados que respalden el rendimiento en producción.
- Fecha de creación/actualización: 2026-12-15, con 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente y carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_safe_atomwise_588db2ce
- Repositorio del proyecto NovoMolGen: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
