# arepaconcafe/nekovtuber-oc-pony-lora

## Resumen

NekoVTuber OC es un LoRA de personaje entrenado sobre Pony Diffusion V6 XL (SDXL) por el usuario arepaconcafe. Su propósito es generar de forma consistente un personaje original de VTuber con rasgos muy definidos: pelo negro corto con puntas verde neón, orejas de gato verdes, ojos esmeralda y un pequeño clip con forma de máscara oni roja. El repositorio incluye, además de los pesos del LoRA, el dataset etiquetado, cinco checkpoints intermedios y un parche para sd-scripts que permite entrenar SDXL en GPUs con 4 GB de VRAM.

El interés técnico del modelo no reside tanto en la calidad artística como en el flujo de trabajo documentado: entrenamiento reproducible en hardware muy limitado (Quadro T2000 de 3,64 GiB), uso de CPU offload, Adafactor con fused backward pass, gradient checkpointing y precisión FP32 para evitar gradientes NaN. El resultado son pesos LoRA en FP16 de dimensión 16 y alpha 8, aplicables sobre el U-Net de Pony V6 XL.

El modelo está etiquetado como NSFW y "not-for-all-audiences", con licencia "other" que remite a las condiciones del modelo base. Está pensado para inferencia con stable-diffusion.cpp y también es compatible con el ecosistema diffusers, aunque el autor documenta principalmente la CLI de sd-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (U-Net only) sobre SDXL / Pony Diffusion V6 XL (UNet + doble text encoder CLIP) |
| Parametros totales | 8.190.735.360 (pesos safetensors del repositorio, incluye base y LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión texto-a-imagen) |
| Tipos de cuantizacion | FP16 en los LoRA; GGUF mencionado en tags; cuantizaciones estándar de SDXL (fp16, fp32, GGUF) para el base |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos) |
| Licencia | other (sujeta a las condiciones de Pony Diffusion V6 XL) |
| Formato de pesos | safetensors (FP16), GGUF (tag), diffusers |

## Arquitectura y entrenamiento

El LoRA se aplica únicamente al U-Net del modelo base Pony Diffusion V6 XL, que es un SDXL con doble text encoder (CLIP ViT-L y CLIP ViT-bigG). La red LoRA tiene dimensión 16 y alpha 8, lo que da un ratio alpha/dim de 0,5, habitual para preservar flexibilidad de estilo. El entrenamiento se realizó con kohya-ss/sd-scripts parcheado, con resolución base 640x640 y Aspect Ratio Bucketing de 512 a 768 en pasos de 64, 16 imágenes de referencia con 6 repeticiones por época y un total de 960 pasos repartidos en 10 épocas.

La innovación destacable es el parche `sd-scripts-4gb-vram-cpu-offload.patch`, que permite entrenar SDXL en una GPU de 3,64 GiB reales (Quadro T2000) con 48 GB de RAM en Void Linux. Para evitar desbordamiento numérico se usa Adafactor con `--fused_backward_pass`, gradient checkpointing y `--mixed_precision="no"` (FP32), además de CPU offload. El autor publica también `train_pony_4gb.sh` con los hiperparámetros exactos, lo que hace el proceso reproducible.

## Capacidades

- Generación de imágenes texto-a-imagen del personaje `nekovtuber_oc` sobre Pony V6 XL.
- Control de rasgos del personaje mediante trigger word y descriptores Danbooru/Pony (`1girl, solo, green cat ears, emerald green eyes`, etc.).
- Poses y expresiones variadas: inclinación, mirada, manos, blush, ropa casual, etc., documentadas en el catálogo de prompts del autor.
- Estilización 2D de VTuber con line art negro limpio y cel shading plano.
- Compatibilidad con LoRAs auxiliares (el autor combina con `Lunas-Zuharu-SDXL-A1` y `animeoutlineV4_16` a pesos bajos).
- Inferencia de bajo VRAM mediante `--clip-on-cpu` y `--vae-tiling` en stable-diffusion.cpp.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente generación de imagen condicionada por texto.

## Casos de uso

- Generación de arte de personaje para VTubers: el trigger word y los descriptores fijos permiten producir ilustraciones consistentes del personaje para streams, banners y avatares sin reentrenar.
- Creación de un catálogo de poses y expresiones: el autor documenta comandos concretos por pose (`oc_01_2`, inclinada hacia adelante sujetando el cuello, 960x1088) que se pueden reutilizar como plantillas en pipelines de generación por lotes.
- Prototipado de personajes originales: sirve como referencia para quien quiera entrenar su propio LoRA de personaje con el flujo de 4 GB documentado.
- Entrenamiento en hardware de gama baja: el parche y el script permiten a desarrolladores con GPUs de 4 GB reproducir el entrenamiento de un LoRA SDXL, algo poco habitual en este ecosistema.
- Integración en herramientas de escritorio o CLI: al funcionar con stable-diffusion.cpp y pesos GGUF, se puede desplegar en entornos sin CUDA de gama alta o con CPU offload.
- Fines educativos sobre LoRA y SDXL: el repositorio incluye dataset, etiquetas y checkpoints intermedios, lo que lo convierte en material didáctico para estudiar el efecto de las épocas y el peso del LoRA (0,7 a 0,9 según checkpoint).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el autor documenta inferencia con `--clip-on-cpu` y `--vae-tiling`, pensada para GPUs de 4 GB; el modelo base SDXL completo en FP16 requiere aproximadamente 6-8 GB si no se usa offload.
- GPU recomendadas: cualquier GPU con 8 GB o más para SDXL en FP16 sin offload (RTX 3060 Ti, RTX 4070, A100, H100); con 4 GB es viable usando CPU offload como en el entrenamiento.
- Cabe en GPU consumer: sí, en GPUs de 4 GB con offload y en 8 GB o más sin él.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`), diffusers, ComfyUI/Automatic1111 mediante carga de LoRA sobre Pony V6 XL, y formatos GGUF para llama.cpp-like backends de difusión.
- Latencia y throughput: no disponibles; dependen del backend, resolución (832x1216 o 960x1088 en los ejemplos) y número de pasos (24-26 con euler_a y cfg 5,5-6,0).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nekovtuber-oc-pony-lora | LoRA de personaje | Pony Diffusion V6 XL | 8.190.735.360 (repo) | No aplica | other | Hugging Face |
| Pony Diffusion V6 XL | Modelo base SDXL | SDXL | ~2.600 M (U-Net) + text encoders | No aplica | other | Hugging Face |
| LoRA de personaje SDXL genérico | LoRA | SDXL | Variable (típicamente <100 M) | No aplica | variable | Hugging Face / Civitai |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido NSFW y etiqueta "not-for-all-audiences": no apto para entornos sin filtrado ni para uso con menores.
- Licencia "other": las condiciones reales dependen de Pony Diffusion V6 XL; conviene revisar la licencia del base antes de uso comercial.
- Sesgos del dataset: 16 imágenes de referencia y estética anime/VTuber muy concreta; el modelo reproduce ese estilo y puede fallar en otros.
- Riesgo de sobreajuste al personaje: los checkpoints de épocas altas (8 y 10) requieren pesos más bajos (0,7-0,9) para no rigidizar la composición.
- Dependencia del modelo base: sin Pony V6 XL el LoRA no funciona; no es un modelo autónomo.
- Idiomas: los prompts de ejemplo están en inglés y con etiquetas Danbooru; el soporte multilingüe no está documentado.
- Alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta (manos, dedos) y artefactos, mitigables con prompts negativos.
- Reproducibilidad del entrenamiento ligada a un hardware y sistema concretos (Quadro T2000, Void Linux, 48 GB RAM); en otras configuraciones pueden aparecer NaN si no se ajusta la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/arepaconcafe/nekovtuber-oc-pony-lora
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v6-xl
- sd-scripts (kohya-ss): https://github.com/kohya-ss/sd-scripts
- stable-diffusion.cpp: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
