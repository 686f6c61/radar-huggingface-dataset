# llaa33219/CWEM-KAN-LM-100k-ko-base

## Resumen

CWEM-KAN-LM-100k-ko-base es un modelo de lenguaje de 100.048 parámetros desarrollado por el autor independiente llaa33219 dentro de la serie CWEM-KAN-LM, un conjunto de 30 modelos que comparten el mismo backbone V7 CWEM-KAN y el mismo arnés de lenguaje. Se trata de un modelo a nivel de byte con vocabulario de exactamente 256 valores UTF-8, sin tokenizador ni BPE, preentrenado sobre texto web coreano del subconjunto `kor_Hang` de FineWeb-2. El problema que aborda es la exploración de alternativas a la autoatención: en lugar de transformers convencionales, emplea mezcladores FIR causales por profundidad y un bloque feedforward basado en KAN con funciones wavelet de Chebyshev.

La relevancia del modelo es fundamentalmente experimental y arquitectónica, no de producto. Con 100.048 parámetros y un contexto de 256 bytes, su capacidad generativa es muy limitada: según la propia model card, imita el estilo y la estructura de documentos web pero el contenido no se sostiene. Resulta útil como referencia reproducible para investigar KAN, modelos byte-level y arquitecturas sin atención, y como punto intermedio de la cuadrícula de tamaños de la serie (1k, 9,98k, 100k, 1,11M y 10,8M de parámetros).

El checkpoint es la variante coreana con receta base, sin ajuste conversacional. La serie incluye variantes chat y de entrenamiento conversacional desde cero con perplejidad de validación sustancialmente menor, por lo que este modelo debe evaluarse como base de preentrenamiento y no como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone V7 CWEM-KAN (KAN con wavelet de Chebyshev y matriz de evaluacion) con arnes de LM: embeddings de token y posicion, 2 mezcladores FIR causales por profundidad con LayerNorm, bloque feedforward KAN y cabeza de salida atada |
| Parametros totales | 100.048 (medidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Dimensiones internas: `d_model` 48, `hidden` 96, grado polinómico 4, `levels` 1 (N = 2 soportes wavelet).

## Arquitectura y entrenamiento

El modelo opera a nivel de byte: lee y escribe bytes UTF-8 crudos con un vocabulario de 256 valores y sin tokenizador, BPE ni fichero de vocabulario. El byte 0 (NUL) se usa como EOS y como separador de documento o turno, ya que no aparece en texto web ni de chat. En coreano, cada sílaba ocupa unos 3 bytes, de modo que una misma ventana de bytes contiene aproximadamente un tercio de caracteres que en inglés.

El bloque feedforward es un KAN de matriz de evaluación con base wavelet compacta (V7). Cada arista aprende una función univariante expandida en `N = 2^levels` soportes que dividen el dominio; dentro de cada soporte se calculan polinomios de Chebyshev con la recurrencia `T_0 = 1, T_1 = z, T_m = 2zT_(m-1) - T_(m-2)` y los valores de base se combinan con los coeficientes aprendidos en un único producto matricial (`Y = Psi @ W`). La versión V7 aprende un warp de rejilla de nudos libres por característica de entrada, impone continuidad c0 en los bordes de soporte y ejecuta todo en fp32 con TF32 desactivado y CUDA graphs. El arnés incluye dos mezcladores FIR causales estrictos (convoluciones sin autoatención) con LayerNorm, conexiones residuales y cabeza de salida atada.

El preentrenamiento usa texto web coreano de FineWeb-2 (`kor_Hang`) con documentos separados por el byte EOS. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la receta base no incluye ajuste por preferencias. La plantilla de chat de la serie, cuando aplica, es `User: {content}\nAssistant: {content}\n` sin tokens especiales ni ChatML.

## Capacidades

- Generación de texto a nivel de byte en coreano, con ensamblaje correcto de sílabas Hangul de 3 bytes sin romper caracteres.
- Modelado de estilo y estructura de documentos web (formato, disposición, registros superficiales).
- Perplejidad de validación baja en su escala: 5,472 en bytes sobre FineWeb-2 coreano.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al coreano; el vocabulario byte-level es universal en teoría, pero el entrenamiento es monolingüe.
- No es un modelo conversacional: la variante chat de la serie es un checkpoint distinto.

## Casos de uso

- Investigación en arquitecturas sin atención: sirve como banco de pruebas reproducible para comparar mezcladores FIR causales frente a autoatención en un régimen de 100k parámetros y contexto de 256 bytes.
- Estudio de KAN con bases wavelet: permite analizar el comportamiento de la matriz de evaluación, el warp de rejilla y la continuidad c0 en un modelo pequeño y entrenable en hardware modesto.
- Experimentos con modelado byte-level: útil para medir cómo afecta la ausencia de tokenizador a la perplejidad y a la integridad de caracteres en coreano, donde cada sílaba son 3 bytes.
- Reproducción de la cuadrícula de escalado de la serie: al compartir backbone y arnés con las variantes de 1k, 9,98k, 1,11M y 10,8M, facilita curvas de escalado controladas.
- Docencia y divulgación: ejemplo mínimo y ligero para explicar KAN, Chebyshev, wavelets y decodificación byte-level sin infraestructura pesada.
- Generación de texto de estilo web para pruebas de pipeline: útil para validar tokenizadores, decodificadores y herramientas de evaluación byte-level, no para contenido fiable.
- Referencia de línea base en evaluación de modelos coreanos pequeños: su perplejidad de 5,472 permite contextualizar mejoras de las variantes chat o de mayor tamaño.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| FineWeb-2 (kor_Hang) | Perplejidad de validacion byte-level | 5,472 |

Comparativa dentro de la serie coreana con receta base:

| Modelo | Parametros | Contexto | Val ppl |
|---|---|---|---|
| CWEM-KAN-LM-9.98k-ko-base | 9.984 | 128 | 7,76 |
| CWEM-KAN-LM-100k-ko-base | 100.048 | 256 | 5,47 |
| CWEM-KAN-LM-1.11M-ko-base | 1.112.096 | 256 | 4,78 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (100.048 parámetros, aproximadamente 0,4 MB de pesos); el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1050, RTX 2060 o superiores; el modelo cabe holgadamente en GPUs de consumo e incluso en CPU.
- Cabe en cualquier GPU de consumo y en sistemas embebidos; no requiere GPU de centro de datos.
- Opciones de despliegue: al ser un backbone KAN personalizado, no es compatible directamente con vLLM, TGI, llama.cpp u Ollama sin implementación propia; requiere el código del repositorio del autor (GitHub `llaa33219/cwem-kan`) y ejecución en fp32 con TF32 desactivado y CUDA graphs.
- Latencia y throughput: no disponibles; por el tamaño, la latencia esperada es de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-100k-ko-base | 100.048 | 256 bytes | KAN wavelet + FIR causal, byte-level | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-chat | 100.048 | 256 bytes | Mismo backbone, receta chat (ppl 3,59) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-base | 1.112.096 | 256 bytes | Misma familia, mayor escala (ppl 4,78) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 bytes | Misma familia, ingles (ppl 5,64) | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Capacidad generativa muy limitada: con 100.048 parámetros, la model card indica explícitamente que imita el estilo y la estructura de documentos web pero que el contenido no se sostiene.
- Contexto de solo 256 bytes, insuficiente para conversaciones multi-turno o documentos largos.
- Modelo base sin ajuste conversacional ni instrucciones; no debe usarse como asistente.
- Entrenado únicamente en coreano; el rendimiento en otros idiomas no está caracterizado.
- Riesgo alto de alucinación y de texto incoherente por escala y por la receta base.
- Sesgos heredados de FineWeb-2 (`kor_Hang`): sesgos de dominio, registro y contenido web no filtrado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su calidad y su dependencia de código de inferencia propio.
- No es compatible con runtimes estándar (vLLM, llama.cpp, Ollama, TGI) sin portar el backbone KAN y los mezcladores FIR.
- Los resultados de perplejidad son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-base
- Repositorio del proyecto: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Variante chat coreana de la serie: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-chat
- Variante base coreana de 1,11M: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-ko-base
- Variante base inglesa de 100k: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-base
