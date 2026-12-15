# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_562ad44a

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_562ad44a es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura Qwen3 con aproximadamente 4,76 millones de parámetros totales y está especializado en la generación de moléculas representadas como cadenas SMILES en modo atomwise. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y está diseñado para su uso mediante la librería `transformers`.

Su relevancia radica en que aplica la parametrización muP (maximal-update parameterization) con un ancho base de 384, lo que obliga a aplicar un multiplicador de logits específico (`logit_mult = 384 / d_model = 2` para este checkpoint con `d_model = 192`) durante la inferencia. Este detalle técnico es crítico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el escalado produce temperaturas efectivas incorrectas. El modelo debe cargarse mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado.

Se trata de un modelo de nicho orientado a la generación molecular en el dominio químico, con un tamaño muy reducido que permite su despliegue en hardware modesto, aunque su especialización lo aleja de los casos de uso generalistas de procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, parametrización muP) |
| Parametros totales | 4.755.840 (~4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only, con un ancho de modelo `d_model = 192` y entrenamiento bajo parametrización muP con ancho base `d_base = 384`. Bajo muP, los logits crudos deben escalarse mediante el factor `384 / d_model`, que para este checkpoint equivale a 2. Esta corrección es imprescindible para mantener la temperatura efectiva correcta durante el muestreo.

El checkpoint está especializado en generación molecular atomwise en formato SMILES, dentro de la familia NovoMolGen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La única particularidad técnica documentada es el requisito de escalado muP en la lectura de logits.

## Capacidades

- Generación de texto especializada en química: produce cadenas SMILES de moléculas en modo atomwise.
- Generación molecular: el caso de uso principal es la propuesta de estructuras moleculares válidas en notación SMILES.
- Modelo de lenguaje causal: soporta generación autoregresiva estándar mediante `transformers`.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se documentan idiomas; el dominio es químico, no lingüístico).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Generación de candidatos moleculares en descubrimiento de fármacos: el modelo puede proponer estructuras SMILES como punto de partida para cribado virtual, aprovechando su especialización química y su reducido tamaño para generar grandes volúmenes de candidatos en poco tiempo.
- Aumento de datos para modelos químicos: al ser un modelo pequeño y rápido de muestrear (aplicando el escalado muP correcto), puede usarse para generar datasets sintéticos de SMILES que alimenten modelos de propiedad o de predicción de actividad.
- Exploración de espacio químico en pipelines de optimización: integrar el modelo en bucles de optimización molecular donde se generen variantes y se filtren por propiedades calculadas, con la ventaja de que cabe en GPU de consumo.
- Prototipado e investigación en modelos de lenguaje químico: sirve como checkpoint de referencia para estudiar el efecto de la parametrización muP en modelos de dominio específico con anchos reducidos.
- Fine-tuning sobre datasets químicos propios: su tamaño de ~4,76 M de parámetros permite reentrenar o ajustar el modelo en hardware modesto para adaptarlo a familias moleculares concretas.
- Generación de SMILES en entornos con recursos limitados: al ser un modelo de menos de 5 millones de parámetros, puede desplegarse en CPU o en GPU de gama baja para tareas de generación molecular en producción ligera.
- Evaluación comparativa de tokenizadores atomwise: útil como banco de pruebas para estudiar representaciones atomwise frente a otras tokenizaciones en generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (los pesos ocupan ~19 MB en fp32; el repositorio completo pesa 0,3 GB). Con cuantización a 8 o 4 bits el consumo sería aún menor, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con la utilidad `load_novomolgen` (obligatoria para el escalado muP), text-generation-inference y endpoints compatibles según los tags. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La familia NovoMolGen incluye otros checkpoints (el identificador sugiere variantes por tamaño y tokenización), pero no se documentan sus especificaciones ni resultados que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_562ad44a | ~4,76 M | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito crítico de escalado muP: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model = 2` produce logits con temperatura efectiva incorrecta. Es obligatorio cargar mediante `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se recomienda validación con herramientas de quimioinformática (por ejemplo, RDKit) antes de usar las salidas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el dominio es exclusivamente químico y no se documentan capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del proyecto NovoMolGen.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un uso muy limitado o reciente; no hay benchmarks publicados que respalden su calidad. La dependencia de código externo (`src.utils.runtime`) para la carga correcta añade fragilidad en despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_562ad44a
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
