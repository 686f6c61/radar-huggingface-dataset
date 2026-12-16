# beycanai/video-models

## Resumen

`beycanai/video-models` no es un modelo individual, sino un repositorio agregador de pesos para generación, edición, escalado y conversión de vídeo a audio en ComfyUI. Lo mantiene el usuario beycanai y agrupa, por familias, modelos de difusión, codificadores de texto y audio, VAE, LoRAs y checkpoints auxiliares procedentes de terceros (Wan 2.1, Wan 2.2, LTX-2.3, Bernini-R, SCAIL-2, entre otros). El repositorio ocupa 285,4 GB y replica la estructura de carpetas `models/` de ComfyUI, de modo que puede descargarse directamente con el CLI de Hugging Face.

Su relevancia es práctica: evita tener que localizar y descargar decenas de ficheros dispersos en distintos repositorios, y algunos de ellos los consume automáticamente la extensión ComfyUI-BCVideoNodes. Cada fichero se copia sin cambios desde su origen y conserva la licencia de este, salvo los marcados como modificados (principalmente repacks a INT8 ConvRot). La licencia global del repositorio figura como `other`, al coexistir componentes con licencias Apache-2.0, MIT, Gemma Terms of Use y LTX-2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: modelos de difusión (Wan 2.1/2.2, LTX-2.3, Bernini-R, SCAIL-2), codificadores de texto (UMT5-XXL, Gemma 3 12B IT), codificadores de audio (Wav2Vec2), CLIP Vision H, VAE y LoRAs |
| Parametros totales | No disponible como valor único; los modelos de difusión incluidos son de 14B (Wan 2.1/2.2) y 22B (LTX-2.3 dev) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot, FP16, BF16, FP8 E4M3FN escalado (en UMT5-XXL) |
| Idiomas soportados | No disponibles (los codificadores incluyen variantes en inglés y chino para audio) |
| Licencia | `other` a nivel de repo; por fichero: Apache-2.0, MIT, Gemma Terms of Use, LTX-2 Community License |
| Formato de pesos | safetensors y ckpt |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: redistribuye artefactos de terceros organizados por familia. En la familia Wan 2.2 se incluyen modelos de difusión de 14B para texto-a-vídeo (t2v), imagen-a-vídeo (i2v), animación (animate), vídeo-a-audio (s2v) y edición (Bernini-R), en variantes high noise y low noise, la mayoría en INT8 ConvRot. Se acompañan de codificadores de texto UMT5-XXL en FP8, CLIP Vision H, VAE de Wan 2.1, codificadores de audio Wav2Vec2 (inglés y chino) y LoRAs de destilación de Lightx2v para inferencia en 4 pasos, además de LoRAs Stable-Video-Infinity y checkpoints Stand-In y cointeract.

La familia Wan 2.1 aporta SCAIL-2 (14B, INT8 ConvRot) con LoRAs DPO y relight, y LoRAs de destilación Lightx2v. La familia LTX-2.3 incluye un transformer de 22B en versión dev (INT8 ConvRot), proyección de texto BF16, Gemma 3 12B IT QAT en BF16 e INT8, y un VAE de vídeo BF16. No se documentan detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible; solo se indica que la LoRA de SCAIL-2 es de tipo DPO.

## Capacidades

- Generación de vídeo a partir de texto (t2v) con Wan 2.2 14B.
- Generación de vídeo a partir de imagen (i2v) con Wan 2.2 14B.
- Animación de personajes y vídeo con Wan 2.2 Animate 14B (versión base y destilada).
- Generación de audio a partir de vídeo (s2v) con Wan 2.2 S2V 14B y módulo auxiliar.
- Edición de vídeo con Bernini-R (high noise y low noise).
- Escalado y edición con SCAIL-2 sobre Wan 2.1 14B, con LoRAs DPO y relight.
- Generación de vídeo con LTX-2.3 22B dev.
- Codificación de texto con UMT5-XXL y Gemma 3 12B IT (QAT).
- Codificación de audio con Wav2Vec2 en inglés y chino.
- Aceleración de inferencia mediante LoRAs de destilación Lightx2v (4 pasos) y Stable-Video-Infinity.
- Integración directa con ComfyUI y con la extensión ComfyUI-BCVideoNodes.

## Casos de uso

- Generación de clips de vídeo a partir de prompts de texto en ComfyUI: usar los pesos t2v de Wan 2.2 14B (high noise y low noise) junto con UMT5-XXL FP8 y el VAE de Wan 2.1 para producir secuencias en un flujo de nodos estándar.
- Animación de retratos o personajes: emplear Wan 2.2 Animate 14B (o su variante destilada) con CLIP Vision H para transferir movimiento desde un vídeo de referencia a una imagen fija.
- Doblaje o generación de audio sincronizado: usar Wan 2.2 S2V 14B con los codificadores Wav2Vec2 para producir audio condicionado por el vídeo de entrada.
- Edición de vídeo existente: aplicar Bernini-R (high/low noise) para modificar contenido de un clip manteniendo coherencia temporal.
- Escalado y retoque de vídeo: combinar SCAIL-2 14B con sus LoRAs DPO y relight para mejorar resolución e iluminación de material ya generado.
- Inferencia rápida en producción: cargar los checkpoints INT8 ConvRot junto con las LoRAs Lightx2v de 4 pasos para reducir el número de pasos de difusión y el consumo de VRAM.
- Flujos automatizados en ComfyUI: instalar el repositorio en `ComfyUI/models` y dejar que ComfyUI-BCVideoNodes descargue y use automáticamente los ficheros necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia por tamaño de pesos, los modelos de difusión de 14B en INT8 ConvRot rondan los 14-16 GB de pesos, y el transformer LTX-2.3 de 22B en INT8 ConvRot ronda los 22-24 GB; a ello hay que sumar codificadores (UMT5-XXL FP8, Gemma 3 12B IT) y VAE.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, los modelos de 14B en INT8 encajan en GPU de 24 GB (RTX 4090, A10G) con margen ajustado, y los de 22B requieren 32 GB o más (A100 40 GB, H100).
- Cabe en GPU de consumo: previsiblemente sí para los 14B en INT8 en tarjetas de 24 GB; no disponible confirmación oficial.
- Opciones de despliegue: ComfyUI (flujo principal), con la extensión ComfyUI-BCVideoNodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beycanai/video-models (agregador) | 14B y 22B por componente | No disponible | No disponible | other (por fichero: Apache-2.0, MIT, Gemma, LTX-2) | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | 14B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Lightricks LTX-2.3 (dev) | 22B | No disponible | No disponible | LTX-2 Community License | Kijai/LTX2.3_comfy |
| ByteDance Bernini-R | No disponible | No disponible | No disponible | Apache-2.0 | Comfy-Org/Bernini-R |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es una recopilación de pesos de terceros; la calidad y el comportamiento dependen de cada componente original.
- Licencias heterogéneas: aunque el repo figura como `other`, cada fichero conserva su licencia (Apache-2.0, MIT, Gemma Terms of Use, LTX-2 Community License); el uso comercial debe revisarse fichero a fichero y consultar `licenses/`.
- Algunos ficheros están modificados (repacks INT8 ConvRot, repack de Gemma 3 12B IT al layout de Comfy-Org, eliminación de la cabeza CTC en Wav2Vec2 chino), lo que puede alterar ligeramente los resultados frente al original.
- Tamaño del repositorio de 285,4 GB: requiere espacio en disco y ancho de banda considerables; conviene descargar solo las carpetas necesarias.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma en la información disponible.
- Dependencia de ComfyUI y de la extensión ComfyUI-BCVideoNodes para el flujo previsto; no se describe soporte para otros runners.
- Los modelos de difusión de vídeo consumen mucha VRAM y tiempo de inferencia; sin cuantización INT8 o LoRAs de destilación el coste es elevado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/video-models
- Extensión ComfyUI-BCVideoNodes: https://github.com/0xBeycan/ComfyUI-BCVideoNodes
- Wan-AI/Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Wan-AI/Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Wan-AI/Wan2.2-Animate-14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B
- Wan-AI/Wan2.2-S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Comfy-Org/Wan_2.2_ComfyUI_Repackaged: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
- Comfy-Org/Wan-Animate-2: https://huggingface.co/Comfy-Org/Wan-Animate-2
- Comfy-Org/Bernini-R: https://huggingface.co/Comfy-Org/Bernini-R
- Comfy-Org/SCAIL-2: https://huggingface.co/Comfy-Org/SCAIL-2
- Kijai/LTX2.3_comfy: https://huggingface.co/Kijai/LTX2.3_comfy
- Kijai/WanVideo_comfy: https://huggingface.co/Kijai/WanVideo_comfy
- lightx2v/Wan2.2-Distill-Loras: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- BowenXue/Stand-In: https://huggingface.co/BowenXue/Stand-In
- georgexin/cointeract: https://huggingface.co/georgexin/cointeract
- Lightricks/gemma-3-12b-it-qat-q4_0-unquantized: https://huggingface.co/Lightricks/gemma-3-12b-it-qat-q4_0-unquantized
- jonatasgrosman/wav2vec2-large-xlsr-53-english: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn
- laion/CLIP-ViT-H-14-laion2B-s32B-b79K: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
