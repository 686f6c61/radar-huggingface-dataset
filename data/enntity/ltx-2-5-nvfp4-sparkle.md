# Enntity/LTX-2.5-NVFP4-Sparkle

## Resumen

LTX-2.5-NVFP4-Sparkle es un empaquetado del modelo de generación de vídeo a partir de imagen (image-to-video) LTX-2.5 de Lightricks, convertido por Enntity para ejecutarse en Glitter, un runtime propio, sobre una única NVIDIA DGX Spark. El modelo base es un transformer de vídeo destilado de 22 000 millones de parámetros que incorpora un codificador de texto Gemma 4 de 12 000 millones. El pack redistribuye los pesos en formato NVFP4 (bloques en 4 bits con escalas, normas y puertas en BF16) junto con los motores TensorRT del autoencoder de vídeo y audio.

La relevancia de esta ficha está en que demuestra la viabilidad de ejecutar un modelo de vídeo de escala 22B en hardware de escritorio de gama alta (GB10 de la DGX Spark), algo que hasta ahora requería GPUs de centro de datos. El pack incluye el manifiesto `sparkle.json` con tamaños y checksums SHA-256 de cada fichero, lo que facilita la verificación de integridad en despliegues.

No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización y reempaquetado del modelo base de Lightricks. La model card no documenta detalles sobre el entrenamiento original ni sobre el dataset utilizado, por lo que los apartados correspondientes se limitan a lo que el autor declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (destilado) con codificador de texto Gemma 4 |
| Parametros totales | 22 000 millones (transformer de vídeo) + 12 000 millones (codificador de texto Gemma 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 para bloques del transformer y del codificador de texto; BF16 para normas y puertas; FP8/BF16 en los motores TensorRT del VAE |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (modelo de vídeo); Apache 2.0 (Gemma 4) |
| Formato de pesos | `.glit` (NVFP4 empaquetado), `.bin` (BF16), `.plan` (TensorRT), `.json` (tokenizer y manifiesto) |
| Tamano del repo | 22,6 GB |
| Pipeline | image-to-video |
| Hardware objetivo | NVIDIA DGX Spark (GPU GB10) con TensorRT 10.13.3.9 |

## Arquitectura y entrenamiento

El modelo base LTX-2.5 es un transformer de difusión para generación de vídeo, en su variante destilada, que se acompaña de un codificador de texto Gemma 4 de 12 000 millones de parámetros con capas conectoras específicas de LTX-2.5. El pack de Enntity no modifica la arquitectura: convierte los bloques del transformer y del codificador de texto a NVFP4, mantiene normas y puertas en BF16 y exporta el autoencoder de vídeo y audio a motores TensorRT precompilados para la GPU GB10.

Los motores TensorRT se construyeron con TensorRT 10.13.3.9, la versión incluida en la imagen `nvcr.io/nvidia/pytorch:25.10-py3` sobre la que se basa la imagen Docker de Glitter. Según la model card, los motores del autoencoder se exportaron desde LTX-2.3, cuyos pesos son idénticos a los de LTX-2.5. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video) a resolución 512x512.
- Generación de clips de unos 4,8 segundos de duración según las mediciones del autor.
- Codificación de texto mediante Gemma 4 para el condicionamiento de los prompts.
- Codificación y decodificación de audio a través de un motor TensorRT específico.
- Producción de clips de avatar (idle y gestos) a partir de un retrato en el entorno SparkLive.
- Ejecución en una única DGX Spark mediante el runtime Glitter.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de clips de avatar para asistentes virtuales: a partir de un retrato, el pack permite filmar clips de reposo y gestos que se pueden usar en interfaces conversacionales; el autor reporta unos 6 minutos para un conjunto de 18 clips.
- Producción de vídeo corto para redes sociales: clips de 4,8 s a 512x512 generados en 9-12 s permiten iterar rápidamente sobre variaciones de una misma imagen de partida.
- Previsualización de storyboards: convertir ilustraciones o fotogramas clave en animaciones breves para validar ritmo y composición antes de una producción mayor.
- Prototipado de experiencias interactivas: integración del runtime Glitter en aplicaciones que necesiten generar vídeo bajo demanda en hardware local sin depender de la nube.
- Investigación en cuantización NVFP4: el pack sirve como referencia reproducible para estudiar el impacto del formato NVFP4 en un transformer de difusión de 22B.
- Demostraciones de vídeo generativo en ferias o entornos con conectividad limitada: al ejecutarse en una única DGX Spark, el sistema completo cabe en una estación de trabajo local.
- Generación de material audiovisual con audio: el motor de audio incluido permite producir clips con pista sonora asociada, útil para pruebas de doblaje o sonorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de velocidad medidas el 2026-12-12 en una DGX Spark durante la construcción de avatares en SparkLive:

| Escenario | Duracion / cantidad | Tiempo medido |
|---|---|---|
| Clip a 512x512 | 4,8 s | 9-12 s |
| Conjunto de clips de avatar | 18 clips | ~6 minutos |

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GPU GB10. Los motores TensorRT `.plan` están compilados específicamente para esta GPU y no cargan en otras.
- Versión de TensorRT: 10.13.3.9, la incluida en la imagen `nvcr.io/nvidia/pytorch:25.10-py3`. Otras versiones no son compatibles con los motores precompilados.
- VRAM estimada: no disponible de forma explícita; el tamaño del repo (22,6 GB) da una cota inferior orientativa para almacenamiento, no para memoria en ejecución.
- GPU de consumo: no se documenta compatibilidad con RTX 4090, RTX 5090 ni otras GPU de consumo; los motores TensorRT no son portables.
- Opciones de despliegue: runtime Glitter (`glitter install ltx25`) e integración con SparkLive. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: 9-12 s por clip de 4,8 s a 512x512 en una DGX Spark; unos 6 minutos para 18 clips de avatar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-NVFP4-Sparkle (este) | 22B + 12B texto | no disponible | NVFP4, TensorRT `.plan` | LTX-2.x Community License | Hugging Face, runtime Glitter |
| Lightricks/LTX-2.5 (base) | 22B + 12B texto | no disponible | pesos originales (no detallados) | LTX-2.x Community License | Hugging Face |
| Otros modelos image-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye datos de rendimiento de modelos alternativos que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Los motores TensorRT están compilados para la GPU GB10 y TensorRT 10.13.3.9; no son portables a otras GPU ni a otras versiones de TensorRT.
- El pack no incluye retratos ni prompts de ejemplo, por lo que el usuario debe aportar sus propias imágenes de entrada.
- No se documentan sesgos conocidos, tasas de alucinación visual ni limitaciones idiomáticas del codificador de texto.
- Licencia restrictiva: uso gratuito solo si los ingresos anuales de la organización son inferiores a 10 000 000 USD; a partir de esa cifra, cualquier uso distinto del no comercial requiere una licencia de pago de Lightricks (licensing@ltx.io).
- Las restricciones de uso del Anexo A se aplican a todos los usuarios y a cualquier tercero al que se transfieran los ficheros.
- El modelo base es destilado, lo que puede implicar menor diversidad o fidelidad que la variante no destilada; no se detalla en la información disponible.
- El tamaño del repo (22,6 GB) y la dependencia de Glitter limitan su uso a entornos preparados para este runtime.
- No se especifican requisitos de VRAM en ejecución, lo que dificulta planificar despliegues fuera de la DGX Spark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enntity/LTX-2.5-NVFP4-Sparkle
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Runtime Glitter: https://github.com/Enntity/glitter
- SparkLive: https://github.com/Enntity/sparklive
- Licencia (texto completo en el repo): LICENSE.md
