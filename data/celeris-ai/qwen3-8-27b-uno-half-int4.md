# Celeris-AI/Qwen3.8-27B-Uno-Half-int4

## Resumen

Qwen3.8-27B-Uno-Half-int4 es un modelo borrador (*draft model*) para decodificacion especulativa, desarrollado por Celeris-AI. No es un modelo generativo autonomo: es el borrador de auto-verificacion (*self-drafting*) de media profundidad del verificador Qwen3.8-27B, cuantizado a int4 con GPTQ. Acompana al articulo *Making Self-Drafting Fast on a Hybrid Model: A Study of Uno on Qwen3.8-27B* (Li Wan, Wentao Lu y Jesse Clark, Celeris).

La propuesta tecnica consiste en conservar solo 32 de las 64 capas del verificador (capas 0-3 y 36-63) y sustituir las capas 4-35 por un mapa lineal aprendido denominado *bridge* (`h_36 = h_4 + h_4 @ W + c`). Los adaptadores LoRA se fusionan en los pesos en FP32 y el resultado se cuantiza a int4 con GPTQ, con una escala bf16 por cada 128 entradas. Los pesos int4 ocupan 6,28 GB y el repositorio completo 7,9 GB.

Su relevancia es practica: permite acelerar la inferencia de Qwen3.8-27B con decodificacion especulativa sin necesidad de un modelo borrador independiente, alcanzando hasta 3,63x la velocidad de la decodificacion autorregresiva en un H200 con una sola peticion. La licencia es Apache-2.0, igual que la del verificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (verificador Qwen3.8-27B) con borrador de media profundidad: 32 capas conservadas (0-3 y 36-63) mas un bridge lineal |
| Parametros totales | No disponible (el repo pesa 7,9 GB; los pesos int4 ocupan 6,28 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de servicio usa `--max-model-len 8192` |
| Tipos de cuantizacion | Int4 GPTQ (uint4b8, escalas bf16 cada 128 entradas); copia int8 de los pesos fusionados para mas de 32 filas de borrador; cabeza de salida en fp8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`draft-int4.safetensors`, `adapter.safetensors`, `bridge.safetensors`) |

## Arquitectura y entrenamiento

El borrador deriva del verificador Qwen3.8-27B, un modelo hibrido de 27.000 millones de parametros. Uno-Half conserva las capas 0-3 y 36-63 y reemplaza las capas 4-35 por un bridge lineal aprendido de dimension 5120x5120: `h_36 = h_4 + h_4 @ W + c`, donde `W` esta en bf16 y `c` en fp32. Los adaptadores LoRA se fusionan en los pesos mediante `W' = W + 64 · B @ A`, calculado en FP32, y despues `W'` se cuantiza a int4 con GPTQ. Las matrices de Hessian se estiman a partir de pasadas del verificador sobre 128 secuencias reservadas de 1.024 tokens.

El repositorio incluye tambien el adaptador LoRA de 32 capas sin fusionar en fp32 (`adapter.safetensors`, `adapter.json`), que el sistema de servicio usa para construir una copia int8 de los pesos fusionados cuando hay mas de 32 filas de borrador, ya que por encima de ese umbral una matriz int4 resulta mas lenta que una int8. La cabeza de salida es una copia fp8 de la cabeza del verificador. El numero de tokens borrador y el arbol de verificación se adaptan al numero de peticiones activas: 16 tokens y 8 hojas hermanas con 1-2 peticiones, 7 tokens con 3-8, 6 con 9-16 y 4 con 17 o mas. Las hojas hermanas solo son exactas en decodificacion greedy; con muestreo, los 16 tokens se verifican como cadena.

## Capacidades

- Generacion de texto y razonamiento como borrador del verificador Qwen3.8-27B (no es un modelo autonomo: requiere el verificador y el stack `vllm-uno`).
- Decodificacion especulativa con verificacion en arbol exacta para greedy decoding y verificacion en cadena para muestreo.
- Auto-borrador (*self-drafting*): no necesita un modelo borrador independiente.
- Ajuste dinamico del numero de tokens borrador y de las hojas hermanas segun la concurrencia de peticiones.
- Modo *thinking* soportado a traves del verificador (los resultados del articulo se reportan con thinking on y off).
- Capacidades multilingues: no disponibles (heredadas del verificador, no documentadas en esta ficha).
- Tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de Qwen3.8-27B con baja concurrencia: con 1-2 peticiones activas el borrador emite 16 tokens y 8 hojas hermanas, logrando hasta 3,63x la velocidad autorregresiva en un H200. Adecuado para cargas interactivas de un solo usuario o pocos usuarios.
- Despliegue de chat con modo thinking: el articulo reporta 4,85 tokens confirmados por ronda con thinking on, lo que reduce la latencia percibida en respuestas largas de razonamiento.
- Generacion de codigo en pipelines de CI/CD con peticiones secuenciales: la decodificacion especulativa acelera la generacion de parches y tests cuando el trafico es bajo, aunque no hay datos de tool calling en esta ficha.
- Evaluacion comparativa de metodos de decodificacion especulativa: el checkpoint incluye `uno_config.json` con todos los ajustes usados en el articulo, util para reproducir experimentos frente a DFlash2 o decodificacion autorregresiva.
- Investigacion sobre borradores de media profundidad: el repositorio separa pesos int4, adaptador LoRA sin fusionar y bridge, lo que permite estudiar el efecto de la cuantizacion y de la fusion LoRA (`gptq_report.json` da el error relativo por modulo).
- Servicio con muestreo: los 16 tokens se verifican como cadena, por lo que puede usarse en escenarios de generacion creativa o diversa con temperatura, aunque las hojas hermanas no aplican.
- Prototipado en un unico H200 (sm_90a): el stack `vllm-uno` esta compilado para esa GPU con CUDA 13.0, lo que encaja en entornos de investigacion con un solo acelerador.

## Benchmarks y rendimiento

Resultados del articulo en un H200 con una peticion, decodificacion greedy:

| Metrica | Thinking on | Thinking off |
|---|---|---|
| Aceleracion frente a autorregresiva | 3,63x | 3,85x |
| Frente a DFlash2 tal como se publico | 9,6% mas rapido | 1,0% mas rapido |
| Tokens confirmados por ronda (1.055 prompts) | 4,85 | 5,23 |
| Longitud de aceptacion frente a Uno-Full | 84% | 84% |

Con 4 o mas peticiones concurrentes, el sistema deja de ser mas rapido que DFlash2 tal como se publico. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: los pesos int4 ocupan 6,28 GB; el repositorio completo 7,9 GB. Hay que sumar la memoria del verificador Qwen3.8-27B y las reservas de KV cache.
- GPU recomendadas: el articulo y los kernels Uno estan construidos para una H200 (sm_90a) con CUDA 13.0. No hay datos de rendimiento en otras GPU.
- GPU de consumo: no disponible; no se documenta soporte en RTX 4090 ni similares.
- Despliegue: exclusivamente mediante `ai-celeris/vllm-uno` (vLLM 0.30.0 con el metodo Uno). El ejemplo de servicio usa `--speculative-config '{"method": "uno", "model": "Celeris-AI/Qwen3.8-27B-Uno-Half-int4"}'`, `--max-model-len 8192`, `--gpu-memory-utilization 0.85` y `--no-enable-prefix-caching`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras absolutas; solo las aceleraciones relativas del articulo.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uno-Half-int4 | Borrador int4, 32 capas | No disponible (6,28 GB en int4) | No disponible (ejemplo con 8192) | 3,63x autorregresiva (thinking on); 84% de la aceptacion de Uno-Full | Apache-2.0 |
| Qwen3.8-27B-Uno-Half | Borrador sin cuantizar, 32 capas | No disponible | No disponible | Referencia de aceptacion (Uno-Full = 100%) | Apache-2.0 |
| Qwen3.8-27B-Uno-Full | Borrador de profundidad completa | No disponible | No disponible | 100% de longitud de aceptacion | Apache-2.0 |
| DFlash2 (tal como se publico) | Borrador alternativo | No disponible | No disponible | 9,6% mas lento con thinking on; 1,0% mas lento con thinking off; mas rapido a partir de 4 peticiones | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador Qwen3.8-27B y el stack `vllm-uno`; la model card marca `inference: false`.
- Las hojas hermanas del arbol de verificacion solo son exactas en decodificacion greedy; con muestreo se verifica una cadena de 16 tokens.
- A partir de 4 peticiones concurrentes el sistema deja de ser mas rapido que DFlash2 tal como se publico, por lo que no es adecuado para servidores de alta concurrencia.
- Por encima de 32 filas de borrador se cambia a una copia int8 de los pesos fusionados, construida al cargar desde el adaptador y el verificador: mayor coste de arranque y de memoria.
- Los kernels Uno estan compilados para sm_90a (H200) con CUDA 13.0; no hay garantia de funcionamiento en otras arquitecturas.
- La cuantizacion int4 GPTQ introduce error relativo por modulo (documentado en `gptq_report.json`), que puede reducir la tasa de aceptacion frente al borrador sin cuantizar.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada; dependen del verificador.
- El articulo es un preprint arXiv (enlace pendiente en la model card); los resultados no estan revisados por pares.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celeris-AI/Qwen3.8-27B-Uno-Half-int4
- Modelo base (Uno-Half): https://huggingface.co/Celeris-AI/Qwen3.8-27B-Uno-Half
- Verificador: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion Uno on Qwen3.8-27B: https://huggingface.co/collections/Celeris-AI/uno-on-qwen38-27b-6b23382ef52c855411cfa2db
- Stack de servicio vllm-uno: https://github.com/ai-celeris/vllm-uno
- Articulo: arXiv, enlace pendiente segun la model card (no disponible)
