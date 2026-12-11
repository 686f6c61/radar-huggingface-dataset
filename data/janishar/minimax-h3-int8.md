# Janishar/MiniMax-H3-int8

## Resumen

MiniMax-H3-int8 es una cuantización a int8 del modelo MiniMax H3, un sistema de generación de vídeo texto-a-vídeo desarrollado originalmente por MiniMaxAI. La versión aquí descrita la publica el usuario Janishar y está pensada específicamente para ejecutarse con helmstudio, una herramienta que integra una copia del motor nativo h3.c (de Salvatore Sanfilippo) sobre Apple Silicon (M5). El modelo base combina un transformer de difusión para vídeo con un codificador de texto Qwen3-VL, y esta variante reduce el peso de los componentes principales de bf16 a int8.

La relevancia de esta ficha es doble. Por un lado, demuestra una estrategia de cuantización pragmática para modelos de vídeo de gran tamaño: el transformer de 66 GB en bf16 baja a 47 GB, y el codificador de texto de 67 GB baja a 35,5 GB, lo que reduce el requisito de memoria en torno a un 30 % y un 47 % respectivamente. Por otro, ilustra las limitaciones del ecosistema: los ficheros no son compatibles de forma directa con diffusers ni ComfyUI, requieren un cargador que interprete la escala por fila, y la licencia comunitaria excluye explícitamente territorios como la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

Se trata, por tanto, de un artefacto muy especializado: útil para quien ya trabaja con helmstudio y hardware Apple, y poco adecuado como punto de partida general para producción en otras plataformas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (FL2VA y Ref2VA) más codificador de texto Qwen3-VL |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 con escala F32 por fila de salida (absmax/127); transformer y text encoder en int8, resto en bf16 sin cambios |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license_name: minimax-h3-community) |
| Formato de pesos | safetensors (con tensores `weight` en I8 y `weight_scale` en F32) |

## Arquitectura y entrenamiento

El modelo base MiniMax H3 se organiza en dos rutas funcionales: FL2VA (texto, imagen y primer/último fotograma a vídeo) y Ref2VA (referencias a vídeo), cada una con su propio transformer. Ambas comparten un codificador de texto Qwen3-VL. Esta variante int8 no reentrena nada: modifica los ficheros `.safetensors` del modelo original, cuantizando las proyecciones lineales de atención (qkv y salida) y las capas fc1/fc2 del MLP de cada bloque del transformer, además de las capas lineales del modelo de lenguaje del codificador de texto.

La cuantización del transformer usa el cuantizador nativo de h3 (`quantizer: h3-gpu`), con absmax por fila dividido entre 127 y redondeo a par más cercano; según la model card, h3 genera los mismos bytes a partir de estos ficheros que de los bf16. El codificador de texto usa un cuantizador distinto (`quantizer: torch-bf16scale`), con la escala redondeada a bf16, lo que introduce pequeñas diferencias (misma escena, cambios menores de pose y encuadre). No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante la ruta FL2VA.
- Generación de vídeo condicionada por imagen y por primer y último fotograma (first-last frame to video).
- Generación de vídeo a partir de referencias visuales (Ref2VA).
- Codificación de instrucciones en lenguaje natural mediante Qwen3-VL como text encoder.
- Inferencia nativa en Apple Silicon a través de h3.c y helmstudio.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Prototipado de vídeo generativo en Mac con Apple Silicon: el modelo se ejecuta con helmstudio y h3.c en un M5, lo que permite iterar localmente sin depender de GPUs de datacenter, siempre que se acepte la licencia y el territorio permitido.
- Generación de clips a partir de un guion textual en flujos de preproducción: la ruta FL2VA permite convertir descripciones en vídeo para maquetas rápidas de storyboard.
- Interpolación y control de movimiento entre fotogramas: la funcionalidad first-last frame permite fijar el inicio y el final de un plano y generar la transición, útil en animación y efectos.
- Transferencia de estilo o contenido desde referencias: la ruta Ref2VA posibilita generar vídeo guiado por imágenes de referencia, aplicable a publicidad y contenido de marca.
- Investigación sobre cuantización de modelos de difusión de vídeo: el repositorio sirve como caso de estudio de cuantización int8 por fila con escala F32 y de su impacto cualitativo en la salida.
- Evaluación de motores nativos alternativos: útil para comparar h3.c frente a stacks basados en PyTorch/diffusers en términos de fidelidad de bytes y rendimiento en Apple Silicon.
- Integración en pipelines de generación de vídeo bajo demanda en entornos con hardware Apple y requisitos de licencia compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el transformer ocupa 47 GB por ruta (FL2VA o Ref2VA) y el text encoder 35,5 GB; en total, el repositorio pesa 129,6 GB.
- Hardware objetivo declarado: Apple Silicon, concretamente un M5 con memoria unificada suficiente para cargar los componentes (no se especifica la cantidad mínima).
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; los ficheros no son compatibles de forma directa con diffusers ni ComfyUI.
- Opciones de despliegue: helmstudio con h3.c; no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-int8 (este) | no disponible | no disponible | int8 (transformer y text encoder) | MiniMax H3 Community (excluye UE, RU, Corea del Sur y EE. UU.) | Hugging Face, motor h3.c/helmstudio |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | bf16 | MiniMax H3 Community | Hugging Face |
| Otras alternativas texto-a-vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia comunitaria excluye el territorio de la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; el uso comercial en España queda fuera de su ámbito permitido.
- El uso está sujeto a la Acceptable Use Policy del modelo base.
- Los ficheros no son intercambiables con diffusers ni ComfyUI: requieren un cargador que lea `weight_scale`.
- La cuantización del text encoder introduce diferencias menores respecto a bf16 (pose y encuadre), por lo que la reproducibilidad exacta no está garantizada.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación comunitaria.
- El tamaño total (129,6 GB) y la dependencia de hardware Apple Silicon limitan su despliegue en infraestructura convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janishar/MiniMax-H3-int8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio helmstudio: https://github.com/janishar/helmstudio
- Licencia (LICENSE) y NOTICE: incluidos en el repositorio del modelo
