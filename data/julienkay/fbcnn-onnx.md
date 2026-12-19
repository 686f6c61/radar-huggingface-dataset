# julienkay/FBCNN-onnx

## Resumen

FBCNN-onnx es una exportación no oficial a formato ONNX del modelo de color de FBCNN ("Towards Flexible Blind JPEG Artifacts Removal", ICCV 2021), desarrollado originalmente por Jiaxi Jiang, Kai Zhang y Radu Timofte. La exportación la mantiene julienkay y está pensada para su uso con Unity Inference Engine dentro de la herramienta Crisp, que elimina artefactos de compresión JPEG y de bloques en texturas antes de reescalarlas.

No es un modelo de lenguaje: es una red de eliminación de artefactos JPEG de tipo image-to-image, con arquitectura CNN de parámetros fijos `nc=[64, 128, 256, 512]` y `nb=4`. El modelo procesa imágenes RGB en el rango [0, 1] y devuelve la imagen limpia junto con un factor de calidad JPEG estimado en [0, 1], lo que permite una restauración "ciega" (sin conocer la calidad de compresión de entrada).

Su relevancia práctica radica en que los pesos se almacenan en float16 dentro de un grafo ONNX de opset 17 con altura y anchura dinámicas (múltiplos de 8), ocupando 137,2 MiB, lo que facilita su integración en pipelines de assets gráficos en Unity y en herramientas de procesamiento de imagen en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN FBCNN (FBCNN color), `nc=[64, 128, 256, 512]`, `nb=4` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | Pesos en float16 con Cast a float32; computo en float32. Existe versión GGUF con pesos cuantizados (julienkay/FBCNN-gguf) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, float16 con Cast a float32); GGUF en la versión alternativa |

## Arquitectura y entrenamiento

FBCNN es una red convolucional diseñada para la eliminación flexible y ciega de artefactos JPEG. La exportación ONNX reconstruye la red a partir de `network_fbcnn.py` del repositorio original con `nc=[64, 128, 256, 512]` y `nb=4`, y carga los pesos con `strict=True`. El forward exportado es el de FBCNN sin su padding interno de entrada; la herramienta Crisp alimenta la red con tiles de tamaño múltiplo de 8.

La exportación se genera con `torch.onnx.export` en opset 17 con altura y anchura dinámicas. Todos los pesos float32 con 16 o más valores se almacenan como float16 seguidos de un `Cast` a float32, de modo que el grafo computa en float32. La entrada es `input` [1, 3, H, W] en RGB [0, 1]; las salidas son `output` [1, 3, H, W] (imagen limpia) y `quality` [1, 1] (factor de calidad JPEG predicho en [0, 1]), todas float32. No se dispone de información sobre el conjunto de entrenamiento, número de tokens o pasos de entrenamiento en la documentación proporcionada.

## Capacidades

- Eliminación de artefactos de compresión JPEG y de bloques en imágenes RGB.
- Restauración ciega: estima el factor de calidad JPEG de la imagen de entrada en el rango [0, 1] sin conocerlo a priori.
- Procesamiento image-to-image con altura y anchura dinámicas (múltiplos de 8).
- Integración con Unity Inference Engine mediante el paquete `Doji.AI.Crisp`.
- Uso previo al reescalado de texturas (upscaling) para mejorar la calidad del resultado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Limpieza de texturas en pipelines de videojuegos: Crisp ejecuta FBCNN sobre texturas comprimidas con JPEG antes de aplicar upscaling, reduciendo artefactos de bloque que se amplificarían al reescalar.
- Restauración de imágenes históricas o de baja calidad: el modelo elimina artefactos de compresión en fotografías antiguas digitalizadas con JPEG de baja calidad, usando la estimación de calidad para adaptar la restauración.
- Preprocesado en pipelines de visión por computador: limpiar imágenes comprimidas antes de pasarlas a un modelo de detección o segmentación reduce falsos positivos causados por artefactos de bloque.
- Procesamiento por tiles en tiempo real: al aceptar altura y anchura dinámicas múltiplos de 8, se puede trocear una imagen grande en tiles y procesarlos secuencialmente en Unity Inference Engine con memoria acotada.
- Mejora de assets en herramientas de edición: integración en editores de texturas para limpiar automáticamente imágenes comprimidas antes de exportarlas a otros formatos.
- Restauración de capturas o miniaturas: recuperar calidad visual en miniaturas y capturas de pantalla comprimidas con JPEG para su uso en interfaces o catálogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX ocupa 137,2 MiB en disco con pesos float16; el grafo computa en float32, por lo que el consumo en memoria durante la inferencia depende del tamaño de los tiles procesados (no se proporcionan cifras exactas).
- GPU recomendadas: no disponible. Al ser un modelo CNN de tamaño moderado, es apto para GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del archivo (137,2 MiB) y la naturaleza CNN del modelo; no se detallan modelos concretos.
- Opciones de despliegue: Unity Inference Engine (vía el paquete `Doji.AI.Crisp`); versión GGUF disponible en `julienkay/FBCNN-gguf` para su carga por defecto en Crisp. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del mismo dominio, el propio repositorio original de FBCNN (jiaxi-jiang/FBCNN) ofrece el modelo en PyTorch (`fbcnn_color.pth`), pero no se han incluido datos comparativos de rendimiento ni de otros eliminadores de artefactos JPEG.

## Limitaciones y advertencias

- Es una exportación no oficial: no está mantenida por los autores originales de FBCNN.
- El forward exportado omite el padding interno de entrada de FBCNN; el llamador debe garantizar que la altura y la anchura sean múltiplos de 8.
- Los pesos se almacenan en float16 pero el grafo computa en float32, por lo que el ahorro de memoria es parcial respecto a una ejecución completamente en float16.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a un modelo de imagen) ni limitaciones de idioma.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; se aplican los términos de la licencia original.
- No se han publicado benchmarks ni métricas de calidad en la información disponible, por lo que el rendimiento real en producción debe validarse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/julienkay/FBCNN-onnx
- Versión GGUF: https://huggingface.co/julienkay/FBCNN-gguf
- Repositorio original de FBCNN: https://github.com/jiaxi-jiang/FBCNN
- Releases de FBCNN (pesos `fbcnn_color.pth`): https://github.com/jiaxi-jiang/FBCNN/releases
- Herramienta Crisp: https://github.com/julienkay/tools.doji.crisp
- Script de exportación: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/export_fbcnn.py
- Script de conversión a float16: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/onnx_weights_fp16.py
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@2.6/manual/index.html
