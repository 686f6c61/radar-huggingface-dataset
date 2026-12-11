# Nekodeus/neko-korean2-flux2-4b-v1

## Resumen

neko-korean2-flux2-4b-v1 es un LoRA de personaje (character LoRA) publicado por Nekodeus para el modelo base de generacion de imagenes `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de tipo rectified flow con un text encoder basado en Qwen3-4B. El adaptador esta entrenado para reproducir el rostro del actor surcoreano Gong Yoo mediante el token activador `korean2`, dentro de una serie mas amplia denominada Korean Top-10.

El modelo resuelve un problema muy concreto: la personalizacion de identidades faciales en pipelines de text-to-image con FLUX.2, algo que los modelos base no cubren de forma fiable sin un adaptador entrenado. Se entrena con 16 imagenes curadas y verificadas facialmente con OpenCV, 2000 pasos y un rango LoRA de 16, lo que lo hace ligero y facil de integrar en flujos existentes de diffusers o ComfyUI.

Es relevante ahora porque FLUX.2-klein-base-4B es un modelo compacto (4B) que reduce los requisitos de VRAM frente a variantes mayores de FLUX, y este LoRA demuestra un flujo de entrenamiento reproducible en hardware modesto (una GPU T4 en Kaggle) con ai-toolkit. El repositorio, sin embargo, tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es practicamente nulo, lo que sugiere que los pesos pueden no estar subidos o que el modelo es muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (rectified flow, text encoder Qwen3-4B) |
| Parametros totales | no disponible (LoRA con dim/alpha 16 sobre base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del text encoder Qwen3-4B del modelo base) |
| Tipos de cuantizacion | entrenado con base cuantizada a 8 bits en fp16; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se espera safetensors de diffusers, no confirmado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (network dim 16, alpha 16) aplicado sobre el modelo de difusion FLUX.2-klein-base-4B, que emplea un text encoder Qwen3-4B. El entrenamiento se realizo con la herramienta ostris ai-toolkit bajo la arquitectura `flux2_klein_4b`, con resoluciones en buckets de 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch 1, precision fp16, gradient checkpointing y base cuantizada a 8 bits. Todo el entrenamiento se ejecuto en una GPU T4 de Kaggle.

El dataset consta de 16 imagenes curadas de Gong Yoo, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean2 person`). Forma parte del conjunto publico `nekodeus/korean-top10-v2`, subcarpeta `korean2/`. No se documenta uso de RLHF, DPO ni tecnicas de preferencia; es un ajuste supervisado clasico de LoRA para difusion. La innovacion principal es la reproducibilidad del pipeline en hardware de consumo y la verificacion automatica de rostros en el dataset.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token `korean2` para representar a Gong Yoo.
- Personalizacion de identidad facial dentro de escenas controladas por prompt (retratos, iluminacion, estilo).
- Integracion como adaptador en pipelines diffusers y ComfyUI sobre FLUX.2-klein-base-4B.
- Composicion con otros prompts y estilos del modelo base (no se documenta composicion con otros LoRAs).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de imagen.
- Capacidades multilingues: no documentadas; el caption de entrenamiento esta en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Retratos de personaje consistentes: usar `korean2 Gong Yoo, portrait photo, studio lighting` para generar retratos con identidad estable en sesiones de prueba de concepto o storyboards.
- Prototipado de personajes para narrativa visual: generar variaciones de un mismo rostro en distintos encuadres y escenas para comics o guiones ilustrados, aprovechando el rango 16 del LoRA.
- Pruebas de pipeline de difusion: validar flujos de diffusers o ComfyUI con FLUX.2-4B y un adaptador ligero antes de escalar a modelos mayores.
- Investigacion sobre personalizacion facial: replicar el entrenamiento (16 imagenes, 2000 pasos, T4) como linea base para estudiar overfitting y fidelidad de identidad en LoRAs de personaje.
- Generacion de material editorial ficticio: crear ilustraciones de referencia con una identidad concreta para maquetas y pruebas de diseno, siempre con las cautelas legales sobre imagen de personas reales.
- Demostracion de entrenamiento en hardware modesto: usar la configuracion documentada (AdamW8bit, 8-bit base, gradient checkpointing) como plantilla para entrenar LoRAs en GPUs de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; depende del modelo base FLUX.2-klein-base-4B y de la cuantizacion empleada. El entrenamiento se realizo en una T4 (16 GB) con base a 8 bits, lo que sugiere que la inferencia en fp16/8 bits es viable en GPUs de 16 GB o superiores.
- GPU recomendadas: no especificadas por el autor. Por el perfil del base (4B), caben en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantizacion; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: probable en RTX 4090 y en GPUs de 16 GB con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: diffusers y ComfyUI (mencionados en la model card); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean2-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | dim/alpha 16 sobre base 4B | no disponible | apache-2.0 | repo de 0.0 GB, 0 descargas |
| FLUX.2-klein-base-4B (base) | Difusion text-to-image | 4B | no disponible | no disponible en esta ficha | modelo base oficial de Black Forest Labs |
| LoRAs de personaje sobre FLUX.1 / SDXL | Adaptadores de identidad | dim variable (8-128) | no disponible | variable | ecosistema amplio en Hugging Face y Civitai |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a categoria, tamano y licencia.

## Limitaciones y advertencias

- Dataset muy reducido (16 imagenes) y caption uniforme, lo que aumenta el riesgo de overfitting y de que el LoRA replique poses o iluminaciones del set de entrenamiento.
- El repositorio figura con 0.0 GB y 0 descargas: los pesos pueden no estar disponibles o el modelo es muy reciente; verificar antes de usarlo en produccion.
- Generar imagenes de una persona real (Gong Yoo) plantea riesgos legales y eticos sobre derechos de imagen; la licencia apache-2.0 del adaptador no exime de esas obligaciones.
- No se documentan sesgos demograficos ni de estilo; al entrenarse solo con rostros de un actor coreano, la generalizacion a otras identidades o contextos no esta garantizada.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir artefactos faciales, manos deformes o incoherencias en escenas complejas.
- Idiomas y comportamiento multilingue no documentados; los prompts deben probarse en ingles segun el caption de entrenamiento.
- Depende estrictamente del modelo base FLUX.2-klein-base-4B; no es portable a otras arquitecturas sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean2-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- Repositorio diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
