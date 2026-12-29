# bikramjitsarkar/V-AI-35B-A3B

## Resumen

V-AI-35B-A3B es un modelo de lenguaje causal con encoder de vision, afinado por Vikramjit Sarkar sobre la base Qwen4-35B-A3B del equipo Qwen. Se trata de un ajuste ligero (LoRA de rango 32 fusionado sobre los pesos FP8 del modelo original) entrenado con 474 ejemplos verificados de programacion, correccion de errores y uso de herramientas, generados localmente por el propio modelo base.

La relevancia de esta publicacion radica en que demuestra un flujo de trabajo de ajuste reproducible en un unico ordenador domestico: seleccion de problemas dificiles (resueltos entre 1 y 3 veces de 4), filtrado por pruebas automaticas y eleccion de respuestas de longitud intermedia. El modelo conserva la arquitectura MoE de su base, con 256 expertos y 8 activos, una longitud de contexto de 1.048.576 tokens y soporte para entrada de imagen y texto.

El repositorio aloja los pesos completos en formato Transformers (FP8, 60,2 GB), pensados para reentrenamiento o despliegue en servidor con vLLM o SGLang; para uso en PC el autor remite a variantes GGUF cuantizadas. La licencia Apache 2.0 permite uso personal y comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (256 expertos, 8 activos) con encoder de vision, 40 capas |
| Parametros totales | 35B (3B activos), mas 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 parametros totales segun metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 (pesos publicados en este repositorio); variantes GGUF a 2, 4 y 8 bits en repositorios hermanos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers, precision FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Mixture of Experts con 256 expertos y 8 activos por token, 40 capas y un encoder de vision para la tarea image-text-to-text. Reports 35B de parametros totales con 3B activos, a los que se suman 20B de embeddings n-gram y 2B de un modulo MTP (multi-token prediction). La precision de los pesos publicados es FP8 y la arquitectura y el formato de ficheros son identicos a los de Qwen4-35B-A3B-FP8, por lo que son aplicables las guias de despliegue de SGLang y vLLM del modelo base.

El entrenamiento consistio en un LoRA de rango 32 aplicado sobre los pesos FP8 y fusionado posteriormente en el modelo completo. El conjunto de datos consta de 474 ejemplos verificados, generados localmente por el modelo base: tareas de codigo y correccion de errores del conjunto MBPP (splits de entrenamiento, validacion y prompt) y tareas multietapa de web, navegador y ficheros. La seleccion priorizo problemas resueltos entre 1 y 3 veces de 4 intentos, conservando la respuesta de longitud intermedia cuando varias superaban las pruebas. Como cambios respecto al modelo base, se desactiva por defecto el pensamiento previo (`preserve_thinking` off) en la plantilla de chat, el tokenizer y los ficheros de procesador. El control de razonamiento se realiza mediante `reasoning_effort` (`high` por defecto, `low`, `off`); la card menciona etiquetas think en la gestion del modo de razonamiento.

## Capacidades

- Generacion de texto y razonamiento en modo controlado mediante `reasoning_effort` (`high`, `low`, `off`).
- Programacion y correccion de errores: el ajuste se centro en tareas de codigo verificadas con pruebas automaticas.
- Uso de herramientas (tool calling / function calling), con ejemplos de tareas multietapa de navegacion web, navegador y manejo de ficheros.
- Comportamiento como agente: resolucion de tareas en varios pasos con llamadas a herramientas.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) mediante encoder de vision.
- Capacidades multilingues limitadas al ingles (`en`), segun los metadatos del Hub.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y corregir codigo con un contexto de 1.048.576 tokens, lo que permite cargar repositorios completos y trazas de error en la misma ventana. El autor recomienda `temperature=0.6` para tareas de codigo.
- Correccion automatica de errores en pipelines de CI: con tool calling puede leer ficheros, ejecutar pruebas y proponer parches en tareas multietapa, gracias a que el ajuste incluyo tareas de bug-fixing verificadas.
- Agente de navegacion web: los ejemplos de entrenamiento con navegador y web habilitan automatizaciones de navegacion y extraccion de informacion en varios pasos.
- Atencion al cliente con documentos extensos: la ventana de 1.048.576 tokens permite incluir manuales, historicos de conversacion y politicas completas, aunque el soporte idiomatico se limita al ingles.
- Analisis de imagenes combinado con texto: el encoder de vision permite extraer informacion de capturas de pantalla o diagramas y generar codigo o explicaciones a partir de ellas.
- Despliegue en servidor de inferencia de alto rendimiento: pensado para vLLM o SGLang con precision FP8, adecuado para entornos con GPU de centro de datos que necesiten servir un MoE de baja activacion (3B activos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados de pruebas y las aplicaciones creadas con el modelo se publican en la pagina del repositorio GGUF, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 60,2 GB en safetensors FP8, por lo que la inferencia con los pesos completos requiere aproximadamente 60 GB o mas de memoria de GPU, segun el framework y el overhead de activaciones.
- GPU recomendadas para el modelo completo: H100 (80 GB) o A100 (80 GB); para FP8 nativo conviene NVIDIA Hopper o Ada (L40S, H100). No hay datos de rendimiento proporcionados; las guias de SGLang y vLLM de Qwen4-35B-A3B-FP8 aplican sin cambios.
- GPU de consumo: los pesos completos no caben en tarjetas de consumo (maximo 24 GB tipico). El autor recomienda las variantes GGUF del repositorio gemelo (4-bit o 8-bit) para PC; existen ademas V AI Lite (17,9 GB) y V AI Mini (15,0 GB) en 2 bits. Con cuantizacion de 4 bits y 35B totales, el peso ronda los 18-20 GB, apto para RTX 4090 o similar, aunque no se ofrecen cifras oficiales.
- Opciones de despliegue: vLLM, SGLang (server), Transformers (fine-tuning e integracion), llama.cpp/Ollama u otros motores GGUF para las variantes cuantizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-AI-35B-A3B | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face (este repo y GGUF) |
| Qwen4-35B-A3B-FP8 (base) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | No disponible en la informacion | Hugging Face |
| V-AI-35B-A3B-GGUF (cuantizado 4/8 bits) | 35B | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| V AI Lite / Mini (2 bits) | 35B | 3B | No disponible | Apache 2.0 | Hugging Face (17,9 GB / 15,0 GB) |

No se dispone de modelos de terceros comparables en la informacion proporcionada; las unicas alternativas documentadas son las variantes del mismo ajuste y el modelo base. El rendimiento comparativo no esta disponible.

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 474 ejemplos; la mejora puede restringirse a tareas de programacion y uso de herramientas y no extenderse a otros dominios.
- Los datos de entrenamiento son solo en ingles, por lo que el rendimiento en castellano u otros idiomas no esta caracterizado.
- Riesgo de alucinacion: el propio autor advierte de que deben verificarse respuestas y codigo importantes antes de confiar en ellos.
- La card indica que, como cualquier IA, las respuestas deben comprobarse; no se documentan evaluaciones de seguridad o sesgos.
- Cambio de comportamiento respecto a la base: el pensamiento previo esta desactivado por defecto (`preserve_thinking` off), lo que afecta a la plantilla de chat, tokenizer y procesador.
- La licencia Apache 2.0 permite uso comercial, pero las tareas de codigo provienen de MBPP (CC BY 4.0), por lo que conviene revisar sus obligaciones de atribucion si se redistribuye.
- El autor advierte de que este repositorio no es la pagina adecuada para ejecutar en un PC domestico: tiene 60,2 GB en FP8 y no cabe en GPU de consumo.

## Enlaces

- Repositorio principal: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Variante GGUF (4 y 8 bits): https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- V AI Lite (2-bit, 17,9 GB): https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- V AI Mini (2-bit, 15,0 GB): https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de despliegue SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Guia de despliegue vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Discusiones del modelo: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B/discussions
- YouTube del autor: https://www.youtube.com/@IamVikramjit
- GitHub del autor: https://github.com/VikramjitSarkar
- X del autor: https://x.com/VikramjitSarkar
- Discord del autor: https://discord.gg/C2HHMeweh9
- Apoyo al autor: https://buymeacoffee.com/vikramjit
