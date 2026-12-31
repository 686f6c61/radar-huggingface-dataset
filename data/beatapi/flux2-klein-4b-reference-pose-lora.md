# beatapi/flux2-klein-4b-reference-pose-lora

## Resumen

`beatapi/flux2-klein-4b-reference-pose-lora` es un adaptador LoRA de control de pose y referencia para el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un transformer de difusion de 4.000 millones de parametros orientado a edicion de imagen. El LoRA, de rango 32 y 88,15 MB en BF16, fusiona un esqueleto OpenPose/DWPose (imagen 1) con una fotografia de referencia del sujeto (imagen 2) para transferir la pose del primero manteniendo la identidad y apariencia del segundo.

El adaptador esta empaquetado por BeatAPI a partir del trabajo original `xocialize/refcontrol-FLUX.2-klein-4B-pose-lora` (checkpoint step-3500) e incluye verificacion SHA-256 de los pesos y un flujo de trabajo de ComfyUI listo para usar. Su relevancia radica en que permite control de pose de alta fidelidad con un modelo base de solo 4B que cabe en GPUs de consumo de 8-12 GB de VRAM, reduciendo el coste frente a alternativas de 12B o 20B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion DiT del modelo base FLUX.2-klein-base-4B |
| Parametros totales | Adaptador de 88,15 MB en BF16 (160 tensores); el modelo base FLUX.2-klein-base-4B tiene 4.000 millones de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | BF16 nativo; el autor indica compatibilidad de inferencia con int4 y fp8 del modelo base |
| Idiomas soportados | no disponible (la generacion de imagen usa prompt en texto, principalmente ingles segun los ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, rango 32, alpha 32) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el backbone DiT (transformer de difusion) de FLUX.2-klein-base-4B, en el layout "BFL-fused DiT" segun la model card. El adaptador tiene rango 32 con alpha 32, 160 tensores y 88,15 MB en BF16, y su funcion es condicionar la generacion a dos entradas visuales simultaneas: un mapa de esqueleto OpenPose/DWPose y una imagen de referencia del sujeto.

Se trata del checkpoint `step-3500` del adaptador original `xocialize/refcontrol-FLUX.2-klein-4B-pose-lora`, que BeatAPI repaqueta con verificacion SHA-256 (prefijo `f9880f907057...`) y un flujo de trabajo de ComfyUI. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del adaptador. El prompt de activacion recomendado es `apply pose from image 1 with reference from image 2`.

## Capacidades

- Transferencia de pose: aplica el esqueleto OpenPose/DWPose de la imagen 1 al sujeto de la imagen 2.
- Preservacion de referencia: mantiene identidad y apariencia del sujeto a partir de la segunda imagen.
- Edicion de imagen image-to-image con doble condicionamiento (pose + referencia).
- Integracion con ComfyUI mediante el workflow `workflow_comfyui.json`.
- Compatibilidad con la libreria `diffusers`.
- Inferencia en cuantizacion int4 y fp8 del modelo base, ademas de BF16.
- Generacion de prompts en ingles (ejemplos de danza editorial, campana de ropa deportiva, hoja de personaje).
- No disponible: tool calling, function calling, agentes, modo thinking, audio o vision general (es un modelo de difusion de imagen, no un LLM).

## Casos de uso

- Fotografia editorial de danza: usar un esqueleto de pose de un bailarin y una foto de referencia del modelo para generar imagenes en un estudio con luz natural; el adaptador mantiene la identidad mientras reproduce la pose exacta.
- Campanas de ropa deportiva: combinar poses deportivas con la foto de un modelo o prenda de referencia para producir variaciones de campana sobre fondos de pista o estadio con coherencia de sujeto.
- Hojas de claves de personaje: generar keyframes de un personaje ficticio en poses concretas sobre fondos neutros con iluminacion de softbox, util en preproduccion de animacion o concept art.
- Edicion de fotos para redes sociales: sustituir la pose de una foto existente por otra pose de referencia manteniendo el sujeto, con resolucion de hasta 1K (o 4K via API segun los ejemplos del autor).
- Prototipado de moda y catologo: generar variaciones de pose de un producto o prenda con el sujeto de referencia, reduciendo sesiones de fotografia.
- Produccion local en ComfyUI: ejecutar el pipeline en una GPU de consumo de 8-12 GB para equipos de diseno que no tienen acceso a infraestructura en la nube.
- Automatizacion via API en la nube: integrar la generacion en un flujo REST (API de BeatAPI) para pipelines de creacion de contenido sin GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta especificaciones de pesos, ajustes de inferencia recomendados (28-50 pasos, guidance 3.5-4.0 en Base 4B; 4 pasos en Distilled 4B; fuerza de LoRA 0.9-1.0) y la compatibilidad con 8-12 GB de VRAM, sin metricas cuantitativas comparativas.

## Requisitos de hardware

- VRAM estimada: el autor indica que cabe en GPUs de consumo de 8-12 GB de VRAM con el modelo base de 4B; con cuantizacion int4 o fp8 el consumo baja respecto a BF16.
- GPU recomendadas: no disponible de forma especifica; por la indicacion de 8-12 GB, cabe en RTX 3060/3070/4060 Ti/4070 o superiores; para BF16 completo probablemente se necesitan GPUs con 16 GB o mas (no confirmado).
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 8-12 GB.
- Opciones de despliegue: ComfyUI (workflow incluido), diffusers; el autor menciona tambien API en la nube de BeatAPI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Un unico dato de referencia es el adaptador original `xocialize/refcontrol-FLUX.2-klein-4B-pose-lora`, del que este repositorio es un repaqueteado (mismo rango 32, 88 MB, checkpoint step-3500), por lo que no constituye una alternativa independiente.

| Modelo | Parametros base | Tipo de control | Licencia | Disponibilidad |
|---|---|---|---|---|
| beatapi/flux2-klein-4b-reference-pose-lora | 4B (FLUX.2-klein-base-4B) | LoRA pose + referencia | Apache-2.0 | Hugging Face |
| xocialize/refcontrol-FLUX.2-klein-4B-pose-lora | 4B | LoRA pose + referencia (origen) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Rendimiento no evaluado: no hay benchmarks publicados; el rendimiento real de pose y preservacion de identidad no esta cuantificado.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar artefactos en manos, extremidades o detalles de la prenda, especialmente en poses complejas.
- Dependencia del prompt de activacion: la model card exige iniciar el prompt con `apply pose from image 1 with reference from image 2`; omitirlo probablemente degrade o anule el efecto del LoRA.
- Requiere dos imagenes de entrada con roles estrictos (imagen 1 = esqueleto, imagen 2 = referencia); invertirlas rompe el condicionamiento.
- Sensibilidad a la calidad del esqueleto OpenPose/DWPose y de la foto de referencia; esqueletos incompletos o referencias de baja resolucion pueden generar resultados deficientes.
- Comportamiento con prompts fuera del dominio ilustrado (danza, deporte, personaje) no esta documentado.
- Idioma de prompts: los ejemplos son en ingles; el soporte multilingue no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base FLUX.2-klein-base-4B tiene su propia licencia que debe verificarse antes de produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni mantenimiento.
- El enlace externo a la API de BeatAPI y a la "FLUX 3.1 Image API" aparece en la model card; se trata de contenido promocional del autor y no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/flux2-klein-4b-reference-pose-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Adaptador original: https://huggingface.co/xocialize/refcontrol-FLUX.2-klein-4B-pose-lora
- API en la nube de BeatAPI: https://beatapi.io/flux-3-1-image-api
- Panel de claves API de BeatAPI: https://beatapi.io/dashboard/apikeys
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
