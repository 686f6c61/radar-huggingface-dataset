# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_d0d55e86

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_d0d55e86 es un checkpoint de un modelo de lenguaje químico de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, con 31.928.064 parámetros y entrenado para la generación de moléculas representadas en notación SMILES. Forma parte de la familia NovoMolGen y se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparámetros entre distintos tamaños de modelo de la misma familia.

El modelo resuelve la tarea de generación de texto especializado en química: producir cadenas SMILES válidas que representen moléculas, con un enfoque atomwise (tokenización a nivel de átomo). Es relevante en el contexto de descubrimiento de fármacos y diseño molecular asistido por IA, donde los modelos de lenguaje químicos permiten explorar espacios químicos de forma generativa.

Con 32 millones de parámetros y un repositorio de 1,9 GB (que incluye pesos en safetensors y artefactos adicionales), se trata de un modelo pequeño orientado a investigación y experimentación, no a despliegue de producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia NovoMolGen, parametrización muP) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | no disponible (modelo de dominio químico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer causal con atención estándar) adaptada al dominio químico mediante la familia NovoMolGen. La anchura del modelo es `d_model = 384`, coincidente con la anchura base `d_base = 384` de la parametrización muP, por lo que el multiplicador de lectura (`logit_mult = 384 / d_model`) es igual a 1 en este checkpoint concreto. La tokenización es atomwise sobre notación SMILES, es decir, los tokens corresponden a átomos y símbolos químicos en lugar de a subpalabras de lenguaje natural.

El entrenamiento se realizó bajo maximal-update parameterization (muP), una técnica que permite transferir hiperparámetros óptimos entre modelos de distintos tamaños dentro de la misma familia. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card advierte de forma explícita que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado.

## Capacidades

- Generación de texto especializado en química: producción de cadenas SMILES que representan moléculas.
- Generación molecular atomwise: la tokenización a nivel de átomo permite construir moléculas símbolo a símbolo.
- Modelado de lenguaje causal: puede emplearse para tareas de continuación de secuencia y puntuación de probabilidad de secuencias SMILES.
- Compatibilidad con el ecosistema transformers y text-generation-inference (según los tags del Hub).
- Compatibilidad con endpoints del Hub (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear cadenas SMILES novedosas como punto de partida para cribado virtual, aprovechando su entrenamiento específico en el dominio químico.
- Filtrado y puntuación de librerías químicas: al ser un modelo de lenguaje causal, permite calcular la probabilidad de secuencias SMILES existentes para priorizar compuestos plausibles dentro de una librería.
- Aumento de datos en quimioinformática: generación de moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, toxicidad, solubilidad).
- Optimización molecular guiada: usando el modelo como generador base, se pueden aplicar técnicas de muestreo condicionado o búsqueda para explorar vecindades químicas de un compuesto líder.
- Investigación en parametrización muP: el checkpoint sirve como caso de estudio reproducible para validar el escalado de hiperparámetros entre anchuras de modelo dentro de la familia NovoMolGen.
- Experimentación académica en modelos de lenguaje químicos: por su tamaño reducido (32M parámetros), es adecuado para prototipado rápido y validación de pipelines de generación molecular en entornos con recursos limitados.
- Integración en pipelines de text-generation-inference: los tags indican compatibilidad con TGI, lo que facilita su despliegue como servicio de generación en infraestructura estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,9M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 128 MB; en fp16/bf16 unos 64 MB. El tamaño del repositorio (1,9 GB) sugiere que incluye artefactos adicionales además de los pesos, pero la inferencia del modelo en sí es muy ligera.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 (ampliamente sobredimensionadas para este tamaño).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook muP), text-generation-inference (según tags), endpoints del Hub. No se especifica soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, la familia NovoMolGen incluye otros checkpoints con distintas anchuras (`d_model != 384`), pero no se detallan sus especificaciones ni resultados. Tampoco se aportan datos de benchmarks frente a otros modelos de generación molecular (por ejemplo, modelos basados en SMILES de otros autores), por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de generar SMILES inválidos: como modelo generativo de lenguaje, puede producir cadenas que no correspondan a moléculas químicamente válidas; se requiere validación con herramientas de quimioinformática (por ejemplo, RDKit) en cualquier pipeline de producción.
- Advertencia crítica de muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura `logit_mult = 384 / d_model`. Aunque en este checkpoint el multiplicador es 1, el uso incorrecto en otros checkpoints de la familia produce temperaturas efectivas erróneas. Se recomienda cargar siempre con `load_novomolgen`.
- Sesgos de dominio: el modelo está entrenado exclusivamente en el dominio químico; no es adecuado para tareas de lenguaje natural general.
- Limitaciones de contexto e idioma: no se dispone de información sobre la longitud máxima de contexto ni sobre idiomas soportados (los idiomas figuran como no disponibles en el Hub).
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin obligación de compartir modificaciones; no obstante, conviene revisar las condiciones de los datasets de entrenamiento, que no se detallan.
- Madurez del modelo: creado en diciembre de 2026 con 5 descargas y 0 likes en el Hub; se trata de un checkpoint de investigación sin validación comunitaria extensa.
- Caveat de producción: al ser un modelo de 32M de parámetros orientado a investigación, no hay garantías publicadas de robustez, estabilidad ni rendimiento en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_d0d55e86
