# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_4aa9d78d

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado basado en la arquitectura T5Gemma, desarrollado por bisectgroup. Está especializado en la generación de moléculas representadas en formato SMILES mediante tokenización atomwise, lo que permite construir moléculas átomo a átomo como si fueran secuencias de texto. El checkpoint concreto tiene 30.829.056 parámetros y una anchura de modelo (`d_model`) de 384.

El modelo se entrena bajo parametrización de actualización máxima (muP, maximal-update parameterization), una técnica que permite transferir hiperparámetros de forma estable entre distintas anchuras de modelo. En este checkpoint concreto, `d_model = 384` coincide con la anchura base `d_base = 384`, por lo que el multiplicador de readout muP es 1.0, pero la model card advierte explícitamente de que no debe hacerse muestreo directo con las clases estándar de transformers sin aplicar dicho multiplicador.

Su relevancia radica en el nicho de generación molecular asistida por IA en química computacional: modelos pequeños (32M de parámetros) entrenados específicamente para SMILES atomwise permiten ejecutar generación de candidatos moleculares en hardware modesto, integrándose en pipelines de diseño de fármacos y materiales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, text2text-generation) |
| Parámetros totales | 30.829.056 (aproximadamente 32M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio químico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una variante encoder-decoder derivada de la familia Gemma adaptada al paradigma T5, orientada a tareas de generación texto-a-texto. En este caso, la entrada y la salida son cadenas SMILES tokenizadas a nivel de átomo (atomwise), lo que convierte la generación molecular en un problema de modelado de secuencias.

El entrenamiento se realiza bajo parametrización muP con anchura base `d_base = 384`, aplicando un multiplicador de readout `logit_mult = 384 / d_model` a los logits antes del muestreo. Para este checkpoint, `d_model = 384`, por lo que el multiplicador efectivo es 1.0. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de moléculas en formato SMILES con tokenización atomwise.
- Modelado texto-a-texto (encoder-decoder) para tareas de química computacional.
- Compatible con la librería `transformers` y con endpoints de Hugging Face.
- Entrenamiento bajo muP, lo que facilita el escalado y la reutilización de hiperparámetros entre anchuras.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el dominio es exclusivamente químico (SMILES).

## Casos de uso

- Generación de candidatos moleculares en diseño de fármacos: el modelo produce cadenas SMILES válidas que pueden filtrarse posteriormente con herramientas de quimioinformática (RDKit) para evaluar propiedades como drug-likeness, solubilidad o toxicidad predicha.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas adicionales para ampliar datasets de entrenamiento de modelos QSAR o de predicción de actividad.
- Exploración de espacio químico en pipelines de optimización: usar el modelo como generador de propuestas dentro de bucles de optimización guiada (por ejemplo, con filtros de docking o de síntesis asequible).
- Generación condicionada por prefijo SMILES: al ser un modelo texto-a-texto, puede condicionarse la generación a partir de un fragmento inicial para explorar derivados de un compuesto conocido.
- Prototipado en investigación académica: con 32M de parámetros, es viable ejecutarlo en GPU de consumo para experimentos de generación molecular y estudios de tokenización atomwise.
- Integración en servicios de química generativa: al ser compatible con `transformers` y endpoints, puede desplegarse como microservicio de generación de SMILES en plataformas de descubrimiento de fármacos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8M de parámetros en fp32, aproximadamente 123 MB de pesos; en fp16/bf16, alrededor de 62 MB. El repo ocupa 1,7 GB, lo que sugiere que puede incluir múltiples ficheros o checkpoints auxiliares.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU para inferencia de baja latencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: `transformers` (con la función `load_novomolgen` del repositorio de código asociado, que instala el hook de escalado muP), endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 32M (este) | 30,8M | no disponible | Apache 2.0 | Hugging Face |
| Modelos de química generativa de mayor tamaño (p. ej. variantes basadas en GPT o T5 químicos) | no disponible | no disponible | variable | no disponible |
| Modelos de lenguaje generales pequeños (p. ej. T5-small) | ~60M | 512 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card advierte de que no debe hacerse muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP; para `d_model = 384` el multiplicador es 1.0, pero el uso correcto requiere cargar mediante `load_novomolgen`.
- No se documentan sesgos conocidos ni evaluación de toxicidad o sesgo químico.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se recomienda validación con RDKit u otras herramientas.
- Limitaciones de contexto e idioma: no disponibles; el modelo está orientado exclusivamente a SMILES.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia.
- Caveat para producción: el modelo es un checkpoint preentrenado de 32M de parámetros; no se documenta fine-tuning para tareas específicas ni métricas de calidad de generación.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_4aa9d78d
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
