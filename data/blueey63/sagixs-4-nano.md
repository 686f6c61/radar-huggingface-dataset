# Blueey63/sagixs-4-nano

## Resumen
Sagixs 4 Nano es un modelo de lenguaje conversacional de 0,6 mil millones de parametros desarrollado por CyanixLabs (bajo el usuario Blueey63) y publicado en Hugging Face. Se trata de un fine-tuning mediante LoRA del modelo base Qwen/Qwen3-0.6B-Base, con el adaptador fusionado en los pesos finales, lo que da lugar a un unico modelo de 596.049.920 parametros listo para usar sin adaptadores separados.

El modelo se distribuye en formato GGUF en precision F16 (aproximadamente 1,1 GB), lo que lo hace ejecutable en dispositivos de bajos recursos como telefonos Android, portatiles modestos o entornos sin GPU dedicada, usando herramientas compatibles con llama.cpp como llama.cpp, Ollama o LM Studio. Su proposito principal es servir como asistente de chat ligero y como base para experimentacion con modelos pequenos.

Su relevancia actual radica en el ecosistema de modelos ultracompactos: al estar construido sobre Qwen3-0.6B-Base (licencia Apache-2.0), ofrece una alternativa abierta y de bajo coste computacional para despliegues en el borde (edge), aunque con las limitaciones inherentes a su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso de Sagixs emplea --n-ctx 8192 |
| Tipos de cuantizacion | F16 (unico archivo publicado); no se han publicado variantes Q4_K_M, Q8_0 ni otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Sagixs-4-nano.gguf) |

## Arquitectura y entrenamiento
Sagixs 4 Nano hereda la arquitectura Qwen3 decoder-only Transformer del modelo base Qwen/Qwen3-0.6B-Base. El proceso de ajuste consistio en un fine-tuning con LoRA cuyo adaptador se fusiono posteriormente en los pesos base, de modo que el repositorio contiene un unico modelo fusionado de 596.049.920 parametros sin necesidad de cargar adaptadores adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio proceso de merge del LoRA. El modelo base Qwen3-0.6B-Base es de licencia Apache-2.0 y fue desarrollado por el equipo Qwen.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles, orientada a chat.
- Razonamiento basico y respuesta a preguntas sencillas, limitado por el tamano de 0,6B.
- Uso experimental de herramientas (tool calling) mediante un protocolo de texto: el modelo responde con un bloque `<tool_call>{json}</tool_call>` que el agente Sagixs parsea y ejecuta, con una llamada por respuesta.
- Integracion con el agente de terminal Sagixs, que expone herramientas de lectura, escritura y edicion de archivos, listado de directorios, busqueda con glob y grep, ejecucion de comandos bash y busqueda/navegacion web.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo thinking ni decodificacion especulativa.

## Casos de uso
- Asistente de chat ligero en dispositivos moviles: el archivo F16 de 1,1 GB cabe en la mayoria de telefonos modernos y puede ejecutarse en Termux compilando llama.cpp, lo que permite conversaciones locales sin conexion ni GPU.
- Prototipado rapido de aplicaciones conversacionales: al ejecutarse con Ollama (`ollama run hf.co/Blueey63/sagixs-4-nano`) o LM Studio, sirve para validar flujos de chat y prompts antes de migrar a modelos mayores.
- Agente de terminal experimental: mediante el agente Sagixs y su protocolo de tool calling en texto, el modelo puede listar directorios, leer archivos, buscar patrones con grep o ejecutar comandos bash, siendo util para tareas acotadas de automatizacion local.
- Educacion y experimentacion con modelos pequenos: su tamano reducido y su licencia Apache-2.0 lo hacen adecuado para estudiar tecnicas de fine-tuning LoRA, fusion de adaptadores y despliegue en GGUF.
- Generacion de texto asistida en entornos sin GPU: en portatiles o servidores modestos con CPU, permite tareas de generacion de texto de baja exigencia sin depender de servicios en la nube.
- Base para fine-tunings derivados: al ser un modelo fusionado y abierto, otros desarrolladores pueden partir de el para ajustes especificos de dominio en ingles con recursos muy limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,1 GB en F16 (el archivo publicado pesa 1,2 GB en el repositorio); al no existir cuantizaciones publicadas, no hay estimaciones para Q4 o Q8.
- GPU recomendadas: no se especifican; al ser un modelo de 0,6B, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) puede alojarlo con holgura, y tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM; tambien en CPU y en telefonos Android via Termux.
- Opciones de despliegue: llama.cpp (llama-cli -hf Blueey63/sagixs-4-nano -cnv), Ollama (ollama run hf.co/Blueey63/sagixs-4-nano), LM Studio y el agente Sagixs con llama-cpp-python (requiere Python 3.10 o superior).
- Latencia y throughput estimados: no disponibles. El ejemplo de uso de Sagixs recomienda --n-ctx 8192 y permite offload de capas a GPU con --n-gpu-layers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sagixs 4 Nano | 596M | no disponible (ejemplo con 8192) | Apache-2.0 | GGUF F16 | Fine-tuning LoRA de Qwen3-0.6B-Base, solo ingles |
| Qwen/Qwen3-0.6B-Base | 0,6B | no disponible | Apache-2.0 | safetensors | Modelo base original, no conversacional |
| Otros modelos de 0,5-1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Al tener 0,6B de parametros, el modelo comete errores factuales y alucina con frecuencia; no es fiable para datos precisos.
- Rendimiento debil en razonamiento multi-paso largo, matematicas complejas y tareas de contexto largo, segun la propia model card.
- No ha sido evaluado para usos criticos de seguridad; no debe usarse para asesoramiento medico, legal o financiero.
- El soporte de tool calling es experimental: puede elegir la herramienta equivocada o generar llamadas mal formadas; se recomienda revisar especialmente las acciones de bash y write_file antes de ejecutarlas.
- El idioma soportado es unicamente el ingles; no se documentan otros idiomas.
- La model card contiene notas de edicion sin completar ("[EDIT: add others if supported]", "[EDIT: update this note if you tested it and have results]"), lo que indica documentacion incompleta.
- Solo se publica la cuantizacion F16; no hay variantes cuantizadas que reduzcan el consumo de memoria.
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas del modelo hacen desaconsejable su uso en produccion sin validacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/Blueey63/sagixs-4-nano
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Ecosistema CyanixLabs: https://cyanixlabs.vercel.app
