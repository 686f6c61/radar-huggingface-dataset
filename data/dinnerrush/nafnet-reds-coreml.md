# dinnerrush/NAFNet-REDS-CoreML

## Resumen

NAFNet-REDS-CoreML es una conversión a Core ML (formato ML Program, precisión fp16) del modelo NAFNet-REDS-width64 desarrollado originalmente por Megvii Research. Se trata de una red neuronal especializada en deblurring de imágenes (eliminación de desenfoque), entrenada sobre el dataset REDS y con capacidad adicional para corregir artefactos de compresión JPEG. El modelo original pertenece a la familia NAFNet (Nonlinear Activation Free Network), una arquitectura de restauración de imágenes que prescinde de funciones de activación no lineales tradicionales.

La relevancia de esta conversión radica en que permite ejecutar el modelo de forma nativa en dispositivos Apple (macOS 15 o superior e iOS 18 o superior) mediante el framework Core ML, sin necesidad de PyTorch ni de servidores externos. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT. La conversión incluye una reescritura numérica de los pesos para evitar desbordamientos en fp16, manteniendo una paridad de 63-70 dB PSNR frente a la implementación original en PyTorch fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (Nonlinear Activation Free Network), width 64 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 384x384) |
| Tipos de cuantizacion | fp16 (ML Program) |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT (código y pesos originales de Megvii; incluye BasicSR bajo Apache-2.0) |
| Formato de pesos | Core ML ML Package (`.mlpackage`), fp16 |
| Entrada | tensor `x` de forma [1, 3, 384, 384] float32, RGB en rango 0-1 (gamma-encoded) |
| Salida | tensor `y` de forma [1, 3, 384, 384] float32, tile restaurado (no residual) |
| Plataforma mínima | macOS 15 / iOS 18 |

## Arquitectura y entrenamiento

NAFNet es una arquitectura de restauración de imágenes basada en bloques sin activaciones no lineales, que sustituye las funciones de activación tradicionales por operaciones de normalización y multiplicación simple (SimpleGate). El modelo aquí presentado corresponde a la variante width 64 entrenada sobre el dataset REDS para deblurring con artefactos JPEG. La entrada se procesa en tiles de 384x384 píxeles con atención de canal global, lo que coincide con la configuración oficial de test-time TLC (base size 1,5 veces el patch de entrenamiento de 256 píxeles).

La conversión a Core ML fp16 requirió una reescritura numérica de los pesos porque el flujo residual de la red excede el rango fp16. Concretamente, el flujo residual se escala a 1/16 (`intro`, `beta`, `gamma` y los sesgos de `downs` se multiplican por 1/16; los pesos de `ending` por 16; y cada epsilon de LayerNorm por 1/256). Además, LayerNorm eleva al cuadrado `d / max|d|` por píxel en lugar de `d`, evitando desbordamientos sin alterar el resultado. La paridad fp32 de la reescritura es de max |Δ| ≈ 2e-6, y frente a PyTorch fp32 la conversión Core ML fp16 alcanza 63-70 dB PSNR. Los pesos width 64 entrenados en GoPro no pueden convertirse con este método porque su flujo alcanza ~6e5 y las capas finales cancelan valores ~10⁴ veces mayores que la salida, algo que fp16 no puede representar.

## Capacidades

- Deblurring de imágenes: restauración de imágenes desenfocadas, incluyendo desenfoque con artefactos de compresión JPEG.
- Procesamiento por tiles: entrada y salida de 384x384 píxeles, pensada para aplicarse por mosaicos sobre imágenes de mayor resolución.
- Ejecución nativa en Apple: inferencia en dispositivos con macOS 15 o iOS 18 mediante Core ML, sin dependencias de PyTorch.
- Precisión fp16 con paridad verificada frente a la implementación original en fp32.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de visión para restauración de imagen).

## Casos de uso

- Restauración de fotografías en apps de edición para iOS y macOS: el modelo puede integrarse directamente en una app nativa mediante Core ML, aplicando deblurring por tiles de 384x384 sobre fotos capturadas con cámara, con inferencia local sin conexión.
- Mejora de imágenes comprimidas con JPEG: al estar entrenado sobre REDS con artefactos JPEG, es adecuado para pipelines que recuperan calidad en imágenes recompresas o de baja calidad recibidas por mensajería.
- Preprocesado en pipelines de visión por computador: como paso previo a tareas de detección, OCR o reconocimiento, reduciendo el desenfoque de las entradas antes de alimentar otro modelo.
- Procesamiento de vídeo fotograma a fotograma: al operar sobre tiles de tamaño fijo, puede aplicarse a cada frame de un vídeo grabado en condiciones de movimiento para estabilizar la nitidez.
- Digitalización de documentos y archivos: restauración de escaneos o fotos de documentos desenfocados antes de aplicar OCR, aprovechando la corrección de artefactos JPEG.
- Aplicaciones de privacidad local: al ejecutarse en el dispositivo mediante Core ML, permite restaurar imágenes sensibles sin enviarlas a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la conversión: paridad fp32 de la reescritura de pesos con max |Δ| ≈ 2e-6 y PSNR de 63-70 dB entre Core ML fp16 y PyTorch fp32. No se proporcionan valores de PSNR/SSIM frente a ground truth en REDS ni comparativas con otros modelos de deblurring.

## Requisitos de hardware

- VRAM/tamaño del modelo: el repositorio ocupa aproximadamente 0,1 GB; los pesos en fp16 son ligeros y aptos para memoria unificada de dispositivos Apple.
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para la Neural Engine y GPU integrada de chips Apple (series M y A) compatibles con macOS 15 / iOS 18.
- Cabe en dispositivos consumer: sí, en cualquier Mac con macOS 15 o iPhone/iPad con iOS 18, al ser un modelo de ~0,1 GB en fp16.
- Opciones de despliegue: Core ML (ML Program) de forma nativa; no se distribuye en formatos GGUF, safetensors ni ONNX en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NAFNet-REDS-CoreML (este) | no disponible (width 64) | 384x384 fijo | MIT | Core ML (.mlpackage) | Conversión fp16 para Apple |
| NAFNet-REDS-width64 original (Megvii) | no disponible (width 64) | 256 patch de entrenamiento, TLC en test | MIT | PyTorch (.pth) | Implementación de referencia |
| NAFNet-GoPro-width64 | no disponible (width 64) | 256 patch de entrenamiento | MIT | PyTorch (.pth) | No convertible a fp16 por rango del flujo residual (~6e5) |

No se dispone de datos de rendimiento comparativo (PSNR/SSIM) en la información proporcionada para establecer una comparativa cuantitativa con alternativas como Restormer o MPRNet.

## Limitaciones y advertencias

- Entrada fija de 384x384: las imágenes de mayor resolución deben procesarse por tiles, lo que puede introducir costuras si no se solapan adecuadamente.
- Solo deblurring: no realiza superresolución, denoising genérico ni otras tareas de restauración.
- Restricción de plataforma: requiere macOS 15 o iOS 18 como mínimo; no es ejecutable en otros sistemas sin reconversión.
- Los pesos width 64 entrenados en GoPro no son convertibles a fp16 con este método por desbordamiento del flujo residual.
- Licencia MIT: permite uso comercial, pero deben conservarse los avisos de copyright de Megvii (MIT) y de BasicSR (Apache-2.0) incluidos en el fichero LICENSE.
- Riesgo de artefactos en imágenes fuera de la distribución de entrenamiento (REDS); no hay benchmarks públicos que cuantifiquen el rendimiento en otros dominios.
- No se especifican sesgos ni limitaciones idiomáticas por tratarse de un modelo de visión sin componente lingüístico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dinnerrush/NAFNet-REDS-CoreML
- Repositorio original NAFNet (Megvii Research): https://github.com/megvii-research/NAFNet
