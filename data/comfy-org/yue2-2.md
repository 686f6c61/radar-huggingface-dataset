# Comfy-Org/YuE2

## Resumen

YuE2 es un empaquetado de pesos en formato single-file para ComfyUI de dos modelos originales publicados por m-a-p: YuE2-3B (generacion de musica a partir de texto) y SheetSage2 (codificador de audio para transcripcion musical). Lo distribuye Comfy-Org con el objetivo de simplificar su uso dentro de los flujos de trabajo de audio de ComfyUI, sin necesidad de descargar ni configurar los repositorios originales.

El paquete incluye dos ficheros safetensors en precision bf16: `yue2_3b_bf16.safetensors` (checkpoint principal, aproximadamente 3.000 millones de parametros segun el nombre del modelo base) y `sheetsage2_bf16.safetensors` (codificador de audio). El repositorio ocupa 15,9 GB en total. La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial.

Es relevante porque permite ejecutar generacion de musica texto-a-musica y music covers (portadas musicales) directamente en ComfyUI mediante plantillas de workflow oficiales, con 235.629 descargas y 354 likes en el momento de la consulta. No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni las capacidades exactas mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de libreria indica `diffusion-single-file`; el modelo base se denomina YuE2-3B) |
| Parametros totales | aproximadamente 3B (inferido del nombre del modelo base `m-a-p/YuE2-3B`; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (ficheros `yue2_3b_bf16.safetensors` y `sheetsage2_bf16.safetensors`); no se indican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la model card proporcionada. Los tags del repositorio indican `diffusion-single-file`, lo que sugiere un modelo de difusion empaquetado en un unico fichero para ComfyUI, pero no se confirma si YuE2-3B es un modelo de difusion puro, un transformer autoregresivo o una arquitectura hibrida. El nombre del modelo base (`m-a-p/YuE2-3B`) apunta a un tamano de aproximadamente 3.000 millones de parametros.

El paquete combina dos componentes: YuE2-3B, que actua como modelo generativo principal, y SheetSage2, un codificador de audio que se coloca en la carpeta `models/audio_encoders/`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas en la informacion disponible.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), segun las plantillas de workflow oficiales.
- Generacion de music covers (portadas musicales) a partir de audio de referencia.
- Integracion con otros modelos de audio en ComfyUI: existe una plantilla que combina ACE Music V1 Flash con YuE2 para text-to-music y otra para music cover.
- Codificacion de audio mediante SheetSage2, orientado a transcripcion musical.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- No se menciona soporte de etiquetas think ni modos de razonamiento.

## Casos de uso

- Generacion de musica de fondo para videojuegos y prototipos: el workflow `YuE2: Text to Music` permite crear pistas musicales a partir de una descripcion textual directamente en ComfyUI, util para iterar rapidamente en fase de diseno.
- Creacion de music covers para produccion musical: el workflow `YuE2: Music Cover` permite generar versiones alternativas de una pista existente, adecuado para explorar arreglos o estilos antes de una produccion final.
- Composicion asistida en flujos de trabajo de audio con ComfyUI: al estar empaquetado como single-file, se integra en pipelines de nodos junto con otros modelos de audio (como ACE Music V1 Flash) sin configuracion adicional.
- Prototipado de bandas sonoras para cortometrajes y contenido audiovisual: la combinacion texto-a-musica permite generar candidatos rapidos que luego se revisan y refinan manualmente.
- Investigacion en generacion musical: el acceso a los pesos bf16 y al codificador SheetSage2 facilita experimentos academicos sobre transcripcion y generacion de musica, sujeto a la licencia no comercial.
- Educacion y demostraciones: las plantillas de workflow de Comfy-Org permiten mostrar el funcionamiento de modelos generativos de audio en talleres o clases sin montar infraestructura compleja.
- Automatizacion de tareas de transcripcion musical: SheetSage2 puede usarse como codificador de audio en pipelines que extraigan informacion musical de grabaciones, aunque no se detallan las capacidades exactas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repositorio (15,9 GB) y en pesos bf16 de un modelo de aproximadamente 3B, se necesitarian del orden de 7-8 GB de VRAM solo para los pesos del checkpoint principal, mas la memoria del codificador y los buffers de inferencia; no obstante, esta cifra no esta confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano de los ficheros bf16 es plausible que quepa en GPUs de consumo con 12-16 GB de VRAM o superiores, pero no hay datos oficiales.
- Opciones de despliegue: ComfyUI (formato nativo del paquete). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son aplicables a este tipo de modelo de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card menciona ACE Music V1 Flash como modelo complementario en los workflows, pero no se ofrecen datos comparativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuE2 (Comfy-Org) | aprox. 3B (no confirmado) | no disponible | no disponible | CC-BY-NC-4.0 | Hugging Face (Comfy-Org/YuE2) |
| ACE Music V1 Flash | no disponible | no disponible | no disponible | no disponible | mencionado en workflows de Comfy-Org |
| SheetSage2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (m-a-p/SheetSage2) |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del titular de los derechos.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion en la informacion disponible.
- No se dispone de informacion sobre idiomas soportados ni limitaciones de contexto.
- El paquete es un reempaquetado para ComfyUI: la documentacion tecnica completa reside en los repositorios originales `m-a-p/YuE2-3B` y `m-a-p/SheetSage2`, que no se han incluido en la informacion proporcionada.
- Los ficheros estan en bf16, lo que implica un consumo de memoria y almacenamiento elevado (15,9 GB en el repositorio); no se ofrecen versiones cuantizadas.
- La fecha de creacion del repositorio (2026-09-11) y la de actualizacion (2026-12-22) son posteriores a la fecha habitual de consulta; conviene verificar la vigencia de los datos.
- No se confirma la arquitectura ni el numero exacto de parametros; las cifras de tamano son inferidas del nombre del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/YuE2
- Modelo base YuE2-3B: https://huggingface.co/m-a-p/YuE2-3B
- Modelo base SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- Workflow YuE2: Music Cover: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_yue2_music_cover.json
- Workflow ACE Music V1 Flash + YuE2: Music Cover: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_ace_music_flash_cover.json
- Workflow ACE Music V1 Flash + YuE2: Text to Music: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_ace_music_flash_yue2.json
- Workflow YuE2: Text to Music: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_yue2_text2music.json
- Repositorio de ComfyUI: https://github.com/Comfy-Org/ComfyUI
