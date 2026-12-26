# Mrbizarro/ltx-2.5-mlx-hq

## Resumen

LTX-2.5 High add-on for Mac (MLX) es una conversión y cuantización a 8 bits del transformer de LTX-2.5 de Lightricks, preparada por el usuario Mrbizarro para ejecutarse en Apple Silicon mediante la librería MLX. El paquete contiene dos ficheros: el transformer completo (no destilado) convertido a MLX y cuantizado a 8 bits (20,6 GB) y el LoRA destilado oficial de Lightricks para la receta High en dos etapas (8,9 GB en bf16 sin modificar). Es un complemento opcional que desbloquea los modos High, Extend y Keyframes dentro de la aplicación Phosphene.

El modelo resuelve la generación de vídeo local y sin conexión en Mac, cubriendo text-to-video, image-to-video, audio-to-video y text-to-audio-video. Su relevancia radica en que permite ejecutar un modelo de vídeo de 22.000 millones de parámetros en hardware de consumo Apple (se recomienda un Mac de 64 GB) sin depender de servicios en la nube. El repositorio ocupa 29,5 GB en total y requiere aceptar la LTX-2.x Community License Agreement antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (LTX-2.5), convertido a MLX; no se detalla en la model card la variante exacta |
| Parametros totales | 22.000 millones (segun el nombre del LoRA destilado `ltx-2.5-22b-distilled-lora-450`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit para el transformer; LoRA en bf16 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | ltx-2.x-community-license-agreement (licencia comunitaria con restricciones de uso; uso comercial por encima de 10 millones de USD de ingresos anuales requiere licencia de pago) |
| Formato de pesos | safetensors (MLX), 8-bit el transformer y bf16 el LoRA |

## Arquitectura y entrenamiento

El paquete es una derivada de LTX-2.5 de Lightricks: el transformer de generación de vídeo se ha convertido al formato MLX y cuantizado a 8 bits mediante los scripts `scripts/convert_ltx_mlx.py` y `scripts/quantize_ltx.py` de Phosphene, sobre el layout de runtime `dgrauet/ltx-2-mlx` (MIT). El segundo fichero es el LoRA destilado oficial de Lightricks `ltx-2.5-22b-distilled-lora-450.safetensors`, sin cambios en bf16, pensado para la receta High en dos etapas.

La model card indica explícitamente que no se ha realizado ningún entrenamiento y que no se ha eliminado nada del modelo base: solo conversión de layout y cuantización. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, pipeline de alineación (RLHF/DPO) ni innovaciones de atención. La arquitectura subyacente es un transformer de difusión para vídeo, pero la variante concreta (atención estándar, lineal o híbrida) no está detallada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de audio (audio-to-video).
- Generación conjunta de vídeo y audio a partir de texto (text-to-audio-video).
- Modo High (nivel de calidad superior) mediante el transformer completo no destilado en combinación con el LoRA destilado oficial.
- Extend: alargar la duración de un clip existente.
- Keyframes: generación guiada por fotogramas clave.
- Ejecución local y totalmente offline en macOS sobre Apple Silicon (M1, M2, M3, M4, M5), con un único sistema de memoria unificada.
- Soporte de LoRA.
- Soporte de tool calling, agentes, razonamiento conversacional, visión y matemáticas: no disponible (el modelo es un generador de vídeo, no un LLM de propósito general).

## Casos de uso

- Generación de vídeo promocional en Mac sin conexión: un editor o creador de contenidos puede generar clips de 5 segundos a 1280x720 en modo High directamente en su Mac, sin subir material a la nube, usando text-to-video con el transformer completo y el LoRA destilado.
- Iteración de vídeo a partir de storyboard (image-to-video): convertir ilustraciones o renders fijos en secuencias animadas para previsualizar escenas antes de una producción 3D completa, con control por imagen inicial.
- Prototipado de anuncios sincronizados con audio (audio-to-video): generar vídeo a partir de una pista de voz o música para validar montajes de forma rápida.
- Ampliación de clips existentes (Extend): extender la duración de una toma generada previamente sin regenerar todo el plano, útil para construir secuencias más largas por tramos.
- Dirección por keyframes: definir fotogramas clave intermedios para forzar la evolución de la escena y reducir la variabilidad de la generación.
- Generación de vídeo con audio integrado (text-to-audio-video): crear clips con sonido coherente sin un pipeline separado de síntesis de audio.
- Flujos de trabajo privados o con datos sensibles: al ejecutarse offline en Apple Silicon, el material no sale del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Instalación desatendida mediante Pinokio o la app Phosphene: equipos que quieran reproducir el entorno en varios Mac sin gestionar manualmente dependencias ni pesos.

## Benchmarks y rendimiento

La model card no publica puntuaciones de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.). Solo incluye una medición de rendimiento operativo:

| Metrica | Valor |
|---|---|
| Clip de 5 s, modo High, 1280x720 | Mediana de 14 min 50 s en M4 Max (wall-clock de extremo a extremo, incluida la carga del modelo) |
| Memoria pico en High 720p | 49,7 GB |
| Memoria recomendada del equipo | 64 GB |

No se han publicado resultados de benchmarks de calidad (VBench u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: se recomienda un Mac con 64 GB de memoria unificada; el pico medido en modo High a 720p es de 49,7 GB.
- GPU: no hay GPU discreta; la ejecución usa la GPU integrada de Apple Silicon (la model card menciona M1, M2, M3, M4 y M5). El benchmark se midió en un M4 Max.
- ¿Cabe en GPU de consumo? No es su objetivo: está diseñado para Mac con memoria unificada. No se dispone de datos para CUDA (RTX 4090, A100, H100) en la información proporcionada.
- Opciones de despliegue: la app Phosphene (Mac, open source) o instalación mediante Pinokio; el runtime de referencia es `dgrauet/ltx-2-mlx`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia: mediana de 14 min 50 s por clip de 5 s a 1280x720 en modo High en M4 Max. No se proporciona throughput en fotogramas por segundo.
- Ficheros: `transformer-dev.safetensors` (20,6 GB) y `ltx-2.5-22b-distilled-lora-450.safetensors` (8,9 GB); total del repo 29,5 GB. Se recomienda instalar primero el paquete de 8 bits (`Mrbizarro/ltx-2.5-mlx-q8`), ya que los dos ficheros de este complemento van en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formatos | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-2.5 (Lightricks, base) | 22B (segun nombre del LoRA) | No disponible | LTX-2.x Community License Agreement | Hugging Face, requiere aceptar licencia |
| Mrbizarro/ltx-2.5-mlx-hq (este paquete) | 22B, transformer en 8-bit + LoRA bf16 | MLX, safetensors | LTX-2.x Community License Agreement (derivada) | Hugging Face, requiere aceptar licencia |
| Mrbizarro/ltx-2.5-mlx-q8 (paquete base 8-bit) | No disponible | MLX | LTX-2.x Community License Agreement | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de text-to-video (por ejemplo, modelos de otros fabricantes) ni de datos de calidad que permitan comparar rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: es una derivada bajo la LTX-2.x Community License Agreement. Una entidad con ingresos anuales de 10.000.000 USD o más necesita una licencia de pago de Lightricks para cualquier uso que no sea no comercial (contacto: ltxv-licensing@lightricks.com).
- Obligación de propagar la licencia: al compartir cualquier derivado hay que incluir el acuerdo; el texto completo está en `LICENSE-LTX-2.x-Community-License.md` y los cambios realizados en `NOTICE.md`.
- El modelo está orientado a Apple Silicon y macOS: no se documenta soporte en CUDA ni en otros sistemas.
- Idioma: solo inglés según la etiqueta de idioma; no se garantiza calidad con prompts en otros idiomas.
- Hidratación obligatoria: los ficheros están tras un gate de Hugging Face que exige aceptar la licencia antes de descargar.
- Requisito de memoria alto: 49,7 GB de pico a 720p en modo High obligan a equipos de 64 GB.
- Es un complemento, no un modelo autónomo: necesita el paquete 8-bit `Mrbizarro/ltx-2.5-mlx-q8` instalado en la misma carpeta.
- El proyecto Phosphene es independiente y no está afiliado a Lightricks.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad; no hay datos de benchmarks de calidad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-hq
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Código de Lightricks: https://github.com/Lightricks/LTX-2
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- App Phosphene: https://phosphene.video
- Requisitos en Mac: https://phosphene.video/mac-requirements
- Benchmarks: https://phosphene.video/benchmarks/
- Repositorio Phosphene: https://github.com/mrbizarro/Phosphene
- Runtime MLX de referencia: https://github.com/dgrauet/ltx-2-mlx
- Paquete 8-bit base: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q8
