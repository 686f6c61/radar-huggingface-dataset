# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_e9421e96

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_e9421e96 es un checkpoint de un modelo de lenguaje químico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Está especializado en generación de moléculas representadas en formato SMILES, por lo que su tarea principal es la generación de texto con vocabulario y sintaxis propios de la química computacional, no la conversación generalista.

El modelo tiene 528.512 parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos extremadamente pequeños (sub-millón de parámetros). Se entrenó bajo parametrización muP (maximal-update parameterization) con ancho base d_base = 384, y este checkpoint concreto tiene d_model = 64, por lo que requiere aplicar un multiplicador de logits de 384/64 = 6 en la lectura (readout) para que la temperatura efectiva sea correcta.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo de modelo de dominio específico (química) entrenado con una receta muP que permite escalar anchos sin reajustar hiperparámetros; por otro, su tamaño reducido lo hace viable para experimentación rápida, prototipado de pipelines de generación molecular y despliegue en hardware muy limitado. La licencia Apache 2.0 facilita su uso comercial y su integración en herramientas de descubrimiento de fármacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3 (según tags del Hub) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3, un transformer decoder-only con mecanismos de atención estándar, adaptada a un vocabulario y una tarea de dominio químico (generación de cadenas SMILES). El modelo se entrenó bajo parametrización muP con ancho base d_base = 384, una técnica que permite transferir hiperparámetros óptimos entre distintos anchos de modelo. En concreto, este checkpoint tiene d_model = 64, por lo que el readout de logits debe escalarse por 384/64 = 6 para preservar la temperatura efectiva de muestreo.

La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, ya que los logits a anchos distintos de 384 tendrían una temperatura efectiva incorrecta. La carga correcta se realiza mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado del readout. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico, concretamente cadenas SMILES que representan moléculas.
- Generación de moléculas válidas sujetas a la sintaxis SMILES (según la tarea declarada en los tags: molecular-generation).
- Modelo de lenguaje causal (text-generation) compatible con la librería transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del Hub.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de moléculas candidatas en pipelines de descubrimiento de fármacos: el modelo puede muestrear cadenas SMILES que luego se filtran por propiedades fisicoquímicas (Lipinski, QED, solubilidad) antes de pasar a docking o simulación. Su tamaño reducido permite generar miles de candidatos por segundo en una sola GPU consumer.
- Aumento de datos para modelos de química: generar moléculas sintéticas SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades, con la ventaja de que el muestreo es rápido y barato computacionalmente.
- Prototipado de recetas muP: al ser un checkpoint con d_model = 64 y d_base = 384, sirve como caso de estudio para validar la implementación del escalado de readout y comparar el comportamiento de modelos de distintos anchos bajo la misma receta.
- Integración en entornos de investigación con hardware limitado: con 528.512 parámetros, el modelo cabe en CPU y en GPUs de gama baja, lo que facilita experimentación en laboratorios sin acceso a clústeres.
- Generación condicionada en pipelines de optimización molecular: combinado con un optimizador (por ejemplo, búsqueda genética o Bayesian optimization) que puntúe las moléculas generadas, el modelo actúa como generador de propuestas dentro del bucle.
- Evaluación comparativa de modelos de dominio: sirve como baseline pequeño para medir la validez SMILES, diversidad y novedad frente a modelos químicos más grandes en tareas de generación molecular.
- Docencia y formación: por su tamaño y su licencia permisiva, es adecuado para demostrar conceptos de modelos de lenguaje de dominio, parametrización muP y generación de SMILES en cursos de machine learning aplicado a química.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (528.512 parámetros equivalen a ~2 MB de pesos en fp32, más overhead de activaciones y contexto). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: sí, en todas las GPU consumer actuales y en la mayoría de CPUs.
- Opciones de despliegue: transformers (con la función `load_novomolgen` para aplicar el escalado muP), text-generation-inference (según tags), endpoints compatibles. No se dispone de información sobre soporte en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el modelo pertenece a la categoría de modelos de lenguaje químicos basados en SMILES de tamaño sub-millón, pero no se han proporcionado datos de benchmarks ni especificaciones de alternativas para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Riesgo de generar cadenas SMILES inválidas o químicamente inestables: al ser un modelo generativo de dominio, la validez de las moléculas debe verificarse con un parser SMILES (por ejemplo, RDKit) antes de cualquier uso downstream.
- Requisito crítico de escalado muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador 384/d_model = 6, o la temperatura efectiva será incorrecta y la calidad de las muestras se degradará.
- Tamaño muy reducido (528.512 parámetros): la capacidad de modelado es limitada, por lo que la diversidad y la calidad de las moléculas generadas serán inferiores a las de modelos químicos más grandes.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo está orientado a SMILES, no a lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el uso en producción de moléculas generadas debe cumplir la normativa aplicable en el dominio químico o farmacéutico.
- Caveat para producción: la ausencia de benchmarks publicados y de información sobre el dataset de entrenamiento impide garantizar el rendimiento en tareas concretas sin una evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_e9421e96
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
