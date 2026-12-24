# ANTRUhub/ANTRU-LEDGE

## Resumen
ANTRU-LEDGE es la edicion "skill-kit" de ANTRU-3B, un modelo de generacion de texto de ANTRUhub afinado a partir de Qwen/Qwen2.5-Coder-3B-Instruct. Su propuesta no consiste en un nuevo entrenamiento, sino en combinar los pesos de ANTRU-3B con un conjunto de cinco herramientas de verificacion para desarrollo web (page-checkup, wire-check, script-check, contrast-fixer y tailwind-helper) que detectan errores mecanicos en HTML, CSS y JavaScript antes de abrir la pagina en un navegador.

El modelo base tiene aproximadamente 3,09 mil millones de parametros, una ventana de contexto nativa de 32K tokens y se distribuye en formato safetensors fp16 (unos 6,2 GB en el repositorio). La documentacion del autor advierte de forma explicita que `model.safetensors` es identico byte a byte a ANTRU-3B: no hubo entrenamiento adicional en desarrollo web ni en comandos de sistema, y las afirmaciones anteriores en ese sentido fueron retiradas.

Su relevancia practica reside en que un modelo de 3B genera paginas rapidamente pero comete errores de detalle (ids mal escritos, llaves sin cerrar, contraste insuficiente). El kit de skills cubre esa brecha en pipelines de agentes y flujos de trabajo con LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,1B) |
| Parametros activos | No procede (modelo denso) |
| Longitud de contexto | 32K tokens nativos |
| Tipos de cuantizacion | fp16 en safetensors; GGUF Q4_K_M disponible en el repositorio de ANTRU-3B |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Qwen Research License (qwen-research, no comercial) |
| Formato de pesos | safetensors (Transformers); GGUF (Q4_K_M) publicado en ANTRUhub/ANTRU-3B |

## Arquitectura y entrenamiento
El modelo es un transformer denso de ~3,1B parametros que hereda la arquitectura de Qwen2.5-Coder-3B-Instruct. El afinamiento que dio origen a ANTRU-3B consistio en un LoRA de rango 16 aplicado sobre 302 ejemplos curados, centrados en identidad ANTRU, respuestas de codigo con explicaciones, matematicas paso a paso y cumplimiento del formato `<tool_call>` (etiquetas tool_call).

LEDGE no modifica los pesos: es la misma red con un toolbox adicional. Las cinco skills son archivos SKILL.md con instrucciones y scripts Python de la biblioteca estandar (script-check requiere ademas Node.js). Las pruebas documentadas muestran que Claude Haiku 5.5, sin acceso al codigo de los scripts, pudo seguir las instrucciones para reparar una pagina cookie-clicker rota y una pagina Tailwind con 12 errores. El autor reconoce que no se ha medido cuanto ayudan las skills al propio ANTRU-LEDGE.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles.
- Generacion de codigo general y, en particular, HTML, CSS y JavaScript en un unico archivo o multiarchivo.
- Razonamiento paso a paso en matematicas, segun los datos del afinamiento LoRA.
- Soporte de tool calling mediante el formato de etiquetas tool_call.
- Uso integrable en aplicaciones de agentes que consuman skills en formato SKILL.md (por ejemplo OpenCode).
- Verificacion post-generacion de paginas web: ids y clases inexistentes, sintaxis JavaScript, contraste de texto, clases Tailwind inventadas y mezcla de frameworks CSS.
- No dispone de vision, audio ni capacidades multimodales segun la informacion disponible.

## Casos de uso
- Generacion de paginas web pequenas: el modelo escribe una pagina HTML/CSS/JS completa y despues `page-checkup` valida el resultado en una sola pasada, de modo que los errores tipicos de un 3B se detectan antes de entregar el archivo.
- Agente de desarrollo front-end: integrar las skills en la carpeta de skills de un agente (por ejemplo `.opencode/skills/`) permite que el agente ejecute wire-check y script-check tras cada edicion y corrija sus propios fallos de id o de llaves sin intervencion humana.
- Auditoria de accesibilidad basica en CI/CD: `contrast-fixer` mide la legibilidad de texto sobre fondo y propone el color mas cercano con la misma tonalidad, util como paso de QA en repositorios de plantillas HTML.
- Validacion de paginas con Tailwind: `tailwind-helper` detecta clases inventadas (`text-bold`, `flex-center`), mezcla con Bootstrap y sintaxis de Tailwind v3 en paginas v4, lo que reduce errores de migracion entre versiones.
- Prototipado rapido en local: con el GGUF Q4_K_M y `llama-server --jinja` se levanta una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, adecuada para pruebas internas o demos sin exponer datos.
- Asistencia educativa de programacion: el afinamiento incluye respuestas de codigo con explicaciones, util para generar ejemplos didacticos de HTML/JS acompanados de razonamiento.
- Limpieza de enlaces y assets en sitios generados por plantillas: wire-check marca enlaces a `#sections` inexistentes, labels sin input asociado, ids duplicados e imagenes sin `alt`, lo que facilita un pre-procesado automatico de contenido heredado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp16: ~6,2 GB para los pesos mas overhead de activaciones y KV cache; con cuantizacion Q4_K_M se reduce a unos 2 GB aproximadamente.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas en fp16 (RTX 3070/4070, RTX 4090) y GPUs con 4-6 GB si se usa Q4_K_M.
- Cabe en GPU de consumo: si, en cualquier tarjeta Ampere/Ada con 8 GB o mas en fp16; en GPUs de 4 GB con cuantizacion 4 bits.
- Opciones de despliegue: Transformers (carga directa en Python), llama.cpp / `llama-server` con `--jinja` (API compatible con OpenAI), y en general los servidores que acepten GGUF (Ollama, LM Studio). No hay instrucciones especificas para vLLM o TGI en la documentacion.
- Compression de contexto: la ventana de 32K tokens en fp16 incrementa el KV cache; con `llama-server -c 16384` la documentacion limita a 16K para mantener el uso de memoria bajo.
- Latencia y throughput: no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANTRU-LEDGE | ~3,1B | 32K | Qwen Research (no comercial) | Hugging Face, safetensors + GGUF via ANTRU-3B | Pesos identicos a ANTRU-3B; anade kit de skills web |
| ANTRU-3B | ~3,1B | 32K | Qwen Research (no comercial) | Hugging Face | Version base sin kit de skills |
| Qwen2.5-Coder-3B-Instruct | ~3,1B | 32K | Apache 2.0 | Hugging Face | Modelo original, con licencia permisiva y sin afinamiento de identidad ni formato tool_call personalizado |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado sesgos especificos en la model card.
- Riesgo de alucinacion: como cualquier modelo de 3B, puede inventar APIs, clases Tailwind o ids; el kit de skills mitiga errores mecanicos pero no valida correccion semantica ni funcional.
- Limitacion de idioma: el modelo esta marcado solo para ingles; el rendimiento en castellano u otros idiomas no ha sido evaluado.
- Licencia: Qwen Research License (no comercial). Cualquier uso en produccion con fines comerciales requiere revisar los terminos del archivo LICENSE del repositorio.
- Caveat importante: el autor indica explicitamente que no hubo entrenamiento en desarrollo web y que los pesos son identicos a ANTRU-3B; no se ha medido el impacto real de las skills sobre el propio ANTRU-LEDGE.
- Algunas skills requieren Node.js (script-check) ademas de Python 3.
- El modelo tiene escasa traccion en el Hub (135 descargas, 0 likes en la fecha del snapshot), lo que limita la evidencia externa de calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-LEDGE
- Modelo base ANTRU-3B: https://huggingface.co/ANTRUhub/ANTRU-3B
- Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- GGUF Q4_K_M: https://huggingface.co/ANTRUhub/ANTRU-3B/blob/main/antru-3b-Q4_K_M.gguf
- Node.js (requerido por script-check): https://nodejs.org/
- Carpeta de skills: https://huggingface.co/ANTRUhub/ANTRU-LEDGE/tree/main/skills
- Licencia: https://huggingface.co/ANTRUhub/ANTRU-LEDGE/blob/main/LICENSE
