# bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_185b2217

## Resumen

NovoMolGen_qwen3_1b_smiles_atomwise_185b2217 es un checkpoint de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generación de moléculas representadas en notación SMILES. Se construye sobre una arquitectura Qwen3 de aproximadamente 992 millones de parámetros (etiquetada como "1b" en el identificador) y está especializado en generación molecular mediante una variante "atomwise" del entrenamiento, lo que implica que el modelo procesa las moléculas a nivel de átomo dentro de la secuencia SMILES.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, y es compatible con la librería transformers y con text-generation-inference. Su relevancia radica en que aplica la parametrización muP (maximal-update parameterization) con una anchura base de 384, lo que exige un factor de escala en la lectura de logits (`logit_mult = 384 / d_model = 0.1875` para `d_model = 2048`) que debe aplicarse obligatoriamente para obtener una temperatura efectiva correcta durante el muestreo.

No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información disponible. El repositorio ocupa 11,9 GB, coherente con el almacenamiento de pesos en precisión completa para un modelo de ~1B de parámetros junto con otros artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) con parametrización muP |
| Parametros totales | 992.388.608 (~992M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Qwen3 de tipo transformer decoder-only, con una dimensión de modelo (`d_model`) de 2048. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un factor de escala en la capa de lectura de logits: `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, dicho multiplicador es `384 / 2048 = 0.1875`.

La variante "atomwise" y la especialización en SMILES indican que el modelo se entrena para generar secuencias de notación molecular a nivel de átomo, en lugar de tratar las moléculas como cadenas genéricas de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la integración de muP, que permite transferir hiperparámetros entre anchuras de modelo, pero obliga a cargar el modelo mediante `load_novomolgen` (que instala automáticamente el hook de escalado de lectura) en lugar de usar directamente `AutoModelForCausalLM`.

## Capacidades

- Generación de texto especializado en química, concretamente generación de moléculas en notación SMILES.
- Generación molecular atomwise: procesa y produce secuencias SMILES a nivel de átomo.
- Compatible con text-generation-inference y endpoints compatibles, lo que facilita su despliegue como servicio de generación.
- Soporte de carga mediante la utilidad `load_novomolgen`, que aplica el escalado muP de logits.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de candidatos moleculares para drug discovery: el modelo genera secuencias SMILES válidas que pueden filtrarse posteriormente con herramientas de quimioinformática (RDKit) para evaluar propiedades fisicoquímicas y de drug-likeness, acelerando la exploración de espacio químico.
- Diseño de librerías combinatorias: dado un contexto o prefijo SMILES, el modelo puede completar y muestrear variantes estructurales, útil para construir librerías virtuales destinadas a cribado virtual.
- Optimización de leads: partiendo de una molécula conocida expresada en SMILES, se puede condicionar la generación para proponer análogos con modificaciones locales, aprovechando el entrenamiento atomwise.
- Servicio de generación molecular en producción: al ser compatible con text-generation-inference y endpoints compatibles, puede desplegarse como API de generación para pipelines internos de quimioinformática.
- Investigación en modelos de lenguaje químicos: el checkpoint sirve como base para fine-tuning en tareas downstream (predicción de propiedades, retrosíntesis, generación condicionada) gracias a la licencia Apache 2.0 y al formato safetensors estándar.
- Integración en pipelines de descubrimiento automatizado: combinado con filtros de validez SMILES y scoring de propiedades, el modelo actúa como generador en un bucle de diseño-generación-evaluación dentro de plataformas de descubrimiento de fármacos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de ~992M de parámetros, en precisión completa (fp32) requeriría del orden de 4 GB solo en pesos; en fp16/bf16, aproximadamente 2 GB; en cuantización de 8 bits, ~1 GB; en 4 bits, ~0,5 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo es ejecutable en GPUs consumer (por ejemplo, RTX 3090, RTX 4090) en fp16/bf16, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16/bf16, aunque no se ha confirmado en la documentación.
- Opciones de despliegue: transformers (con `load_novomolgen` obligatorio para el escalado muP), text-generation-inference (TGI), endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, este checkpoint pertenece a la familia NovoMolGen (modelos de lenguaje químicos sobre Qwen3) y podría compararse con otros modelos de generación molecular basados en transformers, pero no se han facilitado datos de esos modelos ni métricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_1b_smiles_atomwise_185b2217 | ~992M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura (`logit_mult = 0.1875` para `d_model = 2048`), o la temperatura efectiva será incorrecta. Es imprescindible cargar mediante `load_novomolgen`.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir secuencias moleculares inválidas o químicamente inestables; se recomienda validación con RDKit u otras herramientas antes de uso en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: el repositorio ocupa 11,9 GB, lo que puede implicar artefactos adicionales más allá de los pesos; conviene revisar el contenido antes de desplegar. No se documentan requisitos de hardware ni métricas de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_185b2217
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
