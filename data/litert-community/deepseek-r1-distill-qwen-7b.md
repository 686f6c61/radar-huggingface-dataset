# litert-community/DeepSeek-R1-Distill-Qwen-7B

## Resumen

DeepSeek-R1-Distill-Qwen-7B en formato LiteRT-LM es una conversión cuantizada del modelo de razonamiento DeepSeek-R1-Distill-Qwen-7B, publicada por la comunidad litert-community para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google, el motor que sucede a TensorFlow Lite. El modelo base es un Qwen2.5-7B destilado con trazas de razonamiento de DeepSeek-R1, por lo que emite una cadena de pensamiento entre etiquetas think antes de la respuesta final.

La conversión emplea cuantización de pesos int4 por bloques de 32 con recorte óptimo OCTAV y embeddings en INT8, lo que reduce el artefacto a unos 4,53 GB y permite inferencia con aritmética entera en Mac, Android de gama alta (12 GB o más de RAM) y navegadores con WebGPU. La ventana de contexto de la caché KV es de 4096 tokens.

Su relevancia radica en que demuestra que un modelo de razonamiento de 7B puede ejecutarse íntegramente en local sin GPU de centro de datos: en un Mac Studio con M4 Max alcanza 79,1 tok/s de decodificación y 393 ms de TTFT, y en un Galaxy S26 alrededor de 8,6 tok/s. La licencia MIT del artefacto (el base Qwen2.5 es Apache-2.0) facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B destilado de DeepSeek-R1) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (caché KV configurada `ekv4096`) |
| Tipos de cuantizacion | Pesos int4 blockwise (bloque 32) con OCTAV, simétrico; embeddings INT8; cómputo entero |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo base Qwen2.5 Apache-2.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-7B, un Qwen2.5-7B afinado por DeepSeek con datos de destilación procedentes de DeepSeek-R1 para incorporar comportamiento de razonamiento explícito. El modelo genera una secuencia de pensamiento entre etiquetas think antes de la respuesta, lo que mejora el rendimiento en tareas matemáticas y lógicas a costa de un mayor número de tokens generados.

La conversión a LiteRT-LM se realizó con la herramienta oficial `litert-torch` (antes `ai-edge-torch`) sin forks ni código personalizado. Los pesos se cuantizaron a int4 con bloques de 32 elementos, recorte óptimo OCTAV y esquema simétrico, mientras que los embeddings se mantienen en INT8. La revisión del 6 de octubre de 2026 reescribió el grafo de prefill/decode para aplicar composites GPU (`odml.cache_update`, `odml.runtime_bmm`), añadió un tensor de firma `param_tensor` y una firma `prefill_16` que comparte buffers de pesos con `prefill_128`. El archivo de 4.533.682.160 bytes tiene sha256 `050787a59d80acf064ed71209e45a28a7ae734a06f409f271751f254643216e1`.

## Capacidades

- Generación de texto con razonamiento explícito mediante cadena de pensamiento en etiquetas think.
- Razonamiento matemático y lógico: en la validación del autor, 28/30 aciertos en GSM8K con decodificación greedy y máximo de 2048 tokens.
- Generación de código y resolución de problemas técnicos (heredadas del base Qwen2.5 destilado).
- Ejecución en dispositivo con aritmética entera: Mac (GPU Metal), Android con 12 GB o más de RAM (CPU y GPU) y navegador con WebGPU.
- Copia fiable de cadenas numéricas largas con el archivo `long_prompt_fix` (48 dígitos copiados correctamente en los 9 prompts de prueba).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con LiteRT-LM en un Mac con chip Apple Silicon para resolver problemas matemáticos y de lógica sin enviar datos a la nube, aprovechando los 79,1 tok/s de decodificación medidos en M4 Max.
- Aplicaciones Android de alta gama: integrar el modelo mediante `com.google.ai.edge.litert:litert` en dispositivos con 12 GB o más de RAM para ofrecer resúmenes y resolución de problemas offline.
- Demostraciones web sin servidor: usar el archivo de 4,53 GB cargado con WebGPU en la demo de chat de LiteRT-LM para permitir pruebas interactivas del modelo directamente desde el navegador.
- Análisis de documentos cortos con razonamiento: con la ventana de 4096 tokens, procesar facturas, informes o extractos y verificar cálculos paso a paso, usando el archivo `long_prompt_fix` cuando los prompts superen los 2048 tokens.
- Prototipado de agentes de razonamiento en edge: servir como componente de razonamiento en pipelines locales donde la privacidad impide usar APIs en la nube y el hardware no dispone de GPU dedicada.
- Evaluación comparativa de cuantización: usar el modelo como referencia para medir el impacto de int4 blockwise con OCTAV frente al modelo original en fp16 en tareas de GSM8K y copia de números largos.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| GSM8K (30 preguntas, greedy, max 2048 tokens) | 28/30 (archivo nuevo) frente a 27/30 (archivo anterior) | McKemar p = 1.0 |
| Copia de número de 48 dígitos | 9/9 prompts correctos (`long_prompt_fix`) frente a 0/9 (archivo original) | Prompts de 2300-3600 tokens, Mac Studio M4 Max, LiteRT-LM 0.21.0 |
| Sanity check de 8 preguntas | 8/8 en ambos archivos | CPU y GPU |
| Decodificación en Galaxy S26 (GPU) | 8,6 tok/s; prefill 88 tok/s; TTFT 11,75 s; 1268 ops delegadas | LiteRT-LM prebuilt-adac974b, 2026-10-05 |
| Decodificación en Galaxy S26 (CPU) | 8,4 tok/s; prefill 33 tok/s; TTFT 30,99 s | LiteRT-LM prebuilt-adac974b, 2026-10-05 |
| Decodificación en Mac Studio M4 Max (GPU) | 79,1 tok/s; prefill 675 tok/s; TTFT 393 ms; 1268 ops delegadas | LiteRT-LM 0.17.1, 2026-10-05 |
| Fidelidad de conversión | Error de 4e-7 frente al original en Galaxy S26 | `litert_torch.convert` sin modificar, LiteRT 2.2.0, Android 16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 4,53 GB (4,54 GB el `long_prompt_fix`); requiere un dispositivo con 12 GB o más de RAM en Android y no cabe en iPhone ni en teléfonos de 8 GB (el presupuesto es de 4 GB).
- GPU recomendadas: Apple Silicon (Mac Studio M4 Max medido); GPU integrada de Galaxy S26; WebGPU en navegador; no requiere GPU de centro de datos.
- Consumer GPU: sí, en Mac con Apple Silicon; en Android de gama alta; no en teléfonos de 8 GB.
- Despliegue: runtime LiteRT-LM (`litert-lm`), librería Android `com.google.ai.edge.litert:litert`, demo web con WebGPU. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: ver tabla de benchmarks (Mac Studio M4 Max: 79,1 tok/s decode, 675 tok/s prefill, 393 ms TTFT; Galaxy S26: 8,6 tok/s decode en GPU, 8,4 tok/s en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/DeepSeek-R1-Distill-Qwen-7B | 7B | 4096 | `.litertlm` int4 | MIT | Optimizado para LiteRT-LM; ejecución on-device |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | Contexto del base Qwen2.5 (no detallado aquí) | safetensors | MIT | Modelo original en fp16/bf16, requiere GPU o RAM mayor |
| Otros modelos de 7B en formato GGUF | ~7B | Variable | GGUF | Variable | Se ejecutan con llama.cpp; no disponibles en esta ficha |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El archivo `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096.litertlm` puede copiar mal números largos o entrar en repeticiones en GPU cuando el prompt supera aproximadamente 2048 tokens, sin mostrar error; se recomienda usar la variante `long_prompt_fix` en esos casos.
- No cabe en iPhone ni en teléfonos con 8 GB de RAM.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos extensos o conversaciones muy largas.
- La cuantización int4 introduce pérdida de precisión: en la comparación con activaciones fp16 en GPU, 21 de 30 respuestas GSM8K quedaron byte-idénticas frente al archivo anterior.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados; la cadena de pensamiento puede contener pasos incorrectos aunque la respuesta final parezca plausible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en castellano antes de usarlo en producción.
- La licencia MIT del artefacto convive con la licencia Apache-2.0 del base Qwen2.5; revisar condiciones de atribución en uso comercial.
- Las pruebas de velocidad se realizaron en dispositivos concretos (Galaxy S26, Mac Studio M4 Max); no se midió en teléfonos el archivo `long_prompt_fix`.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-7B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/DeepSeek-R1-Distill-Qwen-7B
- Ficha de pruebas edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/deepseek-r1-distill-qwen-7b-q4-block32-ekv4096/CARD.md
- Resultados Android de referencia: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Archivo cuantizado principal: https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-7B/blob/main/DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096.litertlm
- Archivo para prompts largos en GPU: https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-7B/blob/main/DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096_long_prompt_fix.litertlm
