# bisectgroup/NovoMolGen_qwen3_0_5m_selfies_atomwise_f4dc57ff

## Resumen

NovoMolGen_qwen3_0_5m_selfies_atomwise_f4dc57ff es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, publicado por bisectgroup. Utiliza una arquitectura derivada de Qwen3 (transformer causal de tipo decoder-only) con un total de 770.880 parámetros y está especializado en generación de moléculas representadas en formato SELFIES (Self-Referencing Embedded Strings), una codificación de grafos moleculares que garantiza la validez sintáctica de las cadenas generadas.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparámetros óptimos entre distintos anchos de modelo. Para este checkpoint concreto (`d_model = 64`), el multiplicador de lectura muP es `logit_mult = 384 / 64 = 6`, un detalle crítico que debe aplicarse al muestrear para no distorsionar la temperatura efectiva de los logits.

Su relevancia radica en que ejemplifica una línea de trabajo emergente: aplicar arquitecturas LLM modernas (Qwen3) a dominios científicos especializados (generación molecular) con parametrizaciones escalables (muP), lo que facilita el escalado y la reutilización de configuraciones de entrenamiento en un rango amplio de tamaños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen3) |
| Parametros totales | 770.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SELFIES químico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only con atención estándar. Con 770.880 parámetros totales y `d_model = 64`, se trata de un modelo de escala muy pequeña, diseñado probablemente como punto de partida o para experimentación con muP en el rango de anchos reducidos. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la inicialización, las tasas de aprendizaje y el escalado de logits se ajustan según la anchura efectiva del modelo.

La particularidad técnica más destacable es el escalado de lectura muP: los logits en bruto deben multiplicarse por `384 / d_model` (en este caso, 6) antes de aplicar softmax. El autor advierte explícitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva sería incorrecta. Se recomienda cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado. El sufijo "atomwise" en el nombre sugiere un esquema de tokenización o entrenamiento a nivel de átomo sobre las cadenas SELFIES, aunque no se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible.

## Capacidades

- Generación de cadenas SELFIES válidas sintácticamente, orientadas a la generación de moléculas.
- Modelado de lenguaje causal sobre secuencias químicas (predicción del siguiente token).
- Compatibilidad con el ecosistema transformers y con text-generation-inference (tag `text-generation-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo general.

## Casos de uso

- Exploración de espacio químico: generar candidatos moleculares en formato SELFIES para cribado virtual previo a simulaciones de docking o dinámica molecular, aprovechando que SELFIES garantiza validez sintáctica de las cadenas.
- Investigación en muP aplicado a dominios científicos: usar este checkpoint de `d_model = 64` como punto de partida para estudiar la transferencia de hiperparámetros entre anchos dentro de la familia NovoMolGen.
- Generación condicionada por prefijo: dado un fragmento molecular inicial en SELFIES, completar la cadena para proponer análogos estructurales en campañas de optimización de leads.
- Aumento de datos en quimioinformática: muestrear moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (logP, solubilidad, toxicidad).
- Benchmarking de modelos químicos pequeños: servir como línea base de muy bajo coste computacional para comparar con modelos de mayor tamaño en tareas de generación molecular.
- Integración en pipelines de descubrimiento temprano: desplegar el modelo mediante text-generation-inference o transformers para generar propuestas moleculares en entornos de laboratorio con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (770.880 parámetros equivalen a ~3 MB de pesos); en la práctica, el cuello de botella será el overhead del runtime (transformers, CUDA context) más que el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1–2 GB de VRAM disponible; también en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la latencia vendrá dominada por el overhead de framework y el coste de tokenización SELFIES.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_selfies_atomwise | 770.880 | no disponible | SELFIES / química | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generación molecular (p. ej. modelos SELFIES basados en RNN o transformers químicos) | no disponible | no disponible | química | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Riesgo crítico de uso incorrecto: muestrear sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 6`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- Tamaño muy reducido (770.880 parámetros): la calidad y diversidad de las moléculas generadas será limitada en comparación con modelos químicos de mayor escala.
- No se documentan datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y cobertura del espacio químico.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de pipelines que requieran secuencias SELFIES largas.
- El modelo está especializado en SELFIES; no debe esperarse un comportamiento de LLM generalista ni capacidades multilingües.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la ausencia de benchmarks publicados impide garantizar idoneidad en producción sin evaluación propia.
- Las cadenas SELFIES generadas son sintácticamente válidas, pero no necesariamente químicamente estables, sintetizables ni bioactivas; cualquier uso en descubrimiento de fármacos requiere validación posterior con herramientas de quimioinformática.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_selfies_atomwise_f4dc57ff
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
