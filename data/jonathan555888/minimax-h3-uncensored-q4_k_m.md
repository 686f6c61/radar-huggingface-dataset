# Jonathan555888/MiniMax-H3-Uncensored-Q4_K_M

## Resumen

MiniMax-H3-Uncensored-Q4_K_M es un paquete GGUF cuantizado en Q4_K_M del modelo de generacion de video texto-a-video con audio MiniMax-H3, publicado por el usuario Jonathan555888. Reune en un unico repositorio de unos 32,3 GB el transformer de difusion podado (FL2VA), un text encoder sin censura (Sakura) y los VAE de video y audio, todo listo para ejecutarse con stable-diffusion.cpp.

El modelo base, MiniMaxAI/MiniMax-H3, cuenta con 20.111.438.744 parametros segun los metadatos del Hub y se distribuye bajo la MiniMax H3 Community License. Esta variante aporta un text encoder "uncensored" y la cuantizacion Q4_K_M, lo que reduce los requisitos de memoria para hacer inferencia en una GPU de 20 GB mientras el text encoder se ejecuta en CPU.

Su relevancia actual radica en que permite generar video con audio de forma local en hardware de gama alta para consumidores, usando un pipeline de difusion con 4 pasos y CFG 1.0. La ficha se centra en el paquete cuantizado y recoge solo los datos disponibles en el Hub y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion FL2VA (podado) para texto-a-video con audio; incluye text encoder y VAE de video y audio |
| Parametros totales | 20.111.438.744 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (diffusion model y text encoder); VAE en fp16 (video) y fp32 (audio) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (otra) |
| Formato de pesos | GGUF (diffusion model y text encoder), safetensors (VAE) |

## Arquitectura y entrenamiento

El paquete integra cuatro componentes sin modificar respecto a sus fuentes: el diffusion transformer FL2VA podado en `minimax_h3_fl2va_pruned-Q4_K_M.gguf` (procedente de leejet/MiniMax-H3-GGUF), el text encoder `Sakura-MiniMax-H3-TextEncoder-Uncensored-Q4_K_M-14.05GiB.gguf` (de webmp3/Sakura-MiniMax-H3-Uncensored-GGUF), y los VAE `vae/minimax_h3_video_vae_fp16.safetensors` y `vae/minimax_h3_audio_vae_fp32.safetensors` (de unsloth/MiniMax-H3-GGUF). Se trata de un pipeline de difusion texto-a-video con generacion de audio asociada, ejecutado mediante `sd-cli` en modo `vid_gen`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La model card no documenta innovaciones tecnicas especificas del modelo base. Los parametros de muestreo sugeridos son 4 pasos, cfg-scale 1.0, resolucion 640x384 y 25 frames, con el backend de text encoder en CPU y `--diffusion-fa` activado.

## Capacidades

- Generacion de video a partir de texto con audio asociado en un unico pipeline.
- Inferencia local mediante stable-diffusion.cpp (`sd-cli --mode vid_gen`).
- Configuracion de generacion de video con 25 frames, resolucion 640x384, 4 pasos y CFG 1.0 segun el ejemplo de la model card.
- Text encoder sin censura (Sakura) para prompts sin las restricciones del encoder original.
- Ejecucion del text encoder en CPU, reduciendo la VRAM necesaria en GPU.
- Soporte de formato GGUF para los componentes de difusion y text encoder.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue.

## Casos de uso

- Generacion de clips cortos locales: creacion de videos de 25 frames (aprox. 1 segundo a 25 fps) a partir de prompts de texto, adecuada para prototipado creativo en una estacion de trabajo con GPU de 20 GB.
- Prototipado de video con audio sincronizado: el pipeline genera imagen y audio conjuntamente, util para previsualizar escenas con sonido sin recurrir a servicios en la nube.
- Investigacion sobre cuantizacion en difusion de video: permite estudiar el impacto de Q4_K_M frente a pesos fp16 en calidad perceptual y coherencia temporal.
- Creacion de contenido artistico sin restricciones de text encoder: el uso de Sakura-Uncensored facilita prompts que el encoder censurado filtraria, dentro de los limites legales y eticos indicados por el autor.
- Integracion en pipelines de stable-diffusion.cpp: al usar `sd-cli`, se puede automatizar la generacion por lotes desde scripts o entornos de CI para renderizado de videos.
- Evaluacion de despliegue en hardware de consumidor: con el text encoder en CPU, la configuracion cabe en GPU de gama alta y sirve como banco de pruebas para despliegues locales.
- Educacion y demostraciones: muestra el funcionamiento de un pipeline texto-a-video con audio completamente en local, sin deposito de datos en terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: se requiere una GPU de 20 GB para la inferencia del diffusion transformer en Q4_K_M; el text encoder (14,05 GiB en Q4_K_M) se ejecuta en CPU.
- Espacio en disco: aproximadamente 32,3 GB para el repositorio completo.
- GPU recomendadas: GPUs con 20 GB o mas de VRAM (por ejemplo, RTX 3090/4090 con 24 GB en Teoria, o A100/H100 de mayor capacidad); no se detallan modelos exactos en la model card.
- Cabe en GPU de consumidor de gama alta con al menos 20 GB de VRAM; no cabe en GPUs de 16 GB o inferiores sin reducir mas la cuantizacion.
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli --mode vid_gen`; no se documentan vLLM, Ollama, llama.cpp ni TGI para este pipeline.
- Latencia y throughput: no disponibles; el ejemplo usa 4 pasos, CFG 1.0, 640x384 y 25 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Uncensored-Q4_K_M | 20.111.438.744 (base) | no disponible | GGUF + safetensors | minimax-h3-community-license | HF |
| MiniMaxAI/MiniMax-H3 | 20.111.438.744 | no disponible | no disponible | minimax-h3-community-license | HF |
| leejet/MiniMax-H3-GGUF | no disponible | no disponible | GGUF | no disponible | HF |
| webmp3/Sakura-MiniMax-H3-Uncensored-GGUF | no disponible | no disponible | GGUF | no disponible | HF |

No hay datos de rendimiento publicados que permitan comparar calidad o velocidad frente a las variantes anteriores.

## Limitaciones y advertencias

- Contenido para adultos: el autor indica explicitamente "Adults only", prohibiendo representar menores y personas reales sin consentimiento; riesgo de contenido sensible inapropiado si se usa sin control.
- Licencia restrictiva: la MiniMax H3 Community License no cubre la Union Europea, el Reino Unido, Corea del Sur ni Estados Unidos; los productos derivados deben mostrar "MiniMax H3" en su interfaz. Esto limita seriamente el uso comercial en esos territorios.
- El paquete no incluye los pesos originales sin modificar; el diffusion model esta podado y cuantizado, lo que puede afectar a la calidad frente al modelo base.
- No se informa sobre sesgos conocidos, riesgo de alucinacion, idiomas ni longitudes de contexto soportadas.
- Ejecucion local y sin datos de entrenamiento documentados: no se puede garantizar la procedencia de los datos utilizados en el modelo base.
- El text encoder sin censura puede generar outputs inapropiados; conviene aplicar filtros de salida en produccion.
- No hay benchmarks publicados para este paquete cuantizado; el rendimiento real es desconocido.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jonathan555888/MiniMax-H3-Uncensored-Q4_K_M
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Diffusion model origen: https://huggingface.co/leejet/MiniMax-H3-GGUF
- Text encoder origen: https://huggingface.co/webmp3/Sakura-MiniMax-H3-Uncensored-GGUF
- VAE origen: https://huggingface.co/unsloth/MiniMax-H3-GGUF
- Licencia: LICENSE (en el repositorio del modelo)
- Repositorio de stable-diffusion.cpp: no disponible en la informacion proporcionada
