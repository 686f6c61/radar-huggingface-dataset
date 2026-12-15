# local-factories/motion-helpers

## Resumen

`local-factories/motion-helpers` no es un modelo entrenado, sino un repositorio espejo que redistribuye copias byte a byte idénticas de ficheros de terceros publicados por sus autores originales. Contiene tres artefactos: el transformer de vídeo Wan2.2-TI2V-5B de Alibaba convertido a fp8 e4m3fn con factores de escala por Kijai, el VAE de Wan2.2 reempaquetado en fp16 por Comfy-Org y el codificador de texto umT5-XXL de Google convertido a int8 por Comfy-Org. El repositorio ocupa 12,4 GB y se publica bajo licencia Apache-2.0.

Su relevancia es logística más que técnica: centraliza en un único punto de descarga las tres piezas necesarias para ejecutar el pipeline de generación de vídeo texto-imagen-a-vídeo de Wan2.2 en ComfyUI, con sumas SHA-256 verificables. No hay pesos originales, ni entrenamiento, ni conversión propia por parte del autor del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo único: pipeline de difusión de vídeo compuesto por transformer Wan2.2-TI2V-5B, VAE Wan2.2 y codificador de texto umT5-XXL |
| Parámetros totales | No disponible (el transformer se distribuye en fp8; el codificador umT5-XXL en int8) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp8 e4m3fn con escala (transformer), fp16 (VAE), int8 convrot (text encoder) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes de un pipeline de difusión para vídeo. El primero es `Wan2_2-TI2V-5B_fp8_e4m3fn_scaled_KJ.safetensors` (5.277.255.650 bytes), el transformer de Wan2.2-TI2V-5B del equipo Wan (Alibaba), convertido a fp8 e4m3fn con factores de escala por Kijai. El segundo es `wan2.2_vae.safetensors` (1.409.400.960 bytes), el VAE de Wan2.2 reempaquetado en fp16 por Comfy-Org. El tercero es `umt5_xxl_int8_convrot.safetensors` (5.690.749.617 bytes), el codificador de texto umT5-XXL de Google usado por Wan, convertido a int8 por Comfy-Org.

El autor del repositorio declara explícitamente que no ha entrenado, convertido ni editado nada: cada fichero es byte idéntico al publicado por su origen, con SHA-256 verificable. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de ajuste (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto e imagen (pipeline texto-imagen-a-vídeo de Wan2.2-TI2V-5B).
- Codificación de prompts textuales mediante umT5-XXL.
- Decodificación latente de vídeo mediante el VAE de Wan2.2.
- Ejecución en ComfyUI gracias al reempaquetado de Comfy-Org.
- Verificación de integridad mediante SHA-256 de cada fichero.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Despliegue local de generación de vídeo en ComfyUI: el repositorio reúne en un solo lugar las tres piezas (transformer, VAE y text encoder) que ComfyUI necesita para cargar el pipeline de Wan2.2-TI2V-5B, evitando descargas dispersas desde varios repositorios.
- Descarga reproducible con verificación de integridad: los SHA-256 publicados permiten validar que los ficheros no se han corrompido ni manipulado durante la descarga, algo útil en entornos de producción o CI.
- Reproducción de resultados de terceros: al ser copias byte idénticas de los originales, permite reproducir exactamente las salidas obtenidas con las versiones publicadas por Kijai y Comfy-Org.
- Investigación sobre cuantización fp8 en difusión de vídeo: el transformer en fp8 e4m3fn con escala sirve para estudiar el impacto de la cuantización en la calidad de vídeo generado frente a los pesos originales.
- Evaluación comparativa de pipelines de vídeo: al disponer de umT5-XXL en int8 y el VAE en fp16 junto al transformer en fp8, se puede medir el compromiso entre VRAM y fidelidad de generación.
- Archivado y espejo ante caídas de repositorios originales: el repositorio actúa como copia de respaldo de artefactos que podrían desaparecer de sus páginas de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño de los ficheros (12,4 GB en total, con transformer de ~5,3 GB en fp8, VAE de ~1,4 GB en fp16 y text encoder de ~5,7 GB en int8), la inferencia completa requiere holgadamente más de 12 GB de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño agregado de los tres componentes sugiere que no cabe en GPU de consumo de gama media sin técnicas adicionales de offloading.
- Opciones de despliegue: ComfyUI (los ficheros están reempaquetados para ese entorno); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `local-factories/motion-helpers` | Espejo de pipeline de vídeo (Wan2.2 + umT5 + VAE) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| `Wan-AI/Wan2.2-TI2V-5B` | Modelo original de vídeo texto-imagen-a-vídeo | 5B (transformer) | No disponible | Apache-2.0 | Hugging Face |
| `Kijai/WanVideo_comfy_fp8_scaled` | Conversión fp8 del transformer de Wan | No disponible | No disponible | Apache-2.0 | Hugging Face |
| `Comfy-Org/Wan-2.2` | Repositorio de artefactos para ComfyUI | No disponible | No disponible | Apache-2.0 | Hugging Face |

La diferencia clave es que `motion-helpers` no aporta un modelo propio: es una agregación de los tres anteriores en un único repositorio con verificación SHA-256.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado ni afinado; no debe evaluarse como tal.
- No está afiliado, patrocinado ni respaldado por los autores originales (Alibaba/Wan, Kijai, Comfy-Org, Google).
- Los ficheros no son los pesos originales tal como se publicaron: el transformer está convertido a fp8, el VAE reempaquetado en fp16 y el text encoder convertido a int8; esas modificaciones las hicieron terceros, no el autor del repositorio.
- La model card del equipo Wan advierte de que quien use los modelos es plenamente responsable de su uso y que este no debe implicar contenido ilegal, daño a personas o grupos, difusión de información personal con fines dañinos, desinformación ni dirigirse a personas vulnerables.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni rendimiento en producción.
- El repositorio se publica "AS IS", sin garantía de ningún tipo, según la licencia Apache-2.0.
- No se dispone de datos de benchmarks ni de requisitos de hardware oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-factories/motion-helpers
- Modelo original Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio GitHub de Wan2.2: https://github.com/Wan-Video/Wan2.2
- Licencia Apache-2.0 de Wan: https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt
- Conversión fp8 de Kijai: https://huggingface.co/Kijai/WanVideo_comfy_fp8_scaled
- Artefactos Comfy-Org Wan-2.2: https://huggingface.co/Comfy-Org/Wan-2.2
- Artefactos Comfy-Org Wan-2.1: https://huggingface.co/Comfy-Org/Wan-2.1
- Codificador umT5-XXL de Google: https://huggingface.co/google/umt5-xxl
