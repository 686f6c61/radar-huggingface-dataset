# Hoops-McCann/hoi4-portraits-flux2-klein-9b-lora

## Resumen

`Hoops-McCann/hoi4-portraits-flux2-klein-9b-lora` es un LoRA de estilo (no un modelo completo) para el modelo base `black-forest-labs/FLUX.2-klein-base-9B-fp8`, orientado a generar y transformar retratos con la estetica de los retratos de Hearts of Iron IV (HOI4). Lo publica el usuario Hoops-McCann y se distribuye bajo licencia MIT en un repositorio de 6,1 GB con la libreria `diffusers` y pipeline `image-to-image`.

El artefacto principal es un checkpoint entrenado durante 2500 pasos, `hoi4_portrait_flux2_klein_9b_lora_000002500.safetensors`, que se aplica con la etiqueta de activacion `hoi4_portrait style` a fuerza 1.00 mediante `LoraLoaderModelOnly`. Esta pensado para el modelo FLUX.2 Klein 9B destilado y es compatible con las variantes completas, FP8 y GGUF del mismo.

Su relevancia es acotada pero practica: permite a creadores de contenido y modders de HOI4 generar retratos consistentes en ese estilo con solo 4 pasos de muestreo (CFG 1.0, FLUX guidance 1.0, Euler, scheduler simple), lo que reduce drasticamente el coste computacional frente a flujos de difusion tradicionales de 20-50 pasos. No es un modelo de lenguaje ni tiene capacidades de texto, razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion sobre FLUX.2 Klein 9B (transformer de difusion; arquitectura interna del base no detallada) |
| Parametros totales | No disponible para el LoRA; modelo base de 9B (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | Compatible con variantes FP8 y GGUF del modelo base destilado; el LoRA se distribuye en safetensors |
| Idiomas soportados | No disponible (modelo de imagen; los prompts de ejemplo estan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA); el base en FP8 y GGUF segun variante |

## Arquitectura y entrenamiento

El repositorio contiene un LoRA de estilo entrenado sobre FLUX.2 Klein 9B en su variante destilada. El LoRA se aplica como adaptador sobre el transformer de difusion del modelo base mediante `LoraLoaderModelOnly` en ComfyUI, con fuerza 1.00. El checkpoint incluido corresponde al paso 2500 de entrenamiento (`hoi4_portrait_flux2_klein_9b_lora_000002500.safetensors`).

No se detallan en la informacion disponible el numero de tokens o imagenes del dataset, la composicion del conjunto de entrenamiento, ni si se emplearon tecnicas como RLHF, DPO o regularizacion especifica. El flujo recomendado usa el modelo destilado con 4 pasos, CFG 1.0, FLUX guidance 1.0, sampler Euler y scheduler simple, lo que aprovecha la destilacion del base para inferencia rapida. El pipeline del proyecto integra ademas una ruta de restauracion opcional (Adonis Base a Post restoration) que no forma parte del LoRA en si.

## Capacidades

- Generacion de imagenes text-to-image con el estilo HOI4 mediante la etiqueta `hoi4_portrait style`.
- Transformacion image-to-image de retratos existentes al estilo HOI4 (pipeline declarado: `image-to-image`).
- Consistencia de estilo en lotes (batch) con nombre de fichero heredado del input.
- Control fino mediante seeds fijos, randomizacion, incremento o decremento de semilla tras generar.
- Compatibilidad con flujos ComfyUI y Comfy Cloud (importacion via Models → Import, tipo LoRA).
- No soporta tool calling, agentes, razonamiento multi-paso, vision analitica, audio ni capacidades multilingues de texto.

## Casos de uso

- Creacion de retratos para mods de Hearts of Iron IV: el LoRA transforma fotos o retratos generados al estilo del juego con 4 pasos, acelerando la produccion de assets para modders.
- Generacion de avatares de lideres ficticios en text-to-image: con prompts como el ejemplo del autor (soldado sovietico con cabeza de oso) se obtienen retratos coherentes con la estetica del juego sin necesidad de entrenar un modelo completo.
- Restauracion y reestilizado de retratos historicos: el pipeline image-to-image con la ruta Adonis Base a Post restoration permite partir de fotografias de baja calidad y devolver retratos estilizados.
- Produccion por lotes para wikis y contenido de comunidad: el flujo batch con un candidato por input y seeds controladas facilita generar sets homogeneos de retratos para articulos o videos.
- Prototipado rapido en ComfyUI: al requerir solo 4 pasos y CFG 1.0, es viable iterar decenas de variantes en una GPU consumer antes de seleccionar las definitivas.
- Integracion en pipelines de generacion automatica de contenido: el checkpoint safetensors y la etiqueta de activacion permiten invocarlo desde scripts basados en diffusers o ComfyUI para generar retratos bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base es de 9B en formato FP8, lo que situa el requisito tipico en el rango de 10-16 GB de VRAM para inferencia en FP8, y menos en variantes GGUF cuantizadas; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano del base (9B FP8), encajan GPUs con 16 GB o mas (RTX 4080/4090, A100, H100); variantes GGUF permiten bajar a GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 y, con cuantizacion GGUF, en GPUs de 8-12 GB; no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI (flujo principal documentado), Comfy Cloud, y por compatibilidad declarada con variantes FP8 y GGUF del base, tambien llama.cpp/ComfyUI-GGUF para las variantes cuantizadas. No se menciona vLLM ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles; el flujo usa 4 pasos, lo que reduce el coste frente a muestreos de 20-50 pasos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hoi4-portraits-flux2-klein-9b-lora | LoRA de estilo sobre FLUX.2 Klein 9B | Base 9B | No aplica | No disponible | MIT | Hugging Face |
| FLUX.2-klein-base-9B-fp8 (base) | Modelo de difusion text-to-image | 9B | No aplica | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (black-forest-labs) |
| Otros LoRA de estilo para FLUX | LoRA de estilo | Depende del base | No aplica | No disponible | Variable | Hugging Face / Civitai |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA de estilo, no un modelo autonomo: requiere el modelo base FLUX.2 Klein 9B destilado (variantes completas, FP8 o GGUF) para funcionar.
- Solo esta entrenado y validado para el estilo HOI4; fuera de ese dominio el resultado puede degradarse.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre calidad con prompts en castellano u otros idiomas.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, especialmente en manos, texto y detalles finos; no hay evaluaciones publicadas.
- Sesgos: no se documentan sesgos conocidos, pero al tratarse de retratos historicos y militares puede reproducir estereotipos presentes en el dataset de entrenamiento (no confirmado).
- La licencia MIT del LoRA no exime de cumplir la licencia del modelo base FLUX.2 Klein 9B, cuyos terminos no se detallan en la informacion disponible; verificar antes de uso comercial.
- El flujo recomendado depende de ComfyUI y de una ruta de restauracion opcional (Adonis Base a Post restoration) que anade dependencias externas.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la procedencia de las imagenes ni posibles problemas de derechos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoops-McCann/hoi4-portraits-flux2-klein-9b-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B-fp8
- Guia de workflows: https://github.com/hoops-mccann-dev/comfyui-hoi4-portraits/blob/codex/portrait-pipeline/docs/workflows.md
- Referencia de estructura de salida: https://github.com/hoops-mccann-dev/comfyui-hoi4-portraits/blob/codex/portrait-pipeline/docs/output-layout.md
