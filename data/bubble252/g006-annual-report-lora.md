# bubble252/g006-annual-report-lora

## Resumen

El modelo `bubble252/g006-annual-report-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre la base `Qwen/Qwen3.8-27B`, un transformer denso de 27.320.697.856 parámetros. Lo desarrolla el usuario bubble252 dentro de un proyecto interno denominado "盯珍" (un agente de investigación financiera), y su propósito no es el chat generalista sino una tarea muy acotada: la verificación de métricas concretas en informes anuales de empresas cotizadas chinas (A-shares), comparaciones entre periodos, contrastes antes y después de correcciones contables y lectura de tablas financieras en chino e inglés con respuestas recalculables.

El modelo llega en dos variantes de adaptador —una entrenada solo con trazas en chino (990 muestras, 1 epoch, 124 pasos) y otra que añade repetición de problemas numéricos en inglés (1.170 muestras, 1 epoch, 147 pasos, continuando desde el checkpoint anterior)— además de dos pesos GGUF ya fusionados con la base y cuantizados a Q4_K_M. El repositorio ocupa 34,5 GB e incluye sumas de verificación SHA-256.

Su relevancia actual reside en que ejemplifica el patrón de especialización mediante PEFT sobre modelos abiertos grandes: en lugar de reentrenar, se añade un adaptador de rango 8 que convierte un modelo generalista en un agente de tool-use financiero con resultados casi perfectos en su conjunto de evaluación interno (300/300 en la variante china, 295/300 en la bilingüe). La licencia Apache-2.0 facilita su reutilización comercial, aunque las limitaciones de contexto y de dominio son explícitas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B) con adaptador LoRA |
| Parámetros totales | 27.320.697.856 (base); adaptador LoRA de rango 8 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de entrenamiento del adaptador) |
| Tipos de cuantización | Q4_K_M (GGUF); adaptadores en safetensors (bfloat16 en uso) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de la familia Qwen3.8 con 27.320.697.856 parámetros. La configuración LoRA emplea `rank=8`, `alpha=16`, `dropout=0` y `target_modules=all-linear`, es decir, se inyectan matrices de baja graduación en todas las capas lineales del modelo base. La longitud de secuencia de entrenamiento es de 4.096 tokens.

El entrenamiento se realizó en dos fases secuenciales. La primera, "chinese-only", usó 990 muestras de trazas en chino durante 1 epoch y 124 pasos. La segunda, "chinese-english-replay", partió del checkpoint anterior y añadió repetición de problemas numéricos en inglés, totalizando 1.170 muestras, 1 epoch y 147 pasos. No se documenta el uso de RLHF ni DPO; se trata de ajuste supervisado sobre trazas de agente con herramientas congeladas. Los GGUF publicados son el resultado de fusionar el adaptador con la base y cuantizar a Q4_K_M, conservando los tensores MTP (multi-token prediction) del modelo original.

## Capacidades

- Verificación de métricas individuales en informes anuales de empresas cotizadas chinas (A-shares).
- Comparación de valores entre periodos contables.
- Contraste de cifras antes y después de correcciones o reexpresiones.
- Lectura de tablas financieras en chino e inglés con respuestas recalculables.
- Uso de herramientas (tool calling / function calling) dentro de un agente con herramientas congeladas.
- Razonamiento multi-paso orientado a la obtención y verificación de datos.
- Degradación controlada ante falta de evidencia ("缺证降级"): el modelo reconoce cuándo no dispone de respaldo documental.
- Capacidades bilingües limitadas al dominio financiero (chino e inglés).
- No incluye visión, audio ni modo de razonamiento extendido más allá del flujo de agente.

## Casos de uso

- Verificación de una métrica concreta en un informe anual: dado un ticker y un concepto (por ejemplo, ingresos operativos de un ejercicio), el agente localiza la cifra en el documento y la devuelve con la referencia correspondiente, aprovechando el entrenamiento específico en trazas de consulta.
- Comparación interanual de partidas: el modelo puede contrastar el mismo indicador en dos ejercicios y presentar la variación, adecuado por su entrenamiento en comparaciones跨期 (cross-period).
- Detección de reexpresiones contables: permite comparar la cifra original con la corregida tras una enmienda del emisor, un escenario frecuente en la divulgación regulada china.
- Extracción de valores en tablas bilingües: lee tablas financieras en chino e inglés y realiza pequeños recálculos, útil para equipos de análisis que trabajan con informes de emisores que publican en ambos idiomas.
- Agente de investigación con tool-use: se integra como componente de un pipeline de agente donde las herramientas (búsqueda en documentos, calculadora) están fijadas, y el modelo decide qué invocar y cómo encadenar pasos.
- Despliegue en estación de trabajo con una sola GPU: la variante GGUF Q4_K_M está pensada para una RTX 4090 con contexto corto y concurrencia única, lo que permite prototipar el agente en local sin infraestructura de servidor.
- Filtrado y degradación ante falta de evidencia: en flujos de compliance, el modelo puede abstenerse cuando la cifra solicitada no está respaldada por el snapshot de anuncios disponible, reduciendo respuestas inventadas.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Variante china | Variante china+inglés |
|---|---|---:|---:|
| G007, 300 preguntas | `result_correct` (end-to-end) | 300 / 300 | 295 / 300 |

La evaluación se realizó con el mismo punto de entrada de agente, herramientas congeladas y prompts idénticos. Los 5 fallos de la variante bilingüe corresponden a conflictos de representación de tickers en inglés: el plan normaliza el ticker a un nombre de empresa chino, pero la validación exige que el campo `company` aparezca literalmente en el texto de la pregunta. El código de valores del plan era correcto y la llamada a herramientas no falló; la validación no se relajó. El autor advierte que estas cifras corresponden solo al conjunto G007 de 300 preguntas y no deben extrapolarse a otros datos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante GGUF Q4_K_M de un modelo de ~27.300 millones de parámetros requiere aproximadamente 16-18 GB de VRAM, lo que encaja en una RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 para la variante GGUF Q4_K_M en contexto corto y concurrencia única; para la variante LoRA en bfloat16 sobre la base completa se necesitan GPUs de mayor capacidad (A100 80 GB, H100) o carga en múltiples dispositivos con `device_map="auto"`.
- Cabe en GPU de consumo: sí, la variante GGUF Q4_K_M en una RTX 4090; la variante LoRA sin cuantizar no cabe en GPUs de consumo.
- Opciones de despliegue: `llama.cpp` / `llama-server` para GGUF, con `-c 4096 -ngl 99`; `transformers` + `peft` para el adaptador; el autor no documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponible; el autor indica explícitamente que el despliegue GGUF no está pensado como referencia de servicio de alta concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bubble252/g006-annual-report-lora | 27,3 B (base) + LoRA rango 8 | 4.096 tokens | Adaptador especializado en verificación de informes anuales | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,3 B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos financieros abiertos de dominio general | No disponible | No disponible | Ajuste financiero genérico | Variable | No disponible |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada; la única comparación documentada es contra el propio conjunto G007 interno.

## Limitaciones y advertencias

- No apto para chat general, preguntas de dominio abierto ni asesoramiento de inversión.
- El contexto de 4.096 tokens corresponde a la longitud de entrenamiento del adaptador, no a la capacidad total de la base; no debe interpretarse como la ventana efectiva del modelo subyacente.
- Las respuestas están limitadas al snapshot de anuncios congelado durante el entrenamiento; no refleja divulgaciones en tiempo real.
- Riesgo de alucinación en cifras fuera del dominio de entrenamiento; el autor incluye un mecanismo de degradación ante falta de evidencia, pero no elimina el riesgo.
- Los 5 fallos de la variante bilingüe evidencian fragilidad en la normalización de tickers en inglés.
- El repositorio no incluye los PDF de los anuncios originales; los derechos de autor del texto fuente pertenecen a los emisores.
- Los datos de entrenamiento pueden contener fragmentos de tablas de informes anuales y preguntas derivadas; debe verificarse la licencia de las fuentes antes de su uso.
- El despliegue GGUF no está validado para alta concurrencia ni para contextos largos.
- No se documentan sesgos específicos más allá de los derivados del corpus financiero chino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bubble252/g006-annual-report-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
