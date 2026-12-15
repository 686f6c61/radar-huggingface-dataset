# bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_1eeb7817

## Resumen

NovoMolGen es un modelo de lenguaje químico basado en la arquitectura t5gemma (encoder-decoder tipo T5 con inicialización Gemma) orientado a la generación de moléculas en representación SMILES. Lo desarrolla el grupo bisectgroup y se publica como checkpoint preentrenado bajo licencia Apache 2.0. El modelo está diseñado para tareas de generación molecular, probablemente mediante entrenamiento atomwise sobre cadenas SMILES.

Con un tamaño de pesos de aproximadamente 485.248 parámetros, se trata de un modelo extremadamente pequeño, pensado para experimentación y despliegue ligero más que para producción a gran escala. La model card advierte de un detalle técnico crítico: todos los modelos NovoMolGen se entrenan bajo parameterización muP (maximal-update parameterization) con ancho base `d_base = 384`, por lo que es obligatorio aplicar el multiplicador de lectura `logit_mult = 384 / d_model` (en este caso 6) para muestrear correctamente.

El modelo es relevante como ejemplo de aplicación de muP a modelos de lenguaje químicos y de checkpoints de muy bajo coste computacional para generación de SMILES, aunque su tamaño limita severamente sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, inicialización Gemma sobre arquitectura T5) |
| Parametros totales | 485.248 (aproximadamente 0,49 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (especializado en SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante que inicializa un encoder-decoder T5 con pesos de Gemma. El checkpoint tiene un ancho de modelo (`d_model`) de 64 y un total de 485.248 parámetros, lo que lo sitúa en la categoría de modelos microscópicos. El entrenamiento se realizó bajo parameterización muP con ancho base `d_base = 384`, lo que implica que la lectura de logits debe escalarse por `384 / d_model = 6` para mantener la temperatura efectiva correcta. El nombre del checkpoint indica entrenamiento atomwise sobre SMILES.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La principal particularidad técnica documentada es precisamente el uso de muP y la necesidad de aplicar el multiplicador de lectura mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado.

## Capacidades

- Generación de moléculas en representación SMILES (text2text-generation).
- Modelado de lenguaje químico especializado en el dominio molecular.
- Entrenamiento atomwise sobre cadenas SMILES, lo que sugiere capacidad de manipulación a nivel de átomo en la secuencia.
- Compatible con la librería transformers (tags `transformers`, `t5gemma`, `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües en lenguaje natural: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de candidatos moleculares en cribado virtual: el modelo puede muestrear cadenas SMILES válidas como punto de partida para pipelines de descubrimiento de fármacos, dado su entrenamiento específico en el dominio químico.
- Filtrado y priorización de bibliotecas químicas: integrado en un pipeline que genere SMILES y los pase a un validador (RDKit) para descartar cadenas inválidas antes de cálculos de docking.
- Experimentación con parameterización muP: sirve como caso de estudio reproducible para investigadores que quieran validar técnicas de escalado de hiperparámetros en modelos encoder-decoder pequeños.
- Prototipado de modelos químicos en recursos limitados: al tener menos de 0,5 M de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de concepto.
- Generación condicionada de SMILES en tareas text2text: el formato encoder-decoder permite alimentar una descripción textual o una molécula de partida y obtener una cadena SMILES de salida.
- Benchmarking de pipelines de generación molecular: útil como baseline ligero para comparar estrategias de decodificación (temperatura, top-k, top-p) con el escalado muP aplicado correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) dado el tamaño de 485.248 parámetros; el checkpoint ocupa 0.0 GB en el repositorio.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en GPUs consumer de gama baja e incluso en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` del repositorio `src.utils.runtime`), endpoints compatibles según los tags del Hub. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen t5gemma 0,5M (este) | 485.248 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Alternativas de generación molecular (p. ej. ChemGPT, MolT5) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (485.248 parámetros): la calidad y coherencia de las moléculas generadas será muy limitada en comparación con modelos de millones o miles de millones de parámetros.
- Riesgo alto de generar SMILES inválidos o químicamente irrelevantes; se recomienda validación con RDKit u otra herramienta antes de cualquier uso.
- Obligatorio aplicar el multiplicador muP `logit_mult = 384 / d_model = 6`; muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce logits con temperatura efectiva incorrecta.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No hay información sobre idiomas soportados ni sobre contexto máximo; no se recomienda su uso para lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad del modelo en producción.
- El repositorio tiene tamaño 0.0 GB y 0 descargas/0 likes en el momento de la consulta, lo que indica un checkpoint recién publicado y sin validación comunitaria.
- La fecha de creación del repositorio (2026-12-15) es posterior a la fecha de consulta habitual, lo que puede indicar metadatos inconsistentes en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_1eeb7817
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
