# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

SemSimula Ladder Live OWT D384 L8 PMX K16 NP es un modelo de lenguaje experimental de 76,6 millones de parametros desarrollado por el autor independiente dimitarpg13 dentro de su linea de investigacion SemSimula. Se trata de un modelo de lenguaje "conservativo" que abandona la arquitectura transformer y el mecanismo de atencion en favor de un formalismo fisico basado en mecanica lagrangiana, potencial escalar y geodesicas riemannianas, con un integrador exacto de modos amortiguados. El modelo se entrena sobre OpenWebText y se publica como parte de un estudio de ablacion ("ladder study") pre-registrado que compara variantes con y sin pozos de potencial y con distinta profundidad.

Este modelo concreto es la variante de ocho capas con 16 pozos de modo Poisson (PMX-K16-NP) integrados en el flujo amortiguado, construida sobre el nucleo conservativo SR2-NP-L8. Segun el autor, es "el mejor modelo conservativo hasta la fecha", con una perplejidad de validacion asentada de 48,55 sobre OpenWebText, un 1,46% mejor que su predecesor SR2-NP-L8. El interes es fundamentalmente de investigacion: explora si los modelos de lenguaje pueden formularse como sistemas fisicos conservativos sin atencion, y mide experimentalmente el rendimiento marginal de los pozos de potencial a distintas profundidades.

El modelo tiene 76.600.361 parametros, ventana de contexto de bloque de 512 tokens, se entrena con un presupuesto de 532.480.000 tokens y solo soporta ingles. La licencia es CC-BY-4.0. No es un modelo pensado para produccion, sino una pieza de un programa de investigacion sobre mecanismos alternativos a la atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atencion; modelo de lenguaje conservativo con potencial escalar, mecanica lagrangiana, geodesicas riemannianas (metrica de Jacobi), integrador exacto de modos amortiguados (BAOAB, cFC) y 16 pozos de modo Poisson |
| Parametros totales | 76.600.361 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 1,2 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es explicitamente no transformer y sin atencion. El modelo se formula como un sistema fisico conservativo: cada token se trata como una particula en un espacio con un potencial escalar anisotropo gaussiano, y la dinamica se resuelve mediante un integrador exacto de flujo amortiguado de modos rigidos (BAOAB y cFC, "conditional flow coupling"). La geometria se describe con metrica de Jacobi y geodesicas riemannianas, y los 16 pozos de modo Poisson (PMX-K16-NP) se integran exactamente en el flujo amortiguado. Los modos se comparten entre capas; solo sus profundidades se configuran por capa. Respecto a SR2-NP-L8, este modelo anade 6.304 parametros: los centros de los 16 modos (6.144), una profundidad por modo y capa (128) y una anchura y una vida media por modo (32).

El entrenamiento usa OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos x 32 de batch x 512 de bloque), el mismo corpus, tokenizer y lotes de validacion que el resto de la escalera. El autor reporta salud de ejecucion: sin pasos omitidos ni disparadores de pico; la norma global de gradiente supero 1,0 en 4 de 662 pasos registrados (maximo 1,81 en el paso 18.800, recuperado de inmediato), con dos reanudaciones desde checkpoints (paso 13.160 y 25.625) restaurando estado del optimizador y muestreador de lotes. No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje autorregresivo con objetivo de perplejidad.

## Capacidades

- Generacion de texto autorregresiva en ingles sobre el dominio de OpenWebText.
- Modelado de lenguaje y estimacion de perplejidad; es la metrica principal de evaluacion del autor.
- Razonamiento implicito limitado por el tamano (76,6 M de parametros) y el contexto (512 tokens); no se documentan capacidades de razonamiento multi-paso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan modos especiales (thinking, vision, audio).
- El interes tecnico reside en su mecanismo fisico conservativo, no en capacidades funcionales amplias.

## Casos de uso

- Investigacion sobre arquitecturas alternativas a la atencion: sirve como punto de comparacion controlado para estudiar si un modelo sin atencion y con dinamica conservativa puede modelar lenguaje; el autor lo usa en una escalera de ablacion pre-registrada.
- Estudio de ablacion de mecanismos: permite medir el efecto de anadir pozos de potencial (PMX-K16) a distintas profundidades, con comparaciones pareadas por paso frente a SR2-NP-L8.
- Reproduccion de experimentos de fisica-ml: el modelo card documenta pasos, lotes, semilla y checkpoints, lo que facilita reproducir el entrenamiento y las curvas de perplejidad.
- Evaluacion de integradores y geometria riemanniana: util para validar implementaciones de BAOAB, cFC y metricas de Jacobi en modelos de lenguaje a pequena escala.
- Docencia y divulgacion: ejemplo concreto y de bajo coste (76,6 M de parametros) para explicar modelado de lenguaje sin transformer ni atencion.
- Baseline en estudios de eficiencia: al no usar atencion, sirve para comparar coste computacional y perplejidad frente a transformers emparejados en parametros (el autor incluye un GPT-2 FF14 emparejado con PPL 44,07).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero). Metrica: perplejidad de validacion en OpenWebText, bloque 512, asentada (media de las tres ultimas evaluaciones de 500 pasos).

| Modelo | Capas | Pozos | Parametros | PPL asentada | Diferencia vs este modelo |
|---|---:|---:|---:|---:|---:|
| Este modelo (L8-PMX-K16-NP) | 8 | 16 | 76.600.361 | 48,55 | — |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 | −1,46% |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 | −10,44% |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 | −17,02% |
| GPT-2 FF14 emparejado | 8 | — | 76.614.144 | 44,07 | +10,17% |
| GPT-2 W2 emparejado (mismo schedule y lr) | 8 | — | 33.691.776 | 48,37 | +0,37% |
| GPT-2 matched (cosine 6e-4) | 8 | — | 33.691.776 | 49,81 | −2,53% |

Notas del autor: la mejor PPL fue 46,75 en el paso 31.000, pero SR2-NP-L8 baja en el mismo paso de forma similar (47,43) sobre los mismos lotes, por lo que la mejor marca la elige el lote. El par de ablacion profundidad/pozos muestra que los pozos reducen la PPL asentada un 7,35% a dos capas y un 1,46% a ocho; la profundidad la reduce un 15,8% sin pozos y un 10,4% con ellos. Frente a SR2-NP-L8, este modelo va 5,5% por debajo en el paso 1.500, se iguala en el 3.500, va ligeramente por delante al final de la fase estable (−0,0070 nats de media entre los pasos 5.500 y 21.000) y por delante en todas las evaluaciones de la fase de decaimiento (−0,0142 nats de media, 23 de 23).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 76,6 M de parametros, en fp32 son unos 0,31 GB de pesos y en fp16 unos 0,15 GB, mas activaciones y estado del integrador.
- GPU recomendadas: no especificadas por el autor; por tamano cabe en cualquier GPU consumer moderna (RTX 3060 o superior, e incluso en CPU).
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo no transformer en PyTorch, el despliegue requeriria el codigo de inferencia del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (L8-PMX-K16-NP) | 76,6 M | 512 | 48,55 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 | 76,6 M | 512 | 49,27 | CC-BY-4.0 | Hugging Face |
| GPT-2 FF14 emparejado | 76,6 M | 512 | 44,07 | no disponible | Hugging Face |
| GPT-2 W2 emparejado | 33,7 M | 512 | 48,37 | no disponible | Hugging Face |

La comparativa se limita a los modelos de la propia escalera del autor; no se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones de usuario final.
- Sesgos: al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus (texto web en ingles), aunque el autor no los documenta.
- Riesgo de alucinacion: alto en cualquier modelo de este tamano; no se documenta mitigacion.
- Contexto limitado a 512 tokens, lo que restringe tareas de contexto largo.
- Solo ingles; sin soporte multilingue.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no ofrece garantias de calidad para ese fin.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben tratarse con cautela.
- Arquitectura no estandar: requiere codigo propio para inferencia y no es compatible con herramientas habituales (vLLM, llama.cpp, etc.).
- El propio autor senala que a ocho capas los pozos de potencial aportan poco (1,46%), lo que limita el interes practico del mecanismo a mayor profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- Modelo predecesor SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Variante de dos capas PMX-K16-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Variante de dos capas SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 matched (dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
