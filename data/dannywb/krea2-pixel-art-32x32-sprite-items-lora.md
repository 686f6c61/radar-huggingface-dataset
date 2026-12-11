# dannywb/krea2-pixel-art-32x32-sprite-items-lora

## Resumen

Omni 32×32 Pixel Items v2 es un adaptador LoRA de rango 64 para el modelo base Krea-2, desarrollado por el usuario dannywb. Su propósito es generar sprites de objetos de inventario para videojuegos en formato isométrico de 32×32 píxeles, tanto a partir de texto como de imágenes de referencia, además de producir progresiones apilables de 8 etapas y conjuntos completos de equipamiento RPG de 10 ranuras. El adaptador se entrena sobre krea/Krea-2-Raw y se utiliza en inferencia con krea/Krea-2-Turbo en 4-8 pasos sin VAE personalizado.

La innovación principal es el entrenamiento con sobremuestreo entero de 16× (1 píxel nativo = 1 token del DiT), lo que permite al modelo razonar directamente en la rejilla de 32×32 píxeles en lugar de generar una imagen grande y reducirla después. Esto produce siluetas nítidas y paletas controlables, con bloqueos de recuento máximo de colores y de paletas predefinidas (Endesga 32, PICO-8, Game Boy, entre otras).

El adaptador se distribuye con un estudio Gradio autónomo, un generador CLI, la receta de entrenamiento completa y un conjunto de datos abierto de 2.321 objetos personalizados sin activos con copyright. Es relevante para estudios indie y artistas de pixel art que necesitan generar assets de juego de forma rápida y coherente, aunque su licencia comunitaria impone restricciones de uso comercial que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre DiT de Krea-2 (modelo de difusión text-to-image) |
| Parametros totales | no disponible (pesos del adaptador: 458,7 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto textual declarado) |
| Tipos de cuantizacion | FP8 nativo en GPU Ada/Hopper/Blackwell; BF16 en Ampere |
| Idiomas soportados | ingles (en) |
| Licencia | krea-2-community-license (license: other) |
| Formato de pesos | safetensors (formato Diffusers, EDM2 EMA s20) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre el transformer de difusión (DiT) de Krea-2. Se entrena con sobremuestreo entero de 16×, de modo que cada píxel nativo de la rejilla de 32×32 se corresponde con un token del DiT. El checkpoint distribuido es `omni_items32_v2_perfect_edm2_ema_s20_diffusers.safetensors`, con EMA EDM2 en el paso 20 y formato Diffusers. La inferencia se realiza con krea/Krea-2-Turbo en 4-8 pasos y sin VAE personalizado.

El conjunto de entrenamiento es `dannywb/pixel-art-32x32-sprite-items-dataset`, con 2.321 objetos personalizados y referencias HD emparejadas, sin activos de juego con copyright. La model card incluye la receta completa en `training/RECIPE.md` y el script `training/train_omni_items32_v2_perfect.py`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación text-to-sprite de objetos RPG isométricos en 32×32 píxeles con fondo transparente.
- Image-to-sprite: convierte una imagen de referencia (arrastrar y soltar o Ctrl+V) en un sprite 1 a 1.
- Generación de progresiones apilables de 8 etapas en hoja de 128×64 (×1, ×2, ×3, ×4, ×5, ×10, ×25, ×100).
- Generación de conjuntos completos de equipamiento RPG de 9-10 ranuras (amuleto, casco, mochila, arma, armadura, mano secundaria, anillo, piernas, botas, reliquia/municiones) con visor paperdoll interactivo.
- Bloqueo de recuento máximo de colores: 8, 12, 16, 24, 32, 48 o 64 colores.
- Bloqueo de paleta por presets (Endesga 32, Dark Fantasy RPG 32, PICO-8, Sweetie 16, Game Boy) o paleta hexadecimal personalizada.
- Bloqueo de paleta por referencia: extrae los colores dominantes de una imagen subida.
- Protección de contornos nítidos de 1 píxel en negro puro durante la cuantización.
- Bloqueo conjunto de paleta en conjuntos de equipamiento para que las 10 ranuras compartan una paleta coherente.
- Eliminador topológico de fondos v3.2 que respeta metales, acero, granito y brillos blancos.
- Exportación en PNG RGBA transparente nativo, PNG 4× con vecino más cercano y PNG con clave magenta.
- No se declaran capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de inventario para juegos indie: el estudio produce sprites individuales de 32×32 a partir de descripciones textuales, lo que permite poblar catálogos de objetos sin encargar cada pieza a un artista.
- Creación de hojas de progresión de mejoras: la modalidad de 8 etapas genera la secuencia completa de un objeto (de ×1 a ×100) en una sola hoja de 128×64, útil para sistemas de mejora de armas o cultivos.
- Diseño de conjuntos de equipamiento coherentes: la generación de 10 ranuras con bloqueo conjunto de paleta permite vestir a un personaje completo con un estilo cromático unificado para una facción o clase.
- Conversión de conceptos HD a pixel art: el modo image-to-sprite traduce ilustraciones de referencia a sprites de 32×32, acelerando la transición del concept art al asset final.
- Integración en pipelines de assets: el generador CLI `inference.py` permite automatizar la producción por lotes de sprites con paletas fijas dentro de un flujo de construcción de contenido.
- Prototipado rápido de UI de inventario: las exportaciones con clave magenta y PNG 4× se integran directamente en motores como Godot o Unity para maquetar pantallas de inventario antes del arte final.
- Restricción cromática para consolas retro: los bloqueos de paleta Game Boy (4 colores) o PICO-8 (16 colores) permiten generar assets compatibles con limitaciones de hardware retro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11-14 GB en GPU Ada/Hopper/Blackwell con FP8 nativo; en Ampere se usa BF16 y el consumo es mayor (la model card indica 16-24 GB+ de VRAM en total).
- GPU recomendadas: RTX 4090, RTX 5090, L40S, H100 (FP8 nativo); A100 y RTX 3090 (BF16).
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 con FP8; en RTX 3090 con BF16.
- Opciones de despliegue: estudio Gradio autónomo (`studio/omni_items32_studio.py`), generador CLI (`inference.py`) y librería Diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: la inferencia usa 4-8 pasos de Krea-2-Turbo; no se proporcionan cifras concretas de latencia o throughput.
- Requisito adicional: aceptar la licencia y autenticarse en Hugging Face para acceder a krea/Krea-2-Turbo, que está restringido (gated).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni 32×32 Pixel Items v2 (este) | LoRA sobre Krea-2 | no disponible (adaptador de 458,7 MB) | no aplica | krea-2-community-license | Hugging Face, requiere acceso a Krea-2-Turbo |
| Alternativas de pixel art para difusión | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia krea-2-community-license impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estándar.
- El modelo base Krea-2-Turbo está restringido en Hugging Face y requiere aceptar su licencia y autenticarse, lo que condiciona la reproducibilidad y el despliegue.
- Solo se declara soporte de inglés; las indicaciones en otros idiomas pueden degradar la calidad.
- Es un adaptador especializado exclusivamente en sprites de 32×32 isométricos; no está pensado para otros estilos, resoluciones o tareas de imagen general.
- Riesgo de alucinación visual: puede generar siluetas o detalles inconsistentes con la descripción, especialmente en objetos poco representados en el dataset.
- El conjunto de datos tiene 2.321 objetos, un volumen modesto que puede limitar la diversidad de categorías de objetos generados.
- No se han publicado benchmarks objetivos, por lo que la calidad debe evaluarse empíricamente en cada pipeline.
- El recuento de descargas y likes es cero en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-pixel-art-32x32-sprite-items-lora
- Dataset: https://huggingface.co/datasets/dannywb/pixel-art-32x32-sprite-items-dataset
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo de inferencia: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
