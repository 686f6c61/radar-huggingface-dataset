# llaa33219/CWEM-KAN-LM-10.8M-ko-base

## Resumen

CWEM-KAN-LM-10.8M-ko-base es un modelo de lenguaje a nivel de byte en coreano, desarrollado por el autor independiente llaa33219 dentro de la serie CWEM-KAN-LM. Con 10.767.104 parámetros, emplea una arquitectura poco convencional: un backbone V7 CWEM-KAN (Kolmogorov-Arnold Network con base de wavelets de Chebyshev) envuelto en un arnés tipo TinyStories, con mezcladores FIR causales y sin tokenizador. El vocabulario son los 256 bytes UTF-8 crudos y el modelo predice el siguiente byte, lo que elimina por completo BPE y las reglas de merge.

El modelo se ha preentrenado desde inicialización aleatoria sobre texto web coreano de FineWeb-2 (config `kor_Hang`) y posteriormente se ha continuado entrenando con un presupuesto de expansión 4x desde su propio checkpoint. Es un modelo base, sin ajuste conversacional, pensado como pieza de investigación sobre alternativas a los transformers densos clásicos y sobre modelado a nivel de byte en lenguas con escrituras multibyte como el hangul.

Su relevancia es fundamentalmente metodológica: demuestra que una KAN con funciones base compactas y deformación aprendida de la rejilla puede modelar texto coreano byte a byte con una perplejidad de validación de 6,033, manteniendo la cohesión silábica del hangul sin tokenizador. No es un modelo para producción conversacional, sino una pieza de la cuadrícula de ablación de 30 modelos (5 tamaños x 3 recetas x 2 idiomas) publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN: red Kolmogorov-Arnold con base de wavelets de Chebyshev, backbone V7 con mezcladores FIR causales depthwise y cabecera de salida atada |
| Parametros totales | 10.767.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 bytes UTF-8 crudos, sin tokenizador; EOS = byte 0 (NUL) |
| Dimensiones internas | d_model = 512, hidden_dim = 1024, degree = 3, levels = 2 (N = 4 soportes) |
| Precisión de entrenamiento | fp32 (TF32 desactivado) |

## Arquitectura y entrenamiento

La arquitectura combina dos piezas. Por un lado, un arnés tipo TinyStories: embedding de bytes (vocab 256) más embeddings posicionales aprendidos, dos mezcladores FIR causales depthwise con LayerNorm y conexión residual, un LayerNorm final y una cabecera de salida atada al embedding de entrada. Por otro, el backbone V7 CWEM-KAN, que sustituye al bloque FFN convencional: cada arista de la KAN despliega una función universal en una base de wavelets compactas de Chebyshev, y la capa se evalúa como `Y = Psi @ W` (valores de base por coeficientes aprendidos). Los soportes son `N = 2^levels` y la base es exactamente cero fuera de su soporte; la recurrencia de Chebyshev se calcula de forma estable (`T_0 = 1`, `T_1 = z`, `T_m = 2z·T_(m-1) - T_(m-2)`). La innovación clave es el *grid warp* aprendido: para cada característica de entrada, `N - 1` logits definen mediante softmax las anchuras de los límites de soporte, de modo que el modelo aprende no solo los coeficientes sino también dónde mirar. La continuidad C0 en las fronteras de soporte está garantizada por construcción.

El entrenamiento parte de inicialización aleatoria sobre FineWeb-2 `kor_Hang` (subconjunto en streaming de 100 MB, 29.997 documentos, 102.760.448 bytes de entrenamiento y 2.097.152 de validación). Se ejecutaron 70.240 pasos con AdamW (lr 3e-3, weight decay 0.01, batch 16 x contexto 256, semilla 0), procesando 287.703.040 bytes (unas 2,7 épocas del subconjunto) en 9.850,1 s (aproximadamente 2 h 44 min) sobre una NVIDIA GeForce RTX 5060 Ti, con 0,03 ms por paso en mediana gracias a un grafo CUDA estático con reejecución y AdamW fusionado capturable. Después se realizó una continuación desde el propio checkpoint con presupuesto de expansión 4x; los pesos publicados son los del mejor run de expansión. No se documenta RLHF, DPO ni ajuste por preferencias: es un modelo estrictamente base.

## Capacidades

- Generación de texto a nivel de byte en coreano, sin tokenizador ni reglas de merge.
- Modelado de lenguaje autoregresivo puro: predice el siguiente byte UTF-8.
- Cohesión silábica del hangul: en las muestras publicadas mantiene la composición de jamo (inicial, medial, final) sin errores de combinación en generaciones de hasta 280 bytes.
- Coherencia morfológica parcial: reproduce terminaciones verbales y conectores coreanos (`~한다`, `~했다`, `~지만`, `~으며`, `~에서는`) en posiciones gramaticalmente plausibles.
- Reproducción de vocabulario y expresiones típicas de texto web (por ejemplo, "무료 WiFi").
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta visión, audio ni modo de pensamiento.
- No soporta plantilla de chat nativa en esta variante base; la model card describe un formato de etiquetas de rol simple (`User: ...\nAssistant: ...\n`) usado en las variantes chat, pero no en este checkpoint.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: el modelo sirve como punto de comparación controlado dentro de la cuadrícula de 30 modelos del autor (5 tamaños x 3 recetas x 2 idiomas) para estudiar el comportamiento de KAN con base de Chebyshev frente a MLP en modelado de lenguaje.
- Estudio de modelado a nivel de byte en escrituras multibyte: permite analizar cómo un modelo sin tokenizador aprende la composición de jamo del hangul (3 bytes por sílaba) y qué errores comete, algo difícil de aislar con modelos BPE.
- Experimentos de deformación aprendida de rejilla (grid warp): el modelo es un banco de pruebas para investigar si el aprendizaje de los límites de soporte mejora la representación frente a rejillas fijas.
- Generación de texto coreano de dominio web a pequeña escala: útil para prototipar continuaciones de texto corto (hasta 256 bytes de contexto) en tareas de baja exigencia donde el coste computacional es crítico.
- Enseñanza y divulgación: por su tamaño (10,8 M de parámetros) y su entrenamiento reproducible en una sola GPU de consumo, sirve para ilustrar el pipeline completo de un LM desde cero, incluyendo streaming de datos, grafo CUDA estático y evaluación por perplejidad.
- Ablaciones de recetas de entrenamiento: al compartir arnés y receta con las variantes `scratch` y `chat`, permite aislar el efecto del preentrenamiento base frente al ajuste conversacional en un mismo esqueleto arquitectónico.
- Reproducción de bajo coste en hardware de consumo: el checkpoint entero cabe en cualquier GPU moderna con varios GB de VRAM, lo que facilita replicar experimentos sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son la perplejidad de validación a nivel de byte sobre FineWeb-2, sin verificación independiente (`verified: false`).

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Perplejidad de validación (byte-level) | 6,033 | HuggingFaceFW/fineweb-2 | Mejor checkpoint del run de expansión; pérdida final 6,108 |
| Perplejidad de validación (byte-level, mejor) | 6,033 | FineWeb-2 `kor_Hang` | Equivale a loss 1,797 |
| Perplejidad de validación (byte-level, final) | 6,108 | FineWeb-2 `kor_Hang` | Último paso registrado (70.240) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, KLUE, etc.) en la información disponible. La model card advierte explícitamente de que la perplejidad a nivel de byte no es comparable con perplejidad a nivel de token, y de que las tres recetas (base, scratch, chat) se validan sobre flujos de datos distintos, por lo que tampoco son comparables entre sí.

## Requisitos de hardware

- VRAM para inferencia: con 10,77 M de parámetros en fp32, el checkpoint ocupa aproximadamente 43 MB; la inferencia completa cabe holgadamente en menos de 1 GB de VRAM incluyendo activaciones para contexto 256.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó en una NVIDIA GeForce RTX 5060 Ti. Para inferencia basta una GTX 1650, RTX 3050 o superior; también es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos diez años, e incluso en iGPU y en CPU.
- Opciones de despliegue: al publicarse solo en safetensors y no documentarse variantes GGUF, la vía natural es cargar los pesos con la librería `safetensors` y ejecutar el código del repositorio del autor (https://github.com/llaa33219/cwem-kan). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura KAN personalizada probablemente requiere implementación propia.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta 0,03 ms por paso de entrenamiento en mediana con grafo CUDA estático, lo que da una idea del orden de magnitud, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| CWEM-KAN-LM-10.8M-ko-base | 10,77 M | 256 bytes | KAN Chebyshev + FIR causal, byte-level | Apache 2.0 | Perplejidad byte-level 6,033 en FineWeb-2 ko |
| CWEM-KAN-LM-1.11M-ko-base (mismo autor) | 1,11 M | 256 bytes | Idéntica, menor tamaño | Apache 2.0 | Perplejidad byte-level 4,78 en la misma validación |
| CWEM-KAN-LM-100k-ko-base (mismo autor) | 100.048 | 256 bytes | Idéntica, menor tamaño | Apache 2.0 | Perplejidad byte-level 5,47 |
| CWEM-KAN-LM-10.8M-ko-chat (mismo autor) | 10,77 M | 256 bytes | Idéntica, ajustada a chat | Apache 2.0 | Perplejidad 2,69 sobre validación de chat (no comparable con la base) |

No se dispone de datos de benchmarks frente a modelos de otras familias (por ejemplo, GPT-2 small, TinyLlama o modelos coreanos de tamaño comparable) en la información proporcionada. La comparación más informativa es interna a la serie: dentro de la misma validación base de FineWeb-2 coreano, el modelo de 1,11 M obtiene mejor perplejidad (4,78) que el de 10,8 M (6,03), lo que sugiere que el aumento de tamaño no se traduce en mejor modelado con este presupuesto de datos.

## Limitaciones y advertencias

- Modelo base sin ajuste conversacional: no sigue instrucciones ni mantiene diálogos; las variantes `chat` de la serie son las adecuadas para eso.
- Contexto muy corto: 256 bytes, insuficiente para documentos, conversaciones multi-turno o código.
- Perplejidad a nivel de byte no comparable con la de modelos basados en token; no debe usarse para comparaciones cruzadas con modelos BPE.
- Calidad limitada por tamaño y datos: el autor señala que la perplejidad se mantuvo casi plana desde los primeros pasos de evaluación, lo que indica que el modelo ya estaba convergido y que su calidad refleja límites de tamaño y datos, no de entrenamiento.
- Generación con ruido semántico: las muestras publicadas muestran coherencia silábica y morfológica, pero el contenido es fragmentario y sin sentido global ("종력한다. 이했다. 소론출 쳵항을...").
- Riesgo de alucinación y de reproducción de sesgos de FineWeb-2: al entrenarse sobre texto web sin filtrado adicional documentado, puede reproducir estereotipos, contenido de baja calidad o expresiones problemáticas presentes en el corpus.
- Monolingüe: solo coreano; no se documenta transferencia a otros idiomas, y el nivel de byte no garantiza un comportamiento multilingüe útil.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la arquitectura personalizada exige usar su código para cargar los pesos.
- Sin verificación independiente: la métrica de perplejidad está marcada como `verified: false` y no hay benchmarks de terceros.
- Sin soporte documentado en frameworks estándar de inferencia (vLLM, llama.cpp, TGI), lo que complica el despliegue en producción.
- El uso de NUL (byte 0) como delimitador de documento implica que el modelo puede comportarse de forma atípica si el texto de entrada contiene bytes nulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-ko-base
- Repositorio de código: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
- Otros modelos de la serie: https://huggingface.co/llaa33219 (30 modelos: 5 tamaños x 3 recetas x 2 idiomas)
