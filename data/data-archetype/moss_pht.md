# data-archetype/moss_pht

## Resumen

moss_pht es un ajuste fino completo (full fine-tune) orientado a fotografía del modelo de difusión texto-a-imagen MOSS-Image-Base, publicado por el usuario data-archetype. El repositorio no redistribuye el pipeline completo: solo incluye los pesos del transformer (5.082.308.624 parámetros), mientras que el codificador de texto (Qwen3.5-9B), el VAE (decoder pequeño de FLUX.2), el tokenizador y el scheduler se cargan sin cambios desde el repositorio oficial de OpenMOSS-Team. Se distribuye en dos versiones (v1 y v2) tanto en formato Diffusers como en un único archivo safetensors compatible con ComfyUI.

El interés del modelo reside en que demuestra un flujo de trabajo de ajuste fino sobre una arquitectura de difusión moderna con un presupuesto de entrenamiento contenido: 12.500 pasos a 64 imágenes por paso (unas 800.000 muestras), resolución de aproximadamente 1 megapíxel y prompts de hasta 2.304 tokens. La v2 reemplaza el optimizador híbrido dionw de la v1 por AdamW puro, lo que simplifica la receta y facilita su reproducción.

Es relevante para desarrolladores que quieran una variante de MOSS-Image especializada en estética fotográfica y que puedan reutilizar el resto de componentes del modelo base, sustituyéndolos por alternativas cuantizadas si el presupuesto de VRAM es limitado. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales sobre los pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (flow matching) sobre MOSS-Image-Base; codificador de texto Qwen3.5-9B y VAE FLUX.2 small decoder congelados |
| Parametros totales | 5.082.308.624 (solo transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompts de hasta 2.304 tokens |
| Tipos de cuantizacion | Pesos publicados en bfloat16; el codificador de texto admite variantes int8 y w4a8 (Comfy-Org); no se documentan cuantizaciones del transformer en el repo |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas Diffusers `transformer/` y `transformer_v2/`; archivos únicos `moss_pht_bf16.safetensors` y `moss_pht_v2_bf16.safetensors` para ComfyUI) |

## Arquitectura y entrenamiento

El transformer sigue la arquitectura de MOSS-Image-Base, un modelo de difusión con objetivo de flow matching. El ajuste fino entrena todos los parámetros del transformer en fp32 con autocast bf16, manteniendo congelados el codificador de texto y el VAE. La resolución de entrenamiento es de aproximadamente 1 megapíxel con buckets por relación de aspecto, y el 10% de los captions se descarta hacia el prompt vacío para permitir guidance sin clasificador. Los niveles de ruido se muestrean de una logit-normal truncada (μ 1,09, σ 0,95, truncada en 0,95), con un 1% uniforme y un 1% de ruido puro.

La v1 empleó el optimizador dionw (Dion con selección de filas NorMuon sobre las matrices de atención y MLP, AdamW para embeddings, proyecciones AdaLN, cabeza de salida, normas y sesgos), con tasa de aprendizaje 9e-6, warmup lineal de 200 pasos, fase constante hasta el paso 10.500 y cooldown de 2.000 pasos con perfil 1 − √. Las matrices Dion actualizan el 25% de las filas por paso con Newton–Schulz de Gram, momentum heavy-ball 0,95 y normalización NorMuon β₂ 0,975; el weight decay es 0,01 solo en esas matrices y el recorte de gradiente es de norma global 1,0. Los pesos liberados son una EMA (decay 0,999, fp32, actualizada cada paso) almacenada en bfloat16. La v2 mantiene la receta pero cambia a AdamW en todos los parámetros (β = (0,9, 0,99)) y usa un dataset ligeramente distinto.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural, etiquetas o layouts JSON, heredando los formatos del modelo base.
- Especialización en estética fotográfica: retratos, escenas urbanas, iluminación natural y composiciones realistas.
- Prompts largos de hasta 2.304 tokens, útiles para descripciones densas o instrucciones de composición detalladas.
- Control de relación de aspecto mediante buckets de resolución alrededor de 1 megapíxel.
- Integración con sampling multi-paso estándar y con LoRA DMD destilados desde MOSS-Image-Base para acelerar y estabilizar la generación.
- Soporte bilingüe de prompts en inglés y chino.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente generativo de imágenes.

## Casos de uso

- Fotografía de producto simulada: generar bodegones con iluminación controlada mediante prompts descriptivos largos, aprovechando la ventana de 2.304 tokens para especificar materiales, fondo y esquema de luz.
- Creación de fondos para interfaces y webs: producir imágenes de ~1 megapíxel en distintas relaciones de aspecto con un solo checkpoint y el pipeline de MOSS-Image, sin reentrenar.
- Previsualización de conceptos en estudios de diseño: iterar sobre variantes fotográficas de una escena urbana o de interiores usando semillas fijas y guidance_scale en torno a 3,0.
- Generación de material para campañas en redes: combinar el transformer con un codificador de texto cuantizado (int8 o w4a8) para reducir VRAM y desplegar en GPUs de consumo.
- Integración en ComfyUI: sustituir `moss_image_base_bf16.safetensors` por `moss_pht_v2_bf16.safetensors` en flujos existentes para obtener un sesgo fotográfico sin cambiar el grafo.
- Prototipado de datasets sintéticos: producir lotes de imágenes fotorrealistas con prompts controlados para aumentar datos de entrenamiento de modelos de visión, siempre que se revise la calidad por muestra.
- Investigación en ajuste fino de difusión: usar la receta documentada (dionw frente a AdamW, EMA, schedule de learning rate) como referencia reproducible para experimentos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El transformer solo pesa unos 10 GB en bfloat16 (5.082 millones de parámetros × 2 bytes); el repositorio completo ocupa 40,7 GB.
- El codificador de texto Qwen3.5-9B en bfloat16 añade aproximadamente 18 GB, por lo que la inferencia completa sin cuantizar ronda los 28-30 GB de VRAM más el VAE en fp32.
- GPU recomendadas para el pipeline completo en bf16: A100 40/80 GB, H100, L40S o RTX 6000 Ada. En RTX 4090 (24 GB) es necesario usar `enable_model_cpu_offload()` o un codificador de texto cuantizado.
- En GPUs de consumo con 12-16 GB, la ruta práctica es ComfyUI con el codificador int8 o w4a8 de Comfy-Org/MOSS-Image y offload parcial.
- Opciones de despliegue: Diffusers ≥ 0.38 con transformers ≥ 5.3, accelerate ≥ 1.10 y safetensors ≥ 0.6; ComfyUI con soporte nativo de MOSS-Image. No se documenta soporte para vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa 50 pasos de inferencia con guidance_scale 3,0 y `uncond_skip_layers=[22]`; se recomienda añadir un LoRA DMD para reducir pasos y estabilizar la salida.

## Comparativa con modelos similares

| Modelo | Parametros (transformer) | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|
| moss_pht (este) | 5.082 M | 2.304 tokens | Apache 2.0 | Hugging Face, safetensors Diffusers y ComfyUI |
| MOSS-Image-Base | No disponible en la informacion | 2.304 tokens (heredado) | No disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| FLUX.2 (referencia por VAE) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; moss_pht se posiciona como un fine-tune del propio MOSS-Image-Base, por lo que su comparación natural es contra el checkpoint base y contra variantes cuantizadas del mismo pipeline.

## Limitaciones y advertencias

- El repositorio solo contiene el transformer: es imprescindible cargar codificador de texto, VAE, tokenizador y scheduler desde OpenMOSS-Team/MOSS-Image-Base o desde Comfy-Org/MOSS-Image, con el riesgo de incompatibilidades si se mezclan versiones.
- La propia model card advierte de que las generaciones con el sampler multi-paso estándar pueden ser inestables; se recomienda usar un LoRA DMD destilado desde MOSS-Image-Base.
- Solo se documentan prompts en inglés y chino; el rendimiento en castellano no está verificado.
- No hay datos publicados de sesgos, tasas de alucinación visual ni evaluaciones de fidelidad prompt-imagen.
- El ajuste fino se orienta a fotografía: puede degradar el rendimiento en estilos ilustrados, 3D o artísticos respecto al modelo base.
- La licencia Apache 2.0 cubre los pesos publicados, pero el uso comercial debe verificar también las licencias del codificador Qwen3.5-9B y del VAE de FLUX.2 cargados por separado.
- El repositorio registra 0 descargas y 7 likes en el momento de la consulta, por lo que no existe validación comunitaria amplia.
- Las fechas de creación y actualización del repositorio (2026) deben tratarse con cautela al planificar dependencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/data-archetype/moss_pht
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Componentes para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Guía de usuario de MOSS-Image: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Optimizador dionw: https://github.com/JTriggerFish/dionw
