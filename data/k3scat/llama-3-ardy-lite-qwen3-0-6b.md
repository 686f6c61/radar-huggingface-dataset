# k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B

## Resumen

Llama-3-ARDY-Lite-Qwen3-0.6B es un codificador de texto pequeno (0,6B parametros) publicado por el usuario k3scat que sustituye al codificador Llama 3 8B original del sistema ARDY de NVIDIA para generacion de movimiento a partir de texto (text-to-motion). Convierte un prompt de movimiento en un unico vector de embedding de 4096 dimensiones; no genera texto. Se presenta como la opcion por defecto de la familia ARDY-Lite por su equilibrio entre memoria y calidad.

El modelo parte de Qwen/Qwen3-Embedding-0.6B (licencia Apache 2.0) y se ha ajustado por destilacion para replicar los vectores que ARDY espera de su codificador original, de modo que la calidad medida en los benchmarks de ARDY se mantiene practicamente intacta (R@3 de 69,4 frente a 69,2). La reduccion de recursos es sustancial: 1,19 GiB de pesos frente a 14,1 GiB, y unos 2,69 GiB de VRAM totales cuando se combina con ARDY.

Su relevancia radica en que permite ejecutar ARDY en GPU de consumo con latencias de 9-16 ms por prompt en una RTX 5090, sin reentrenar el modelo generativo de movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encodificador (derivado de Qwen3-Embedding-0.6B) con capa de salida adicional; extraccion de caracteristicas |
| Parametros totales | 616.762.368 (0,62B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada maxima del prompt) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 (LICENSE) |
| Formato de pesos | safetensors (repo de 1,3 GB) |
| Dimension de salida | Vector unico de 4096 dimensiones, longitud aproximada 130 |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Pipeline | feature-extraction |
| Dataset de entrenamiento | nvidia/SEED-Timeline-Annotations (mas HumanML3D y prompts sinteticos con Qwen3-VL-4B) |

## Arquitectura y entrenamiento

Se trata de un codificador de texto basado en Qwen3-Embedding-0.6B que produce un embedding de 4096 dimensiones a partir del estado medio de todos los tokens combinado con el estado del ultimo token, pasando ambos por una capa de salida pequena incluida en `model.safetensors`. La entrada es el prompt en texto plano, sin espacios exteriores, sin instruccion ni prefijo, hasta 256 tokens; el tokenizador anade su propio token de fin. El vector resultante no debe normalizarse y un texto vacio devuelve ceros.

El entrenamiento consistio en un ajuste fino completo de 40.000 pasos sobre 527.000 prompts de movimiento, con el objetivo de igualar los vectores del codificador original tal y como ARDY los percibe. Los pesos de ARDY no se modificaron. Los datos proceden de SEED Timeline Annotations de NVIDIA (CC BY 4.0, filtrados, reformulados y combinados), HumanML3D y prompts generados con Qwen3-VL-4B. Se verifica compatibilidad de vectores con transformers 5.1.0 y 5.8.1.

## Capacidades

- Codificacion de prompts de texto a embeddings de 4096 dimensiones para condicionar generacion de movimiento en ARDY.
- Extraccion de caracteristicas (pipeline `feature-extraction`); no genera texto ni dialogo.
- Compatibilidad directa con la libreria `ardy-lite` y su clase `ArdyLiteEncoder`.
- Salida determinista y reutilizable: un mismo prompt produce el mismo vector.
- Soporte de prompts con multiples acciones, aunque ARDY tiende a ignorar el orden (recomendacion del autor: enviar acciones una tras otra).
- Solo ingles.

## Casos de uso

- Generacion de animaciones 3D a partir de prompts de texto: se usa como codificador de ARDY, sustituyendo al modelo de 8B para reducir memoria y latencia sin reentrenar el generador.
- Prototipado en estaciones de trabajo con GPU de consumo: al ocupar 1,19 GiB de pesos, permite probar ARDY en tarjetas de 8-16 GB donde el codificador original no cabria.
- Integracion en pipelines de animacion automatica: la latencia de 9-16 ms por prompt en RTX 5090 facilita generar lotes de animaciones en batch para videojuegos o previsualizacion.
- Investigacion en text-to-motion: permite reproducir la linea base de ARDY con menores requisitos de hardware para experimentos comparativos.
- Aplicaciones interactivas con cambio de prompt a mitad de movimiento: el autor reporta R@3 de 25,5 (original) y perdida estimada de -1,11 (-0,07) con este modelo, adecuado para demos en tiempo real.
- Generacion condicionada por restricciones de pose o trayectoria: R@3 de 84,7 con restricciones y perdida estimada de 0,48 (0,99), util en edicion de animaciones con objetivos espaciales.
- Servicios de backend ligeros: al ser un modelo de 0,6B, se puede desplegar junto a ARDY en una sola GPU compartida con otros servicios de inferencia.

## Benchmarks y rendimiento

| Metrica | Original (Llama 3 8B) | Este modelo | Perdida (limite superior 95%) |
|---|---|---|---|
| Parametros del encoder | 8B, 14,1 GiB | 0,6B, 1,19 GiB | - |
| Encoder + ARDY en nvidia-smi | ~15,6 GiB (estimado) | 2,69 GiB | - |
| Tiempo por prompt (RTX 5090) | 31-45 ms | 9-16 ms | - |
| Benchmark NVIDIA, R@3 | 69,2 | 69,4 | -0,17 (0,35) |
| Redaccion no vista, R@3 | 52,9 | 52,5 | 0,38 (1,22) |
| Cambio de prompt a mitad de movimiento, R@3 | 25,5 | - | -1,11 (-0,07) |
| Con restricciones de pose o trayectoria, R@3 | 84,7 | - | 0,48 (0,99) |

| Similitud con los vectores originales | Coseno centrado | Distancia relativa |
|---|---|---|
| Benchmark (2.623) | 0,969 | 0,157 |
| Redaccion no vista (1.570) | 0,952 | 0,214 |

R@3 mide la frecuencia con la que el prompt propio de un movimiento queda entre los tres primeros. Todas las cifras se han evaluado sobre los seis checkpoints de ARDY. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de extraccion de caracteristicas.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 1,19 GiB de pesos en precision completa; 2,69 GiB combinado con ARDY segun `nvidia-smi`.
- GPU recomendadas: cualquier GPU con al menos ~3 GiB de VRAM para ARDY completo; probado en RTX 5090 con 9-16 ms por prompt.
- Caben en GPU de consumo: si, desde tarjetas de 8 GB en adelante con holgura; incluso inferiores si se cuantiza (no se proporcionan recetas de cuantizacion).
- Opciones de despliegue: integracion via `ardy-lite` y `transformers` (probado con 5.1.0 y 5.8.1); no se ha probado vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 9-16 ms por prompt en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-ARDY-Lite-Qwen3-0.6B | 0,6B | 256 tokens | Codificador de prompts para ARDY | Llama 3 | Hugging Face (k3scat) |
| Codificador original de ARDY | 8B | no disponible | Codificador de prompts para ARDY | Llama 3 | Incluido en NVIDIA ARDY |
| Llama-3-ARDY-Lite-ModernBERT | no disponible | no disponible | Codificador de prompts para ARDY | no disponible | Hugging Face (k3scat) |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | Embedding general | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Solo procesa ingles; no se ha evaluado con hablantes nativos en pruebas controladas.
- Fallan movimientos ausentes en los textos de entrenamiento, por ejemplo "gangnam style".
- ARDY tiende a ignorar el orden de las acciones dentro de un mismo prompt; se recomienda enviar cada accion por separado.
- No genera texto ni responde a instrucciones: es exclusivamente un codificador de caracteristicas.
- La licencia Llama 3 impone condiciones de uso (incluida la politica de uso aceptable de Meta), a pesar de derivar de un modelo Apache 2.0.
- El autor no esta afiliado a NVIDIA ni a Meta.
- Existe riesgo de duplicar vectores obsoletos si se reutiliza una cache antigua (`.cache/text_embeddings`) al sustituir el codificador original.
- El modelo no incrementa la calidad respecto al original: las perdidas negativas indican ruido estadistico, no mejoras.
- No se proporciona informacion sobre cuantizacion ni despliegue fuera de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B
- Version ModernBERT: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-ModernBERT
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Libreria ardy-lite: https://github.com/k3scat/ardy-lite
- Resultados y metodo: https://github.com/k3scat/ardy-lite/blob/main/docs/RESULTS.md
- NVIDIA ARDY: https://github.com/nv-tlabs/ardy
- Dataset SEED Timeline Annotations: https://huggingface.co/datasets/nvidia/SEED-Timeline-Annotations
- HumanML3D: https://github.com/EricGuo5513/HumanML3D
