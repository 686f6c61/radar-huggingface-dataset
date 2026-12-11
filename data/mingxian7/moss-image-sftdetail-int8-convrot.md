# MingXian7/moss-image-sftdetail-int8-convrot

## Resumen

MOSS-Image SFT-detail INT8 W8A8 ConvRot es un checkpoint pre-fusionado y cuantizado del modelo de generación de imágenes texto-a-imagen MOSS-Image, desarrollado originalmente por OpenMOSS-Team. Este derivado, publicado por el usuario MingXian7, combina los pesos de `MOSS-Image-Base` y `MOSS-Image-SFT` mediante una receta de interpolación lineal por capas denominada SFT-detail, y posteriormente los cuantiza al formato nativo de ComfyUI `int8_tensorwise` con rotación ConvRot (W8A8 real: pesos y activaciones en int8).

El problema que resuelve es operativo: el nodo personalizado `MOSSMergePreset` de ComfyUI vuelve a fusionar ambos checkpoints en tiempo de carga (201 parches), lo que en almacenamiento conectado a red puede tardar más de 20 minutos y, además, pierde los metadatos `comfy_quant`, provocando una caída silenciosa a desquantización. Al realizar la fusión fuera de línea y distribuir un único archivo cuantizado, el tiempo de carga baja a minutos y se preserva la ruta int8 W8A8.

El modelo está pensado para su uso directo en ComfyUI (probado en la versión 0.48.0) sin necesidad de nodos personalizados de fusión. El repositorio ocupa 5,4 GB e incluye tanto el checkpoint int8 final (5,04 GB) como un intermedio en bf16 (9,47 GB) para recuantizar con otros presets. La licencia es Apache 2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen MOSS-Image (detalles internos de la arquitectura no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8_tensorwise W8A8 con ConvRot (grupo de 256), bf16 en el intermedio |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (int8 y bf16) |

## Arquitectura y entrenamiento

El modelo base MOSS-Image es un generador texto-a-imagen de OpenMOSS-Team, aunque la model card de este derivado no detalla su arquitectura interna (tipo de backbone, número de parámetros, mecanismo de atención). Lo que sí se documenta es el proceso de fusión: se realiza en bf16 mediante interpolación lineal por capas hacia los pesos de SFT, con un coeficiente `w` que crece en profundidad. Las capas iniciales (0-7) reciben solo un 25 % de contribución SFT, mientras que las capas 36-41 alcanzan el 90 %, y componentes como `video_embedder`, `text_embedder.proj` y `shared_block_modulation` se quedan en 0,30. Los componentes no listados toman contribución SFT nula (Base puro).

Tras la fusión, se cuantizan 168 capas lineales de bloque a int8 con escala f32 por fila de salida y rotación Regular-Hadamard por bloque de entrada de 256 elementos, usando el script `quantize_convrot.py` del repositorio Kromoss. La similitud coseno en el peor caso frente a bf16 es de 0,999952 (capa `layers.41.proj.o.weight`). No se realizó reentrenamiento alguno; los cambios respecto a los modelos base son exclusivamente la interpolación de pesos y la cuantización.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline text-to-image).
- Soporte bilingüe de prompts en inglés y chino.
- Compatibilidad nativa con ComfyUI mediante `UNETLoader`, `CLIPLoader` (tipo `moss_image`) y `VAELoader`.
- Ejecución en la ruta int8 W8A8 real, con pesos y activaciones en int8, lo que reduce requisitos de memoria frente a bf16.
- Fusión precalculada que preserva los metadatos `comfy_quant`, evitando la desquantización silenciosa del nodo de merge en tiempo de carga.
- Compatibilidad con LoRAs (verificado con `feverdream-epoch-07` y `TJFilmMoss_V1` en la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking; es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Generación de imágenes en producción con ComfyUI: el checkpoint se carga directamente con el `UNETLoader` nativo, sin nodos personalizados de fusión, lo que simplifica los pipelines automatizados y reduce el tiempo de arranque en entornos con almacenamiento en red.
- Despliegue en infraestructura con almacenamiento conectado a red (NAS/AutoFS): al eliminar la fusión en tiempo de carga, se evita el bloqueo de 20+ minutos y la pérdida de metadatos de cuantización; se recomienda el flag `--disable-mmap` para evitar el bloqueo de page-lock de AutoFS.
- Generación de ilustración y arte conceptual con control de composición: la contribución de Base en capas 0-7 mantiene más estable la estructura de layout y fondo, útil para prompts con composición específica.
- Flujos con LoRAs de estilo: la model card verifica la combinación con LoRAs de estilo cinematográfico, adecuada para producción de storyboards o material visual con identidad estética consistente.
- Generación en formato vertical 9:16 a 1,5 MP (912 × 1632): apropiado para contenido para redes sociales, carteles móviles o material de vídeo vertical.
- Recuantización y experimentación: el archivo bf16 intermedio (9,47 GB) permite recuantizar con otros presets sin repetir la fusión, útil para investigadores que ajustan el esquema de cuantización.
- Prompts en chino e inglés: adecuado para equipos con documentación o clientes en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de fidelidad de cuantización y tiempos de ejecución:

| Metrica | Valor |
|---|---|
| Similitud coseno peor capa vs bf16 | 0,999952 (`layers.41.proj.o.weight`) |
| Tiempo de generacion (912x1632, 35 pasos, cfg 3, er_sde) | 466 s (incluye ~280 s de carga en frio) |
| Tiempo de generacion, MOSS-Image-SFT sin fusionar | 186 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint int8 ocupa 5,04 GB en disco y el bf16 9,47 GB, por lo que la inferencia int8 requiere sustancialmente menos memoria que la versión bf16.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del checkpoint int8, es plausible su ejecución en GPU de consumo con VRAM suficiente, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: ComfyUI 0.48.0 (probado); requiere `UNETLoader`, `CLIPLoader` con `qwen3.5_9b_int8_convrot.safetensors` (tipo `moss_image`) y `VAELoader` con `flux2-vae.safetensors`.
- Flags recomendados: `python main.py --disable-mmap` si los modelos residen en sistema de archivos en red.
- Parámetros de muestreo verificados: 35 pasos, cfg 3.0, sampler `er_sde`, scheduler `simple`, resolución 912 × 1632.
- Latencia: 466 s por imagen en la configuración verificada (incluyendo ~280 s de carga en frío); 186 s para el modelo SFT sin fusionar en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image SFT-detail INT8 ConvRot (este) | no disponible | no disponible | int8 W8A8 ConvRot + bf16 | Apache 2.0 | Hugging Face, ComfyUI |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | bf16 (original) | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | no disponible | bf16 (original) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparación se limita a licencia, formato y disponibilidad. No se han identificado en la información disponible otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de este derivado; al ser un modelo texto-a-imagen, puede reproducir sesgos presentes en sus datos de entrenamiento originales.
- Riesgo de alucinación visual: como generador de imágenes, puede producir contenido que no se corresponde fielmente con el prompt, especialmente en composiciones complejas o prompts ambiguos.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantización int8 introduce una pérdida mínima pero no nula de fidelidad respecto a bf16 (similitud coseno mínima de 0,999952 en la peor capa).
- El rendimiento reportado (466 s por imagen) incluye tiempos de carga en frío y puede no ser representativo de entornos con almacenamiento local rápido.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base y de los componentes auxiliares (CLIP `qwen3.5_9b_int8_convrot`, VAE `flux2-vae`) que no forman parte de este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del checkpoint.
- Requiere ComfyUI 0.48.0 o compatible; no se documenta compatibilidad con otras versiones ni con otros frameworks de inferencia (vLLM, llama.cpp, TGI no aplican a este tipo de modelo).
- En sistemas de archivos en red puede ser necesario `--disable-mmap` para evitar bloqueos de carga.

## Enlaces

- Hugging Face: https://huggingface.co/MingXian7/moss-image-sftdetail-int8-convrot
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio de recetas de fusión: https://github.com/slmonker/ComfyUI-MOSS-Merge-Presets
- Script de cuantización Kromoss: https://huggingface.co/lodestones/Kromoss/blob/main/quantize_convrot.py
