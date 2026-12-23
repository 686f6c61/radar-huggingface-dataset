# Comfy-Org/Yue2

## Resumen

Yue2 es un paquete de pesos en formato single-file para ComfyUI, publicado por Comfy-Org, que reempaqueta los modelos originales m-a-p/YuE2-3B y m-a-p/SheetSage2 para su uso directo en flujos de generacion musical. No se trata de un modelo de lenguaje, sino de un sistema de generacion de audio/musica: el checkpoint principal (yue2_3b_bf16.safetensors) es el modelo generativo de aproximadamente 3.000 millones de parametros, y sheetsage2_bf16.safetensors actua como codificador de audio auxiliar para tareas de music cover.

El repositorio incluye plantillas de workflow oficiales para tres escenarios: text-to-music, music cover y combinaciones con ACE Music V1 Flash. Su relevancia practica radica en que elimina la friccion de instalacion manual: basta con colocar los dos archivos en las carpetas `models/audio_encoders/` y `models/checkpoints/` de ComfyUI para disponer de generacion musical local.

El modelo se distribuye bajo licencia CC-BY-NC-4.0, lo que restringe el uso comercial. El repo ocupa 15,9 GB y acumula mas de 235.000 descargas, lo que indica una adopcion notable dentro del ecosistema ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de audio; se infiere arquitectura tipo diffusion/transformer a partir de los tags `diffusion-single-file`, sin detalle en la informacion) |
| Parametros totales | ~3.000 millones en el checkpoint principal (segun el nombre `YuE2-3B`); parametros de SheetSage2 no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (los archivos incluidos son `bf16.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors single-file (`yue2_3b_bf16.safetensors`, `sheetsage2_bf16.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original. Los metadatos indican que el checkpoint principal deriva de m-a-p/YuE2-3B, un modelo de aproximadamente 3.000 millones de parametros orientado a generacion musical, y que el codificador auxiliar deriva de m-a-p/SheetSage2, un modelo de transcripcion/analisis musical. Los tags del repositorio lo clasifican como `diffusion-single-file`, lo que sugiere un paradigma generativo basado en difusion, aunque no se especifica el detalle de la red (transformer, U-Net, etc.).

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas. Cualquier afirmacion al respecto seria especulativa y no se incluye.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), segun el workflow oficial `audio_yue2_text2music.json`.
- Generacion de versiones/cover musicales (music cover), segun el workflow `audio_yue2_music_cover.json`.
- Combinacion con ACE Music V1 Flash para pipelines hibridos de text-to-music y music cover.
- Analisis/condicionamiento de audio mediante el codificador SheetSage2.
- Integracion nativa en ComfyUI como nodos de audio.
- No se documentan capacidades de generacion de texto, codigo, razonamiento, vision, tool calling ni agentes.

## Casos de uso

- Generacion de musica instrumental para prototipos: mediante el workflow text-to-music, un desarrollador puede generar pistas a partir de una descripcion textual para bandas sonoras provisionales de videojuegos o demos.
- Creacion de covers musicales: el workflow de music cover permite transformar una pieza existente en una nueva version estilizada, util para experimentacion creativa o produccion de variantes.
- Pipelines hibridos con ACE Music V1 Flash: los workflows combinados permiten encadenar un modelo de generacion musical con YuE2 para refinar o cubrir resultados, adecuado en flujos de produccion que requieren mayor control.
- Prototipado rapido en ComfyUI: al ser un single-file compatible con ComfyUI, es adecuado para pruebas de concepto sin montar infraestructura de inferencia compleja.
- Investigacion en generacion musical: sirve como baseline reproducible para comparar tecnicas de generacion de audio en entornos academicos (uso no comercial, coherente con la licencia).
- Automatizacion de contenido de audio para entornos locales: al ejecutarse en local, permite generar audio sin depender de APIs externas, util en entornos con requisitos de privacidad o sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un checkpoint BF16 de ~3.000 millones de parametros ocupa aproximadamente 6 GB en pesos; el codificador SheetSage2 anade carga adicional. El repo completo ocupa 15,9 GB en disco.
- GPU recomendadas: no disponibles en la informacion. Por tamano de pesos, GPUs con 12-16 GB de VRAM o superiores son el rango razonable, pero no hay confirmacion oficial.
- Cabe en GPU consumer: no confirmado; probablemente en GPUs de gama alta con >=16 GB, pero no hay datos oficiales.
- Opciones de despliegue: ComfyUI (soporte nativo via single-file safetensors). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada. Se indica como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Comfy-Org/Yue2 | ~3.000 M (checkpoint principal) | no disponible | CC-BY-NC-4.0 | Hugging Face (single-file ComfyUI) |
| ACE Music V1 Flash | no disponible | no disponible | no disponible | referenciado en workflows de ComfyUI |
| m-a-p/YuE2-3B (original) | ~3.000 M | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa; relevante para cualquier despliegue en produccion.
- Es un repackaging de terceros (Comfy-Org) sobre modelos de m-a-p; la responsabilidad sobre calidad y sesgos recae en los modelos originales.
- No hay informacion sobre sesgos, calidad de las generaciones ni evaluacion objetiva en la documentacion disponible.
- No se documentan idiomas soportados ni cobertura linguistica.
- Al ser un modelo de audio, no debe evaluarse con criterios de LLM (no hay tool calling, contexto textual, etc.).
- No se especifican requisitos de hardware oficiales; el despliegue en produccion requiere validacion propia de VRAM y latencia.
- Riesgo de alucinacion en sentido estricto no aplica, pero no hay garantias de fidelidad musical ni de derechos sobre las obras generadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Comfy-Org/Yue2
- Modelo original YuE2-3B: https://huggingface.co/m-a-p/YuE2-3B
- Modelo original SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- ComfyUI (repositorio): https://github.com/Comfy-Org/ComfyUI
- Workflow YuE2: Music Cover: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_yue2_music_cover.json
- Workflow ACE Music V1 Flash + YuE2: Music Cover: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_ace_music_flash_cover.json
- Workflow ACE Music V1 Flash + YuE2: Text to Music: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_ace_music_flash_yue2.json
- Workflow YuE2: Text to Music: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/audio_yue2_text2music.json
