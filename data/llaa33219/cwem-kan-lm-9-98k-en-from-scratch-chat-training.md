# llaa33219/CWEM-KAN-LM-9.98k-en-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-9.98k-en-from-scratch-chat-training es un modelo de lenguaje de generación de texto de escala experimental publicado por el usuario llaa33219 en Hugging Face. Se trata de un modelo de apenas 9.984 parámetros que opera a nivel de byte (sin tokenizador), construido sobre una arquitectura singular denominada CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix Kolmogorov-Arnold Network), que sustituye el bloque feed-forward convencional por una red de Kolmogorov-Arnold con soportes wavelet de Chebyshev y una rejilla de nudos aprendida.

El modelo forma parte de una serie de 30 variantes (5 tamaños x 3 recetas x 2 idiomas) y esta checkpoint concreto corresponde a la receta "from-scratch-chat-training": los pesos se inicializan de forma aleatoria y se entrenan directamente sobre un corpus de conversaciones, sin etapa de preentrenamiento ni checkpoint base heredado. Todo lo que el modelo sabe de inglés proviene de 200.000 conversaciones renderizadas del dataset HuggingFaceTB/smoltalk.

Su relevancia es fundamentalmente de investigación: demuestra que un modelo de menos de 10.000 parámetros puede alcanzar una perplejidad de validación a nivel de byte de 7,491 sobre smoltalk, y sirve como banco de pruebas para arquitecturas KAN alternativas al transformer estándar en el régimen de escala extrema. No está pensado para uso en producción ni para tareas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con wavelet de Chebyshev) embebida en un harness causal tipo TinyStories con dos mezcladores FIR depthwise causales y cabeza de salida atada |
| Parametros totales | 9.984 (medidos, seed 0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros de configuración: `d_model=16`, `hidden_dim=16`, `degree=2` (dos órdenes locales por arista), `levels=2` (N=4 soportes por característica).

## Arquitectura y entrenamiento

El modelo opera a nivel de byte puro: el vocabulario son los 256 valores de byte UTF-8, sin tokenizador, BPE ni fichero de vocabulario. Las muestras se separan con un único byte EOS (byte 0, NUL), que es un byte ordinario del vocabulario de 256 vías y no un token especial. El núcleo feed-forward es la CWEM-KAN V7 en su forma de ejecución fusionada: N = 2^levels soportes wavelet compactos particionan el dominio de entrada mapeado [-1,1]; en el soporte n la coordenada local es z_n(x) = N·x - (2n + 1 - N) y la base local normalizada es E_m(x) = s1 · T_m(z_n(x)), con T_m el polinomio de Chebyshev de primera especie evaluado por la recurrencia estándar. La rejilla es aprendida mediante un warp de nudos libres (anchuras de nudo con softmax, por característica de entrada) y una resolución de continuidad c0 garantiza que las funciones de borde se unan de forma continua entre soportes. La base multiplicada por coeficientes aprendidos forma la matriz de evaluación Y = Psi @ W, evaluada como producto matricial sin bucles Python por arista. Todo el cálculo se ejecuta en fp32 con TF32 desactivado.

El backbone se embebe en un harness causal LM estilo TinyStories: embedding de token más embedding de posición, dos mezcladores FIR depthwise causales (convoluciones 1D aprendidas con padding a la izquierda, mezcla de secuencia sin atención) con LayerNorm, el backbone FFN V7 dentro de una conexión residual y una cabeza de salida atada (la matriz de embedding de byte se reutiliza como proyección de salida). Los turnos de chat se renderizan como `User: {content}\nAssistant: {content}\n` con etiquetas de rol simples, sin corchetes angulares, porque los modelos de byte diminutos sobreajustan los tokens especiales estilo ChatML.

El entrenamiento usa el dataset HuggingFaceTB/smoltalk (config `all`), 200.000 conversaciones renderizadas con la plantilla `User:` / `Assistant:`, con 762.245.407 bytes totales (747.000.498 de entrenamiento y 15.244.909 de validación). El modelo nunca vio texto web general, solo este corpus de chat. Se realizaron 91.184 pasos con aproximadamente 1.493.958.656 bytes vistos (~1,49 GB). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte en inglés, con salida en bytes UTF-8 crudos.
- Conversación multi-turno mediante la plantilla `User:` / `Assistant:`.
- Modelado de lenguaje causal con contexto de 128 bytes.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (existe una variante coreana separada en la serie).
- No dispone de visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como banco de pruebas mínimo para estudiar el comportamiento de la CWEM-KAN V7 en el régimen de escala extrema, comparando su perplejidad con la de variantes de la misma serie.
- Estudio de modelos a nivel de byte sin tokenizador: permite analizar cómo aprende un modelo de 9.984 parámetros directamente sobre bytes UTF-8, sin sesgos de vocabulario BPE.
- Experimentos de ablación de recetas de entrenamiento: al existir variantes `base`, `chat` y `from-scratch-chat-training` del mismo tamaño, se puede comparar el efecto de entrenar directamente sobre datos de chat frente a preentrenar y luego ajustar.
- Docencia y divulgación: un modelo de menos de 10.000 parámetros es útil para explicar conceptos de arquitectura, perplejidad y entrenamiento causal en entornos educativos con recursos mínimos.
- Pruebas de infraestructura de inferencia: sirve para validar pipelines de carga de safetensors, generación de bytes y evaluación de perplejidad en configuraciones de muy bajo coste.
- Referencia de línea base en investigación de modelos diminutos: proporciona un punto de comparación reproducible (seed 0, perplejidad 7,491) para nuevas arquitecturas en la misma escala.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | HuggingFaceTB/smoltalk | Perplejidad de validación a nivel de byte | 7,491 |

Comparación dentro de la serie CWEM-KAN-LM de 9.984 parámetros (perplejidad de validación a nivel de byte del mejor checkpoint):

| Modelo | Parametros | Mejor ppl |
|---|---:|---:|
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 8,74 |
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training (este modelo) | 9.984 | 7,49 |
| CWEM-KAN-LM-9.98k-en-chat | 9.984 | 7,70 |
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training | 9.984 | 5,49 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en fp32 (9.984 parámetros x 4 bytes ≈ 40 KB), por lo que cabe en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, e incluso iGPU) y en CPU.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dado el tamaño, la latencia sería despreciable en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (byte, smoltalk) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training (este) | 9.984 | 128 bytes | 7,49 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 128 bytes | 8,74 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-chat | 9.984 | 128 bytes | 7,70 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-from-scratch-chat-training | 100.048 | 256 bytes | 4,47 | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otras familias en este régimen de escala extrema; la comparativa se limita a variantes de la misma serie CWEM-KAN-LM.

## Limitaciones y advertencias

- Escala extremadamente reducida: con 9.984 parámetros, la capacidad de generar texto coherente es muy limitada; no es apto para producción.
- Contexto de solo 128 bytes, insuficiente para conversaciones reales o documentos.
- Entrenado únicamente sobre el corpus de chat smoltalk; no ha visto texto web general, lo que limita su generalización fuera del dominio conversacional.
- Solo inglés; no soporta otros idiomas (existe una variante coreana separada).
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo.
- Sesgos heredados del dataset smoltalk, no documentados ni mitigados.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Los resultados de perplejidad están declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable cualquier aplicación productiva real.
- No se documentan procesos de alineación (RLHF/DPO) ni filtrado de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-en-from-scratch-chat-training
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
