# matrixy/pixelot

## Resumen

Pixelot es un paquete de inferencia para generación de pixel art nativo a 64 × 64 píxeles, publicado por el desarrollador matrixy (cuantización a cargo de Yossi Elkrief). No se trata de un modelo entrenado desde cero, sino de una combinación de dos componentes: el modelo de dibujo RD Flow 64 de Retro Diffusion (271 millones de parámetros, sin modificar) y un lector de prompts basado en las capas de texto de Qwen3-VL-4B-Instruct, convertido a GGUF y cuantizado a Q8_0 para ejecutarse con llama.cpp.

El problema que resuelve es práctico: el lector de prompts original en PyTorch ocupa 6,2 GB y tarda unos 7,3 segundos de CPU en procesar un prompt de unas 230 tokens, lo que dificulta su uso en equipos modestos. La versión Q8_0 reduce el lector a 3,3 GB y el tiempo de CPU a 1,1 segundos, manteniendo una adherencia de prompt CLIP prácticamente idéntica (0,340 frente a 0,339). El paquete completo pesa 3,9 GB frente a los 6,8 GB de la versión original.

Es relevante ahora porque demuestra una vía de optimización de pipelines texto-a-imagen mediante cuantización del codificador de texto, sin tocar los pesos del modelo generativo, y porque el flujo completo corre en local con llama.cpp, con soporte de Metal, CUDA y CPU. La licencia del modelo de dibujo es no comercial, lo que condiciona su uso en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para difusión sobre píxeles (RD Flow 64) + lector de prompts transformer (Qwen3-VL-4B, capas de texto 0–26) |
| Parametros totales | 3.114.090.752 (según safetensors del repo); modelo de dibujo: 271 M; lector Q8_0: 3,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de prompt como máximo para el lector |
| Tipos de cuantizacion | Q8_0 (incluida en el repo); el autor compara además Q6, Q5 y Q4 en su informe |
| Idiomas soportados | No disponible (el lector hereda las capacidades multilingües de Qwen3-VL, pero no se documentan idiomas concretos) |
| Licencia | RD Flow 64 Model License (uso no comercial; uso comercial de imágenes generadas permitido según sección 5); lector bajo Apache 2.0 |
| Formato de pesos | safetensors (modelo de dibujo, 542 MB) y GGUF (lector de texto Q8_0, 3,3 GB) |

## Arquitectura y entrenamiento

El componente generativo es RD Flow 64, un modelo de flow matching de 271 millones de parámetros que produce imágenes nativas de 64 × 64 píxeles, es decir, resolución de pixel art real y no un downscaling posterior. Los pesos y la configuración se mantienen sin cambios respecto al original de Retro Diffusion; el repositorio incluye `rd-flow-64.safetensors` (542 MB) y `config.json` con los ajustes de arquitectura y sampler originales.

El componente de texto es un extractor de características derivado de Qwen3-VL-4B-Instruct: se conservan las capas de texto 0–26, la normalización final y el tokenizador embebido, y se descarta el resto del modelo. El lector devuelve 2.560 características por token junto con una máscara de padding que consume el sampler. La conversión a GGUF y la cuantización Q8_0 las realizó Yossi Elkrief sin reentrenar ningún peso. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de pixel art nativo a 64 × 64 píxeles a partir de texto.
- Creación de sprites y conjuntos de sprites coherentes para videojuegos.
- Edición de paleta sobre las imágenes generadas (según la demo del autor).
- Procesamiento de prompts de hasta 512 tokens con el lector Q8_0.
- Ejecución local con llama.cpp; el lector corre en CPU por defecto y el modelo de dibujo usa Apple Metal, CUDA o CPU según detecte PyTorch.
- Integración programática: el lector puede invocarse de forma aislada pasando una caption en crudo y devuelve características y máscara de padding para el sampler.
- No se documentan tool calling, function calling, capacidades de agente, modo thinking, visión de entrada ni audio.

## Casos de uso

- Generación de assets para videojuegos indie: el modelo produce sprites de 64 × 64 directamente utilizables en motores 2D, sin necesidad de reescalado ni postproceso de pixelado, lo que encaja en pipelines de arte procedural.
- Prototipado rápido de personajes y objetos: con 1,1 segundos de CPU por prompt de ~230 tokens, un diseñador puede iterar decenas de variantes en una sesión sobre un portátil sin GPU dedicada.
- Creación de sets de sprites coherentes: la demo del autor muestra generación de conjuntos completos y edición de paleta, útil para mantener consistencia cromática entre animaciones de un mismo personaje.
- Herramientas de autoría integradas en editores: el lector puede llamarse por separado y devolver características de 2.560 dimensiones, lo que permite incrustarlo en una aplicación de escritorio o web local sin cargar el modelo de dibujo en el mismo proceso.
- Pre-generación de assets bajo licencia permisiva para imágenes: la sección 5 de la licencia permite uso comercial de las imágenes generadas, incluidos assets pre-generados, lo que habilita su inclusión en un juego o producto publicado.
- Experimentación e investigación en cuantización de codificadores de texto: el informe de cuantización del autor compara Q8, Q6, Q5 y Q4 con métricas CLIP, y sirve como referencia reproducible para estudiar el impacto de la cuantización en pipelines de difusión.
- Despliegue en hardware sin GPU: al correr el lector en CPU y el modelo de dibujo en CPU o Metal, es viable en equipos tipo NUC o portátiles Apple, aunque las mediciones en Linux NUC están pendientes según el autor.

## Benchmarks y rendimiento

| Metrica | Lector PyTorch original | Lector Pixelot Q8_0 |
|---|---:|---:|
| Pesos del lector de prompts | 6,2 GB | 3,3 GB |
| Pesos totales | 6,8 GB | 3,9 GB |
| Memoria del lector en proceso | 5,9 GB | 4,2 GB |
| Tiempo de CPU para prompt de ~230 tokens | 7,3 s | 1,1 s |
| Adherencia media de prompt CLIP | 0,339 | 0,340 |

Mediciones realizadas en un Apple M5 Max con seis hilos de CPU, comparando PyTorch en bfloat16 con llama.cpp Q8_0. La comparación de imágenes usó 56 prompts con dos semillas por prompt y los mismos pesos de dibujo y ajustes. Q8_0 promedió 0,988 de similitud CLIP de imagen con la misma semilla, frente a 0,946 con semilla distinta; las salidas pueden diferir píxel a píxel. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo son 3,9 GB de pesos; el lector Q8_0 consume 4,2 GB en proceso y el modelo de dibujo 542 MB.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 8 GB o más, y también en CPU.
- GPU recomendadas: cualquier GPU compatible con CUDA o Apple Metal; el autor validó en Apple M5 Max. No se especifican modelos concretos como RTX 4090, A100 o H100.
- Opciones de despliegue: llama.cpp para el lector (GGUF Q8_0), PyTorch para el modelo de dibujo, y la aplicación propia del autor (`prepare.py` + `server.py`) que levanta un lienzo local.
- Latencia: 1,1 segundos de CPU para un prompt de ~230 tokens con seis hilos (lector Q8_0). El tiempo de muestreo del modelo de dibujo no se detalla en la información disponible.
- Las mediciones en Linux NUC están pendientes según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de prompt | Licencia | Despliegue |
|---|---|---|---|---|---|
| Pixelot (RD Flow 64 + Qwen3-VL Q8_0) | 271 M (dibujo) + lector 3,3 GB | 64 × 64 nativo | 512 tokens | No comercial (RD Flow 64 Model License) + Apache 2.0 (lector) | llama.cpp + PyTorch, local |
| RD Flow 64 original (Retro Diffusion) | 271 M (dibujo) + lector PyTorch 6,2 GB | 64 × 64 nativo | No disponible | RD Flow 64 Model License | PyTorch |
| Qwen3-VL-4B-Instruct (solo lector) | 4 B | No aplica (es VLM) | No disponible | Apache 2.0 | Múltiples runtimes |

La comparación directa más relevante es con el RD Flow 64 original, del que Pixelot reutiliza los pesos de dibujo sin cambios y solo optimiza el lector. No se dispone de datos de otros generadores de pixel art comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial para el modelo de dibujo: un producto comercial que embeba o invoque el modelo requiere una licencia escrita adicional de Retro Diffusion.
- La sección 4 de la licencia prohíbe usar las imágenes generadas para entrenar, ajustar o destilar modelos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir sprites incoherentes o con detalles no solicitados; no se documentan tasas de fallo.
- Resolución fija de 64 × 64 píxeles; no admite otras resoluciones sin reescalado externo.
- Límite de 512 tokens de prompt en el lector.
- No se documentan sesgos concretos ni cobertura de idiomas; el rendimiento con prompts en castellano no está verificado.
- Las salidas pueden diferir píxel a píxel entre ejecuciones aunque se fije la semilla (similitud CLIP de 0,988, no identidad exacta).
- Solo se publican pesos Q8_0; Q6, Q5 y Q4 aparecen en el informe comparativo pero no se distribuyen en este repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/matrixy/pixelot
- Aplicación y guía de instalación: https://github.com/MaTriXy/pixelot
- Informe de cuantización y reproducción: https://github.com/MaTriXy/pixelot/blob/main/docs/quantization-report.md
- Código del lector GGUF: https://github.com/MaTriXy/pixelot/blob/main/app/rdflow/reader.py
- Código del pipeline de inferencia: https://github.com/MaTriXy/pixelot/blob/main/app/rdflow/pipeline.py
- Modelo base de dibujo: https://retrodiffusion.ai (Retro-Diffusion/rd-flow-64)
- Modelo base del lector: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia del modelo: LICENSE.md en el repositorio de Hugging Face
- Vídeo de lanzamiento: media/pixelot-launch.mp4 en el repositorio de Hugging Face
