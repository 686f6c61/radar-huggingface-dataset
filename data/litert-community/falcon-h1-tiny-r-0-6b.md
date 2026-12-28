# litert-community/Falcon-H1-Tiny-R-0.6B

## Resumen

Falcon-H1-Tiny-R-0.6B en formato LiteRT-LM es una conversión del modelo base tiiuae/Falcon-H1-Tiny-R-0.6B, publicada por la comunidad litert-community para inferencia en dispositivos (on-device) mediante el runtime LiteRT-LM de Google. Se trata de un modelo de 0,6B parámetros con arquitectura híbrida que combina atención con consultas agrupadas (GQA) y barrido selectivo Mamba2 en paralelo en sus 44 capas, lo que reduce el coste de memoria frente a un transformer puro.

La variante "R" es un modelo de razonamiento: abre de forma autónoma un bloque de razonamiento delimitado por etiquetas think antes de responder, y el archivo declara el canal de pensamiento para que el runtime separe razonamiento y respuesta y permita limitar el presupuesto de pensamiento con `--thinking-budget`. El peso publicado es una cuantización int8 dinámica en las capas lineales FC, con tabla de embeddings externalizada y mantenida en coma flotante para no degradar el razonamiento.

Su relevancia actual reside en que ofrece capacidades de razonamiento de un modelo de 0,6B en 873 MB, ejecutable en móviles (Galaxy S26, Pixel 8a, iPhone 17 Pro) con delegación completa de los 6566 operadores en GPU y velocidades de decodificación de 16 a 23 tok/s en dispositivos de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GQA y Mamba2 (barrido selectivo) en paralelo por capa, 44 capas |
| Parametros totales | 0,6B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se exportan firmas de prefill multi-longitud de 1 a 1024 tokens) |
| Tipos de cuantizacion | int8 dinámica en lineales FC; embeddings en float; convoluciones y scan en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | No disponible |
| Licencia | falcon-llm-license (other) |
| Formato de pesos | .litertlm (LiteRT-LM), 873 MB |

## Arquitectura y entrenamiento

El modelo base es Falcon-H1-Tiny-R, una arquitectura híbrida en la que cada una de las 44 capas ejecuta en paralelo una rama de atención con consultas agrupadas (GQA) y una rama de barrido selectivo Mamba2. Cada capa mantiene estado KV más un estado recurrente de convolución/SSM de tamaño constante, lo que evita el crecimiento lineal de la caché KV característico de los transformers puros. Esta combinación procede de la familia Falcon-H1 de TII (Technology Innovation Institute), que incluye las variantes 0.5B, 1.5B, 1.5B-Deep y 3B-Instruct.

La conversión a LiteRT-LM aplica un parche de caché híbrida específico de la familia y un empaquetado orientado a razonamiento. La receta de cuantización es int8 dinámica únicamente en las capas lineales FC, manteniendo la tabla de embeddings en coma flotante y separada en una sección propia para CPU, de modo que el grafo del decodificador pueda delegarse íntegramente en GPU. El archivo declara el canal `thought` y una plantilla de chat actualizada el 2026-09-21 para aceptar la forma de partes de contenido 0.18, manteniendo pesos, tokenizador y metadatos del ejecutor idénticos byte a byte. Los tokens de parada son `<|end_of_text|>` (11) y `<|im_end|>` (228), tomados de la configuración de generación original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento explícito: el modelo abre un bloque delimitado por etiquetas think antes de responder, y el runtime separa el razonamiento en un canal `thought`.
- Control del presupuesto de razonamiento mediante `--thinking-budget` (verificado con un límite de 16 tokens que corta el razonamiento exactamente en ese punto).
- Razonamiento lógico y matemático: en la comprobación de 8 preguntas, todos los ítems de razonamiento, lógica y matemáticas pasan en todos los backends probados.
- Inferencia en dispositivo con delegación completa de operadores en GPU (6566 de 6566 operadores delegados en Galaxy S26 y Pixel 8a).
- Ejecución en múltiples backends: CPU y GPU en macOS, CPU y Metal en iPhone.
- Prefill multi-longitud (firmas de 1 a 1024 tokens) para que el runtime elija bloques ajustados.
- No se han documentado en la información disponible capacidades de tool calling, function calling, uso de agentes, visión, audio ni multilingüismo.

## Casos de uso

- Asistentes conversacionales en aplicaciones móviles: el modelo cabe en 873 MB y se ejecuta íntegramente en el dispositivo con delegación completa en GPU, lo que permite ofrecer respuestas razonadas sin enviar datos a la nube. En iPhone 17 Pro alcanza 22,8 tok/s de decodificación y en Galaxy S26 16,1 tok/s.
- Razonamiento matemático offline en dispositivos: el modelo resuelve problemas aritméticos y de lógica (17 × 23, 17 + 25) con razonamiento visible y presupuesto acotado, útil para aplicaciones educativas o de cálculo sin conectividad.
- Automatización de flujos en el borde con latencia controlada: con TTFT de 760 ms en Galaxy S26 y 0,13 s en Apple M4 Max (GPU), es adecuado para interacciones donde el tiempo de primera respuesta es crítico.
- Prototipado de pipelines de razonamiento con trazabilidad: al separar el razonamiento en el canal `thought`, permite auditar la cadena de pensamiento del modelo en aplicaciones de depuración o evaluación.
- Aplicaciones de privacidad por diseño: el procesamiento local en móviles permite manejar consultas sensibles sin salida de datos a servidores externos.
- Evaluación comparativa de cuantización en el borde: el repositorio documenta protocolos reproducibles (GSM8K con 100 preguntas, comprobaciones de 8 preguntas) que sirven como referencia para validar otras conversiones LiteRT-LM.
- Despliegue en entornos con restricciones de memoria: el estado recurrente de tamaño constante de Mamba2 reduce la huella de caché frente a transformers equivalentes, lo que facilita su uso en dispositivos con memoria limitada.

## Benchmarks y rendimiento

Rendimiento en Apple M4 Max con `litert-lm benchmark`, `-p 256 -d 256 --runs 3 --cache no`:

| Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|
| GPU | 2216 tok/s | 97,8 tok/s | 0,13 s |
| CPU | 381 tok/s | 47,8 tok/s | 0,69 s |

Rendimiento en dispositivo (arranque en frío, ejecuciones únicas, prompt compuesto de 148 tokens):

| Dispositivo | Backend | Prefill | Decode | TTFT (frío) |
|---|---|---|---|---|
| Galaxy S26 | GPU | 310 tok/s | 16,1 tok/s | 760 ms |
| iPhone 17 Pro | GPU | 260 tok/s | 22,8 tok/s | 12,88 s |
| Pixel 8a | GPU | No disponible | No disponible | No disponible (6566 ops delegados) |

Corrección:

| Prueba | Resultado |
|---|---|
| GSM8K (100 preguntas, greedy, presupuesto 2048, puntuadas tras etiquetas think) | 76/100 (int8 LiteRT-LM) frente a 71/100 (bf16 PyTorch), 64 correctas en ambos |
| Comprobación de 8 preguntas (litert-lm 0.16.0, presupuesto 2048) | Mac CPU 6/8, Mac GPU 7/8, iPhone CPU 6/8, iPhone Metal 6/8 |

Los fallos de la comprobación de 8 preguntas corresponden a dos ítems de recuerdo factual ("capital de Japón", "gracias en francés") que el modelo bf16 también falla bajo perturbaciones de una sola palabra en el prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo int8 ocupa 873 MB; el repositorio completo suma 2,6 GB. No se publica un desglose de memoria por componente.
- GPU recomendadas: Apple M4 Max (referencia de benchmark, 97,8 tok/s de decodificación en GPU), GPU móviles de Galaxy S26 e iPhone 17 Pro con Metal. No se especifican modelos de GPU de escritorio ni de centro de datos.
- Cabida en GPU de consumo: no se han publicado resultados para GPU de consumo como RTX 4090; con 873 MB en int8 el modelo es compatible con dispositivos de memoria muy reducida, pero no hay mediciones al respecto.
- Opciones de despliegue: LiteRT-LM >= 0.16 exclusivamente (formato .litertlm); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: Galaxy S26 con 310 tok/s de prefill, 16,1 tok/s de decodificación y 760 ms de TTFT; iPhone 17 Pro con 260 tok/s de prefill, 22,8 tok/s de decodificación y 12,88 s de TTFT en frío; Apple M4 Max con 2216 tok/s de prefill y 97,8 tok/s de decodificación en GPU. El check de 8 preguntas muestra 6/8 o 7/8 según backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon-H1-Tiny-R-0.6B (este, LiteRT-LM int8) | 0,6B | No disponible | GSM8K 76/100 | falcon-llm-license | LiteRT-LM >= 0.16 |
| tiiuae/Falcon-H1-Tiny-R-0.6B (bf16 PyTorch) | 0,6B | No disponible | GSM8K 71/100 | falcon-llm-license | PyTorch estándar |
| Falcon-H1-0.5B (familia, conversión LiteRT-LM) | 0,5B | No disponible | No disponible | falcon-llm-license | LiteRT-LM |
| Falcon-H1-1.5B-Instruct (familia, conversión LiteRT-LM) | 1,5B | No disponible | No disponible | falcon-llm-license | LiteRT-LM |
| Falcon-H1-3B-Instruct (familia, conversión LiteRT-LM) | 3B | No disponible | No disponible | falcon-llm-license | LiteRT-LM |

No se dispone de datos de benchmark publicados para las variantes 0.5B, 1.5B, 1.5B-Deep y 3B-Instruct en la información proporcionada, por lo que la comparación de rendimiento se limita a las dos versiones de 0,6B.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación y fragilidad factual: a esta escala, el modelo falla ítems de recuerdo factual simple ("capital de Japón", "gracias en francés") y el modelo bf16 también los falla bajo perturbaciones mínimas del prompt.
- Estabilidad del razonamiento bajo cuantización: la tabla de embeddings en int8 desestabiliza el razonamiento (pensamiento desbocado y cambios en decodificación greedy), motivo por el cual el embedder se mantiene en coma flotante; cualquier recuantización de esa tabla debe validarse.
- Advertencia crítica de runtime: en LiteRT-LM 0.18.0, reutilizar un mismo Engine para una segunda conversación reutiliza el estado recurrente de la conversación anterior y produce respuestas incorrectas (documentado con la pregunta del color del cielo respondida como "white" frente a "blue" con un Engine nuevo). La corrección se integró en main el 2026-11-03 (commit e1f86b05) y está en la versión v0.20.0, pero este modelo no se probó con Engine compartido en v0.20.0. Se recomienda crear un Engine por conversación.
- Restricciones de licencia: falcon-llm-license con términos y condiciones propios; no es una licencia permisiva estándar y deben revisarse las condiciones de uso comercial enlazadas antes de producción.
- Dependencia de versión: requiere litert-lm >= 0.16; no hay indicación de compatibilidad con otros runtimes de inferencia.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: las firmas de prefill cubren de 1 a 1024 tokens, pero no se documenta el máximo de contexto soportado en generación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Falcon-H1-Tiny-R-0.6B
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-0.6B
- Repositorio de LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue de LiteRT-LM sobre estado recurrente entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit de corrección en LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Ficha edge-compat del modelo: https://github.com/john-rocky/edge-compat/blob/main/cards/falcon-h1-tiny-r-0.6b-int8/CARD.md
- Términos y condiciones de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Conversión Falcon-H1-3B-Instruct (familia): https://huggingface.co/litert-community/Falcon-H1-3B-Instruct
