# bsisduck/cellgemma-e4b-mlx-4bit

## Resumen

CellGemma E4B MLX 4-bit es una exportación cuantizada a 4 bits del modelo google/cellgemma-e4b, desarrollado originalmente por Google DeepMind y convertido a formato MLX por el usuario bsisduck para su ejecución en Apple Silicon. Se trata de un modelo especializado en biología computacional: predice cómo cambia la expresión génica tras una perturbación, como un tratamiento farmacológico o un knockdown mediante CRISPR. No es un modelo de chat generalista, sino una herramienta de dominio específico que combina un modelo de lenguaje con 13 decodificadores de expresión entrenados para reconstruir perfiles transcriptómicos continuos.

El modelo base cuenta con 7.730.531.370 parámetros totales (aproximadamente 7,7 mil millones) y una ventana de contexto documentada de 16K tokens en el pipeline de ejemplo, aunque la configuración declara un valor de `max_position_embeddings` superior. La exportación 4-bit reduce el peso de los archivos del modelo de lenguaje de 15,46 GB (BF16) a 4,35 GB, manteniendo los decodificadores de expresión en sus pesos originales. Esta reducción permite ejecutar el modelo en equipos con memoria unificada modesta, como un Apple M2 Max de 32 GiB.

La relevancia actual del modelo radica en su enfoque: aplicar un LLM a la predicción de respuestas celulares a perturbaciones, un problema central en descubrimiento de fármacos y biología de sistemas. La licencia Apache 2.0 y la disponibilidad de los decodificadores y controles de muestra facilitan su uso en investigación. No obstante, el propio autor advierte que la cuantización puede alterar las predicciones y que la pila de ejecución aún no constituye una base de rendimiento reproducible de forma consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 text) con 13 decodificadores de expresión asociados |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K tokens documentados en el pipeline de ejemplo (la configuración declara un valor mayor de `max_position_embeddings`) |
| Tipos de cuantizacion | 4-bit affine con group size 64 (exportación MLX); existe variante BF16 sin cuantizar |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); pesos del modelo de lenguaje en 4-bit, decodificadores en pesos originales |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma 4 (etiqueta `gemma4_text`) con aproximadamente 7,7 mil millones de parámetros. La arquitectura combina un modelo de lenguaje que genera secuencias de rangos génicos con signo (signed gene ranks) y un conjunto de 13 decodificadores de expresión que reconstruyen la expresión continua a partir de esas secuencias. El pipeline funciona en dos fases: primero el LLM produce una secuencia de genes ordenados con signo, y después el decodificador correspondiente al dataset reconstruye los valores de expresión normalizados en unidades log1p. Este diseño híbrido permite que el modelo de lenguaje razone sobre relaciones génicas mientras los decodificadores aportan la calibración numérica específica de cada conjunto de datos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La exportación MLX 4-bit no realizó entrenamiento adicional: es una conversión de los pesos originales de google/cellgemma-e4b. Los decodificadores de expresión conservan sus pesos originales en ambas exportaciones (4-bit y BF16), y en la variante BF16 se verificó la igualdad exacta de los 665 tensores del modelo. La innovación técnica destacable es la separación entre generación simbólica (rangos génicos) y reconstrucción numérica (decodificadores), que permite adaptar el modelo a distintos datasets (Tahoe, K562) con decodificadores específicos.

## Capacidades

- Predicción de cambios en la expresión génica tras perturbaciones: trata con fármacos (por ejemplo, Panobinostat a 0,5 uM) y knockdowns génicos (por ejemplo, MYC en K562).
- Generación de secuencias de rangos génicos con signo a partir de un prompt que describe la perturbación y la célula control.
- Reconstrucción de expresión continua mediante 13 decodificadores específicos de dataset, en unidades log1p normalizadas.
- Manejo de datasets transcriptómicos concretos: Tahoe (19.720 filas) y K562 (18.238 genes).
- Uso de descripciones de grafos de conocimiento para genes concretos (por ejemplo, la descripción de MYC en el ejemplo de knockdown).
- Generación de texto en inglés como parte del pipeline (prompt a secuencia de genes).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Descubrimiento de fármacos y reposicionamiento: el modelo predice el perfil de expresión génica tras tratar una línea celular con un compuesto (por ejemplo, Panobinostat en Tahoe), lo que permite priorizar candidatos antes de validación experimental. Es adecuado porque genera rankings génicos con signo que los decodificadores convierten en cambios de expresión cuantitativos.
- Análisis de knockdowns CRISPR: dado un gen diana (por ejemplo, MYC en K562), el modelo estima qué genes cambian su expresión, útil para estudiar redes de regulación génica y validar hipótesis de pérdida de función.
- Investigación en biología de sistemas: integración de predicciones de perturbación en pipelines de análisis para generar hipótesis sobre mecanismos de acción y vías afectadas.
- Experimentación local en Apple Silicon: investigadores con Mac equipados con chip de la serie M pueden ejecutar el modelo en 4-bit con un pico de memoria de aproximadamente 5 GB, lo que facilita prototipado sin acceso a clústeres GPU.
- Generación de datasets sintéticos de expresión: usar las predicciones como datos aumentados para entrenar o validar modelos secundarios de clasificación de respuestas celulares.
- Docencia y formación en biología computacional: el ejemplo incluido (predict.py) permite reproducir un flujo completo de prompt, generación y reconstrucción con archivos de salida claros (expression.csv, residual_genes.txt, benchmark.json).
- Validación de pipelines de conversión de modelos: la variante BF16 sirve como referencia para comprobar la fidelidad de la cuantización 4-bit en los 665 tensores del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad predictiva (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son mediciones de rendimiento de inferencia local en un Apple M2 Max de 32 GiB con macOS 27.0, usando Tahoe control cell 0, el prompt de Panobinostat, 4.128 tokens de entrada y 128 tokens generados (una ejecución de calentamiento y tres medidas):

| Medición | 4-bit: mediana (mínimo a máximo) |
|---|---|
| Tiempo hasta el primer token | 10,73 s (10,51 a 15,24) |
| Predicción y reconstrucción | 23,22 s (18,01 a 43,61) |
| Throughput de generación | 10,51 tokens/s (4,55 a 17,79) |
| Asignación pico de MLX | 5,05 GB (5,03 a 5,05) |

Una validación BF16 anterior de una sola ejecución reportó 9,83 tokens/s de generación y 16,36 GB de asignación pico de MLX para 128 tokens de salida, aunque con un procedimiento distinto y sin repeticiones. El autor advierte que las mediciones se tomaron con otras aplicaciones abiertas y no constituyen un benchmark aislado de hardware. Además, una ejecución programada posterior sufrió un timeout de la GPU Metal durante el calentamiento en ambos formatos, con causa no resuelta.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,05 GB de asignación pico de MLX para la variante 4-bit en el ejemplo medido; la variante BF16 requiere unos 16,36 GB de pico.
- GPU recomendadas: Apple Silicon (el ejemplo se validó en un Apple M2 Max de 32 GiB de memoria unificada). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (32 GiB en el caso medido); no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX y mlx-lm (versiones probadas: mlx 0.32.5, mlx-lm 0.32.2, transformers 5.25.0, huggingface-hub 2.5.0, numpy 2.5.5, safetensors 0.8.0) sobre Python 3.12 y macOS 27. El binario de MLX 0.32.5 probado requiere macOS 27; no se ha probado con versiones anteriores.
- Latencia y throughput: tiempo hasta el primer token de 10,73 s (mediana) y throughput de generación de 10,51 tokens/s (mediana) en el M2 Max con carga compartida; predicción y reconstrucción de 23,22 s (mediana).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bsisduck/cellgemma-e4b-mlx-4bit | 7.730.531.370 | 16K documentados | MLX 4-bit | apache-2.0 | Hugging Face |
| bsisduck/cellgemma-e4b-mlx-bf16 | no disponible (mismo modelo base) | 16K documentados | MLX BF16 | apache-2.0 | Hugging Face |
| google/cellgemma-e4b | no disponible en la información | no disponible en la información | no disponible en la información | apache-2.0 (según modelo base) | Hugging Face |

No se dispone de información sobre otros modelos comparables de predicción de perturbaciones génicas en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización 4-bit puede alterar las predicciones respecto a los pesos originales; el autor lo advierte explícitamente.
- Los genes ausentes en la secuencia generada conservan la predicción de desplazamiento medio; la ausencia no implica que el gen no se vea afectado.
- El valor `change` en expression.csv es la expresión predicha menos el control en unidades log1p normalizadas, no un ratio de fold-change bruto.
- Una ejecución de 512 tokens es solo una vista previa; si `truncated` es true, la generación alcanzó el límite. El presupuesto de salida original es de 8192 tokens.
- El contexto está limitado a 16K tokens documentados, aunque la configuración declare un valor mayor de `max_position_embeddings`.
- Solo soporta inglés según la model card.
- Riesgo de alucinación: al ser un modelo de lenguaje, puede generar secuencias de genes no respaldadas por la evidencia biológica; las predicciones requieren validación experimental.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base google/cellgemma-e4b y de los decodificadores.
- Inestabilidad de la pila: se produjo un timeout de la GPU Metal durante el calentamiento en ambos formatos, con causa no resuelta; el autor indica que la pila no es aún una base de rendimiento reproducible de forma consistente.
- Compatibilidad: el binario de MLX probado requiere macOS 27; versiones anteriores de macOS no se han probado con esta combinación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-4bit
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Variante BF16: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-bf16
- Perfil del autor: https://huggingface.co/bsisduck
- Informe de rendimiento 4-bit: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-4bit/benchmarks/2026-12-03-m2-max-4bit.json
- Informe de validación BF16: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-bf16/blob/441409ed14ef3e6234b66c2abc8e6f65e8737979/validation.json
- Script de ejemplo: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-4bit/examples/predict.py
