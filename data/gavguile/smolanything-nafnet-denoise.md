# GavGuile/smolanything-nafnet-denoise

## Resumen

NAFNet SIDD denoising, smol es una versión comprimida del modelo NAFNet (width 64) entrenado para eliminación de ruido real en imágenes, partiendo de la exportación ONNX publicada por Qualcomm AI Hub. El modelo original fue desarrollado por investigadores de Megvii Research y presentado en el paper "Simple Baselines for Image Restoration" (ECCV 2022). Esta variante la publica el usuario independiente GavGuile mediante su herramienta SmolAnything, que aplica poda estructurada y sustituciones de bajo rango sin reentrenamiento.

El objetivo es reducir el tamaño del modelo manteniendo prácticamente intacta la calidad de restauración. Se eliminan 18,5 millones de parámetros (un 15,9 % del total) y el fichero ONNX baja de 465,7 MB a 390,2 MB, con una pérdida de solo 0,055 dB de PSNR en el conjunto de test SIDD. La arquitectura subyacente es una red de restauración de imágenes no generativa, con 97,5 millones de parámetros y una entrada fija de 256×256 píxeles.

Es relevante para quienes necesitan desplegar denoising de ruido real de cámara de smartphone en entornos con restricciones de tamaño de artefacto, sin renunciar a la fidelidad del modelo original. Al estar en formato ONNX, se integra directamente en ONNX Runtime con aceleración CUDA o CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NAFNet (width 64), red de restauración de imágenes con bloques residuales y atención de canal |
| Parámetros totales | 97,5 M (original: 116 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija 1×3×256×256) |
| Tipos de cuantización | no disponible (solo se distribuye el ONNX en float32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`) |

## Arquitectura y entrenamiento

NAFNet es una red convolucional para restauración de imágenes que sustituye las funciones de activación no lineales tradicionales por SimpleGate (multiplicación de dos activaciones) y simplifica los bloques de atención. La variante aquí comprimida corresponde al modelo de anchura 64 entrenado para denoising de ruido real sobre el dataset SIDD. La compresión se realizó con SmolAnything, que elimina dos ramas residuales de los bloques centrales 4 y 6 (8,4 M de parámetros) y convierte las convoluciones de atención de canal en versiones de bajo rango (rango 4-16 en bloques tardíos, 32-64 en tempranos), sumando otros 10 M de parámetros recortados.

No hay reentrenamiento: cada sustitución se ajusta en forma cerrada mediante mínimos cuadrados con regularización ridge para reproducir las salidas de la capa original sobre recortes ruidosos de calibración. Las capas que procesan píxeles a resolución completa se dejan intactas porque los errores de aproximación se amplifican por SimpleGate. La calibración usó 640 recortes ruidosos de validación de SIDD (escenas 1-20) y el test se evaluó una sola vez sobre las escenas 21-40.

## Capacidades

- Eliminación de ruido real de cámara de smartphone en imágenes sRGB (ruido SIDD).
- Restauración de imagen a imagen con entrada y salida RGB float32 en [0, 1].
- Inferencia sobre recortes fijos de 256×256; imágenes mayores requieren mosaico por teselas.
- Ejecución en ONNX Runtime con proveedores CUDA y CPU.
- No soporta tool calling, agentes, texto, visión semántica ni generación de contenido.
- No es multilingüe ni procesa lenguaje natural.
- No dispone de modo thinking ni capacidades multimodales más allá de la imagen.

## Casos de uso

- Limpieza de fotos de smartphone en pipelines de revelado automático: el modelo elimina ruido de sensor en imágenes sRGB y puede encadenarse tras la captura para mejorar la calidad percibida antes del guardado.
- Preprocesado para visión por computador: reducir ruido antes de detección o segmentación mejora la robustez en condiciones de poca luz, usando el modelo como etapa de restauración en un pipeline de inferencia.
- Aplicaciones móviles o de escritorio con recursos limitados: el fichero ONNX de 390 MB y la inferencia por teselas de 256×256 permiten integrarlo en apps que no pueden alojar el modelo original completo.
- Procesado por lotes en servidor: con ONNX Runtime y CUDA, el modelo procesa teselas en unos 32 ms en una RTX 3070 Ti, lo que permite limpiar grandes volúmenes de imágenes en pipelines ETL.
- Restauración de archivos fotográficos: recuperación de imágenes antiguas o ruidosas de cámaras compactas, siempre que el ruido se parezca al de SIDD.
- Evaluación comparativa de técnicas de compresión: sirve como referencia para medir el impacto de poda y bajo rango en calidad de restauración con métricas PSNR y SSIM.
- Integración en herramientas de edición de imagen como filtro de denoising opcional, con salida en float32 que se recorta a [0, 1] antes de convertir a 8 bits.

## Benchmarks y rendimiento

| Métrica | Original | Este modelo | Diferencia |
|---|---|---|---|
| Parámetros | 116 M | 97,5 M | −15,9 % |
| MACs (256×256) | 63,2 G | 61,6 G | −2,6 % |
| PSNR SIDD test | 40,016 dB | 39,961 dB | −0,055 dB |
| SSIM SIDD test | 0,9182 | 0,9178 | −0,0004 |
| PSNR PolyU (91 recortes) | 36,789 dB | 36,783 dB | −0,006 dB |
| SSIM PolyU (91 recortes) | 0,9546 | 0,9546 | 0,0000 |
| Latencia RTX 3070 Ti (ONNX Runtime CUDA) | 32,6 ms | 32,0 ms | −1,8 % |
| Latencia CPU Ryzen 5 5600X | 703 ms | 700 ms | −0,4 % |
| Tamaño fichero ONNX | 465,7 MB | 390,2 MB | −16,2 % |

El paper original de NAFNet reporta 40,30 dB sobre el conjunto completo de validación SIDD; la cifra de 40,016 dB corresponde al modelo original evaluado sobre la mitad de escenas 21-40.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero es de 390 MB en float32 y la entrada es de 256×256, por lo que el uso de memoria es moderado y cabe en GPUs consumer.
- GPU recomendadas: RTX 3070 Ti o superior para latencias de ~32 ms por tesela; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, cualquier GPU con al menos unos pocos GB de VRAM libre puede ejecutarlo.
- Opciones de despliegue: ONNX Runtime (CUDA o CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: ~32 ms por tesela de 256×256 en RTX 3070 Ti y ~700 ms en CPU Ryzen 5 5600X.
- Throughput: no disponible de forma agregada; se deduce del procesado por teselas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | PSNR SIDD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (smol) | 97,5 M | 256×256 fija | 39,961 dB | MIT | ONNX en Hugging Face |
| NAFNet original (Qualcomm export) | 116 M | 256×256 fija | 40,016 dB | MIT | ONNX en Hugging Face |
| NAFNet PyTorch (paper) | 116 M | tamaño variable | 40,30 dB (validación completa) | MIT | Repo GitHub |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Validado únicamente sobre SIDD (ruido de smartphone en sRGB); el comportamiento en otros tipos de ruido no está garantizado.
- Entrada fija de 256×256: imágenes mayores deben procesarse por teselas solapadas, lo que añade complejidad y posibles costuras.
- Fallos conocidos en zonas oscuras y planas: tanto el original como esta versión producen colores y patrones irreales en teselas oscuras y uniformes.
- No es un modelo generativo: no corrige contenido, solo reduce ruido; no debe esperarse recuperación de detalle perdido.
- Pérdida pequeña pero real de calidad (−0,055 dB PSNR en SIDD), aceptable en la mayoría de casos pero medible.
- Licencia MIT, lo que permite uso comercial, pero se recomienda verificar los términos de los datos y del modelo base.
- Al ser un proyecto independiente, no hay garantía de mantenimiento ni soporte oficial.
- No dispone de cuantizaciones publicadas; el despliegue en entornos muy restringidos requeriría cuantizarlo por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GavGuile/smolanything-nafnet-denoise
- Modelo base (Qualcomm): https://huggingface.co/qualcomm/NAFNet-DeNoise
- Repositorio SmolAnything: https://github.com/gavguile/SmolAnything
- Informe del estudio de compresión: https://github.com/gavguile/SmolAnything/blob/main/examples/nafnet/study/report.md
- Repositorio NAFNet: https://github.com/megvii-research/NAFNet
- Dataset PolyU: https://github.com/csjunxu/PolyU-Real-World-Noisy-Images-Dataset
