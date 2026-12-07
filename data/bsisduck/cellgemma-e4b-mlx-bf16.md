# bsisduck/cellgemma-e4b-mlx-bf16

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado originalmente por Google DeepMind. Su función principal es predecir cómo cambia la expresión génica tras una perturbación, como un tratamiento farmacológico o un knockdown génico mediante CRISPR. El modelo combina un lenguaje base de la familia Gemma 4 con 13 decodificadores de expresión entrenados específicamente para reconstruir perfiles de expresión continuos a partir de secuencias de rangos génicos con signo generadas por el modelo.

La versión aquí descrita es una exportación no oficial a formato MLX en precisión BF16, realizada por el usuario bsisduck, que permite ejecutar el modelo en Apple Silicon (chips M-series) mediante la librería MLX de Apple. No se realizó entrenamiento adicional: se preservan los valores tensoriales originales del modelo base google/cellgemma-e4b, con verificación de igualdad exacta en los 665 tensores del modelo.

Con 7.730 millones de parámetros totales, contexto documentado de 16K tokens y licencia Apache 2.0, el modelo está orientado a investigadores que necesitan ejecutar predicciones de expresión génica localmente en hardware Apple, sin depender de infraestructura GPU dedicada. Su relevancia radica en democratizar el acceso a modelos biológicos especializados en entornos de sobremesa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), con 13 decodificadores de expresión acoplados |
| Parámetros totales | 7.730.531.328 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16K tokens (documentado en el ejemplo; `max_position_embeddings` de la configuración es mayor) |
| Tipos de cuantización | BF16 sin cuantizar (esta exportación); existe variante MLX 4-bit affine con group size 64 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), BF16 |
| Tamaño en disco (pesos LM) | 15,46 GB (BF16); 4,35 GB (4-bit) |
| Tamaño total del repo | 15,6 GB |
| Librería | mlx, mlx-lm |
| Modelo base | google/cellgemma-e4b |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Gemma 4 (identificador interno `gemma4_text`) con aproximadamente 7.730 millones de parámetros. Sobre el modelo de lenguaje se acoplan 13 decodificadores de expresión que transforman las secuencias de rangos génicos con signo generadas por el LM en valores de expresión continuos normalizados en unidades log1p. El modelo incluye además controles de muestra (sample controls) y descripciones génicas provenientes de un grafo de conocimiento, que se incorporan al prompt para contextualizar la predicción.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La exportación MLX BF16 no añade entrenamiento: es una conversión directa de los pesos de google/cellgemma-e4b, con verificación de igualdad exacta tensor a tensor. La innovación técnica principal del modelo es el enfoque de predicción de perturbaciones: el LM genera una secuencia ordenada de genes con signo (sobreexpresados o reprimidos) y los decodificadores reconstruyen la magnitud de expresión, un esquema híbrido entre generación simbólica y regresión continua.

## Capacidades

- Predicción de cambios de expresión génica ante perturbaciones farmacológicas (por ejemplo, Panobinostat a 0,5 uM en la línea celular Tahoe).
- Predicción de knockdown génico mediante CRISPR (por ejemplo, MYC en la línea K562).
- Generación de secuencias de rangos génicos con signo (`residual_genes.txt`) que codifican dirección e intensidad relativa del cambio.
- Reconstrucción de expresión continua mediante 13 decodificadores especializados, con salida en CSV por gen (control, baseline medio, expresión predicha y cambio).
- Uso de descripciones génicas de un grafo de conocimiento para contextualizar la predicción de genes concretos.
- Generación de texto en inglés (pipeline text-generation), aunque el uso previsto es la predicción biológica.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Descubrimiento de fármacos in silico: dado un compuesto y una línea celular, el modelo predice el perfil transcriptómico resultante, lo que permite priorizar candidatos antes de validación experimental en laboratorio.
- Análisis de knockdowns CRISPR: simular el efecto de silenciar un gen concreto (por ejemplo, MYC en K562) para generar hipótesis sobre su función y sus dianas downstream.
- Investigación académica en transcriptómica: investigadores con Macs pueden ejecutar predicciones localmente sin acceso a clústeres GPU, gracias a la exportación MLX y a los 16K tokens de contexto.
- Validación cruzada de experimentos: comparar la expresión predicha con datos reales de perturbación para evaluar la fiabilidad del modelo en líneas celulares específicas.
- Generación de datasets sintéticos: producir perfiles de expresión simulados para aumentar datos de entrenamiento de modelos secundarios o para análisis de sensibilidad.
- Reproducibilidad y auditoría de modelos biológicos: la exportación BF16 con verificación exacta de tensores sirve como referencia para comprobar conversiones y comparar frente a la variante 4-bit.
- Docencia en biología computacional: ejecutar el ejemplo incluido (Tahoe, Panobinostat) en un portátil Apple para ilustrar el flujo completo de predicción de perturbaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona mediciones de rendimiento de inferencia en Apple M2 Max (32 GiB de memoria unificada, macOS 27.0), con Tahoe control cell 0, prompt de Panobinostat, 4.128 tokens de entrada y 128 tokens generados:

| Medición | 4-bit: mediana (mín.–máx.) | BF16 (validación única) |
|---|---|---|
| Tiempo hasta el primer token | 10,73 s (10,51–15,24) | no disponible |
| Predicción y reconstrucción | 23,22 s (18,01–43,61) | no disponible |
| Throughput de generación | 10,51 tok/s (4,55–17,79) | 9,83 tok/s |
| Pico de asignación MLX | 5,05 GB (5,03–5,05) | 16,36 GB |

Advertencia del autor: una ejecución programada posterior sufrió un timeout de la GPU Metal durante el warmup con ambos formatos, con causa no resuelta. El stack no constituye todavía una base de rendimiento reproducible de forma consistente.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 16,36 GB de pico en BF16 para 128 tokens de salida; unos 5,05 GB en la variante 4-bit.
- Hardware de referencia probado: Apple M2 Max con 32 GiB de memoria unificada y macOS 27.0.
- No cabe en GPUs consumer con 8-12 GB en BF16; la variante 4-bit (≈4,5 GB) sí es viable en Macs con 16 GiB o más.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte en la información disponible; la exportación es específica para MLX y Apple Silicon.
- Opciones de despliegue: MLX 0.32.5 y mlx-lm 0.32.2 con Python 3.12; el binario MLX de esta prueba requiere macOS 27 (versiones anteriores necesitan un build compatible, no probado).
- Dependencias del ejemplo: transformers 5.25.0, huggingface-hub 2.5.0, numpy 2.5.5, safetensors 0.8.0.
- Throughput observado: 9,83–10,51 tok/s de generación; el tiempo hasta el primer token supera los 10 s con 4.128 tokens de entrada.
- Presupuesto de salida: 512 tokens es solo una vista previa; el presupuesto upstream es de 8.192 tokens, con contexto documentado de 16K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B MLX BF16 (esta ficha) | 7,73 B | 16K documentado | MLX BF16, Apple Silicon | Apache 2.0 | Hugging Face (bsisduck) |
| CellGemma E4B MLX 4-bit (bsisduck) | 7,73 B | 16K documentado | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face (bsisduck) |
| google/cellgemma-e4b (original) | 7,73 B | 16K documentado | Pesos originales (PyTorch) | Apache 2.0 | Hugging Face (Google) |

No se dispone de datos de benchmarks comparativos entre estas variantes ni frente a otros modelos de predicción de perturbaciones en la información proporcionada. La diferencia principal entre las tres es el formato y el hardware objetivo, no la capacidad del modelo.

## Limitaciones y advertencias

- La exportación MLX no ha establecido acuerdo numérico entre la generación completa en MLX y en PyTorch; los resultados pueden diferir del modelo original.
- El autor reporta un timeout de la GPU Metal durante el warmup con ambos formatos, con causa no resuelta; el stack no es todavía una base de rendimiento reproducible.
- Una ejecución de 512 tokens es solo una vista previa: si el campo `truncated` es `true`, la generación alcanzó el límite y los resultados están incompletos.
- Los genes ausentes de la secuencia generada conservan la predicción de desplazamiento medio; su ausencia no implica que el gen no esté afectado.
- El campo `change` es expresión predicha menos control en unidades log1p normalizadas, no un ratio de fold-change bruto.
- Riesgo de alucinación biológica: el modelo puede generar asociaciones gen-perturbación plausibles pero incorrectas; requiere validación experimental.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre líneas celulares concretas (Tahoe, K562 en los ejemplos), la generalización a otros tejidos u organismos es incierta.
- Idioma: solo inglés; las descripciones génicas y prompts están en inglés.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre predicciones biológicas usadas en contextos clínicos o farmacéuticos recae en el usuario.
- Dependencia de macOS 27 para el binario MLX probado; combinaciones con versiones anteriores no han sido validadas.
- El repositorio es una conversión no oficial; para producción conviene contrastar con los pesos originales de Google.

## Enlaces

- Repositorio Hugging Face (esta exportación): https://huggingface.co/bsisduck/cellgemma-e4b-mlx-bf16
- Modelo base original: https://huggingface.co/google/cellgemma-e4b
- Variante MLX 4-bit: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-4bit
- Perfil del autor de la conversión: https://huggingface.co/bsisduck
- Informe de validación BF16 original: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-bf16/blob/441409ed14ef3e6234b66c2abc8e6f65e8737979/validation.json
- Informe de benchmark 4-bit (3 de diciembre de 2026): benchmarks/2026-12-03-m2-max-4bit.json (incluido en el repositorio)
- Script de ejemplo: examples/predict.py (incluido en el repositorio)
