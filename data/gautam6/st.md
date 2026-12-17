# Gautam6/St

## Resumen

Gautam6/St es una redistribucion en formato GGUF de Qwen3-VL-8B-Instruct, el modelo de vision-lenguaje de 8.190.735.360 parametros desarrollado por el equipo Qwen de Alibaba. El repositorio no aporta pesos nuevos: empaqueta el modelo base en dos componentes separados, el modelo de lenguaje (LLM) y el codificador de vision (`mmproj`), en varias precisiones (FP16, Q8_0 y Q4_K_M para el LLM; FP16 y Q8_0 para el `mmproj`), de modo que puedan combinarse segun la memoria disponible en el equipo.

La relevancia de esta variante es practica: permite ejecutar un modelo multimodal de 8B en CPU, GPU NVIDIA (CUDA), Apple Silicon (Metal) o GPU Intel (SYCL) mediante llama.cpp u Ollama, sin necesidad de un stack de inferencia especifico de transformers. El modelo base esta disenado para tareas de percepcion visual, razonamiento multimodal, OCR multilingue y comprension de video de larga duracion, con una ventana de contexto nativa de 256K tokens ampliable a 1M.

La licencia declarada es Apache 2.0. El repositorio se publico el 17 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Qwen3-VL); el modelo base dispone tambien de variantes MoE, no aplicables a esta version de 8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativa, ampliable a 1M (segun la model card del modelo base) |
| Tipos de cuantizacion | LLM: FP16, Q8_0, Q4_K_M. Vision encoder (`mmproj`): FP16, Q8_0. Compatible con cuantizaciones adicionales de llama.cpp (p. ej. IQ2_XXS) |
| Idiomas soportados | No disponible en los metadatos del repositorio; la model card del base menciona OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en LLM y `mmproj`); el repositorio tambien declara `transformers` como libreria |
| Tamano del repositorio | 32.0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal denso con un codificador de vision ViT acoplado a un LLM de 8B parametros. La model card del modelo base describe tres innovaciones de arquitectura: Interleaved-MRoPE, que distribuye las frecuencias de las codificaciones posicionales entre tiempo, ancho y alto para mejorar el razonamiento sobre video de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para capturar detalle fino y alinear imagen y texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision de marca temporal en video.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro metodo de alineacion. El repositorio Gautam6/St no documenta ningun proceso de entrenamiento o ajuste propio: es una conversion a GGUF del modelo base. Si se documenta el uso de llama.cpp con cuantizacion adicional desde los pesos FP16 y unos hiperparametros de generacion recomendados (top_p 0.8, top_k 20, temperature 0.7, presence_penalty 1.5, out_seq_length 16384 para vision; top_p 1.0, top_k 40 para texto).

## Capacidades

- Generacion de texto y comprension de imagen en un unico modelo, con fusion texto-vision sin perdida segun la model card del base.
- Razonamiento multimodal y resolucion de problemas STEM y matematicos con analisis causal y respuestas basadas en evidencia.
- Agente visual: reconocimiento de elementos de interfaz en GUIs de PC y movil, comprension de su funcion, invocacion de herramientas y ejecucion de tareas.
- Codigo visual: generacion de diagramas Draw.io y de HTML/CSS/JS a partir de imagenes o videos.
- Percepcion espacial avanzada: juicio de posiciones de objetos, puntos de vista y oclusiones; grounding 2D y 3D para razonamiento espacial y IA encarnada.
- Comprension de video de larga duracion con indexacion a nivel de segundo y recuperacion completa dentro del contexto.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque e inclinacion, con mejor manejo de caracteres raros o antiguos y de jerga, y mejor analisis de estructura de documentos largos.
- Reconocimiento visual ampliado: celebridades, anime, productos, monumentos, flora y fauna.
- Soporte de conversacion multi-turno y formato compatible con endpoints (tag `endpoints_compatible`, `conversational`).
- No se documenta en la informacion disponible soporte explicito de tool calling estructurado ni de modo de razonamiento extendido (thinking) en esta variante de 8B Instruct; la model card del base menciona ediciones Thinking separadas.

## Casos de uso

- Automatizacion de escritorio y movil: el modelo reconoce elementos de la GUI, entiende su funcion e invoca herramientas para completar tareas, por lo que puede integrarse en agentes que operan interfaces sin API.
- Digitalizacion de documentos: el OCR en 32 idiomas con soporte de caracteres raros y estructura de documentos largos permite extraer texto y jerarquia de facturas, contratos o formularios escaneados en condiciones degradadas.
- Analisis de video de vigilancia o industrial: con contexto de 256K y alineacion texto-marca temporal, puede localizar eventos concretos con precision de segundo en grabaciones de horas.
- Generacion de codigo a partir de capturas: la capacidad de producir HTML/CSS/JS y diagramas Draw.io desde imagenes sirve para prototipado rapido de interfaces a partir de mockups.
- Asistente de accesibilidad: descripcion de escenas, lectura de texto en imagenes y respuesta a preguntas sobre el entorno visual para usuarios con discapacidad visual.
- Razonamiento STEM asistido: resolucion de problemas de matematicas y ciencias con analisis causal sobre diagramas, graficas y figuras tecnicas.
- Despliegue en hardware de consumo: al estar en GGUF con cuantizacion Q4_K_M, puede ejecutarse en portatiles con Apple Silicon o GPU de gama media mediante llama.cpp u Ollama, habilitando prototipos multimodales sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card del modelo base incluye dos imagenes con resultados comparativos (rendimiento multimodal y rendimiento en texto puro), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16, 8-9 GB en Q8_0 y 5-6 GB en Q4_K_M para el LLM, mas 1-2 GB adicionales para el `mmproj` en FP16 o Q8_0. El repositorio completo ocupa 32.0 GB porque incluye todas las precisiones.
- GPU recomendadas: A100, H100 o L40S para FP16 con contexto largo; RTX 4090 o RTX 3090 para Q8_0; RTX 4070 o superior para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M, y en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp (CLI con `llama-mtmd-cli`, servidor con `llama-server` y API compatible con OpenAI en `/v1/chat/completions`), Ollama, y cualquier herramienta basada en GGUF. El repositorio tambien declara compatibilidad con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de version: la model card exige usar la version mas reciente de llama.cpp (build desde fuente o release b6907 o posterior) para soportar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gautam6/St (Qwen3-VL-8B-Instruct GGUF) | 8.190.735.360 | 256K (ampliable a 1M) | Apache 2.0 | GGUF + transformers | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-8B-Instruct | 8.190.735.360 | 256K (ampliable a 1M) | Apache 2.0 | safetensors | Hugging Face (modelo base oficial) |
| Qwen3-VL-235B-A22B-Instruct | 235B totales, 22B activos | 256K (ampliable a 1M) | Apache 2.0 | GGUF, safetensors | Hugging Face (variante MoE de la misma familia) |
| Qwen3-VL-4B-Instruct | 4B | 256K (ampliable a 1M) | Apache 2.0 | GGUF, safetensors | Hugging Face (variante menor de la misma familia) |

No se dispone de datos de benchmarks comparativos numericos en la informacion proporcionada para establecer diferencias de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Repositorio no oficial: Gautam6/St es una conversion a GGUF de Qwen/Qwen3-VL-8B-Instruct, no una publicacion del equipo Qwen. No hay garantia de que la conversion sea fiel ni de que se mantenga actualizada.
- Sin traccion ni validacion de la comunidad: 0 descargas y 0 likes en el momento de la ficha, por lo que no existe evidencia publica de calidad de la cuantizacion.
- Riesgo de alucinacion: como todo modelo de lenguaje multimodal, puede generar descripciones o respuestas plausibles pero incorrectas sobre imagenes, especialmente en OCR con caracteres raros o en escenas ambiguas.
- Sesgos conocidos: no documentados en la informacion disponible; el reconocimiento de celebridades, productos y monumentos puede heredar sesgos de los datos de preentrenamiento.
- Idiomas: los metadatos del repositorio no listan idiomas soportados; solo se menciona OCR en 32 idiomas en la model card del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de las dependencias de llama.cpp.
- Caveat de produccion: la model card advierte que se requiere una version reciente de llama.cpp; versiones antiguas pueden no cargar correctamente el `mmproj` o el formato Interleaved-MRoPE.
- Contexto largo: aunque se anuncia 256K ampliable a 1M, el coste de memoria y la latencia crecen de forma significativa con la longitud de contexto, lo que puede hacer inviable el contexto maximo en GPUs de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gautam6/St
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Chat de Qwen: https://chat.qwenlm.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de compilacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Release de llama.cpp b6907: https://github.com/ggml-org/llama.cpp/releases/tag/b6907
- Documentacion del servidor de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Documentacion de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md
- Arquitectura Qwen3-VL (imagen): https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Rendimiento multimodal Qwen3-VL 4B/8B: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_vl_instruct.jpg
- Rendimiento en texto Qwen3-VL 4B/8B: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_text_instruct.jpg
