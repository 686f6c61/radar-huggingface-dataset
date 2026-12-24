# AI-KSK/omega-image-21-ten-workflows-341

## Resumen

AI-KSK/omega-image-21-ten-workflows-341 no es un modelo de IA, sino un repositorio de acompanamiento de la serie china AI-KSK (episodio 341). Contiene diez grafos de ComfyUI en formato JSON (rondas R11, R12 y R12.2) que orquestan el modelo de edicion de imagen Image 2.1 Omni 90K, sus LoRA de aceleracion y restauracion, y modulos auxiliares como SAM 3.1 o estimadores de pose, para cubrir generacion en cuatro pasos, fusion de hasta diez referencias, eliminacion de objetos, outpainting guiado y salida con fondo transparente.

El valor del repositorio esta en la interconexion: no incluye pesos ni entrena nada, solo documenta el orden de nodos, sampler y rutas de condicionamiento que el autor uso en su video. El tamano del repositorio es de 0.0 GB, sin descargas ni likes, creado el 15 de diciembre de 2026. La licencia declarada es Apache 2.0 sobre los propios grafos, mientras que los checkpoints de terceros mantienen sus licencias propias.

Es relevante ahora porque la modelo original (Image 2.1 Omni, base Qwen-Image 2.1 paso 90000) se ha convertido en un ecosistema muy fragmentado de LoRA y cuantizaciones comunitarias; disponer de grafos versionados y separados por pasada reduce el coste de reproducir y depurar cada pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows ComfyUI; los modelos referenciados usan arquitectura de difusion tipo Qwen-Image 2.1 con text encoder multimodal Qwen3-VL 8B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (contexto de imagen/video limitado por el modelo base Image 2.1 Omni; no se especifica) |
| Tipos de cuantizacion | los grafos referencian pesos BF16, FP16, FP32 e INT8 con ConvRot |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (solo sobre los grafos; los pesos de terceros conservan su licencia) |
| Formato de pesos | JSON (workflows ComfyUI); pesos referenciados en safetensors (BF16, FP16, FP32, INT8 ConvRot) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Su contenido son diez grafos de ComfyUI que encadenan checkpoints de difusion Image 2.1 (base Qwen-Image-2.1 step 90000 y variantes turbo/removal), un text encoder Qwen3-VL 8B (BF16 e INT8), un VAE BF16, un SAM 3.1 multiplex FP16 para segmentacion, LoRA de aceleracion (2, 4, 6 y 8 pasos), LoRA de consistencia, outpainting, restauracion, outfit-swap y eliminacion de objetos, un controlnet union FUN INT8, un pixel head v03/x2 BF16 y un estimador de pose SDpose wholebody.

No hay datos de entrenamiento, dataset, tokens ni fases de RLHF/DPO aportados por el autor: los pesos son releases de terceros. La aportacion tecnica concreta es la reordenacion de nodos y la seleccion de samplers y rutas de condicionamiento por pasada (R11 para pasadas base, R12 para mejora de prompts, fusion de referencias y reparacion en alta resolucion, R12.2 para outpainting en diseno compacto).

## Capacidades

- Generacion de imagen texto-a-imagen en cuatro y dos pasos con aceleradores LoRA.
- Edicion nativa de imagen (Image 2.1 Omni 90K) con mascara y referencia.
- Fusion de hasta diez imagenes de referencia simultaneas.
- Eliminacion precisa de objetos mediante LoRA dedicada (6 y 8 pasos).
- Outpainting guiado y salida con fondo transparente.
- Control estructural por profundidad, bordes Canny y pose via SDpose wholebody.
- Segmentacion vectorial auxiliar con SAM 3.1 multiplex.
- Reparacion de detalle en alta resolucion (pasada R12).
- Comparativa de muestreo (sampler sweeps) para seleccion de parametros.
- Soporte bilingue en chino e ingles en prompts y documentacion.

## Casos de uso

- Reproduccion de tutoriales de ComfyUI: importar los diez JSON y replicar exactamente la salida grabada por el autor en cada pasada, comparando con las capturas incluidas.
- Edicion fotografica profesional con mascara: la pasada 03 usa SAM 3.1 y LoRA de restauracion para rehacer zonas concretas de una imagen manteniendo coherencia con la referencia.
- Outpainting en redes sociales: la pasada R12.2 amplia imagenes a formatos compactos (cuadrado, cuna de reels) usando la LoRA Outpaint v2.
- Eliminacion de objetos en fotografias de producto: las LoRA de objeto-removal en 6 y 8 pasos permiten limpiar fondos sin regenerar la escena completa.
- Control de composicion para disenio: el workflow 04 aplica profundidad, canny y pose SDpose para mantener composicion entre generaciones.
- Fondos transparentes para composicion grafica: la pasada de fondo transparente se encadena con el pixel head x2 para recortes de alta resolucion.
- Comparativa de samplers para investigacion: las comparativas integradas permiten medir convergencia entre 2, 4, 6 y 8 pasos sin recomponer el grafo.
- Base para pipelines de produccion: los diez grafos son modulares y versionados, por lo que cada pasada se puede sustituir por su versi\u00f3n siguiente cuando cambie un checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del checkpoint Image 2.1 cargado (el text encoder Qwen3-VL 8B en BF16 ocupa alrededor de 16 GB por si solo, y las variantes INT8 ConvRot reducen ese consumo, pero no hay mediciones publicadas).
- GPU recomendadas: no disponible en el repositorio.
- Compatibilidad con GPU consumer: no disponible explicitamente; la presencia de cuantizaciones INT8 ConvRot y LoRA de aceleracion de 2 a 8 pasos sugiere que las graficas de gama alta consumer pueden ejecutar los grafos si recortan el text encoder a INT8.
- Opciones de despliegue: ComfyUI con custom nodes (unico entorno documentado). No consta soporte en vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un LLM.
- Latencia y throughput: no disponible; el autor menciona generacion en dos y cuatro pasos con aceleradores, sin cifras de tiempo.

## Comparativa con modelos similares

| Criterio | AI-KSK/omega-image-21-ten-workflows-341 | Comfy-Org/Qwen-Image-2.1 (base) | Viggle/Qwen-Image-2.1-viggle-turbo | Repositorio de workflows aleatorio |
|---|---|---|---|---|
| Tipo | Workflows JSON versionados | Checkpoint de difusion | LoRA aceleradora | Workflows |
| Parametros | no disponible | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | apache-2.0 | no disponible | no disponible | variable |
| Disponibilidad | Hugging Face, 0 descargas | Hub publico | Hub publico | variable |
| Reproducibilidad | Alta (versionado por pasada y captures) | N/A | N/A | Baja |

## Limitaciones y advertencias

- No se redistribuyen pesos: sin instalar en ComfyUI los 35 safetensors referenciados, los grafos no se pueden ejecutar.
- Los modelos referenciados son de terceros y sus licencias pueden no ser Apache 2.0; el autor reconoce no tener autoria sobre ellos.
- La version de ComfyUI y de los custom nodes no esta fijada en el repositorio, por lo que una actualizacion puede romper la reproduccion.
- Riesgo de alucinacion visual y artefactos en ediciones con mascara: no hay metricas objetivas publicadas (FID, LPIPS, etc.).
- La serie es de origen chino; la documentacion esta en zh y en, no en castellano, y puede haber detalles sutiles solo en Bilibili.
- Cero descargas y cero likes indican que el repositorio no ha sido validado por la comunidad; revisar manualmente antes de integrarlo.
- Dependencias con versiones concretas de checkpoints (sufijos en el nombre): cambios en el pipeline pueden dejar grafos obsoletos sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/omega-image-21-ten-workflows-341
- Hub de la serie: https://AIKSK.cc (indexado de la matriz en siete plataformas)
- Checkpoints referenciados:
  - https://huggingface.co/Comfy-Org/Qwen-Image-2.1
  - https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
  - https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA
  - https://huggingface.co/ausboss/Qwen-Image-2.1-Outpaint-LoRA
  - https://huggingface.co/ausboss/Qwen-Image-2.1-Restore-LoRA
  - https://huggingface.co/Comfy-Org/sam3.1
