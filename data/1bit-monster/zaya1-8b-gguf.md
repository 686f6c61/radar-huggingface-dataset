# 1bit-MONSTER/ZAYA1-8B-GGUF

## Resumen

ZAYA1-8B-GGUF es la conversión a formato GGUF del modelo ZAYA1-8B desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER como parte de la vitrina de arquitecturas de su motor de inferencia (1bit engine). El modelo base cuenta con 8.840.233.464 parámetros (aproximadamente 8,84 mil millones) y combina mecanismos de atención con rutas recurrentes y expertos enrutados, lo que lo hace especialmente sensible a la cuantización. Esta conversión es la primera disponible en GGUF para ZAYA1, ya que el modelo no existía previamente en ese formato.

La relevancia de esta ficha radica en su enfoque metodológico: el autor no se limita a publicar cuantizaciones, sino que mide cada una contra la referencia F16 mediante divergencia KL y acuerdo top-1 sobre ventanas de wikitext-2, y establece un umbral de calidad del 95 % de acuerdo top-1 para considerar una cuantización publicable. Solo una variante, `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB), supera ese umbral con un 96,7 % de acuerdo top-1 y una KLD de 0,0075 frente a BF16, mientras que el resto de cuantizaciones publicadas quedan por debajo y se mantienen solo por compatibilidad.

El repositorio ocupa 139,7 GB e incluye 18 archivos GGUF, desde F16 completo (17,74 GB) hasta IQ3_XXS (3,66 GB), además de documentar explícitamente las cuantizaciones descartadas (Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M) por fallar la prueba de respuesta conocida. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con expertos enrutados y ruta de atención recurrente (según notas del autor; detalles completos no disponibles) |
| Parámetros totales | 8.840.233.464 (8,84 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, ZQ8L0b, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_1, Q4_K_M, Q4_K_S, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18 archivos); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base ZAYA1-8B de Zyphra emplea una arquitectura que el autor de la conversión describe como especialmente sensible a la cuantización debido a dos componentes: expertos enrutados (*routed experts*) y una ruta de atención recurrente. Esta combinación se aleja del transformer denso convencional y explica que las cuantizaciones agresivas degraden el rendimiento de forma no lineal: mientras Q8_0 retiene un 91,6 % de acuerdo top-1, Q4_K_M cae al 69,3 % y las variantes IQ2 llegan a valores cercanos al 0 % de acuerdo. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La conversión a GGUF se realizó desde cero mediante un `zaya.py` propio integrado en el fork de llama.cpp del motor 1bit, con un pin de compilación concreto (`7c4f4885`). Las cuantizaciones se generaron con una matriz de importancia (*imatrix*) calibrada con texto disjunto del conjunto de evaluación, y cada archivo se validó con una prueba de respuesta conocida (la capital de Francia) antes de publicarse. La validación frente al modelo original en transformers en FP32 sobre CPU mostró un acuerdo top-1 de 95/96 posiciones para F16, superior al 91/96 que alcanza el propio checkpoint BF16 de Hugging Face frente a FP32.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y `endpoints_compatible`, lo que indica soporte para despliegue en endpoints compatibles con la API de Hugging Face.
- Razonamiento y generación de código: el autor verifica la tokenización con pasajes de wikitext, código y texto de escritura mixta, lo que sugiere cobertura de estos dominios, aunque no se detallan evaluaciones específicas.
- Soporte multilingüe: no disponible; la model card no especifica idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo con la variante ZQ8L0b: con 10,90 GiB, esta cuantización cabe en GPUs con 12-16 GB de VRAM y mantiene un 96,7 % de acuerdo top-1 frente a BF16, lo que la hace adecuada para asistentes conversacionales locales donde la fidelidad respecto al modelo original es crítica.
- Inferencia en CPU con llama.cpp: el autor reporta velocidades de 553 tok/s en prefill y 46,9 tok/s en decodificación sobre HRX GPU, y validaciones en CPU con el binario estándar de llama.cpp, lo que permite ejecutar el modelo en servidores sin GPU dedicada usando la variante Q8_0 (9,49 GB) como compromiso calidad/tamaño.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KLD y acuerdo top-1 para 18 variantes, lo que lo convierte en un recurso para investigadores que estudien el impacto de la cuantización en arquitecturas híbridas con expertos enrutados y atención recurrente.
- Integración en pipelines de CI/CD para validación de modelos: la metodología del autor (prueba de respuesta conocida, KLD contra referencia, umbral del 95 % top-1) es replicable como test automatizado de aceptación de cuantizaciones en producción.
- Prototipado rápido de aplicaciones conversacionales: al estar etiquetado como `endpoints_compatible`, puede desplegarse tras un endpoint compatible con la API de Hugging Face para pruebas de concepto sin necesidad de infraestructura propia.
- Investigación sobre sensibilidad a la cuantización: la tabla comparativa de 18 cuantizaciones con sus métricas permite estudiar qué rangos de bits preservan el comportamiento del modelo y dónde aparecen fallos (las variantes IQ2 e IQ1 muestran colapso total con acuerdos top-1 entre 0,0 % y 0,3 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas de calidad de cuantización y velocidad de inferencia:

| Archivo | Tamaño (GB) | KLD media vs F16 | Acuerdo top-1 | Velocidad HRX pp512 / tg128 (tok/s) |
|---|---|---|---|---|
| ZAYA1-8B-ZQ8L0b.gguf | 10,90 | 0,0075 vs BF16 | 96,7 % | 553 / 46,9 |
| zaya1-8b-f16.gguf | 17,74 | 0 (referencia) | 100 % | 1.439 / 47 |
| zaya1-8b-Q8_0.gguf | 9,49 | 0,0320 | 91,6 % | 6.273 / 87 |
| zaya1-8b-Q6_K.gguf | 7,35 | 0,1089 | 85,1 % | 5.376 / 97 |
| zaya1-8b-Q5_K_M.gguf | 6,43 | 0,2186 | 79,2 % | 5.908 / 92 |
| zaya1-8b-Q4_K_M.gguf | 5,57 | 0,5722 | 69,3 % | 5.975 / 134 |
| zaya1-8b-Q3_K_M.gguf | 4,51 | 0,9299 | 60,7 % | 4.682 / 98 |
| zaya1-8b-IQ3_XXS.gguf | 3,66 | 1,9008 | 45,1 % | 1.203 / 61 |

Las cuantizaciones Q2_K, IQ2_M, IQ2_S, IQ2_XXS e IQ1_M no se publicaron porque fallaron la prueba de respuesta conocida, con acuerdos top-1 entre 0,0 % y 38,6 % y KLD entre 2,74 y 13,85.

## Requisitos de hardware

- VRAM estimada: ZQ8L0b requiere aproximadamente 10,90 GiB; Q8_0 unos 9,49 GB; Q6_K unos 7,35 GB; Q4_K_M unos 5,57 GB; las variantes IQ3 rondan los 3,66-4,84 GB.
- GPU recomendadas: el autor reporta pruebas en HRX GPU (plataforma Strix Halo) con velocidades de 46,9 tok/s en decodificación para ZQ8L0b. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, la mayoría de variantes caben en GPUs con 8-16 GB de VRAM; ZQ8L0b y F16 requieren 12-24 GB respectivamente.
- Opciones de despliegue: llama.cpp (fork del motor 1bit con el pin `7c4f4885`), endpoints compatibles con la API de Hugging Face. No se confirma compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 46,9 tok/s de decodificación y 553 tok/s de prefill para ZQ8L0b en HRX GPU; Q4_K_M alcanza 134 tok/s de decodificación en la misma plataforma; la validación en CPU se realizó con llama.cpp estándar, reportando 96,25 % de acuerdo top-1 en CPU para ZQ8L0b.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| ZAYA1-8B (este, vía 1bit-MONSTER) | 8,84 mil millones | no disponible | Apache 2.0 | Sí, 18 variantes | Primera conversión GGUF de ZAYA1; metodología de validación explícita |
| Zyphra/ZAYA1-8B (original) | 8,84 mil millones | no disponible | Apache 2.0 | No (safetensors/BF16) | Modelo base de referencia; sin cuantizaciones oficiales |
| Alternativas de ~8B en GGUF | no disponible | no disponible | varía | sí | No se dispone de datos comparativos de rendimiento en la información proporcionada |

No se dispone de información suficiente para comparar el rendimiento de ZAYA1-8B con modelos de tamaño similar en benchmarks estándar.

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantización: solo ZQ8L0b supera el umbral del 95 % de acuerdo top-1; el resto de variantes publicadas queda por debajo, y las de 4 bits o menos pierden entre un 30 % y un 55 % de acuerdo top-1, lo que las hace inadecuadas para producción sin validación específica.
- Las cuantizaciones de 2 bits e inferiores no se publicaron por colapso del modelo (acuerdo top-1 cercano a 0 %), lo que indica que no es viable comprimir por debajo de ~3,6 GB sin degradación severa.
- Riesgo de alucinación: no evaluado en la información disponible; la prueba de respuesta conocida (capital de Francia) es un test mínimo que no cubre alucinaciones en dominios abiertos.
- Idiomas soportados no especificados: no hay garantía de rendimiento multilingüe más allá de lo que el modelo base ofrezca.
- Compatibilidad de despliegue limitada: la conversión se validó con el fork de llama.cpp del motor 1bit en un pin concreto; no se confirma funcionamiento en otras implementaciones (vLLM, TGI, Ollama).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la fidelidad de las cuantizaciones no recomendadas.
- El repositorio ocupa 139,7 GB, lo que puede ser problemático para descargas parciales; se recomienda descargar solo el archivo ZQ8L0b.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Issue de revisión de calidad: https://github.com/1bit-MONSTER/engine/issues/3660
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
