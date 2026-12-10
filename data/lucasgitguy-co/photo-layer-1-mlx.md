# Lucasgitguy-co/Photo-Layer-1-MLX

## Resumen

Photo-Layer-1-MLX es la conversión al framework MLX de Apple del modelo Photo-Layer-1, un modelo de segmentación de imágenes especializado en matting (extracción de canal alfa) y descomposición en capas (foreground/background). Lo desarrolla el usuario independiente Lucasgitguy-co y se publica bajo licencia Apache 2.0. El modelo resuelve la tarea de separar un sujeto del fondo en imágenes RGB, devolviendo logits de matte, primer plano y fondo, lo que lo hace útil para edición fotográfica, composición y pipelines de generación de imágenes.

La relevancia de esta variante concreta es de infraestructura: permite ejecutar la red completa en hardware Apple Silicon mediante MLX, sin depender de PyTorch, y ofrece además pesos en GGUF cargables a través del runtime propio del autor. No es un modelo de lenguaje ni un transformer generativo, sino una red de segmentación de imagen; por tanto, no dispone de contexto textual, tokenizador ni capacidades conversacionales.

El repositorio es pequeño (0,1 GB, 2 ficheros, 228 tensores) y sus pesos son idénticos, valor por valor, al checkpoint original de Photo-Layer-1 en el commit `d5dd9cf`, salvo 24 tensores reordenados en ejes para convoluciones channels-last propias de MLX. Por ello, los resultados de evaluación del modelo original se aplican sin cambios a esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación de imagen para matting y descomposición en capas (detalles de capas no disponibles) |
| Parametros totales | no disponible (228 tensores en 2 ficheros; recuento de parámetros no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen safetensors y GGUF, sin detallar niveles de cuantización |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y GGUF (cargable solo mediante el runtime propio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que `photo_runtime.py` ejecuta la red completa en MLX y que la entrada es un array float32 de forma `[batch, height, width, 3]` en rango 0..1, devolviendo logits de matte, foreground y background. Se trata, por tanto, de una red de segmentación de imagen orientada a matting, no de un transformer de lenguaje. La conversión a MLX reordena 24 tensores a formato channels-last para las convoluciones, manteniendo los valores idénticos al original.

El entrenamiento se documenta en el directorio `training/` del repositorio de GitHub, y la calibración aplicable a este repo en `calibration/README.md`, con herramientas asociadas (`lvw-calibrate`). No se especifican en la información disponible el número de imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con preferencias. El autor indica explícitamente que llama.cpp no puede ejecutar esta arquitectura, lo que condiciona el despliegue a MLX o al runtime Python propio.

## Capacidades

- Matting de imagen: genera un canal alfa (matte) a partir de una imagen RGB, útil para recorte fino de sujetos.
- Descomposición en capas: devuelve primer plano (foreground) y fondo (background) separados.
- Segmentación de imágenes en general, según el pipeline declarado (`image-segmentation`).
- Ejecución nativa en Apple Silicon mediante MLX con tensores float32.
- Carga de pesos GGUF a través del runtime propio (requiere el paquete `gguf`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento (thinking).

## Casos de uso

- Edición fotográfica automatizada: extraer el sujeto de un retrato o producto para sustituir el fondo, usando la salida de matte y foreground del runtime MLX.
- Composición publicitaria: generar capas separadas (producto y fondo) para maquetación en herramientas de diseño sin trabajo manual de recorte.
- Preprocesado para generación de imágenes: producir máscaras alfa y capas que alimenten pipelines de inpainting o sustitución de fondo.
- Herramientas de escritorio en macOS: integrar el modelo en aplicaciones nativas de Apple Silicon aprovechando MLX y evitando la dependencia de PyTorch.
- Procesado por lotes en local: ejecutar la red sobre colecciones de imágenes en equipos Apple para catalogación o limpieza de fondos.
- Prototipado e investigación en matting: servir de base para ajuste fino con el directorio `training/` y comparar exportaciones con `validation.json`.
- Verificación de conversiones: usar los scripts de verificación para comprobar que los pesos MLX coinciden con el checkpoint original antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (métricas de matting como SAD, MSE o IoU) en la información disponible para esta variante. El único dato de validación es de equivalencia de pesos: los 228 tensores del repo son idénticos, valor por valor, al checkpoint original en el commit `d5dd9cf`, con 24 tensores reordenados en ejes. El autor remite a la model card de Photo-Layer-1 para los resultados de evaluación, que no se incluyen aquí.

| Comprobacion | Resultado |
|---|---|
| Tensores verificados | 228 (2 ficheros) |
| Tensores idénticos al original | 228 |
| Tensores reordenados (channels-last) | 24 |
| Fecha de verificacion | 2026-12-08 |
| Metricas de calidad (SAD, MSE, IoU) | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,1 GB, por lo que la huella de pesos es muy reducida y cabe holgadamente en memoria unificada de equipos Apple.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; no se documenta soporte CUDA.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño del repo; no se detallan requisitos mínimos de memoria.
- Opciones de despliegue: MLX con `photo_runtime.py`; pesos GGUF mediante el runtime propio con el paquete `gguf`. llama.cpp no es compatible con esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de contexto cualitativo:

| Modelo | Tipo | Framework | Licencia | Notas |
|---|---|---|---|---|
| Photo-Layer-1-MLX | Matting y capas | MLX | Apache 2.0 | Esta ficha; pesos idénticos al original |
| Photo-Layer-1 | Matting y capas | PyTorch | Apache 2.0 | Checkpoint original del que deriva |
| Photo-Layer-1-GGUF | Matting y capas | Runtime propio | Apache 2.0 | Exportación GGUF del mismo modelo |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts textuales, contexto ni generación de texto.
- No se han publicado métricas de calidad de matting en esta variante; la validación se limita a la equivalencia de pesos.
- llama.cpp no puede ejecutar esta arquitectura, lo que limita las opciones de despliegue fuera de MLX.
- La carga de GGUF requiere el runtime propio y el paquete `gguf`; no es un GGUF estándar de llama.cpp.
- Sesgos conocidos: no documentados; al ser un modelo de segmentación, puede heredar sesgos del dataset de entrenamiento original, no especificado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede producir mattes incorrectos en imágenes fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento original.
- El proyecto es de un autor independiente, con 20 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Exportación GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-GGUF
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/photo-layer-model
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramientas de calibración: https://github.com/Gitguy268/lvw-calibrate
