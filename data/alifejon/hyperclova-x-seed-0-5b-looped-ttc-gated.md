# alifejon/HyperCLOVA-X-SEED-0.5B-Looped-TTC-Gated

## Resumen

HyperCLOVA X SEED 0.5B Looped-TTC-Gated es una modificación experimental del modelo naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B, un transformer Llama de 24 capas y 566,3M de parámetros desarrollado por Naver. La modificación, publicada por el usuario alifejon, reestructura el modelo en una arquitectura de profundidad recurrente tipo Prelude-Core-Coda: las 10 primeras capas y las 10 últimas permanecen congeladas, mientras que 4 capas centrales se ejecutan de forma repetida (k veces) con compuertas de inyección residual entrenables.

El objetivo es explorar el test-time compute mediante repetición de capas en lugar de aumentar el número de parámetros. Con k=1 el modelo es matemáticamente idéntico al original; con k=2 y k=3 se obtienen 28 y 32 capas efectivas respectivamente, aplicando refinamiento recurrente con compuertas. Solo se añaden 9,86M de parámetros entrenables (+1,71% sobre el total), lo que sitúa el modelo en 576,19M de parámetros.

Es relevante como prueba de concepto de arquitecturas looped/recursive sobre modelos pequeños ya entrenados, con resultados medidos en perplejidad y benchmarks de sentido común en coreano e inglés. Está orientado a Apple Silicon mediante la librería MLX y su licencia deriva de la de HyperCLOVA X SEED.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama con profundidad recurrente (Prelude-Core-Coda), 4 capas centrales compartidas ejecutadas k veces |
| Parametros totales | 576.191.488 (566,3M base + 9,86M entrenables, +1,71%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16, ~1.099 MB) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | hyperclovax-seed (other), derivada de HyperCLOVA X SEED |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo parte del transformer Llama estándar de 24 capas del HyperCLOVAX-SEED-Text-Instruct-0.5B y lo reorganiza en tres bloques. El Prelude (capas L0-L9) y la Coda (capas L14-L23) se mantienen congelados. El Core (capas L10-L13) se comparte y se ejecuta k veces, con inyección de entrada antes del Core y actualización residual con compuertas canal a canal: h_in = h + tanh(β_t)·h_prelude y h_next = h + tanh(α_t)·(Core_t(h_in) − h). Los parámetros extra son compuertas residuales y de inyección, RMSNorms adicionales para los bucles extra y adaptadores LoRA de rango 32 para los bucles adicionales.

El uptraining se realizó sobre 0,72M de tokens disjuntos en coreano e inglés, con 350 pasos y unos 9,3 minutos en una Apple M2 Max. La inicialización de las compuertas cerca de la identidad (α = 0,05) evitó el colapso observado con el bucle ingenuo, que provocaba crecimiento lineal de la norma de los estados ocultos (9,2 → 14,4) y aumento de perplejidad (7,00 → 11,74). Los bucles extra se entrenaron con entropía cruzada de etiquetas duras, sin anclaje KL al profesor instruido, lo que explica el desplazamiento de calibración en clasificación binaria. Con num_loops=1 en inferencia el modelo revierte sin pérdida al original de 24 capas.

## Capacidades

- Generación de texto conversacional en coreano e inglés, heredada del modelo base instruido.
- Razonamiento de sentido común y causal en coreano (KoBEST COPA, HellaSwag, SentiNeg).
- Modelado de lenguaje con perplejidad mejorada en coreano y en inglés.
- Escalado de cómputo en tiempo de inferencia mediante el parámetro num_loops (k=1, 2, 3), que ajusta la profundidad efectiva entre 24, 28 y 32 capas.
- Retroceso sin pérdida al modelo original de 24 capas con num_loops=1.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre profundidad recurrente: permite comparar directamente un transformer estándar de 24 capas con variantes de 28 y 32 capas efectivas sobre los mismos pesos, aislando el efecto del test-time compute.
- Experimentación en Apple Silicon: el modelo está empaquetado para MLX y se ejecuta en un M2 Max, lo que facilita prototipado local sin GPU dedicada.
- Modelado de lenguaje en coreano: la reducción de perplejidad en Ko-Wiki (6,98 → 4,31 con k=3) lo hace útil como base para tareas de generación y evaluación lingüística en ese idioma.
- Evaluación de calibración y clasificación binaria: sirve para estudiar cómo el entrenamiento sin anclaje KL afecta a tareas como BoolQ, con la caída documentada de 64,4% a 50,4%.
- Docencia y divulgación: ejemplo reproducible de conversión de un transformer preentrenado a arquitectura looped con compuertas, con código e informe de ablaciones públicos.
- Pruebas de eficiencia de decodificación: comparar throughput en M2 Max entre k=1 (139,0 tok/s), k=2 (149,3 tok/s) y k=3 (127,6 tok/s) para estudiar el equilibrio entre profundidad y velocidad.

## Benchmarks y rendimiento

| Modelo / profundidad | Params | Profundidad efectiva | Ko-Wiki PPL | WikiText-2 PPL | KMMLU (5-sh) | KoBEST COPA | KoBEST HellaSwag | KoBEST SentiNeg | KoBEST media (5 tareas) | HAE-RAE 1.1 | ARC-Easy | Decodificación (tok/s, M2 Max) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Standard-24L (k=1, original) | 566,3M | 24L | 6,98 | 59,4 | 30,1% | 68,4% | 50,8% | 97,2% | 66,6% | 56,7% | 64,5% | 139,0 |
| Looped-TTC-Gated (k=2) | 576,2M | 28L | 4,46 | 41,7 | 27,0% | 69,6% | 54,0% | 97,6% | 65,0% | 53,5% | 60,2% | 149,3 |
| Looped-TTC-Gated (k=3) | 576,2M | 32L | 4,31 | 40,4 | 30,1% | 69,6% | 53,2% | 97,6% | 64,6% | 54,5% | 61,0% | 127,6 |

Las evaluaciones se realizaron sobre conjuntos retenidos disjuntos de los datos de uptraining: 3.050 preguntas de opción múltiple, 65.536 tokens de perplejidad y mediciones de throughput en M2 Max. La media agregada de 4 benchmarks cae de 54,5% a 52,5% con k=3 por el efecto en BoolQ.

## Requisitos de hardware

- VRAM estimada: el modelo en bfloat16 ocupa aproximadamente 1.099 MB, por lo que cabe en cualquier GPU consumer con más de 2 GB de memoria; en cuantizaciones de 4 bits ocuparía del orden de 300-400 MB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: el autor lo valida en Apple Silicon (M2 Max) mediante MLX; por tamaño, también es viable en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque no se han publicado pruebas en estas.
- Cabe en GPU consumer sin problema por su tamaño reducido.
- Opciones de despliegue: MLX y mlx-lm son las vías documentadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura looped requeriría adaptaciones en esos motores.
- Latencia y throughput: 139,0 tok/s (k=1), 149,3 tok/s (k=2) y 127,6 tok/s (k=3) en decodificación sobre M2 Max.

## Comparativa con modelos similares

| Modelo | Params | Profundidad efectiva | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| HyperCLOVA X SEED 0.5B Looped-TTC-Gated (k=3) | 576,2M | 32L | No disponible | hyperclovax-seed | Hugging Face, MLX |
| HyperCLOVAX-SEED-Text-Instruct-0.5B (original) | 566,3M | 24L | No disponible | hyperclovax-seed | Hugging Face |
| Modelos looped/recursive de propósito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con su modelo base, del que hereda pesos y tokenizador; la modificación añade profundidad efectiva a cambio de un 1,71% más de parámetros y de una ligera pérdida de calibración en clasificación binaria. No se dispone de datos de otros modelos looped comparables en la información proporcionada.

## Limitaciones y advertencias

- El uptraining usó solo 0,72M de tokens y 350 pasos, por lo que las mejoras pueden no generalizar fuera de los dominios evaluados.
- El entrenamiento de los bucles extra con entropía cruzada de etiquetas duras, sin anclaje KL al profesor instruido, degrada la calibración en clasificación binaria (BoolQ de 64,4% a 50,4%).
- La media agregada de benchmarks cae con k=3 (54,5% a 52,5%), así que el aumento de profundidad no mejora todas las tareas.
- Solo se documentan coreano e inglés; no hay evidencia de comportamiento en otros idiomas.
- La longitud de contexto no está especificada en la model card.
- La licencia hyperclovax-seed impone condiciones derivadas de HyperCLOVA X SEED; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El despliegue está limitado a MLX en Apple Silicon según la documentación; la integración en otros motores de inferencia requeriría trabajo adicional.
- Riesgo de alucinación inherente a un modelo de 0,5B; no se han publicado evaluaciones de veracidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alifejon/HyperCLOVA-X-SEED-0.5B-Looped-TTC-Gated
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B
- Código, hipótesis (H1-H9) e informe de ablaciones: https://github.com/alifejon/looped-transformer
