# mradermacher/Wall-Brain-9B-0930-GGUF

## Resumen
Wall-Brain-9B-0930-GGUF es la version cuantizada en formato GGUF del modelo Wall-Brain-9B-0930, desarrollado por x-square-robot y cuantizado por mradermacher. Se trata de un modelo multimodal orientado a robotica y IA encarnada (embodied AI), con capacidades de grounding visual, comprension de multiples vistas y video, y planificacion de tareas. El pipeline declarado es robotics y la etiqueta de arquitectura qwen3_5 sugiere una base derivada de la familia Qwen.

El modelo cuenta con aproximadamente 8,95 mil millones de parametros y licencia Apache 2.0, lo que permite uso comercial. La cuantizacion GGUF facilita su despliegue en entornos con recursos limitados, desde GPU de consumo hasta servidores, mediante herramientas como llama.cpp y Ollama. Admite chino e ingles como idiomas y expone pesos en safetensors (original) y GGUF (esta version), junto con ficheros mmproj para el componente multimodal.

Su relevancia actual radica en la emergencia de modelos ligeros (~9B) especializados en percepcion y planificacion para robots, que pueden ejecutarse en hardware asequible sin renunciar a la comprension multimodal y el razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con etiqueta qwen3_5 (detalles exactos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta version); safetensors/transformers en el modelo base |

## Arquitectura y entrenamiento
El modelo base es x-square-robot/Wall-Brain-9B-0930, construido sobre una arquitectura Qwen3.5 segun los metadatos de la model card. Incorpora un componente multimodal (visto en los ficheros mmproj-Q8_0 y mmproj-f16 del repositorio GGUF), lo que confirma que combina un backend de lenguaje con un proyectores visuales para procesar imagenes y video.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF o DPO. La model card solo indica el skinny y las verticales de aplicacion: robotica, grounded visual, multi-view understanding, video understanding y planificacion de tareas. No hay datos sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Comprension multimodal de imagenes con grounding visual (localizacion de objetos).
- Comprension multi-vista (multi-view) y de video.
- Planificacion de tareas (task planning) orientada a agentes encarnados.
- Generacion de texto y razonamiento conversacional multi-turno.
- Soporte multilingue limitado a chino e ingles.
- Uso en pipelines de robotica y agentes con entorno visual.
- No se indica explicitamente soporte de tool calling, function calling ni etiquetas think; no disponible.

## Casos de uso
- Planificacion de manipulacion robotica: el modelo recibe imagenes de camaras multi-vista y genera pasos concretos de agarre o movimiento, gracias a sus capacidades de grounding visual y task planning.
- Inspeccion industrial con video: analizar secuencias de video para detectar anomalias en lineas de produccion, aprovechando la comprension de video y la ventana de contexto (longitud no disponible) para mantener coherencia entre frames.
- Robot movil en interiores: interpretar vistas de camaras y planificar trayectorias simples con el modulo de razonamiento multi-paso.
- Asistente de laboratorio con entrada visual: describir y manipular objetos identificados en imagen para documentar experimentos.
- Prototipos de IA encarnada en simuladores (Gazebo, Isaac): integrar el GGUF via llama.cpp para pruebas de bajo coste en GPU de consumo.
- Analisis de escenas con multiples camaras: fusionar informacion de varias vistas para desambiguar objetos ocultos.
- Generacion de instrucciones de tarea en chino o ingles para operarios roboticos: usar el soporte multilingue limitado a estos dos idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (solo pesos, sin overhead de contexto/KV): Q2_K ~4 GB, Q4_K_M ~5,8 GB, Q5_K_M ~6,6 GB, Q8_0 ~9,6 GB, f16 ~18 GB. Sumar ~0,7-1,0 GB por el fichero mmproj para el componente multimodal.
- GPU recomendadas: para Q4_K_M/Q5_K_M, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090 24 GB; para f16, A100 40 GB o H100. En GPUs de 8 GB es viable con Q3/Q2 con calidad reducida.
- Cabe en GPU de consumo en cuantizaciones Q2 a Q5 (con mmproj en Q8_0), siempre que se deje margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente servidores compatibles con GGUF; no se indica soporte verificado de vLLM/TGI para multimodal GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wall-Brain-9B-0930-GGUF | ~9B | no disponible | GGUF multimodal robotica | Apache 2.0 | Hugging Face |
| Modelos Qwen3.5 base (familia) | ~9B | no disponible | GGUF/safetensors | Apache 2.0 (segun familia) | Hugging Face |
| Otros modelos embodied-AI ~9B | no disponible | no disponible | GGUF | variable | variable |

No hay comparativas detalladas de rendimiento ni de benchmarks publicadas en la informacion disponible.

## Limitaciones y advertencias
- Solo se han declarado idiomas chino e ingles; el rendimiento en castellano no esta respaldado y puede degradarse.
- El cuantizador advierte que no hay quants ponderados/imatrix disponibles en esta version, por lo que los quants bajos (Q2/Q3) pueden sufrir perdida de calidad mayor de lo habitual.
- La etiqueta "lower quality" aparece explicitamente para Q3_K_M en la tabla del autor.
- Riesgo de alucinacion en descripciones visuales y planificaciones, no evaluado publicamente.
- No se dispone de datos sobre contexto maximo ni sobre robustez en escenarios de robotica reales.
- Aunque la licencia es Apache 2.0, el uso en produccion debe considerar la falta de benchmarks y verificacion independiente.
- La model card no documenta sesgos conocidos; no disponible.

## Enlaces
- Modelo GGUF: https://huggingface.co/mradermacher/Wall-Brain-9B-0930-GGUF
- Modelo base: https://huggingface.co/x-square-robot/Wall-Brain-9B-0930
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Wall-Brain-9B-0930-GGUF
- Cuantizaciones/multimodal mmproj: https://huggingface.co/mradermacher/Wall-Brain-9B-0930-GGUF/tree/main
- Politica de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
