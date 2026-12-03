# Harsha001/DaisyRose-27B-ROCmFPX

## Resumen

DaisyRose-27B-ROCmFPX es una colección de cuantizaciones GGUF del modelo DaisyRose-27B de RadixArk, publicada por el usuario Harsha001. DaisyRose-27B es a su vez un fine-tune mediante aprendizaje por refuerzo de Qwen3.8-27B, un transformer denso de 27.320.697.863 parámetros con 64 capas que combina gated delta net con atención completa cada cuatro capas e incorpora entrada de imagen. El repositorio no contiene los pesos originales, sino versiones comprimidas pensadas para GPUs AMD (Vulkan y ROCm) y para hardware Strix Halo.

La particularidad del proyecto es el uso de los formatos de pesos ROCmFPX, que añaden escalas por tensor (potencias de dos almacenadas como ficheros `.scale`) y requieren un fork específico de llama.cpp; no cargan en llama.cpp estándar. Se ofrecen cuatro niveles de compresión (8, 6, 4 y ~2 bits) más un codificador visual F16 separado, con el objetivo de que un modelo de 27B quepa en tarjetas de 32 GB, 24 GB e incluso 8 GB de VRAM.

Es relevante ahora porque cubre un hueco práctico: inferencia de un modelo multimodal de 27B en GPUs AMD de consumo y en equipos Strix Halo, un segmento tradicionalmente mal atendido por los cuantizadores orientados a CUDA. El autor advierte de que las pruebas se han hecho solo en CPU y de que el soporte Vulkan/ROCm aún no se ha validado con este modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas, gated delta net con atención completa cada cuarta capa; capa de predicción multi-token conservada; codificador visual para entrada de imagen |
| Parámetros totales | 27.320.697.863 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no especificada por el autor; los ejemplos de ejecución usan 32.768 tokens (Q6_K), 8.192 tokens (IQ2_XXS) y 4.096 tokens con visión en IQ2_XXS |
| Tipos de cuantización | Q8_0 ROCmFPX (28,3 GB), Q6_K ROCmFPX (22,5 GB), Q4_0 ROCmFP4 con atención/salida en 8 bits ROCmFPX (19,2 GB), IQ2_XXS con salida Q3_K y embeddings Q4_K (7,7 GB); codificador visual F16 (0,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX y ROCmFP4); requiere el fork ROCmFPX de llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parámetros y 64 capas que alterna capas de gated delta net con capas de atención completa cada cuatro capas, e incluye un codificador visual para entrada image-text-to-text. La capa de predicción multi-token del modelo original se conserva en todos los ficheros cuantizados. DaisyRose-27B se describe como un fine-tune por aprendizaje por refuerzo de Qwen3.8-27B; no se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo DPO u otras etapas de alineamiento.

El trabajo de este repositorio es exclusivamente de cuantización. El proceso consistió en convertir los pesos a BF16 con `convert_hf_to_gguf.py` y cuantizar después con `llama-quantize` activando las escalas de tensor ROCmFPX (una escala potencia de dos por tensor, almacenada aparte). Se generó una importance matrix a partir de `calibration_datav3` sobre los pesos BF16. Cada fichero se validó con una comprobación de chat greedy antes de subirse.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat de Qwen3.8.
- Modo thinking activado por defecto en la plantilla de chat.
- Entrada de imagen (image-text-to-text) mediante el codificador visual F16 opcional.
- Razonamiento y respuesta conversacional; el autor no detalla capacidades específicas de código o matemáticas.
- Predicción multi-token conservada en todos los ficheros, lo que habilita decodificación especulativa a nivel de modelo.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local de un modelo multimodal de 27B en GPUs AMD: el fichero Q6_K ROCmFPX (22,5 GB) permite ejecutar el modelo con contexto de 32K en tarjetas de 24-32 GB usando el fork ROCmFPX con backend Vulkan o ROCm.
- Despliegue en equipos Strix Halo: los ficheros Q8_0 (28,3 GB) y Q6_K (22,5 GB) están dimensionados para la memoria unificada de 32 GB de estas plataformas, lo que permite servir el modelo en un equipo compacto sin GPU dedicada.
- Análisis de documentos con imagen y texto: añadiendo `mmproj-DaisyRose-27B-F16.gguf` el modelo procesa entradas image-text-to-text, útil para extracción de información de capturas, formularios o figuras.
- Prototipado en tarjetas de 8 GB: el fichero IQ2_XXS (7,7 GB, con unos 7,0 GB en GPU) permite probar el modelo con contexto corto (~8K tokens) en hardware de gama baja, asumiendo la pérdida de calidad documentada.
- Evaluación comparativa de formatos de cuantización en AMD: los datos de perplejidad y KL del autor permiten medir el compromiso calidad/tamaño de ROCmFPX frente a cuantizaciones estándar en el mismo backend.
- Asistente conversacional con modo thinking: la plantilla de Qwen3.8 activa el razonamiento por defecto, adecuado para tareas de análisis que requieren cadena de pensamiento antes de responder.
- Integración en pipelines de inferencia con llama-server: los ejemplos del autor muestran el despliegue como servidor HTTP con `--jinja`, lo que facilita su uso como endpoint compatible con clientes OpenAI.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (perplejidad sobre wikitext-2, divergencia KL frente a BF16 y coincidencia del token más probable), no benchmarks de tareas.

| Build | Tamaño | Perplejidad | KL a BF16 | Mismo token top |
|---|---:|---:|---:|---:|
| BF16 (referencia, no publicado) | 54,6 GB | 5,941 | — | — |
| Q8_0 ROCmFPX | 28,3 GB | 5,946 | 0,00025 | 99,3% |
| Q6_K ROCmFPX | 22,5 GB | 5,947 | 0,0020 | 98,0% |
| Q4_0 ROCmFP4 STRIX_O8 | 19,2 GB | 5,998 | 0,019 | 94,0% |
| IQ2_XXS-8GB | 7,7 GB | 8,409 | 0,42 | 72,6% |
| Q8_0 estándar (comparación, no subido) | 29,0 GB | 5,946 | 0,00037 | 99,2% |
| Q6_K estándar (comparación, no subido) | 22,4 GB | 5,940 | 0,0018 | 97,9% |
| Q4_K_M estándar (comparación, no subido) | 16,8 GB | 5,942 | 0,014 | 94,6% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 28,3 GB (Q8_0), 22,5 GB (Q6_K), 19,2 GB (Q4_0 ROCmFP4), 7,7 GB (IQ2_XXS, de los cuales ~7,0 GB en GPU); el codificador visual añade 0,9 GB.
- GPUs recomendadas: tarjetas AMD de 32 GB (Q8_0 y Q6_K), AMD de 24 GB (Q4_0 y Q6_K con contexto corto), equipos Strix Halo con 32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en el caso de IQ2_XXS en tarjetas de 8 GB, con contexto de ~8K tokens y el codificador visual en CPU (`--no-mmproj-offload`).
- Opciones de despliegue: fork ROCmFPX de llama.cpp (rama `main`), compilado con Vulkan o ROCm/HIP; `llama-server` con `-ngl 99`, `--jinja` y, opcionalmente, `--mmproj`. llama.cpp estándar no puede cargar los ficheros ROCmFPX.
- Latencia y throughput: no disponibles. El autor indica que solo se ha verificado en CPU y que Vulkan y ROCm no se han probado con este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-ROCmFPX (este) | 27,3B denso | no especificado (ejemplos hasta 32K) | Apache-2.0 | GGUF ROCmFPX, requiere fork de llama.cpp | Optimizado para AMD y Strix Halo; multimodal |
| RadixArk/DaisyRose-27B | 27,3B denso | no disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo base sin cuantizar |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | no disponible en la información | Pesos originales | Modelo del que deriva DaisyRose |
| Cuantizaciones estándar Q8_0 / Q6_K / Q4_K_M de DaisyRose | 27,3B denso | no especificado | Apache-2.0 | GGUF estándar (llama.cpp) | Comparadas por el autor en la tabla de calidad; no subidas |

## Limitaciones y advertencias

- El fichero IQ2_XXS pierde calidad de forma notable: perplejidad 8,409 frente a 5,941 de BF16, KL de 0,42 y solo 72,6% de coincidencia en el token top. El propio autor lo desaconseja salvo para tarjetas de 8 GB.
- A 4 bits, el Q4_K_M estándar es más pequeño (16,8 GB) y más fiel a BF16 (KL 0,014) que el ROCmFP4 de este repositorio (19,2 GB, KL 0,019); la ventaja de ROCmFP4 es el diseño para los kernels ROCmFP4 de AMD, no la calidad.
- Los ficheros ROCmFPX no cargan en llama.cpp estándar: requieren el fork ROCmFPX, lo que limita la portabilidad y el soporte de herramientas.
- El autor solo ha verificado el funcionamiento en CPU; el rendimiento y la estabilidad en Vulkan y ROCm no están probados con este modelo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base y de su fine-tune por RL.
- Idiomas soportados no especificados; la validación del autor se limita a una pregunta en inglés.
- No es una release oficial de RadixArk ni del equipo Qwen; el crédito del modelo corresponde a RadixArk y Qwen.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fork de runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DaisyRose-27B-ROCmFPX
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
