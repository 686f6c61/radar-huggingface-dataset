# gong0907/Qwen4-35B-A3B-TableChoice-LoRA

## Resumen

Qwen4-35B-A3B-TableChoice-LoRA es un adaptador LoRA de investigación publicado por el usuario gong0907 sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del ID). El adaptador se entrena con aprendizaje de preferencias de un solo paso sobre tareas de transformación de tablas en chino: dado un prefijo común, se optimiza únicamente el primer token donde una respuesta correcta verificada por programa difiere de una respuesta fallida.

El experimento, denominado TableChoice, busca comprobar si corregir una única decisión de token en el punto de divergencia mejora la generación completa de una tabla JSON sin restricciones de gramática ni reparación posterior. Se entrenó con 5.633 pares de preferencia y 765 pares de validación, y los resultados son exploratorios: en generación completa, la tasa de objetos JSON exactos pasó de 2/96 en el modelo base a 7/96 con el adaptador a cuarto de intensidad y 4/96 a intensidad completa.

Es relevante ahora porque explora una técnica de alineación muy barata (actualización solo en `lm_head`, rango 16) y porque documenta con inusual honestidad tanto las ganancias como las regresiones observadas en predicción token a token, lo que resulta útil para investigadores que evalúan métodos de preferencia de un solo paso frente a DPO a nivel de secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen/Qwen4-35B-A3B (MoE, según nomenclatura del ID) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible (modelo base MoE de 3B activos según nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16 en los experimentos) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA; no se distribuyen pesos base) |
| Rango LoRA | 16 (alpha 32, dropout 0) |
| Modulo actualizado | lm_head únicamente (backbone congelado) |
| Libreria | PEFT |
| Tamano del repo | 0.0 GB (adaptador ligero) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre la cabeza de salida (`lm_head`) del modelo base Qwen4-35B-A3B, que permanece congelado. Se usa rango 16, alpha 32 y dropout 0, con optimizador AdamW a tasa 0,0002, batch 128, semilla 73121 y 3 épocas. Solo 45 filas del vocabulario aparecieron en los pares de entrenamiento: se optimizaron esas filas de la matriz B y la matriz A completa, y después se expandió B con ceros para exportar un adaptador PEFT estándar.

La pérdida es de preferencia de un solo paso: con la referencia fijada al modelo base, el prefijo compartido cancela los normalizadores softmax y la diferencia de logits de referencia, de modo que la pérdida es `softplus(-0.5 × (delta_chosen - delta_rejected))`. La pérdida por pares evolucionó de 0,6931 sin actualización a 0,4550, 0,3830 y 0,3386 en las tres épocas. El entrenamiento se realizó en 1 GPU MetaX C550 de 64 GB con Torch 2.10.0+metax3.9.0.8. La cobertura fue de 112 familias de entrenamiento y 16 familias de validación disjuntas.

El autor advierte explícitamente de que se trata de entrenamiento de preferencia de un solo paso: el modelo no evalúa la continuación rechazada más allá de esa única decisión, y un DPO a nivel de secuencia requeriría puntuar ambas continuaciones completas. El conjunto de datos, gong0907/StructTrace-TableChoice, contiene 6.398 pares (5.633 de entrenamiento y 765 de validación) y no añade preguntas nuevas respecto a una fase previa de entrenamiento supervisado.

## Capacidades

- Generación de texto en chino orientada a tareas de transformación de tablas y salida en formato JSON.
- Aprendizaje de preferencia de un solo paso: favorece el token elegido en el primer punto de divergencia entre una respuesta correcta y una fallida.
- Generación completa de objetos JSON para tablas, evaluada con decodificación voraz, sin modo thinking, máximo 256 tokens generados y sin gramática ni reparación.
- Capacidad de desactivar el adaptador para comparar contra el modelo base (mediante `disable_adapter()` de PEFT).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento matemático; el propio autor indica que el experimento no respalda afirmar mejoras en razonamiento matemático.
- Multilingüe: solo chino declarado en la model card.

## Casos de uso

- Investigación en alineación de bajo coste: el adaptador sirve como banco de pruebas reproducible para comparar preferencia de un solo paso frente a DPO a nivel de secuencia, con scripts de reproducción y métricas detalladas publicadas.
- Estudio de reparación de tablas JSON en chino: permite analizar si corregir el primer token divergente reduce errores de parseo o de esquema en la generación completa de tablas, con 96 prompts de evaluación por familia.
- Evaluación de adaptadores PEFT sobre cabezas de salida: el caso documenta un flujo completo de entrenamiento en `lm_head`, expansión de B con ceros y verificación de recarga con Transformers 5.27.1 y PEFT 0.22.0.
- Análisis de regresiones por cambio de distribución: los diagnósticos en caché (caída de aciertos top-1 de 2.843 a 2.678 sobre 2.966 tokens de tabla) sirven para estudiar cómo una mejora en decisión binaria puede degradar la predicción token a token.
- Comparación de intensidades de adaptador: el barrido 0,25× frente a 1× permite estudiar el compromiso entre ganancia en objetos exactos (7/96 frente a 4/96) y truncamientos (0 frente a 7).
- Reproducción en hardware alternativo: el entrenamiento en MetaX C550 con runtime de proveedor sirve para validar portabilidad de flujos PEFT fuera de CUDA.
- Filtrado de errores históricos por familia: la tabla de errores históricos (177 pares de parseo y 588 de campo o esquema) permite priorizar qué tipos de fallo corrige el adaptador (105→177 y 48→331 victorias respectivamente).

## Benchmarks y rendimiento

Resultados de generación completa sobre 96 prompts (6 por cada una de 16 familias de validación, decodificación voraz, thinking off, máximo 256 tokens, sin gramática ni reparación):

| Configuracion | JSON valido / 96 | Objeto exacto / 96 | Truncados | Ganados / perdidos vs base |
|---|---:|---:|---:|---:|
| Base | 82 | 2 | 0 | 0 / 0 |
| Adaptador 0,25× | 92 | 7 | 0 | 6 / 1 |
| Adaptador 1× | 81 | 4 | 7 | 4 / 2 |

Resultados en los 765 pares de validación (comparación binaria del token elegido frente al rechazado):

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---:|---:|
| Token elegido estrictamente por delante | 153 | 508 |
| Empates (sin credito) | 9 | 6 |

Diagnóstico en 60 pares con estados en caché y 2.966 tokens de tabla con teacher forcing:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Victorias estrictas en dos vias | 6 | 35 |
| Aciertos top-1 en tokens de tabla | 2.843 | 2.678 |
| NLL media | 0,106 | 0,281 |
| Aciertos en 1.253 tokens aritmeticos | 1.048 | 1.069 |

Desglose por etiqueta de error histórico:

| Etiqueta | Pares | Victorias base | Victorias adaptador |
|---|---:|---:|---:|
| Parseo | 177 | 105 | 177 |
| Campo o esquema | 588 | 48 | 331 |

El autor indica que estos resultados son exploratorios, que la tasa de victoria del base está condicionada por la selección de pares fallidos y que no deben interpretarse como precisión poblacional. En los 60 IDs presentes en caché, la nueva ejecución dio 5 victorias base y 37 del adaptador (frente a 6 y 35 en caché); los 705 IDs restantes dieron 148 y 471.

## Requisitos de hardware

- El adaptador es un LoRA de rango 16 sobre `lm_head` con repo de 0,0 GB; el requisito real lo marca el modelo base Qwen4-35B-A3B en BF16.
- VRAM estimada para el base en BF16: no disponible en la información proporcionada; por el tamaño nominal de 35B en BF16 serían del orden de 70 GB, lo que excede GPUs de consumo.
- GPU utilizada en el entrenamiento y la generación: 1 × MetaX C550 de 64 GB con Torch 2.10.0+metax3.9.0.8.
- GPU de consumo: no disponible; el adaptador no reduce los requisitos de memoria del base, por lo que no cabe en consumer GPU en BF16 sin cuantización adicional no documentada.
- Despliegue: PEFT con Transformers (verificado con Transformers 5.27.1 y PEFT 0.22.0); el autor recomienda cargar el adaptador sobre el modelo original sin fusionar por defecto. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación se realizó con decodificación voraz y máximo 256 tokens nuevos, sin cifras de rendimiento.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. La única referencia interna es el propio modelo base Qwen/Qwen4-35B-A3B, frente al cual el adaptador mejora la decisión binaria (153→508 victorias en 765 pares) y los objetos JSON exactos (2/96→7/96 a 0,25×), pero empeora los aciertos top-1 en tokens de tabla (2.843→2.678) y aumenta la NLL (0,106→0,281).

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TableChoice-LoRA | LoRA sobre MoE | Base 35B-A3B; adaptador rango 16 en lm_head | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen4-35B-A3B (base) | MoE | 35B totales / 3B activos según nomenclatura | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Entrenamiento de preferencia de un solo paso: la pérdida solo mide la decisión en el primer token divergente y no garantiza que la respuesta completa sea correcta.
- El punto de divergencia a veces es solo una diferencia de puntuación o de serialización, no un error semántico.
- Regresión documentada en predicción token a token: los aciertos top-1 en tokens de tabla caen de 2.843 a 2.678 y la NLL sube de 0,106 a 0,281.
- Los pares se seleccionaron porque una respuesta archivada falló una comprobación, por lo que la tasa de victoria del base está condicionada por esa selección y no es una estimación de precisión poblacional.
- Diferencias no explicadas entre la evaluación con estados en caché y la ejecución completa: 6/35 frente a 5/37 en los mismos 60 IDs; el autor no ha aislado la causa y pide no sumar ambos resultados.
- El experimento no respalda generalización a otros dominios ni mejoras en razonamiento matemático.
- Solo se declara chino como idioma; no hay datos de otros idiomas.
- No se distribuyen pesos base; el adaptador requiere cargar Qwen/Qwen4-35B-A3B por separado.
- Los pesos son solo para investigación según el autor: requieren validación independiente antes de cualquier despliegue.
- El redondeo en FP32 de logits delta puede afectar a predicciones empatadas.
- Licencia Apache 2.0, sin restricciones comerciales adicionales documentadas, pero con la advertencia de uso solo investigador del autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/gong0907/Qwen4-35B-A3B-TableChoice-LoRA
- Dataset de pares: https://huggingface.co/datasets/gong0907/StructTrace-TableChoice
- Dataset de estados de entrenamiento: https://huggingface.co/datasets/gong0907/StructTrace-Qwen4-Training-States
- Modelo en ModelScope: https://modelscope.cn/models/gongfan990/Qwen4-35B-A3B-TableChoice-LoRA
- Código y experimento: https://github.com/VanGong1999/Qwen4-RepairLab/tree/main/studies/tablechoice
- Guía de reproducción: https://github.com/VanGong1999/Qwen4-RepairLab/blob/main/studies/tablechoice/REPRODUCE.md
