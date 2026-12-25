# bikramjitsarkar/V-AI-35B-A3B-GGUF

## Resumen

V-AI-35B-A3B es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bikramjitsarkar en formato GGUF y orientado a la ejecución local de un asistente de programación con capacidades de agente, uso de herramientas y visión. El objetivo declarado por el autor es ofrecer una alternativa privada y offline que quepa en una GPU de gama de consumo de 16 GB de VRAM, con velocidades de generación cercanas a las de un modelo notablemente menor.

El modelo base es una arquitectura MoE (mezcla de expertos) de la familia Qwen4, con 56.376.690.560 parámetros totales según los metadatos del Hub y una ventana de contexto anunciada de hasta 1M de tokens en la model card. El ajuste añade una capa de decodificación especulativa integrada (MTP, multi-token prediction) y una diferenciación de esfuerzo de razonamiento configurable por plantilla de chat.

Su relevancia actual radica en que combina tres factores poco frecuentes en modelos locales: contexto muy largo, un modo de visión opcional mediante un fichero proyector multimodelo independiente y un rendimiento de codificación que, según las mediciones del propio autor, supera ligeramente al modelo base en tareas MBPP (127/160 frente a 122/160). Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) con capa MTP integrada |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | No disponible (la denominación "35B-A3B" sugiere ~35B totales y ~3B activos, pero el Hub reporta 56,4B de pesos totales) |
| Longitud de contexto | Hasta 1M de tokens (anunciado); configuración de ejemplo con `-c 16384` y `-c 65536` |
| Tipos de cuantizacion | GGUF 4-bit (Q4 recomendado, 32,7 GB) y 8-bit (Q8_0, 60,0 GB en 2 partes); caché KV cuantizada q8_0 (`-ctk q8_0 -ctv q8_0`) e imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión separado `vai-vision.gguf` (0,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos de tipo transformer. Sobre esa base, el autor ha realizado un ajuste fino con relación declarada `finetune` y ha incorporado una capa MTP (multi-token prediction) dentro del propio fichero GGUF para acelerar la decodificación especulativa sin necesidad de un modelo borrador externo. La model card indica que el ajuste se centró en "los problemas difíciles", es decir, tareas de codificación que el modelo base resuelve de forma intermitente, y en reducir el consumo de tokens de razonamiento y el tiempo hasta la respuesta.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF, DPO o similar. La model card sí documenta un mecanismo de control del razonamiento por plantilla de chat: `reasoning_effort` con valores `low` y `high` (por defecto), y la opción `enable_thinking: false` para desactivar por completo el pensamiento. El autor menciona además que el razonamiento antiguo no se arrastra en la conversación, lo que reduce el consumo de contexto en chats largos. Los ficheros se generan con cuantización imatrix, y existe un cuantizador MTP alternativo publicado por el mismo autor (Vikram MTP) que, según sus mediciones, eleva la velocidad de escritura de 177,9 a 186,8 tokens/s.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento configurable (bajo, alto o desactivado).
- Generación de código: aplicaciones web autocontenidas (juegos, escenas 3D, apps con gráficos) generadas en una sola petición, según los demos incluidos.
- Razonamiento y resolución de problemas de programación (tareas tipo MBPP).
- Uso de herramientas (tool calling / function calling) para agentes de código, tareas web, de navegador y de ficheros.
- Modo agente con razonamiento en varios pasos, mediante API compatible con OpenAI expuesta por `llama-server`.
- Capacidades de visión: entrada de imagen junto con texto (pipeline `image-text-to-text`) mediante el proyector `vai-vision.gguf`. Soporta capturas de pantalla, diseños y fotografías.
- Contexto muy largo (hasta 1M de tokens anunciado, con ejemplos prácticos de 16K y 64K en la configuración de llama.cpp).
- Decodificación especulativa mediante capa MTP integrada o con el borrador externo Vikram MTP.
- No se documentan capacidades de audio ni de generación de imagen.
- Solo inglés: no se anuncia soporte multilingüe.

## Casos de uso

- Asistente de programación local en estación de trabajo: desplegado con `llama-server` y conectado como endpoint compatible con OpenAI (`http://localhost:8080/v1`), el modelo puede usarse desde IDE y agentes de código sin que el código salga de la máquina, gracias a la ventana de contexto ampliable y al tool calling.
- Agentes de código autónomos con herramientas de ficheros y navegador: la model card documenta pruebas de tareas web, navegador y ficheros (56/66), lo que lo sitúa en el rango adecuado para pipelines de agente con múltiples pasos.
- Generación de prototipos web completos en una sola petición: los demos del repositorio (juego espacial, isla 3D flotante, aplicación de presupuesto con gráficos) se generaron en 35-47 segundos sobre una RTX 4080 SUPER, lo que resulta útil para prototipado rápido de front-end.
- Corrección de errores en aplicaciones existentes: con 20/20 bugs corregidos en la prueba del autor (5 bugs × 4 rondas), el modelo puede integrarse en un bucle de diagnóstico y parcheo sobre un repositorio.
- Clasificación y enrutado de correo o documentos: la prueba de clasificación de 60 correos × 4 rondas con 239/240 aciertos indica su viabilidad para tareas de automatización de bandeja de entrada y triaje documental.
- Asistencia con entrada visual en local: con `vai-vision.gguf`, puede analizar capturas de pantalla y diseños para depuración de interfaz o generación de código a partir de una maqueta, manteniendo la privacidad de las imágenes.
- Atención de soporte técnico con contexto largo: la ventana anunciada de 1M de tokens permite incorporar documentación extensa o histórico de incidencias, aunque en consumo han de calibrarse los requisitos de RAM/VRAM y el uso de caché KV cuantizada.

## Benchmarks y rendimiento

Los datos publicados por el autor proceden de pruebas propias sobre una única máquina (RTX 4080 SUPER 16 GB, 32 GB RAM, llama.cpp b13043), comparando V-AI con su modelo base Qwen/Qwen4-35B-A3B, ambos en 4 bits (Q4_K_M para la base) y con los mismos ajustes y semillas.

| Prueba | V-AI | Modelo base |
|---|---|---|
| Tareas de código resueltas (MBPP test, 40 tareas × 4 rondas) | 127 / 160 | 122 / 160 |
| Bugs corregidos en una app real (5 bugs × 4 rondas) | 20 / 20 | 19 / 20 |
| Clasificación de correo (60 correos × 4 rondas) | 239 / 240 | 239 / 240 |
| Tareas de herramientas web, navegador y ficheros | 56 / 66 | 56 / 66 |
| Respuestas cortadas (de 404) | 0 | 2 |
| Tokens consumidos en el test completo | 164,7K | 177,2K |
| Tiempo del test completo | 31 min | 36 min |
| Velocidad de escritura con Vikram MTP en ambos | 186,8 tok/s | 177,3 tok/s |
| Velocidad de escritura con MTP integrado (solo V-AI) | 177,9 tok/s | no disponible |
| VRAM en esos ajustes | 14,9 GB | 15,9 GB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con Q4 (32,7 GB de fichero), aproximadamente 14,9 GB de VRAM en la configuración de ejemplo descargando parte de la capa MoE a CPU (`--n-cpu-moe 32 --moe-cache-mib 5632`). El autor indica un objetivo de 16 GB de VRAM.
- RAM: 32 GB para el fichero Q4; 64 GB o más para el Q8_0 en dos partes (60,0 GB).
- GPU recomendadas: RTX 4080 SUPER 16 GB probada por el autor; la propia model card etiqueta el modelo como `16gb-vram`, por lo que cabe en tarjetas de consumo de 16 GB (por ejemplo, RTX 4080/4080 SUPER, RTX 4070 Ti SUPER). No se documentan pruebas en A100, H100 ni en tarjetas de 8 GB.
- Cabe en GPU de consumo: sí, en modelos de 16 GB con descarga de expertos a CPU; se recomienda subir `--n-cpu-moe` hasta 40 y bajar `--moe-cache-mib` si se dispone de menos VRAM.
- Opciones de despliegue: llama.cpp (build b13043 o superior), `llama-server` con interfaz web y API compatible con OpenAI; no se documenta soporte probado de vLLM, TGI, Ollama o LM Studio, aunque el formato GGUF es compatible con los usuarios de GGUF.
- Latencia y throughput: 177,9 tok/s con MTP integrado y 186,8 tok/s con el borrador Vikram MTP en RTX 4080 SUPER 16 GB; lectura de prompt largo de 825 tok/s (frente a 743 tok/s del base); 164,7K tokens en 31 minutos para el test completo.
- Opciones de razonamiento: ajustar `reasoning_effort` a `low` para respuestas rápido/día a día o desactivar con `enable_thinking: false`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-AI-35B-A3B (GGUF) | 56,4B totales (MoE) | Hasta 1M (anunciado) | MBPP 127/160; 186,8 tok/s con MTP externo | Apache 2.0 | Hugging Face (bikramjitsarkar) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | No disponible en la información | MBPP 122/160; 177,3 tok/s con MTP en ambos | Apache 2.0 (heredada) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF | No disponible | No disponible | MTP alternativo del mismo autor; +9 tok/s sobre el integrado | Apache 2.0 | Hugging Face (bikramjitsarkar) |

No se dispone en la información proporcionada de datos de terceros (Llama, Mistral, Gemma u otros) para establecer comparaciones verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un ajuste fino sobre un modelo base en inglés, hereda los sesgos del modelo original sin análisis publicado.
- Riesgo de alucinación: no se menciona ni se evalúa en la documentación; las pruebas del autor miden capacidad de código y clasificación, no veracidad factual.
- Idioma: solo inglés. No se anuncia rendimiento en castellano ni en otros idiomas; su uso en productos en español requiere evaluación previa.
- Restricciones de licencia: Apache 2.0, que permite uso comercial, modificación y redistribución con obligaciones de atribución y aviso de licencia. No se identifican restricciones adicionales en la model card; conviene verificar también la licencia del modelo base.
- Caveats de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización del 25 de diciembre de 2026, por lo que se trata de una publicación reciente y sin validación externa. Todos los benchmarks son autoinformados por el autor en un único entorno con una sola semilla por configuración, y las pruebas de MBPP (40 tareas × 4 rondas) son una muestra reducida frente al conjunto estándar.
- La configuración recomendada depende de descargar parte de la capa MoE a CPU; el rendimiento y la latencia pueden degradarse en máquinas con menos RAM o ancho de banda de memoria inferior.
- El proyector de visión (`vai-vision.gguf`) es un componente adicional: el fichero principal no incluye capacidades visuales por sí solo.
- Requiere llama.cpp build b13043 o superior para las opciones empleadas (`--moe-cache-mib`, `--moe-cache-cpu-share`, `--spec-type draft-mtp`).
- La ventana de 1M de tokens es una afirmación de la tarjeta que no se acompaña de evaluación de degradación a esa longitud; los ejemplos de despliegue usan 16K o 64K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador MTP alternativo del autor: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Directorio de demos del repositorio: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/tree/main/demos
- Canal de YouTube del autor: https://www.youtube.com/@IamVikramjit
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
