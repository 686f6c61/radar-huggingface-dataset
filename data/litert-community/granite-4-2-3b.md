# litert-community/granite-4.2-3b

## Resumen

Granite 4.2-3B es un modelo de lenguaje compacto de IBM, publicado en agosto de 2026, orientado a razonamiento explícito mediante etiquetas think. Se trata de un transformer denso de 3,66 mil millones de parámetros con 40 capas, dimensión oculta de 2560, atención GQA con proporción 40:8, embeddings no atados y un vocabulario de 100 000 tokens. El modelo genera un bloque de razonamiento antes de emitir la respuesta final.

Esta ficha corresponde a la conversión de `litert-community/granite-4.2-3b`, que transforma los pesos originales de IBM al formato `.litertlm` para ejecución en dispositivo mediante el runtime LiteRT-LM de Google. La conversión ofrece dos variantes cuantizadas: una de 2,19 GB en int4 (blockwise-32 con OCTAV en capas lineales y embedding en int8) y otra de 3,76 GB en int8 dinámico. Ambas requieren LiteRT-LM 0.16 o superior.

La relevancia de esta conversión radica en que permite ejecutar un modelo de razonamiento de 3,66B en teléfonos y equipos de escritorio con aceleración GPU (OpenCL en Android, Metal en Apple Silicon, WebGPU en navegador) con delegación completa de operaciones: 1783/1783 nodos delegados en un Galaxy S26 con Adreno. El coste de la cuantización int4 es medible: 11 puntos de GSM8K frente a la referencia bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, hidden 2560, GQA 40:8, embeddings no atados, vocabulario 100k |
| Parametros totales | 3,66B (modelo base); tamano de fichero 2,19 GB (int4) y 3,76 GB (int8) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (presupuesto KV declarado en el bundle) |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con embedding int8; int8 dinamico en lineales y embedding |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 40 capas con atención de consultas agrupadas (40 cabezas de consulta y 8 de clave/valor), dimensión oculta de 2560, embeddings de entrada y salida no atados y un vocabulario de 100 000 tokens. La innovación principal de esta versión 4.2 respecto a la 4.1 del mismo linaje es el modo de razonamiento: el modelo emite un bloque de pensamiento delimitado por etiquetas think antes de la respuesta final, y la plantilla de chat (marcadores ChatML `<|im_start|>`/`<|im_end|>`) prellena la apertura del bloque de pensamiento, igual que la plantilla oficial de IBM.

La conversión a LiteRT-LM añade metadatos específicos: un canal `thought` declarado en el bundle para que el runtime separe el razonamiento de la respuesta y respete un presupuesto de pensamiento (`ThinkingConfig`), y seis firmas de prefill (1024, 256, 64, 16, 4 y 1 tokens). El número de firmas se redujo deliberadamente de once a seis porque cada firma exportada consume memoria del motor independientemente de si se invoca; en la conversión de la familia 4.1, un build con once firmas fue terminado por iOS durante la inicialización del motor Metal. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento explícito en bloque de pensamiento previo a la respuesta.
- Razonamiento matemático de varios pasos (evaluado en GSM8K con cadena de pensamiento 0-shot).
- Separación de razonamiento y respuesta final mediante el canal `thought` del bundle, con soporte de presupuesto de pensamiento en el runtime.
- Ejecución en dispositivo con delegación completa de operaciones en GPU (OpenCL en Android/Adreno, Metal en Apple Silicon, WebGPU en navegador).
- Soporte de backend CPU y GPU en el runtime LiteRT-LM.
- Ejecución en navegador mediante el demo web de LiteRT-LM con WebGPU.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Asistente de razonamiento en teléfono móvil: el bundle int4 (2,19 GB) cabe en un smartphone y alcanza 15,6 tok/s de decodificación en GPU en un Galaxy S26 con Adreno, suficiente para consultas interactivas con razonamiento visible y respuesta separada por el canal `thought`.
- Aplicaciones de matemáticas educativas offline: el modelo resuelve problemas aritméticos de varios pasos con cadena de pensamiento; en int8 alcanza 90,0% en GSM8K, prácticamente paridad con bf16 (91,0%), por lo que es adecuado para tutores sin conexión en dispositivos con 3,76 GB disponibles.
- Chat web sin instalación: el demo de LiteRT-LM carga `granite-4.2-3b_int4.litertlm` (2,19 GB) y lo ejecuta con WebGPU en el navegador, útil para demos, prototipos y validación de casos de uso sin infraestructura de servidor.
- Procesamiento de texto en equipos de escritorio Apple Silicon: en un Mac Studio M4 Max con GPU, el modelo int4 alcanza 85,5 tok/s de decodificación y 237 ms de TTFT, lo que permite integrarlo en herramientas locales de análisis o generación de texto con latencia baja.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en dispositivo, los datos del usuario no salen del terminal, lo que encaja en escenarios sanitarios, jurídicos o corporativos con requisitos de confidencialidad.
- Evaluación y benchmarking de runtimes: las métricas publicadas (decode, prefill, TTFT por plataforma y backend) y el registro edge-compat permiten comparar LiteRT-LM frente a otros runtimes en el mismo hardware y modelo.
- Integración en apps iOS con presupuesto de memoria controlado: el build de seis firmas de prefill y el presupuesto KV de 4096 tokens están diseñados para evitar terminaciones por memoria en iOS durante la inicialización del motor Metal.

## Benchmarks y rendimiento

GSM8K, greedy, 0-shot chain-of-thought, max_tokens 2048, n=100, mismo prompt, harness y extracción de respuesta para todas las filas; las filas LiteRT se ejecutaron en el motor litert-lm 0.16.1 (backend CPU) y se puntuó el texto posterior al canal de pensamiento:

| Configuracion | GSM8K |
|---|---|
| PyTorch bf16 (referencia, MPS) | 91,0% |
| LiteRT int8 | 90,0% (−1) |
| LiteRT int4 (block-32) | 80,0% (−11) |

Un build int4 con bloque de 128 puntúa 81,0% con el mismo protocolo, por lo que el coste de 11 puntos es una propiedad de la cuantización int4 en este modelo y no del tamaño de bloque.

Rendimiento medido en dispositivo (edge-compat, LiteRT-LM 0.16.0, 2026-08-31):

| Plataforma | Backend | Variante | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 (Snapdragon SM8850, Adreno) | GPU | int4 | 15,6 tok/s | 235 tok/s | 940 ms |
| Galaxy S26 | CPU | int4 | 9,8 tok/s | 22 tok/s | 9,28 s |
| Mac Studio M4 Max | GPU | int4 | 85,5 tok/s | 1240 tok/s | 237 ms |
| Galaxy S26 | GPU | int8 | 9,2 tok/s | 241 tok/s | 960 ms |
| Galaxy S26 | CPU | int8 | 7,0 tok/s | 51 tok/s | 4,20 s |
| Mac Studio M4 Max | GPU | int8 | 70,7 tok/s | 1208 tok/s | 244 ms |

En el Galaxy S26 con GPU se delegaron 1783/1783 nodos OpenCL en todas las firmas de prefill y decode, sin operaciones rechazadas. En un iPhone 17 Pro, el fichero int4 pasó la comprobación de 8 preguntas con 7/8 en GPU Metal (init 13,0 s; el fallo es una línea de rima al final de un prompt compuesto de 8 preguntas, que el modelo responde bien por separado en otras plataformas) y 8/8 en CPU (init 5,5 s), con memoria de proceso disponible nunca por debajo de ~4,2 GB.

## Requisitos de hardware

- VRAM/memoria: 2,19 GB para el bundle int4 y 3,76 GB para el int8, más el presupuesto KV de 4096 tokens y la memoria del motor del runtime.
- GPU recomendadas: Adreno (Galaxy S26, Snapdragon SM8850) con OpenCL, Apple Silicon (Mac Studio M4 Max, iPhone 17 Pro) con Metal, y cualquier GPU compatible con WebGPU para el demo de navegador.
- Cabe en GPU de consumo: sí; el int4 está dimensionado para teléfonos y el int8 para equipos con ~4 GB disponibles.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` con `--backend gpu` o CPU, `--cache no`), demo web con WebGPU. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks (15,6 tok/s decode y 940 ms TTFT en Galaxy S26 GPU con int4; 85,5 tok/s y 237 ms en M4 Max GPU con int4).
- Presupuesto de salida: se recomienda al menos 2048 tokens; un modelo de razonamiento truncado a mitad de pensamiento no produce respuesta final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-3b (LiteRT int8) | 3,66B denso | 4096 | 90,0% | Apache 2.0 | `.litertlm`, 3,76 GB |
| granite-4.2-3b (LiteRT int4) | 3,66B denso | 4096 | 80,0% | Apache 2.0 | `.litertlm`, 2,19 GB |
| granite-4.2-3b (bf16 referencia) | 3,66B denso | 4096 | 91,0% | Apache 2.0 | PyTorch/safetensors |
| granite-4.1-3b (no thinking) | misma forma | no disponible | no disponible (coste int4 de −4 puntos reportado) | Apache 2.0 | no disponible |

No se dispone en la información proporcionada de resultados de otros modelos de 3B comparables (por ejemplo, de otras familias) para completar la comparativa.

## Limitaciones y advertencias

- La cuantización int4 cuesta 11 puntos de GSM8K frente a bf16 (80,0% frente a 91,0%); si el dispositivo admite 3,76 GB, el int8 es el build de calidad (90,0%).
- El modelo requiere un presupuesto de salida amplio (≥ 2048 tokens); truncado a mitad de razonamiento no emite respuesta final.
- El contexto está limitado a 4096 tokens por el presupuesto KV del bundle.
- No hay información sobre idiomas soportados; no se debe asumir multilingüismo.
- No se documentan capacidades de tool calling, agentes, visión ni audio en esta conversión.
- Riesgo de alucinación y sesgos: no se aportan datos específicos en la información disponible; aplican las advertencias habituales de un modelo de 3,66B.
- En iPhone 17 Pro con GPU Metal se observó 7/8 en la comprobación de 8 preguntas (fallo en una línea de rima dentro de un prompt compuesto); en CPU fue 8/8.
- El runtime LiteRT-LM 0.16 o superior es obligatorio; versiones anteriores no cargan el bundle.
- La licencia Apache 2.0 permite uso comercial, pero la conversión es de la comunidad `litert-community` y no de IBM; conviene verificar la model card del modelo base para condiciones adicionales.
- El número de firmas de prefill está limitado a seis por restricciones de memoria del motor en iOS; no se debe asumir soporte de firmas adicionales.

## Enlaces

- Hugging Face (conversión LiteRT): https://huggingface.co/litert-community/granite-4.2-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/granite-4.2-3b
- Registro edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int4/CARD.md
- Registro edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int8/CARD.md
