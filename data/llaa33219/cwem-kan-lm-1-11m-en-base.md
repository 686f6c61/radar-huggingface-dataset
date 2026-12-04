# llaa33219/CWEM-KAN-LM-1.11M-en-base

## Resumen
CWEM-KAN-LM-1.11M-en-base es un modelo de lenguaje a nivel de byte (byte-level) de 1.112.096 parámetros desarrollado por el usuario llaa33219. Su particularidad es que no utiliza tokenizador: recibe UTF-8 en bruto y genera el siguiente byte, con un vocabulario de exactamente 256 valores. El backbone es CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix Kolmogorov-Arnold Network), una arquitectura que aprende funciones univariadas en cada arista en lugar de pesos escalares, evaluadas mediante una matriz Chebyshev-wavelet.

Forma parte de una familia de 30 checkpoints (5 tamaños × 3 recetas × inglés/coreano) que comparten arquitectura; este es el segundo mayor de la serie y corresponde a la receta "base" en inglés, con preentrenamiento sobre texto web plano de FineWeb y sin ajuste conversacional. El contexto es de solo 256 bytes y todos los pesos están en fp32.

Su relevancia es fundamentalmente investigadora: es un artefacto para estudiar qué aprende un KAN byte-level de ~1M de parámetros, no un asistente listo para producción. La perplexity de validación declarada es 4,95 sobre FineWeb, y la licencia Apache 2.0 facilita su reutilización experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con matriz de evaluacion Chebyshev-wavelet), sin atencion; mezcladores causales depthwise FIR |
| Parametros totales | 1.112.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en (ingles); la familia incluye variantes ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

Dimensiones de la rejilla para este tamaño: d=160, h=320, grado=3, niveles=2, contexto=256, 1.112.096 parámetros.

## Arquitectura y entrenamiento
El modelo opera a nivel de byte: el texto se codifica en UTF-8 y cada documento termina con un byte EOS (0, NUL), que no aparece en texto web y sirve como separador inequívoco. El backbone V7 evalúa funciones de arista con una matriz Chebyshev-wavelet Y = Psi @ W: N = 2^levels soportes wavelet compactos particionan [-1, 1], en cada soporte se construyen polinomios de Chebyshev mediante la recurrencia T_0=1, T_1=z, T_{m+1}=2z·T_m - T_{m-1} (grado M-1), y un grid warp aprendido reasigna cada característica de entrada a [-1, 1]. La continuidad c0 entre fronteras de soporte evita saltos en las funciones aprendidas.

El harness completo es: embedding de token + embedding de posición → 2 mezcladores causales depthwise FIR (cada uno con LayerNorm y residual) → LayerNorm final → backbone V7 como FFN con residual → cabeza de salida atada de vuelta al vocabulario de 256 bytes. No se usa atención en ningún punto. Todos los pesos están en fp32, sin fp16/bf16 y con TF32 desactivado.

El entrenamiento de la receta base en inglés usa HuggingFaceFW/fineweb, configuración sample-10BT. Este checkpoint proviene del run de entrenamiento extendido (4× presupuesto de bytes), conservado por alcanzar mejor pérdida de validación que el run original. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset más allá de la fuente FineWeb.

## Capacidades
- Generación de texto a nivel de byte: predice el siguiente byte UTF-8, sin tokenizador.
- Modelado de lenguaje autoregresivo sobre texto web en inglés.
- Manejo nativo de texto multibyte UTF-8 (coreano incluido) mediante el mismo mecanismo de bytes.
- Separación de documentos mediante el byte EOS (NUL).
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de capacidades de visión ni audio.
- No dispone de modo thinking ni etiquetas think.
- Capacidad multilingüe limitada a lo aprendido de bytes; la variante de este checkpoint es solo inglesa.

## Casos de uso
- Investigación sobre arquitecturas KAN: permite estudiar empíricamente qué representa un KAN byte-level de ~1M de parámetros, comparando curvas de pérdida y comportamiento de las funciones de arista.
- Experimentos de modelado byte-level sin tokenizador: útil para analizar cómo un modelo pequeño aprende fronteras de palabras y morfemas directamente sobre UTF-8, sin vocabulario discreto.
- Reproducción de la rejilla de escalado: al compartir arquitectura con los otros 29 checkpoints, sirve como punto de la curva tamaño-rendimiento (de 1.000 a 10,8M de parámetros) para estudios de scaling.
- Generación de texto exploratoria en contextos muy cortos: con 256 bytes de ventana, adecuado para completar fragmentos breves o analizar distribuciones de probabilidad del siguiente byte.
- Base para fine-tuning de investigación: al estar en Apache 2.0 y en safetensors fp32, se puede reentrenar o adaptar en experimentos académicos de bajo coste.
- Docencia y divulgación: modelo lo bastante pequeño (1,1M de parámetros) para ejecutarse en CPU y explicar paso a paso el funcionamiento de un KAN y de un LM byte-level.

## Benchmarks y rendimiento

| Modelo | Parametros | Dataset | Metrica | Valor |
|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | HuggingFaceFW/fineweb | Perplexity de validacion byte-level | 4,95 |
| CWEM-KAN-LM-1.11M-en-chat | 1.112.096 | FineWeb | Perplexity de validacion | 3,46 |
| CWEM-KAN-LM-100k-en-base | 100.048 | FineWeb | Perplexity de validacion | 5,64 |
| CWEM-KAN-LM-10.8M-en-base | 10.767.104 | FineWeb | Perplexity de validacion | 8,19 |

Los datos proceden del model-index declarado por el autor y no están verificados de forma independiente (verified: false). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 10 MB en fp32 (1,1M de parámetros × 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100, H100 ni RTX 4090. Una GTX 1650 o incluso una iGPU es suficiente.
- Cabe en cualquier GPU consumer, incluida la gama de entrada, y en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (la arquitectura KAN sin atención no es compatible de forma nativa con esos motores).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la inferencia es prácticamente instantánea en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (FineWeb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 256 bytes | 4,95 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-chat | 1.112.096 | 256 bytes | 3,46 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 bytes | 5,64 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-en-base | 10.767.104 | 256 bytes | 8,19 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos byte-level de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Es un artefacto de investigación, no un asistente: no está ajustado para conversación ni para seguir instrucciones.
- Contexto extremadamente corto (256 bytes), insuficiente para la mayoría de tareas prácticas de generación de texto.
- Riesgo elevado de alucinación y de texto incoherente fuera de distribuciones cercanas a FineWeb.
- Solo inglés en este checkpoint; el manejo de otros idiomas depende de la codificación UTF-8 y no está evaluado.
- Sesgos heredados de FineWeb (texto web en inglés) sin filtrado ni mitigación documentada.
- Pesos únicamente en fp32; no se ofrecen versiones cuantizadas, lo que limita su uso en algunos pipelines.
- La perplexity declarada no está verificada de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su tamaño y contexto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-en-base
- Repositorio del proyecto (logo y código): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
