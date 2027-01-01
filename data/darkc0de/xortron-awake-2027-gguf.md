# darkc0de/XORTRON-AWAKE-2027-GGUF

## Resumen
XORTRON-AWAKE-2027-GGUF es una conversión al formato GGUF de un modelo multimodal (vision-language) publicado por el usuario de Hugging Face darkc0de. Según los metadatos del Hub, los pesos completos suman 27.854.794.240 parámetros (aproximadamente 27,85 mil millones), y el repositorio ocupa 20,8 GB, lo que encaja con una cuantización Q4_K_M del modelo junto con el proyector multimodal en BF16 (`mmproj-XORTRON-AWAKE-2027.BF16.gguf`).

La ficha del repositorio es mínima: incluye la etiqueta `muse_glimmer` en los tags del Hub y la menciones a `llama.cpp`, `llama-cpp`, `unsloth`, `vision-language-model`, `endpoints_compatible` y `conversational`. No se publica licencia, idiomas soportados ni pipeline. La conversión a GGUF se realizó con Unsloth y está pensada para ejecutarse con `llama-cli` (texto) o `llama-mtmd-cli` (multimodal) mediante el flag `--jinja`.

Su relevancia actual es limitada pero identificable: es un artefacto recién publicado (creado el 1 de enero de 2027) con cero descargas y cero likes, de un autor que mantiene otros modelos de la familia Arete-27B y un espacio de chat asociado denominado XORTRON. Para un desarrollador, su interés principal es evaluar si el modelo base (27B, multimodal) resulta viable en llama.cpp con cuantización Q4_K_M, pero la ausencia de documentación técnica, licencia y benchmarks obliga a tratar cualquier uso en producción como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `muse_glimmer` en el Hub; no se detalla si es transformer denso, MoE o híbrida) |
| Parametros totales | 27.854.794.240 (~27,85 B) según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo `XORTRON-AWAKE-2027.Q4_K_M.gguf`); proyector multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF BF16 (`mmproj-...BF16.gguf`) |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna del modelo base. Los metadatos del Hub incluyen la etiqueta `muse_glimmer`, que sugiere una familia o arquitectura denominada así por el autor, pero la model card no describe capas, tipo de atención, mecanismo de mezcla de expertos ni longitud de contexto. El tamaño de 27,85 B parámetros es consistente con un modelo denso de ~27B, aunque no puede confirmarse sin la configuración del modelo.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de alineación. La única información operativa es que la conversión a GGUF se realizó con Unsloth, y que el paquete incluye un proyector multimodal (`mmproj`) en BF16, lo que indica que el modelo base acepta entradas de imagen además de texto. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Procesamiento multimodal de imagen y texto: el repositorio incluye `mmproj-XORTRON-AWAKE-2027.BF16.gguf`, y la model card indica usar `llama-mtmd-cli` para modelos multimodales.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecución en llama.cpp mediante `--jinja`, lo que sugiere soporte de plantillas de chat Jinja.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, modo de pensamiento ni capacidades de audio.
- Capacidades multilingües: no disponibles (no se declaran idiomas).

## Casos de uso
- Evaluación de modelos multimodales en local: el paquete GGUF + `mmproj` permite probar en una estación de trabajo con llama.cpp si el modelo responde a entradas de imagen, usando `llama-mtmd-cli -hf darkc0de/XORTRON-AWAKE-2027-GGUF --jinja`. Es adecuado porque no requiere infraestructura de servidor ni GPU de datacenter para una prueba inicial.
- Integración en pipelines de chat con plantilla Jinja: el flag `--jinja` permite reutilizar la plantilla de chat del modelo en servidores compatibles con OpenAI (por ejemplo, `llama-server`), lo que facilita conectar el modelo a interfaces conversacionales existentes.
- Prototipado de asistentes con entrada de imagen: con el proyector BF16 se pueden construir demos de descripción de imágenes o preguntas sobre capturas, siempre que se valide primero la calidad real del modelo, no documentada.
- Investigación comparativa de cuantizaciones: al estar disponible en Q4_K_M, sirve para medir el impacto de la cuantización frente al modelo original en tareas de texto y visión, si el autor publica los pesos originales.
- Despliegue en entornos con memoria limitada: 20,8 GB de repositorio permiten cargar el modelo en GPUs de 24 GB (RTX 4090, A5000) o en CPU con RAM suficiente, lo que lo hace utilizable en equipos de desarrollo sin clúster.
- Pruebas de regresión de llama.cpp: al ser un artefacto GGUF reciente con proyector multimodal, puede usarse como caso de prueba para validar versiones nuevas de llama.cpp y `llama-mtmd-cli`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 16-17 GB (el repositorio completo son 20,8 GB, incluyendo el proyector BF16 de unos 3-4 GB). Con contexto largo y caché KV, se recomienda reservar 20-24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto moderado; A6000 (48 GB) o L40S para contexto amplio; A100/H100 si se requiere servir a varios usuarios o usar cuantizaciones mayores.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M; en GPUs de 16 GB no cabe el archivo completo y requeriría cuantizaciones menores no publicadas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal, `llama-server` con `--jinja` para API compatible con OpenAI). No se documenta soporte en vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con Ollama si se importa manualmente.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XORTRON-AWAKE-2027-GGUF | ~27,85 B | No disponible | Sí (proyector BF16) | No disponible | GGUF en Hugging Face |
| darkc0de/Arete-27B-heretic-test1/2/3 | ~27 B (según nombre) | No disponible | No disponible | No disponible | Repositorios del mismo autor |
| Alternativas de ~27B GGUF con visión | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoría; la única referencia directa son los otros repositorios del mismo autor (familia Arete-27B), de los que tampoco se publican especificaciones en la información disponible.

## Limitaciones y advertencias
- Ausencia total de licencia: no se declara licencia en el Hub ni en la model card, por lo que no puede asumirse permiso para uso comercial.
- Sin documentación técnica: no hay arquitectura, contexto, idiomas ni datos de entrenamiento, lo que impide evaluar riesgos de sesgo o alucinación con base en información publicada.
- Riesgo de alucinación no cuantificado: al no haber benchmarks ni evaluación, no puede estimarse la fiabilidad del modelo en tareas de texto o visión.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que el artefacto haya sido validado por terceros.
- Nombre y contexto del autor: el espacio asociado se denomina "XORTRON Criminal Computing" y la model card remite a condiciones de acceso a "experimental AI research"; conviene revisar esas condiciones antes de cualquier uso.
- Compatibilidad multimodal dependiente de `llama-mtmd-cli`: el proyector BF16 debe cargarse junto al modelo Q4_K_M; no se documenta si otras herramientas (vLLM, TGI) lo soportan.
- Cuantización única: solo se publica Q4_K_M; no hay variantes Q8_0, Q5_K_M o F16 para comparar pérdida de calidad.

## Enlaces
- Hugging Face: https://huggingface.co/darkc0de/XORTRON-AWAKE-2027-GGUF
- Perfil del autor: https://huggingface.co/darkc0de
- Espacio de chat XORTRON: https://darkc0de-chat.hf.space/
- Repositorio de Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- Contenido del espacio darkc0de/chat: https://huggingface.co/spaces/darkc0de/chat/tree/main
