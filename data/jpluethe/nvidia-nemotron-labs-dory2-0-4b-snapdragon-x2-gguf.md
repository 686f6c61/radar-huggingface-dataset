# Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B Snapdragon X2 GGUF es una cuantización en formato GGUF del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicada por el usuario Jpluethe y optimizada específicamente para ejecutarse en los procesadores Snapdragon X2 de Qualcomm (arquitectura ARM64 con Hexagon v81). El modelo base es un transformer recurrente desarrollado por NVIDIA que repite un bloque de 24 capas compartidas hasta cuatro veces, lo que permite incrementar la profundidad efectiva de cómputo sin aumentar el número de pesos. El total de parámetros en los metadatos del Hub asciende a 4.116.202.816.

La relevancia de esta publicación radica en que demuestra la viabilidad de ejecutar un modelo de 4.000 millones de parámetros en un SoC ARM de consumo mediante un runtime personalizado que aprovecha los aceleradores HMX y HVX del Hexagon NPU (CDSP). El repositorio incluye tres variantes GGUF (Select Q5/Q6, Compact Q4_0 y Q8 Head), una matriz de importancia calibrada con conciencia de bucles (loop-aware imatrix), scripts de cuantización y un runtime Linux ARM64 con soporte de offload al DSP.

La ficha describe la publicación de Jpluethe y no el modelo oficial de NVIDIA; las variantes GGUF son experimentales y el autor advierte de que la precisión en contexto largo y la velocidad sostenida no han sido verificadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas compartidas recurrentes (24 capas compartidas, hasta 4 bucles); estado recurrente 64 × 32 |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | No aplica (no es MoE); 24 capas compartidas ejecutadas hasta 4 veces |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF mixto Select Q5/Q6 (con cabeza Q8_0), Compact Q4_0 (2.452.681.632 bytes), Q8 Head (2.654.008.032 bytes) |
| Idiomas soportados | Inglés (`language: en` en la model card) |
| Licencia | OpenMDW-1.1 (`other` en el Hub, enlace en la model card) |
| Formato de pesos | GGUF (para llama.cpp); el modelo base está en BF16 (`safetensors`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia NVIDIA Nemotron Labs Dory 2.0 y emplea una arquitectura Transformer con **capas compartidas recurrentes**: un bloque de 24 capas se aplica de forma iterativa hasta cuatro veces durante la inferencia, lo que incrementa la profundidad efectiva sin replicar pesos. El estado recurrente tiene dimensiones 64 × 32 según el diagrama de la model card. Para la variante Snapdragon, el autor precomputa las proyecciones aprendidas de cada bucle, lo que constituye la mayor parte de la ganancia en la fase de decodificación.

No hay información disponible en la model card sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineación del modelo base. Tampoco se documentan innovaciones de entrenamiento específicas más allá de la arquitectura de capas compartidas. La cuantización se realizó con una matriz de importancia calibrada específicamente para los bucles (`dory-x2-imatrix-v06`), que utiliza 2.432 tokens por presupuesto de bucle y cubre 308 grupos.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento iterativo gracias a la arquitectura de bucles: el modelo obtiene mejores resultados en los tests del autor con 2, 3 y 4 bucles que con 1.
- Resolución de preguntas cortas de razonamiento y código: en las pruebas del autor, las variantes pasan de 11/12 a 1 bucle a 12/12 a partir de 2 bucles.
- Ejecución en CPU ARM64 y offload al Hexagon NPU (CDSP) de Snapdragon X2 mediante HMX (procesamiento de prompt) y HVX (generación de tokens).
- Compatibilidad con llama.cpp y con el runtime de inferencia `dory` incluido en el repositorio de GitHub del autor.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistentes conversacionales locales en portátiles con Snapdragon X2: el modelo puede mantener diálogos multi-turno completamente en el dispositivo sin conexión a la nube, aprovechando el offload al CDSP para reducir el consumo energético y la latencia percibida.
- Prototipado de razonamiento iterativo en CPU: los distintos presupuestos de bucles (1 a 4) permiten explorar el compromiso entre calidad y velocidad en un mismo binario, útil para estudios de decodificación iterativa en entornos con recursos limitados.
- Evaluación de técnicas de cuantización consciente de bucles: la imatrix calibrada y las recetas publicadas sirven como referencia para otros investigadores que quieran cuantizar modelos con capas compartidas sin degradar la precisión en los bucles superiores.
- Inferencia en el borde con ARM64 Linux: el runtime empaquetado (`scripts/install-preview.sh`) permite desplegar el modelo en equipos ARM64 con Hexagon v81 sin GPU dedicada, por ejemplo en entornos de desarrollo móvil o embebido.
- Preguntas y respuestas de dominio general en inglés: con 4B de parámetros y cuantización Q5/Q6 (~2,5 GB), el modelo es viable para tareas de QA breve y generación de texto en dispositivos de gama alta con poca memoria disponible.
- Investigación sobre aceleradores NPU en SoC ARM: los tests de operadores publicados (error absoluto máximo de 0,00120448 en el estado recurrente frente a doble precisión) sirven como referencia de precisión numérica para desarrolladores de kernels HMX/HVX.
- Pruebas de regresión de runtimes llama.cpp en ARM: el repositorio incluye configuraciones de reproducibilidad, tests de FastRPC y comparativas de CPU frente a BF16, útiles para validar portes de inferencia en ARM64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos provienen de las mediciones internas del autor en Snapdragon X2:

| Bucles | Control tokens/s | Preview tokens/s |
|---:|---:|---:|
| 1 | 27,41 | 29,23 |
| 2 | 20,86 | 22,75 |
| 3 | 16,14 | 18,11 |
| 4 | 13,19 | 14,80 |

Con 4 bucles, la generación en el preview mejoró un 12,2 % y el tiempo mediano de petición pasó de 1.003 ms a 887 ms (32 tokens de entrada, 8 tokens generados, un calentamiento y dos ensayos). Los ocho IDs de tokens generados coincidieron con el control en cada profundidad. En 12 preguntas cortas de 4 bucles, el modelo pasó 12/12. En tests separados de operadores, HMX alcanzó un error absoluto máximo de 0,00120448 en el estado recurrente frente a referencia en doble precisión, por encima de la tolerancia original de 0,0001.

## Requisitos de hardware

- **VRAM/RAM**: las variantes GGUF ocupan entre 2,45 GB (Compact Q4_0) y ~2,5 GB (Select Q5/Q6); el modelo base BF16 ocupa 8,24 GB.
- **GPU/SoC**: el runtime está diseñado para Snapdragon X2 con Hexagon v81 y acceso a CDSP; el offload al NPU requirió 53/53 capas activas en las pruebas del autor. Compatible también con ejecución en CPU ARM64 y con llama.cpp en x86/ARM.
- **GPU de consumo**: no se documentan pruebas en RTX 4090, A100, H100 ni otras GPU; la model card solo reporta mediciones en Snapdragon X2.
- **Opciones de despliegue**: llama.cpp (archivos GGUF), runtime `dory` propio del repositorio de GitHub (`./dory --x2-preview 4`), `scripts/install-preview.sh` para Linux ARM64, y la v0.6 preview descargable desde las releases del repositorio.
- **Rendimiento y latencia**: entre 13,19 y 29,23 tokens/s en Snapdragon X2 según el número de bucles; tiempo mediano de petición de 887 ms en el preview v0.5 con 4 bucles y 8 tokens generados. La velocidad sostenida y la precisión en contexto largo no han sido verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B Snapdragon X2 GGUF (este) | 4.116.202.816 | No disponible | OpenMDW-1.1 | Hugging Face, GitHub | Variante GGUF experimental para Snapdragon X2; 13–29 tok/s en el SoC |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (base) | 4.116.202.816 | No disponible | OpenMDW-1.1 | Hugging Face | Pesos BF16 originales (8,24 GB); sin pruebas de rendimiento en la información disponible |
| Dory 2.0 4B X2 Compact v0.3 (misma publicación) | 4.116.202.816 | No disponible | OpenMDW-1.1 | Hugging Face | Q4_0 en la cabeza de salida (2,45 GB); mismo rendimiento en tests cortos (12/12 a 2+ bucles) |
| Dory 2.0 4B X2 Q8 Head v0.3 (misma publicación) | 4.116.202.816 | No disponible | OpenMDW-1.1 | Hugging Face | Cabeza Q8_0 restaurada (2,65 GB); mismos resultados que Compact en los tests cortos |

No hay datos disponibles de modelos de terceros comparables (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas de razonamiento del autor usan 12 preguntas cortas y repetidas; el propio autor advierte de que "no establecen una mejora en razonamiento".
- La precisión en contexto largo y la velocidad sostenida no han sido verificadas.
- Los tests de operadores HMX muestran un error absoluto máximo de 0,00120448, por encima de la tolerancia de 0,0001, y el cálculo experimental de decaimiento FP32 aún superaba la tolerancia de HVX.
- La fiabilidad de FastRPC está bajo investigación: existen problemas de agotamiento persistente de sesiones y el host protegido es opt-in.
- El modelo está etiquetado solo en inglés; el rendimiento multilingüe no está documentado.
- La licencia OpenMDW-1.1 (`other`) debe revisarse antes de uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/ y no aclara restricciones específicas de despliegue.
- El repositorio tiene 12,9 GB pese a que cada GGUF individual ocupa ~2,5 GB, debido a que contiene varias variantes e imatrix de calibración.
- El modelo es una publicación de terceros (Jpluethe), no oficial de NVIDIA; solo consta el modelo base como referencia.
- Riesgo de alucinación inherente a un modelo de 4B: no se documentan mitigaciones ni evaluaciones de seguridad.
- La ejecución del preview requiere compilación o instalación del runtime específico desde el checkout de GitHub; el instalador estándar no compila ese runtime.

## Enlaces

- [Hugging Face: Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF](https://huggingface.co/Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF)
- [Modelo base: nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [Repositorio GitHub del runtime y resultados](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0)
- [Resultados v05 (benchmarks, tests de operadores, profiling)](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/tree/main/results/v05)
- [Resultados v06 (imatrix y calibración)](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/tree/main/results/v06)
- [Receta de calibración](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/blob/main/results/v06/CALIBRATION.md)
- [Resultados v07](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/tree/main/results/v07)
- [Resultados v08 (FastRPC)](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/tree/main/results/v08)
- [Release v0.6-preview](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/releases/tag/v0.6-preview)
- [Instrucciones de reproducción en Snapdragon X2](https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0/tree/main/results/v05#reproduction-on-this-x2)
- [Matriz de importancia loop-aware (ZIP)](https://huggingface.co/Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF/resolve/main/calibration/dory-x2-imatrix-v06.zip)
- [Pesos Select Q5/Q6 v0.2](https://huggingface.co/Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF/resolve/main/Dory2.0-4B-X2-Select-Q5-Q6-v0.2.gguf)
