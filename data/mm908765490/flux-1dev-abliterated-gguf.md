# MM908765490/flux.1dev-abliterated-gguf

## Resumen

flux.1dev-abliterated-gguf es una cuantizacion en formato GGUF del modelo de generacion de imagenes aoxo/flux.1dev-abliterated, que a su vez deriva de FLUX.1-dev de Black Forest Labs. Lo publica el usuario MM908765490 en Hugging Face y su proposito es facilitar la ejecucion de esta variante "abliterated" (con las capas de rechazo eliminadas) en entornos de consumo mediante ComfyUI y herramientas de cuantizacion GGUF. El modelo resuelve el problema de desplegar un modelo de difusion de gran tamano en hardware con VRAM limitada, a costa de posibles perdidas de calidad.

La arquitectura subyacente es la de FLUX.1-dev, un transformer de difusion (flow matching) con aproximadamente 11.900 millones de parametros, mas los codificadores de texto CLIP-L y T5-XXL y el VAE (autoencoder) que acompanan al pipeline. El contexto de texto lo aporta principalmente T5-XXL, que en esta publicacion se ha cuantizado a FP8. El repositorio ocupa 53,4 GB e incluye los pesos GGUF del transformer, los safetensors del text encoder y del VAE, y un binario estatico de llama-quantize.

Es relevante ahora porque permite probar una variante sin censura de FLUX.1-dev en GPUs de consumo, pero el propio autor advierte que no garantiza que funcione correctamente. Se trata de un artefacto de cuantizacion de terceros, sin benchmarks publicados ni validacion independiente, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (flow matching) tipo FLUX.1-dev, con CLIP-L + T5-XXL como text encoders y VAE |
| Parametros totales | 11.901.408.320 (transformer, segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones del transformer); T5-XXL en FP8; CLIP-L y VAE en safetensors sin cuantizar |
| Idiomas soportados | no disponible (prompts en lenguaje natural, principalmente ingles) |
| Licencia | apache-2.0 (segun la model card; el modelo base FLUX.1-dev original tiene licencia no comercial, dato a verificar) |
| Formato de pesos | GGUF (transformer), safetensors (CLIP-L, T5-XXL FP8, VAE) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. El pipeline sigue la arquitectura de FLUX.1-dev: un transformer de difusion con atencion conjunta texto-imagen, acompasado de dos codificadores de texto (CLIP-L y T5-XXL) y un VAE para codificar y decodificar imagenes. El autor indica que los archivos clip_l.safetensor y ae.safetensor provienen directamente del text_encoder y el VAE de aoxo/flux.1dev-abliterated, mientras que el t5xxl se fusiono a partir de shards con un script propio y se cuantizo a FP8.

El proceso de conversion consistio en fusionar los shards safetensors, guardar el modelo mediante el nodo ModelSave de ComfyUI, convertir a GGUF con la herramienta de city96 (ComfyUI-GGUF) y cuantizar con una version parcheada de llama-quantize. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre procesos de RLHF o DPO; esos datos corresponden al modelo base original y no se detallan en esta publicacion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante prompts en lenguaje natural.
- Variante "abliterated": se han eliminado las capas de rechazo del modelo base, por lo que acepta prompts que el FLUX.1-dev original rechazaria.
- Integracion con ComfyUI a traves del nodo GGUF de city96.
- Soporte de text encoders duales (CLIP-L y T5-XXL) para condicionamiento textual.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; es un modelo puramente generativo de imagenes.
- Capacidades multilingues: no disponibles; el condicionamiento textual de FLUX se ha entrenado principalmente con prompts en ingles.

## Casos de uso

- Generacion de imagenes de concepto en estudio de diseno: el modelo permite iterar rapidamente sobre prompts en ComfyUI con cuantizaciones ligeras que caben en GPUs de consumo, ideal para bocetos y variaciones.
- Prototipado de pipelines de difusion en local: util para desarrolladores que quieran probar el flujo GGUF de ComfyUI sin depender de GPUs de datacenter.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, sirve para estudiar como la eliminacion de capas de rechazo afecta a la calidad y al comportamiento del modelo.
- Generacion de assets para videojuegos o ilustracion: con prompts controlados y revision manual, puede producir material de referencia para artistas.
- Pruebas de cuantizacion: comparar la calidad de distintas cuantizaciones GGUF frente al modelo original en FP16/BF16.
- Entornos educativos: demostrar el proceso de conversion safetensors a GGUF y la cuantizacion de text encoders a FP8.
- No recomendado para produccion sin validacion previa, dado que el autor no garantiza su correcto funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion GGUF elegida; el transformer tiene unos 11,9 mil millones de parametros, por lo que las cuantizaciones Q4-Q8 requieren aproximadamente entre 7 y 13 GB solo para el transformer, mas el T5-XXL en FP8 (varios GB) y el VAE.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 y superiores para cuantizaciones medias; A100/H100 para FP16 sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB de VRAM segun la cuantizacion y el uso de T5-XXL en FP8.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF de city96; llama.cpp no aplica directamente a difusion; el autor menciona un binario estatico de llama-quantize para la conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flux.1dev-abliterated-gguf (este) | 11,9 mil millones (transformer) | no disponible | apache-2.0 (segun model card) | Hugging Face, 0 descargas |
| aoxo/flux.1dev-abliterated (base) | 11,9 mil millones | no disponible | no disponible | Hugging Face |
| FLUX.1-dev (Black Forest Labs) | 12 mil millones aprox. | no disponible | no comercial | Hugging Face, ampliamente usado |
| Stable Diffusion 3.5 Large | 8 mil millones aprox. | no disponible | licencia comunitaria | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no garantiza que el modelo funcione bien ni correctamente; es un artefacto experimental.
- La licencia declarada es apache-2.0, pero el modelo base FLUX.1-dev original tiene licencia no comercial; conviene verificar la compatibilidad antes de uso comercial.
- Al ser una variante abliterated, puede generar contenido no filtrado; requiere moderacion y revision en cualquier despliegue publico.
- Riesgo de alucinacion visual y artefactos propios de las cuantizaciones GGUF, especialmente en cuantizaciones bajas.
- Sin benchmarks ni validacion independiente; no hay evidencia de calidad frente al modelo original.
- Capacidades multilingues no documentadas; los prompts en castellano pueden rendir peor que en ingles.
- Repositorio con 0 descargas y 0 likes; sin comunidad que lo valide.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la mayoria de referencias, lo que sugiere posibles inconsistencias en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/MM908765490/flux.1dev-abliterated-gguf
- Modelo base: https://huggingface.co/aoxo/flux.1dev-abliterated
- Herramienta de conversion GGUF de city96: https://github.com/city96/ComfyUI-GGUF/tree/main/tools
- Script de fusion de safetensors: https://github.com/soursilver/safetensors-merger
- Script de conversion a FP8: https://huggingface.co/Clybius/Chroma-fp8-scaled/blob/main/convert_fp8_scaled_stochastic.py
- Tutorial de conversion de FLUX a GGUF: https://medium.com/@yushantripleseven/convert-flux-models-to-gguf-6a80f6c7377a
