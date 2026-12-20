# AgentAnon/Sulphur-3

## Resumen
Sulphur 3 es un modelo de generacion de video derivado de MiniMax H3, publicado por el usuario AgentAnon en Hugging Face. Se trata de un fine-tune de MiniMaxAI/MiniMax-H3 orientado a generacion de video sin censura, distribuido en un repositorio de 276,5 GB con pesos en formato safetensors. El modelo se apoya en la libreria `minimax-h3` y hereda la arquitectura y el contexto del modelo base, aunque la model card no detalla especificaciones tecnicas propias.

La relevancia del modelo es limitada y de nicho: se trata de un checkpoint comunitario con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados. Su interes principal radica en ser un ejemplo de fine-tune de un modelo de generacion de video de gran tamano, con variantes cuantizadas para reducir el consumo de VRAM y un fichero corrector opcional con nodos de ComfyUI.

La model card indica que el uso basico consiste en descargar `s3.safetensors` y ejecutarlo como cualquier modelo MiniMax H3, con opciones cuantizadas en la carpeta `quantized/` para entornos con menos VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de MiniMaxAI/MiniMax-H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye una carpeta `quantized/` con opciones de menor VRAM, sin detallar formatos) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (licencia comunitaria de MiniMax H3) |
| Formato de pesos | safetensors (`s3.safetensors`, `s3_raw.safetensors`, `s3_ref2va.safetensors`, `s3_raw_lora.safetensors`, `s3_corrector.safetensors`) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna de Sulphur 3. La model card indica que es un derivado de MiniMaxAI/MiniMax-H3 y que se ejecuta con la libreria `minimax-h3`, por lo que hereda la arquitectura del modelo base, que no se describe en la informacion proporcionada.

En cuanto al entrenamiento, la model card menciona que existe una variante `s3_raw.safetensors` descrita como "Sulphur 3 sin el LoRA de RL", lo que sugiere que el checkpoint principal incorpora un ajuste mediante aprendizaje por refuerzo aplicado como LoRA. Tambien se incluye una variante `s3_ref2va` que, segun la model card, no ha sido entrenada. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como DPO o RLHF mas alla de la mencionada LoRA de RL.

## Capacidades
- Generacion de video: el modelo se presenta explicitamente como un modelo de generacion de video.
- Fine-tune sin censura: la model card lo describe como "uncensored video generation model", orientado a reducir las restricciones de contenido del modelo base.
- Variante Ref2VA: se incluye `s3_ref2va.safetensors` como variante Ref2VA, aunque la model card indica que no esta entrenada.
- Corrector opcional: se distribuye `s3_corrector.safetensors` junto con nodos y workflow de ComfyUI (`S3_ComfyUI.zip`) para usar el corrector, que segun la model card tambien funciona con otros modelos H3.
- Soporte de LoRA: se incluye `s3_raw_lora.safetensors`, que permite aplicar la variante raw como LoRA.
- Tool calling, agentes, razonamiento, codigo, matematicas, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Generacion de video creativo sin restricciones de contenido: el modelo se puede cargar en ComfyUI o en un pipeline compatible con MiniMax H3 para producir clips de video a partir de prompts, aprovechando el fine-tune sin censura para escenas que el modelo base rechazaria.
- Prototipado de workflows de video en ComfyUI: el paquete `S3_ComfyUI.zip` incluye nodos y workflow listos para usar con el corrector, lo que facilita montar un pipeline de generacion de video con correccion opcional en un entorno grafico.
- Investigacion sobre fine-tuning de modelos de video: al publicarse `s3_raw.safetensors` y `s3_raw_lora.safetensors`, el repositorio sirve como material de estudio para analizar el efecto de una LoRA de RL sobre un modelo de generacion de video de gran tamano.
- Despliegue en entornos con VRAM limitada: la carpeta `quantized/` ofrece versiones de menor consumo de memoria, adecuadas para equipos que no pueden cargar el checkpoint completo de 276,5 GB.
- Integracion del corrector en pipelines H3 existentes: como el corrector funciona tambien con otros modelos H3, puede incorporarse a proyectos que ya usen MiniMax H3 para mejorar la salida sin cambiar de modelo base.
- Experimentacion con variantes Ref2VA: la variante `s3_ref2va.safetensors`, aunque no entrenada, permite explorar el flujo Ref2VA dentro del ecosistema H3 para quienes quieran evaluar esa modalidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 276,5 GB, lo que da una idea del orden de magnitud del checkpoint completo, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible. La model card menciona opciones de menor VRAM en `quantized/`, pero no indica que quepan en GPU de consumo concretas.
- Opciones de despliegue: la model card indica ejecutarlo "como cualquier modelo MiniMax H3" con la libreria `minimax-h3`, y proporciona nodos y workflow de ComfyUI para el corrector. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur 3 | no disponible | no disponible | sin benchmarks publicados | minimax-h3-community-license | Hugging Face (0 descargas, 0 likes) |
| MiniMaxAI/MiniMax-H3 (modelo base) | no disponible | no disponible | no disponible | minimax-h3-community-license | Hugging Face |
| Merges de TenStrip | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. Al ser un fine-tune "sin censura", es previsible que el modelo genere contenido que el modelo base filtraria, con los riesgos legales y de reputacion que ello implica.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponible. No se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: se distribuye bajo la MiniMax H3 Community License, una licencia "other" que puede imponer condiciones al uso comercial. Es necesario revisar el fichero `LICENSE` del repositorio antes de cualquier uso en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no cuenta con evaluaciones independientes y la model card recomienda ignorar los ficheros de la carpeta `experimental/`. La variante `s3_ref2va` no esta entrenada. El corrector es opcional y requiere instalar nodos de ComfyUI.
- El modelo es un derivado comunitario sin soporte oficial de MiniMax; la calidad y estabilidad no estan verificadas.

## Enlaces
- Hugging Face: https://huggingface.co/AgentAnon/Sulphur-3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- X del autor: https://x.com/FusionCow11
- Discord del autor: https://discord.gg/C3d56f39Ah
- Merges de TenStrip (recomendados por el autor): https://huggingface.co/TenStrip
