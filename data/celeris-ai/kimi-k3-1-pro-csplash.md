# Celeris-AI/Kimi-K3.1-Pro-CSplash

## Resumen

CSplash es un modelo borrador (drafter) de decodificacion especulativa de 2,4 mil millones de parametros en BF16, desarrollado por Celeris-AI para acelerar la inferencia de moonshotai/Kimi-K3.1-Pro. No es un modelo generativo autonomo: su funcion es proponer hasta siete tokens en paralelo que el modelo objetivo verifica en una sola pasada, reduciendo la latencia de decodificacion sin alterar la distribucion de salida del modelo base.

El modelo combina estados ocultos de las capas 75, 79, 83, 87 y 91 del objetivo mediante cinco capas de decodificador con atencion de consulta agrupada (64 cabezas de consulta, 16 de clave/valor), ventana deslizante de 4.096 tokens y convoluciones agrupadas. Un selector de rango 256 puntua 16 candidatos por posicion condicionando cada eleccion al token anterior, y el borrador comparte los embeddings y la cabeza de salida del modelo objetivo.

Su relevancia radica en el rendimiento publicado: segun la model card, alcanza 382 tokens/s por usuario en B200 y 375 en B300 en el leaderboard publico de SemiAnalysis (InferenceX), por delante de DSpark (362 y 368) y de la mejor implementacion de RadixArk (278). El repositorio ocupa 9,6 GB y esta etiquetado para vLLM con parches especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: 5 capas de decodificador con GQA (64 cabezas Q, 16 KV), ventana deslizante de 4.096 tokens, convoluciones agrupadas y selector de rango 256 sobre 16 candidatos |
| Parametros totales | 2.379.854.464 (2,4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 4.096 tokens en el borrador; el objetivo Kimi-K3.1-Pro se probo con 16.384 tokens y la model card afirma que mantiene velocidad en contextos de cientos de miles de tokens |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,6 GB |
| Modelo base | moonshotai/Kimi-K3.1-Pro |
| Descargas / likes | 456 descargas, 3 likes |

## Arquitectura y entrenamiento

CSplash es un drafter de decodificacion especulativa que combina estados ocultos extraidos de las capas 75, 79, 83, 87 y 91 de Kimi-K3.1-Pro. Sobre esa representacion opera un decodificador de cinco capas con atencion de consulta agrupada (64 cabezas de consulta y 16 de clave/valor), ventana deslizante de 4.096 tokens y convoluciones agrupadas. El mecanismo de seleccion es un selector de rango 256 que puntua 16 candidatos por posicion y condiciona cada eleccion al token precedente. El borrador comparte los embeddings y la cabeza de salida del modelo objetivo, lo que reduce el coste de parametros adicionales.

El despliegue documentado usa vLLM con una imagen fijada que incluye los parches de CSplash, drafting probabilistico y rechazo por bloques. La configuracion probada emplea 8 GPU B300 y un contexto de 16.384 tokens, con un primer arranque de aproximadamente 30 minutos dedicado a ajuste de kernels y carga. Las tablas de busqueda del selector ocupan 171 MB, un tamano que la model card senala como apto para memoria on-chip en aceleradores como el SN50 de SambaNova. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone siete tokens en paralelo para que el modelo objetivo los verifique en una sola pasada.
- Aceptacion de tokens: segun la model card, acepta 4,85 tokens por ronda en sesiones agenticas con Kimi-K3, frente a 3,47 de RadixArk y 2,63 de Inferact.
- Rendimiento en contextos largos: mantiene su velocidad en contextos de cientos de miles de tokens.
- Integracion con vLLM: incluye parches, drafting probabilistico y rechazo por bloques.
- Eficiencia en memoria: las tablas de busqueda del selector (171 MB) caben en memoria on-chip de aceleradores como SambaNova SN50.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling por si mismo, no tiene modo de razonamiento ni capacidades de vision o audio. Todas esas capacidades dependen del modelo objetivo Kimi-K3.1-Pro.

## Casos de uso

- Servicio de inferencia de alta concurrencia: desplegar Kimi-K3.1-Pro con CSplash como drafter en vLLM permite servir mas tokens por segundo por usuario (382 tok/s en B200, 375 en B300 segun la model card), lo que reduce el coste por peticion en entornos con muchos usuarios simultaneos.
- Flujos agenticos multi-paso: en sesiones agenticas con Kimi-K3, CSplash acepta 4,85 tokens por ronda y logra 253 tok/s en decodificacion, un 41% mas rapido que RadixArk y un 90% mas que Inferact, lo que acorta la latencia acumulada de cadenas de llamadas a herramientas.
- Razonamiento con cadenas largas: la ventana deslizante de 4.096 tokens del borrador y el mantenimiento de velocidad en contextos de cientos de miles de tokens lo hacen adecuado para tareas de analisis de documentos extensos donde el objetivo genera respuestas largas.
- Despliegue en aceleradores con memoria on-chip limitada: las tablas del selector (171 MB) caben en la memoria on-chip del SN50 de SambaNova, donde la model card reporta un speedup de 2,44x bajo su protocolo de prueba, el mayor de los tres drafters comparados.
- Optimizacion de infraestructura existente: equipos que ya sirven Kimi-K3.1-Pro con vLLM pueden anadir CSplash mediante el script `run_vllm.sh` incluido, sin cambiar el modelo objetivo ni la API (`/v1/chat/completions`).
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible en el leaderboard InferenceX de SemiAnalysis para comparar drafters sobre el mismo hardware y configuracion.

## Benchmarks y rendimiento

Datos publicados en la model card (leaderboard InferenceX de SemiAnalysis para Kimi-K3.1-Pro):

| Metrica | CSplash | DSpark (Inferact) | RadixArk |
|---|---|---|---|
| Tokens/s por usuario en B200 | 382 | 362 | 278 (mejor en B200 o B300) |
| Tokens/s por usuario en B300 | 375 | 368 | 278 (mejor en B200 o B300) |
| Tokens aceptados por ronda (agentico) | 4,85 | 2,63 | 3,47 |
| Decodificacion en sesiones agenticas (tok/s) | 253 | 133 | 180 |
| Speedup bajo protocolo SambaNova SN50 | 2,44x | 2,17x | 2,34x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que CSplash no es un modelo evaluable de forma independiente sino un componente de aceleracion.

## Requisitos de hardware

- VRAM para el borrador: pesos en BF16 de 2,4B parametros, aproximadamente 4,8 GB, mas las tablas del selector (171 MB) y el estado de ejecucion. El repositorio completo ocupa 9,6 GB.
- VRAM total: debe sumarse la del modelo objetivo Kimi-K3.1-Pro, que no se detalla en la informacion disponible.
- GPU recomendadas: la configuracion probada usa 8 GPU B300 con contexto de 16.384 tokens. Tambien se reportan resultados en B200 y en el acelerador SN50 de SambaNova.
- GPU de consumo: no se documenta soporte para GPU de consumo (RTX 4090 u otras); el despliegue depende de vLLM con parches y del modelo objetivo, cuyo tamano no permite inferencia en una unica GPU de consumo.
- Opciones de despliegue: vLLM con la imagen fijada y los parches CSplash incluidos en el repositorio (`run_vllm.sh`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 382 tok/s por usuario en B200, 375 en B300 y 253 tok/s en decodificacion agentica. El primer arranque tarda unos 30 minutos por ajuste de kernels y carga.
- Requisitos de entorno: Linux, NVIDIA Container Toolkit y Docker; autenticacion con `hf auth login` para descargar pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Tokens/s por usuario (B200/B300) | Tokens aceptados por ronda | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CSplash (Celeris-AI) | Drafter especulativo para Kimi-K3.1-Pro | 2,4B | 382 / 375 | 4,85 | No disponible | Hugging Face, 456 descargas |
| DSpark (Inferact) | Drafter especulativo para Kimi-K3.1-Pro | No disponible | 362 / 368 | 2,63 | No disponible | No disponible |
| RadixArk | Drafter especulativo para Kimi-K3.1-Pro | No disponible | 278 (mejor en B200 o B300) | 3,47 | No disponible | No disponible |

La comparativa se limita a los tres drafters evaluados en el leaderboard InferenceX para Kimi-K3.1-Pro, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Kimi-K3.1-Pro como modelo objetivo y los parches de vLLM incluidos; no puede usarse con otras arquitecturas sin adaptacion.
- Licencia no disponible: no se especifica la licencia en los metadatos del Hub ni en la model card, lo que impide confirmar si el uso comercial esta permitido.
- Idiomas no disponibles: no se documenta el soporte multilingue del borrador.
- Dependencia de version: la model card fija una revision concreta del modelo objetivo (`d9e99b0792a5e93b78ea9bea62a68167e36ddd9e`) y una imagen de vLLM con parches, por lo que cambios de version pueden romper la compatibilidad.
- Coste de puesta en marcha: el primer arranque requiere aproximadamente 30 minutos de ajuste de kernels.
- Evaluacion limitada: los resultados provienen del leaderboard de SemiAnalysis y de las pruebas del propio autor; no hay benchmarks independientes publicados en la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa, pero la calidad de la salida depende por completo del modelo objetivo, cuya model card no forma parte de la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celeris-AI/Kimi-K3.1-Pro-CSplash
- Modelo base Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Leaderboard InferenceX de SemiAnalysis: https://inferencex.semianalysis.com/infx/inference/kimi-k31-pro?g_engine=csplash
