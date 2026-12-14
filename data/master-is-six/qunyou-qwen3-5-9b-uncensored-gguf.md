# master-is-six/QunYou-Qwen3.5-9B-Uncensored-GGUF

## Resumen

QunYou-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion GGUF de un ajuste fino comunitario de tipo persona sobre el modelo multimodal Qwen3.5-9B de Alibaba. Lo publica el usuario master-is-six y esta orientado a conversacion de rol en chino (persona de "grupo de amigos" de estetica ACG), con el comportamiento de rechazo por defecto eliminado (abliterated). El modelo es multimodal imagen-texto, acepta imagenes ademas de texto y esta pensado para ejecucion local en llama.cpp, LM Studio, KoboldCpp u Ollama.

La relevancia practica esta en que ofrece un VLM de unos 9 mil millones de parametros en formato GGUF con cuantizacion Q4_K_M de 5,29 GiB, mas un proyector de vision F16 de 875,6 MiB, lo que permite desplegarlo en hardware de consumo. La ventana de contexto configurada en el script de referencia es de 32.768 tokens. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado explicitamente como NSFW y no apto para todas las audiencias.

Conviene subrayar que no es un modelo de proposito general: es un ajuste fino de persona para chino, con un system prompt de rol muy especifico, y la model card recomienda desactivar el modo thinking. Su interes para desarrolladores es acotado: sirve para experimentar con VLM locales sin censura, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; no se detalla en la informacion disponible |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el script de llama-server de referencia) |
| Tipos de cuantizacion | Q4_K_M para los pesos; proyector multimodal en F16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos Q4_K_M + mmproj F16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B (atencion, capas, tipo de FFN). Lo que si se sabe es que se trata de un modelo multimodal de tipo image-text-to-text, con un proyector de vision independiente (mmproj) que se carga junto con los pesos principales en llama.cpp. El modelo es un ajuste fino (finetune) en dos etapas: parte de Qwen/Qwen3.5-9B y pasa por master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored antes de llegar a esta version QunYou v5.3.

El ajuste se orienta a una persona conversacional china de estilo ACG y roleplay, con el comportamiento de rechazo eliminado (abliterated). No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card incluye un radar de benchmarks de seis ejes como imagen, pero no se aportan los valores numericos de esos ejes en el texto.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con enfasis en registro coloquial de foro y roleplay.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj; el system prompt recomendado pide comentar detalles reales de la imagen y no inventar contenido cuando no hay imagen.
- Modo thinking desactivable; la model card recomienda `enable_thinking=False` y un presupuesto de razonamiento de 0.
- Comportamiento sin rechazo por defecto (abliterated), orientado a contenido NSFW y creativo sin restricciones.
- Soporte de plantilla de chat con kwargs de configuracion (`enable_thinking`).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Roleplay y personajes conversacionales en chino: el modelo esta ajustado especificamente para una persona de "companero de grupo" ACG, con un system prompt de referencia incluido, lo que permite montar un bot de personaje con poco trabajo de prompting.
- Descripcion y comentario de imagenes en local: gracias al proyector mmproj, puede recibir una imagen y generar comentarios sobre su contenido real, util para prototipos de analisis visual sin enviar datos a la nube.
- Experimentacion con modelos sin censura: sirve como banco de pruebas para estudiar el comportamiento de modelos abliterated y sus diferencias frente al base, en entornos de investigacion controlados.
- Escritura creativa y narrativa sin filtros: la ausencia de rechazo por defecto facilita la generacion de ficcion adulta o temas sensibles en un entorno local y privado.
- Despliegue en hardware de consumo: con Q4_K_M de 5,29 GiB puede ejecutarse en GPU de gama media o incluso en CPU, lo que lo hace util para demos offline en portatiles.
- Integracion en LM Studio, KoboldCpp u Ollama: la model card incluye instrucciones y un script de llama-server listos para usar, lo que acelera la puesta en marcha de un servidor local compatible con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una imagen de radar de benchmarks de seis ejes, pero no se proporcionan los valores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,2 GiB en total para pesos Q4_K_M (5,29 GiB) mas proyector F16 (875,6 MiB), sin contar el coste del contexto KV cache.
- Con contexto de 32.768 tokens y cache de tipo q8_0 (como en el script de referencia), el consumo adicional de memoria puede ser significativo; conviene ajustar `-c` segun la VRAM disponible.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM para el contexto completo; con 6-8 GB puede funcionar reduciendo el contexto.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, KoboldCpp y Ollama, segun los tags y la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QunYou-Qwen3.5-9B-Uncensored-GGUF | 8,95 B | 32.768 (configurado) | Imagen-texto | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | Imagen-texto | no disponible en la informacion | HF |
| master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored (modelo intermedio) | 8,95 B | no disponible | Imagen-texto | no disponible en la informacion | HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y no apto para todas las audiencias: el modelo esta etiquetado explicitamente como 18+ y su uso en produccion publica puede incumplir politicas de plataformas.
- Sesgos: al ser un ajuste de persona china ACG, el registro y los sesgos culturales estan fuertemente orientados a ese contexto; puede comportarse de forma inadecuada fuera de el.
- Riesgo de alucinacion: la propia model card advierte contra inventar detalles de imagenes o personajes cuando no hay informacion; el modelo puede fabular si no se le instruye lo contrario.
- Limitaciones de idioma: solo chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el cumplimiento legal recaen en el usuario; la model card declina responsabilidad sobre usos ilegales o daninos.
- Caveat de produccion: es un ajuste comunitario sin benchmarks publicados; no se recomienda como modelo generalista ni para tareas que requieran fiabilidad medida.
- El modo thinking debe desactivarse segun la model card; dejarlo activo puede degradar la calidad de las respuestas de persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/QunYou-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo intermedio: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
