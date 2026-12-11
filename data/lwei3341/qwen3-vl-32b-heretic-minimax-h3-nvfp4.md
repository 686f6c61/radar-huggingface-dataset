# Lwei3341/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4

## Resumen

Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4 es una recuantización en precisión mixta NVFP4 del codificador de texto sin censura (Heretic) para el modelo de generación de vídeo MiniMax-H3. Lo publica Lwei3341 (Lna-Lab) partiendo del build INT8-ConvRot de ethanfel, que a su vez deriva del Qwen3-VL-32B de Alibaba adaptado como text encoder de MiniMax-H3. No es un modelo de chat general, sino un componente de un pipeline de generación de vídeo en ComfyUI: convierte el prompt de texto (y opcionalmente imagen) en condicionamiento para el modelo de difusión.

La relevancia del build es puramente práctica: reduce el codificador de 26,4 GB (INT8) a 15,7 GB, lo que permite cargarlo en una GPU de 16 GB. El autor reporta un pico de VRAM de unos 9,9 GB durante la generación de un vídeo vertical de 480×864 de 6 segundos con audio, usando el modelo de difusión MiniMax-H3 `fl2va` pruned INT8, 20 pasos de `res_multistep`, ComfyUI 0.30.0 y Sage Attention sobre una RTX PRO 2000 Blackwell.

El interés técnico está en cómo se hizo la cuantización: los pesos upstream están rotados con una matriz de Hadamard (ConvRot), y recuantizar sin deshacer esa rotación produce un fichero que carga y ejecuta sin errores pero genera vídeo completamente ajeno al prompt. El autor documenta el procedimiento de desrotación y la decisión de mantener `model.embed_tokens` en INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL-32B adaptado como text encoder de MiniMax-H3) |
| Parámetros totales | 32B (según denominación del modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 mixto: 350 capas lineales en NVFP4 (TensorCoreNVFP4Layout, group size 16); `model.embed_tokens` en INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (los pesos de MiniMax-H3 subyacentes se rigen por la MiniMax H3 Community License) |
| Formato de pesos | safetensors (fichero `qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors`, 15,7 GB) |

## Arquitectura y entrenamiento

El modelo es un recuantizado, no un entrenamiento. La cadena de procedencia es: Qwen3-VL-32B (Alibaba/Qwen) adaptado como codificador de texto de MiniMax-H3, descensurado por ethanfel en el build Ultra-Heretic H3 ComfyUI INT8-ConvRot, y finalmente recuantizado a NVFP4 por Lna-Lab. La arquitectura subyacente es un transformer de 32B con capacidades de visión (VL), empaquetado según las convenciones de ComfyUI.

La innovación técnica del build es el tratamiento de ConvRot. Los pesos upstream almacenan cada peso multiplicado por una matriz de Hadamard normalizada (`W_stored = W @ Hᵀ`, por grupos de 256) y rotan las activaciones en tiempo de ejecución para compensar. Para recuantizar a NVFP4 hay que deshacer esa rotación multiplicando de nuevo por `H` (la Hadamard es ortogonal) antes de cuantizar; el autor incluye el código de desrotación basado en `_build_hadamard` de `comfy_kitchen.backends.eager.convrot_w4a4`. El bake se ejecuta en una sola GPU de 16 GB en unos dos minutos. Se mantiene `model.embed_tokens` (151.936 × 5.120 = 778 M parámetros) en INT8, igual que el build oficial de Comfy-Org, porque cuantizarlo aporta poco tamaño y sus temporales provocan OOM en 16 GB durante el horneado. ComfyUI lee metadatos `comfy_quant` por capa, por lo que el fichero mixto carga sin manejo especial.

## Capacidades

- Codificación de prompts de texto e imagen para condicionar la generación de vídeo de MiniMax-H3 en ComfyUI (tipo `minimax` en `CLIPLoader`).
- Comprensión visual heredada de Qwen3-VL, ya que el encoder original es un modelo visión-lenguaje.
- Generación de condicionamiento sin censura (variante Heretic/abliterated), orientada a prompts creativos que los builds oficiales rechazan o atenúan.
- Integración directa como drop-in replacement del encoder NVFP4 oficial de Comfy-Org: mismo tamaño (15,7 GB) y mismos metadatos por capa.
- No es un modelo de chat, tool calling ni agentes: su función es exclusivamente la codificación de texto para el pipeline de vídeo.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Generación de vídeo creativo sin restricciones en GPU de consumo: sustituir el encoder censurado de Comfy-Org por este fichero en `CLIPLoader` permite mantener el mismo workflow de MiniMax-H3 y trabajar con prompts que el encoder oficial filtra, todo en una tarjeta de 16 GB.
- Producción de vídeo vertical para redes sociales: el autor valida el pipeline con 480×864 vertical y audio en 6 segundos, un formato directamente utilizable para contenido de móvil.
- Prototipado en estaciones de trabajo de gama media: con un pico de ~9,9 GB de VRAM y ~36 GB de RAM de sistema, encaja en equipos con una RTX 4090, RTX 5090 o RTX PRO 2000 Blackwell sin necesidad de offload agresivo.
- Iteración rápida de prompts creativos: al ser drop-in respecto al build oficial, se puede alternar entre encoder censurado y Heretic para comparar resultados con la misma semilla y prompt.
- Investigación sobre cuantización: el repositorio documenta el fallo de rotación ConvRot y su corrección, lo que sirve como referencia para quien recuantice otros encoders empaquetados por Comfy-Org.
- Pipelines de vídeo con imagen de referencia: al heredar la componente visual de Qwen3-VL, el encoder puede procesar entradas imagen-texto para el condicionamiento del modelo de difusión, según el flujo `fl2va` empleado en la validación.
- Despliegue en entornos con VRAM limitada: frente al build INT8 de 26,4 GB, que requiere offload, este permite mantener el encoder en memoria y reducir la latencia de carga entre generaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta una única medición de inferencia:

| Métrica | Valor |
|---|---|
| GPU | 1× RTX PRO 2000 Blackwell (16 GB, sm_120) |
| VRAM pico durante generación | ~9,9 GB |
| Encoder en VRAM | 14,9 GB (carga dinámica) |
| RAM de sistema usada por ComfyUI | ~36 GB |
| Configuración | vídeo 480×864, 6 s, con audio; difusión `fl2va` pruned INT8; `res_multistep` 20 pasos; ComfyUI 0.30.0; Sage Attention |
| Comparación cualitativa | visualmente equivalente al build INT8-ConvRot upstream con mismo prompt y semilla |

## Requisitos de hardware

- VRAM: ~9,9 GB de pico en el escenario medido; el encoder ocupa 14,9 GB en VRAM con carga dinámica, por lo que se recomienda al menos 16 GB para evitar offload.
- RAM de sistema: ~36 GB usados por el proceso de ComfyUI en la prueba del autor.
- GPU validadas: RTX PRO 2000 Blackwell (sm_120). NVFP4 requiere soporte hardware; el autor usó Blackwell tanto para el horneado como para la inferencia.
- GPU de consumo: cabe en tarjetas de 16 GB con soporte NVFP4 (por ejemplo, generación Blackwell de 16 GB). En arquitecturas anteriores sin soporte NVFP4 nativo el rendimiento será degradado o no funcionará.
- Despliegue: ComfyUI 0.30.0 o superior, con el fichero en `ComfyUI/models/text_encoders/` y seleccionado en `CLIPLoader` con tipo `minimax`. Requiere además el modelo de difusión y los VAE de Comfy-Org/MiniMax-H3.
- Horneado de la cuantización: una GPU de 16 GB y unos dos minutos para reproducir el proceso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Precisión | Cabe en 16 GB | Censura | Licencia |
|---|---|---|---|---|---|
| Heretic NVFP4 (este repo) | 15,7 GB | NVFP4 mixto + embed INT8 | Sí | No (abliterated) | apache-2.0 |
| Heretic INT8-ConvRot (ethanfel, upstream) | 26,4 GB | INT8 tensorwise con ConvRot | No (requiere offload) | No (abliterated) | apache-2.0 |
| Comfy-Org NVFP4 oficial | 15,7 GB | NVFP4 mixto | Sí | Sí | según MiniMax H3 Community License |

La comparativa se limita a los tres builds del mismo encoder mencionados en la model card; no hay datos de otros encoders alternativos para MiniMax-H3 en la información disponible.

## Limitaciones y advertencias

- No es un modelo de propósito general: no sirve para chat, razonamiento autónomo ni tool calling; solo codifica condicionamiento para MiniMax-H3.
- La recuantización INT8 → NVFP4 hereda el redondeo del build INT8; el autor indica que un horneado directo desde BF16 sería marginalmente más limpio, pero no disponía de esos pesos.
- Trampa crítica de rotación: si se recuantiza sin deshacer ConvRot, el modelo carga y ejecuta sin errores pero produce vídeo sin relación con el prompt. Ante resultados incoherentes, hay que sospechar de un desajuste de rotación antes que de la cuantización.
- Dependencia de hardware: NVFP4 exige soporte nativo (Blackwell, sm_120 en la validación); en GPUs sin ese soporte el modelo no es utilizable o rinde mal.
- Naturaleza abliterated/Heretic: el encoder no aplica los filtros del build oficial, lo que traslada al usuario la responsabilidad sobre el contenido generado y puede afectar a políticas de plataformas o entornos corporativos.
- Licencia: el repo declara apache-2.0, pero los pesos de MiniMax-H3 subyacentes están sujetos a la MiniMax H3 Community License, con posibles restricciones de uso comercial que deben revisarse antes de producción.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada, lo que impide garantizar el comportamiento multilingüe o con prompts largos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente más allá de la prueba del autor.
- Riesgo de alucinación: no evaluado; en un encoder de condicionamiento se traduce en descripciones visuales que no corresponden al prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lwei3341/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4
- Modelo base (INT8-ConvRot de ethanfel): https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-MiniMax-H3-ComfyUI-INT8-ConvRot
- MiniMax-H3 (MiniMaxAI): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Comfy-Org/MiniMax-H3 (modelo de difusión, VAE y encoder oficial): https://huggingface.co/Comfy-Org/MiniMax-H3
- Perfil del autor de la recuantización (Lna-Lab): https://x.com/Tono_Ken3
