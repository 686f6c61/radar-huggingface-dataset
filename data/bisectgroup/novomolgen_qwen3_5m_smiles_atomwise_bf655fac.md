# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_bf655fac

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_bf655fac es un checkpoint preentrenado de un modelo de lenguaje químico especializado en generación de moléculas representadas como cadenas SMILES, desarrollado por el grupo bisectgroup. Se construye sobre la arquitectura Qwen3 y pertenece a la familia NovoMolGen, un conjunto de modelos de lenguaje químico entrenados bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`.

Con 4.755.840 parámetros totales y una anchura de modelo (`d_model`) de 192, es un modelo compacto orientado a tareas de generación molecular y química computacional. El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería transformers y con text-generation-inference.

Su relevancia radica en que aplica muP de forma explícita, lo que permite escalar la anchura del modelo manteniendo hiperparámetros de entrenamiento; sin embargo, exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 2` para este checkpoint) para que la temperatura efectiva de muestreo sea correcta. No se dispone de datos sobre idiomas soportados ni de benchmarks publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parámetros totales | 4.755.840 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con una anchura de modelo (`d_model`) de 192 y 4.755.840 parámetros totales. El entrenamiento se realizó bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que la capa de lectura (readout) debe escalarse con el factor `logit_mult = 384 / d_model`. Para este checkpoint concreto, dicho factor es `384 / 192 = 2`.

La model card advierte de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura de muP, ya que en anchuras distintas de 384 los logits tendrían una temperatura efectiva incorrecta. El cargador recomendado es `load_novomolgen`, que instala automáticamente el hook de escalado de lectura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto orientada a química y generación de moléculas en formato SMILES.
- Generación de secuencias moleculares con representación atomwise (según el identificador del checkpoint).
- Compatibilidad con la librería transformers y con text-generation-inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de moléculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES válidas para su posterior evaluación con herramientas de quimioinformática (RDKit, docking), aprovechando su especialización en química y su tamaño reducido para generar grandes lotes en poco tiempo.
- Aumento de datos para modelos predictivos de propiedades moleculares: al generar SMILES sintéticos, se puede ampliar el conjunto de entrenamiento de modelos de regresión de propiedades (solubilidad, toxicidad, afinidad) en escenarios con pocos datos experimentales.
- Exploración de espacio químico en pipelines de diseño generativo: integrado en un bucle de optimización (por ejemplo, optimización bayesiana o algoritmos genéticos), el modelo propone nuevas moléculas a partir de prefijos SMILES que codifican fragmentos deseados.
- Prototipado rápido en entornos con recursos limitados: con menos de 5 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de consumo para experimentos de investigación y pruebas de concepto sin infraestructura dedicada.
- Filtrado y priorización de bibliotecas químicas: el modelo puede puntuar o completar cadenas SMILES parciales para priorizar compuestos dentro de una biblioteca antes de análisis más costosos.
- Investigación educativa y reproducibilidad en química computacional: al ser un checkpoint pequeño con licencia Apache 2.0 y pesos safetensors, es adecuado para reproducir experimentos de modelado de lenguaje químico y comparar enfoques de parametrización muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 millones de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 19 MB, y en fp16/bf16 alrededor de 9,5 MB; el consumo total de VRAM vendrá dominado por el contexto y las estructuras de inferencia, no por los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de数据中心. Funciona en GPU de consumo (RTX 3060, RTX 4090, etc.) y probablemente en CPU.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: transformers (cargando mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference (tag `text-generation-inference`), y endpoints compatibles. No se indica soporte explícito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, otros modelos de lenguaje químico de tamaño reducido (por ejemplo, variantes de ChemBERTa o MolGPT) abordan tareas similares, pero no se dispone de datos verificados para establecer una comparativa con este checkpoint.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_bf655fac | 4.755.840 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 2` para este checkpoint) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- No se dispone de información sobre sesgos conocidos del modelo.
- No se dispone de información sobre la tasa de alucinación ni sobre la validez química de las moléculas generadas.
- No se dispone de información sobre la longitud de contexto soportada ni sobre los idiomas cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero no se dispone de información sobre restricciones adicionales del autor.
- Al ser un checkpoint preentrenado (no ajustado), es probable que requiera fine-tuning para tareas específicas; no se dispone de confirmación en la documentación.
- No se dispone de información sobre caveats adicionales para producción.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_bf655fac
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
