# bikramjitsarkar/V-AI-35B-A3B

## Resumen

V-AI-35B-A3B es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Qwen, publicado por Vikramjit Sarkar bajo licencia Apache 2.0. Se soporta sobre la misma arquitectura Mixture of Experts del modelo base: 256 expertos con 8 activos, 40 capas, 1.048.576 tokens de contexto y cuantizacion FP8. El ajuste se ha realizado mediante una LoRA de rango 32 sobre los pesos FP8, posteriormente fusionada en el modelo completo.

El modelo esta especializado en tareas de codigo, correccion de errores, uso de herramientas (tool calling) y razonamiento multilingue, con capacidades de vision y entrada image-text-to-text. El entrenamiento partio de 474 ejemplos verificados de codigo y bug-fixing (generados localmente por el modelo base) y tareas multi-paso de navegador, web y ficheros. Es relevante por su enfoque practico: un ajuste pequeno y comedido (474 ejemplos, LoRA de rango 32) que no obstante conserva la ventana de 1M de contexto y los 256 expertos del modelo base, y porque anade control explicito de razonamiento mediante `reasoning_effort` con valores `high`, `low` y `off`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con codificador de vision; 256 expertos, 8 activos; transformer causal |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (35B segun la model card, mas embeddings n-gram de 20B y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 en el repo principal; GGUF (4-bit, 8-bit, 2-bit) en repos externos del mismo autor |
| Idiomas soportados | `en` (ingles) segun tags y metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repos derivados |

## Arquitectura y entrenamiento

Arquitectura Mixture of Experts de 40 capas con 256 expertos y 8 activos por token, codificador de vision y soporte de prediccion multi-token (MTP) con 2B de parametros adicionales. La model card declara 35B de parametros con 3B activos, mas 20B de embedding n-gram; los metadatos del Hub registran 56.823.261.843 parametros de peso totales. El modelo se precio en FP8 y reutiliza la misma arquitectura y formato de ficheros que Qwen4-35B-A3B-FP8.

El ajuste se realizo con una LoRA de rango 32 aplicada sobre los pesos FP8 y fusionada despues en el modelo completo. La estrategia de datos fue restrictiva: se seleccionaron tareas de codigo y bug-fixing que el modelo base resolvia entre 1 y 3 veces de cada 4, y se entrenaron solo las respuestas que pasaban los tests. Cuando varias respuestas pasaban, se conservaba la de longitud intermedia, para ensenar razonamiento suficiente sin exceso. Se anadieron tareas reales de herramientas en varios pasos (web, navegador y ficheros). El conjunto total son 474 ejemplos verificados, generados localmente por el modelo base; las tareas de codigo provienen de los splits de entrenamiento, validacion y prompt de MBPP. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento con control explicito mediante `reasoning_effort` (`high` por defecto, `low`, `off`).
- Codigo y correccion de errores; el ajuste esta orientado a coding y bug-fixing.
- Tool calling y function calling, con ejemplos de tareas multi-paso de utilidades.
- Agentes y razonamiento multi-paso: tareas de navegador, web y manejo de ficheros.
- Capacidades de vision e entrada image-text-to-text.
- Ventana de contexto de 1.048.576 tokens.
- Capacidades multilingues: los metadatos declaran exclusivamente ingles (`en`).
- Control de thinking mediante `reasoning_effort`; `preserve_thinking` desactivado por defecto, a diferencia del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno con hasta 1.048.576 tokens de contexto, por lo que puede mantener historiales largos de calidad e incidencias sin truncado.
- Generacion y revision de codigo en produccion: es un fine-tune orientado a coding y bug-fixing, entrenado con tareas de MBPP; puede integrarse en pipelines de revision de PR o CI para proponer parches verificables.
- Agentes de automatizacion con herramientas: soporta function calling y tareas multi-paso de web, navegador y ficheros, adecuado para agentes operativos que encadenen llamadas a APIs.
- Asistentes de programacion con adjuntos de imagen: el codificador de vision y el pipeline image-text-to-text permiten comentar capturas de pantalla de errores, diagramas o mockups junto al codigo.
- Analisis documental con contexto largo: la ventana de 1M tokens permite procesar repositorios, manuales o expedientes extensos en una sola pasada para extraccion y resumen.
- Codificacion assistida con despliegue economico en computo: con solo 3B de parametros activos, el modelo se puede servir en vLLM o SGLang con throughput alto sin necesidad de hardware de multiples GPUs de 80 GB.
- Generacion de codigo con nivel de razonamiento configurable: `reasoning_effort` permite usar `low` para completados rapidos y `high` para depuracion compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina GGUF del mismo autor para los resultados de pruebas.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 del repo ocupan aproximadamente 60,2 GB; hacen falta alrededor de 64 GB de memoria para inferencia y mas para manejar el contexto de 1M tokens. Las variantes GGUF en repos del autor son de 4-bit y 8-bit para el modelo base, y de 17,9 GB (V AI Lite) y 15,0 GB (V AI Mini) en 2 bits.
- GPU recomendadas: GPUs de 80 GB (H100, A100 80GB) para el FP8 completo; para la variante GGUF de 4-bit basta vRAM en el rango de 24 a 48 GB.
- GPU de consumo: las variantes GGUF de 4 y 2 bits son las indicadas para PC domestico segun el propio autor; el repo FP8 no esta pensado para ese caso.
- Opciones de despliegue: vLLM y SGLang (misma arquitectura y formato que Qwen4-35B-A3B-FP8), transformers, llama.cpp y Ollama con las variantes GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Sampling recomendado por el autor: `temperature=1.0`, `top_p=0.95`, `top_k=20`; para coding, `temperature=0.6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Categoria |
|---|---|---|---|---|
| V-AI-35B-A3B | 35B (3B activos) + 20B embedding n-gram + 2B MTP | 1.048.576 | Apache 2.0 | MoE vision-texto, fine-tune de Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | mismos parametros que V-AI | 1.048.576 | Apache 2.0 | MoE vision-texto, sin ajuste de codigo/herramientas |
| V AI Lite (2-bit GGUF) | derivado del mismo modelo base | no disponible | Apache 2.0 | variante reducida en 17,9 GB |
| V AI Mini (2-bit GGUF) | derivado del mismo modelo base | no disponible | Apache 2.0 | variante reducida en 15,0 GB |

No se dispone de benchmarks publicados para comparar rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (474 ejemplos); el ajuste puede sobreespecializar y degradar capacidades generales del modelo base.
- Idioma: los metadatos solo declaran `en`; no hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinacion: como cualquier modelo generativo, y especialmente en tareas de codigo, los resultados deben verificarse antes de usarlos; el propio autor lo advierte.
- No hay resultados de benchmarks publicados en esta ficha; no se puede validar quantitativamente la mejora frente al modelo base.
- Restricciones de licencia: Apache 2.0, uso personal y comercial permitido; las tareas de codigo provenen de MBPP (CC BY 4.0), por lo que conviene revisar obligaciones de atribucion.
- El repo principal en FP8 ronda los 60,2 GB y no es adecuado para ejecucion local en PC; el autor redirige a los GGUF.
- `preserve_thinking` esta desactivado por defecto en el chat template, tokenizer y processor, a diferencia del modelo base: cambiar ese comportamiento requiere reconfiguracion.
- La diferencia entre los 35B declarados en la model card y los 56.823.261.843 parametros de los metadatos del Hub debe tenerse en cuenta al estimar requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Variante GGUF: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- V AI Lite (2-bit GGUF): https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- V AI Mini (2-bit GGUF): https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Guia de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- V Studio: https://myvstudio.xyz
- YouTube del autor: https://www.youtube.com/@IamVikramjit
- GitHub del autor: https://github.com/VikramjitSarkar
- X del autor: https://x.com/VikramjitSarkar
- Discord: https://discord.gg/C2HHMeweh9
- Apoyo al autor: https://buymeacoffee.com/vikramjit
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
