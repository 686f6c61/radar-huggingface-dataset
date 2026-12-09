# arraypress/restore-gfpgan

## Resumen

GFPGAN v1.4 es un modelo de restauración de rostros desarrollado originalmente por Tencent ARC y empaquetado aquí por arraypress para su ejecución nativa en Apple Silicon mediante Core AI. El modelo recibe un recorte facial de 512x512 píxeles alineado con la plantilla de cinco puntos FFHQ y devuelve una versión restaurada de la misma resolución, corrigiendo desenfoque, ruido, compresión JPEG y pérdida de detalle en fotografías antiguas o dañadas. Este repositorio concreto no contiene el modelo en formato PyTorch tradicional, sino una conversión optimizada para el framework coreai con pesos en float16.

La relevancia de esta ficha radica en que se trata de una conversión técnica verificable: el autor documenta el hash SHA-256 de los pesos originales, el script de exportación y las métricas de paridad frente a PyTorch float32. Frente a otras distribuciones de GFPGAN, esta versión elimina la dependencia de kernels CUDA de StyleGAN2 y reescribe las convoluciones moduladas para evitar desbordamientos en float16, lo que la hace apta para inferencia local en hardware Apple.

El modelo no es un LLM ni un modelo multimodal generativo: es una red de restauración de imágenes de tipo image-to-image con una única entrada y una única salida. No procesa texto, no tiene ventana de contexto en el sentido lingüístico y no soporta tool calling. Su utilidad es acotada pero muy específica: restaurar rostros en flujos de recuperación de fotografías antiguas ejecutados en Macs con chip de la serie M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GFPGANv1Clean (generador StyleGAN2 con encoder U-Net y módulo de degradación facial) |
| Parámetros totales | no disponible (no declarado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija 512x512) |
| Tipos de cuantización | float16 (pesos y cómputo); no se documentan otras |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | coreai (librería coreai, coreai-torch 0.4.4); no se distribuye safetensors ni GGUF |
| Entrada | tensor [1, 3, 512, 512] RGB en rango 0…1, rostro alineado a plantilla FFHQ de cinco puntos |
| Salida | tensor [1, 3, 512, 512] RGB en rango 0…1 |
| Punto de entrada | `main` |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a GFPGANv1Clean, la variante del generador de GFPGAN que prescinde de los kernels CUDA específicos de StyleGAN2. El modelo combina un generador StyleGAN2 con un encoder U-Net que extrae características del rostro degradado y las inyecta en el espacio latente, de modo que la reconstrucción conserva la identidad del sujeto mientras recupera textura y nitidez. La conversión realizada por arraypress reescribe cada convolución modulada para escalar la entrada y la salida en lugar de los pesos (la misma suma reordenada) y divide el estilo por 1024 para evitar desbordamientos en float16, operación que se cancela matemáticamente. El ruido del decodificador se almacena de forma fija, lo que hace la inferencia determinista.

No se documentan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a CelebA-HQ y FFHQ en las pruebas. Los pesos proceden de GFPGANv1.4.pth de la release v1.3.4 de TencentARC/GFPGAN, con SHA-256 `e2cd4703ab14f4d01fd1383a8a8b266f9a5833dacee8e6a79d3bf21a1b6be5ad`. La paridad frente a PyTorch float32 se midió en recortes alineados de CelebA-HQ, obteniendo entre 55,0 y 62,3 dB de PSNR en GPU. No se menciona RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de restauración de imagen.

## Capacidades

- Restauración de rostros en fotografías antiguas, dañadas o de baja calidad, con recuperación de detalle fino en ojos, piel y cabello.
- Corrección de desenfoque, ruido, reescalado descendente y artefactos de compresión JPEG en recortes faciales.
- Entrada y salida de resolución fija 512x512, pensada para trabajar sobre recortes alineados y no sobre imágenes completas.
- Inferencia determinista gracias al ruido del decodificador almacenado.
- Ejecución nativa en Apple Silicon mediante Core AI, sin dependencia de CUDA.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de texto: es exclusivamente image-to-image.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Digitalización de archivos fotográficos familiares: el modelo se aplica a cada recorte facial detectado y alineado previamente con la plantilla FFHQ, restaurando rostros de negativos escaneados con ruido y desenfoque antes de recomponer la imagen final.
- Restauración de fotos históricas en proyectos de patrimonio: útil para recuperar retratos de baja resolución en archivos municipales o colecciones privadas, ejecutando el modelo localmente en un Mac para no enviar material sensible a la nube.
- Limpieza de retratos para impresión: tras un escaneado a baja resolución, el recorte facial se restaura a 512x512 y se integra en el flujo de ampliación, mejorando la nitidez percibida en la copia impresa.
- Preprocesado en pipelines de reconocimiento facial: la restauración previa de rostros degradados puede mejorar la calidad de las embeddings aguas abajo en sistemas de verificación, siempre que se valide el impacto en la identidad.
- Aplicación de escritorio para usuarios finales: integrada en la herramienta `img restore` de arraypress, permite a usuarios no técnicos restaurar caras desde una interfaz local en macOS sin GPU dedicada.
- Pruebas de investigación en restauración de imagen: la paridad documentada frente a PyTorch float32 (55,0–62,3 dB PSNR) y las métricas LPIPS permiten usar esta conversión como referencia reproducible en experimentos de cuantización o portabilidad.
- Restauración por lotes en servidores Mac: al no requerir CUDA, puede desplegarse en granjas de Mac Studio o Mac mini para procesar colecciones completas de recortes faciales de forma determinista.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| PSNR frente a PyTorch float32 | 55,0–62,3 dB | Recortes alineados de CelebA-HQ, en GPU |
| LPIPS (imagen completa) antes | 0,627 | 40 rostros de CelebA-HQ con desenfoque, ruido, downscale y JPEG |
| LPIPS (imagen completa) después | 0,322 | Mismo conjunto, tras la restauración |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo lógico al tratarse de un modelo de restauración de imagen y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en float16 y un repositorio de 0,2 GB, el modelo es ligero y cabe holgadamente en la memoria unificada de cualquier chip Apple de la serie M.
- GPU recomendadas: hardware Apple Silicon con soporte Core AI; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se indica compatibilidad con RTX 4090 u otras GPU de consumo convencionales en esta conversión.
- Opciones de despliegue: framework coreai (coreai-torch 0.4.4) y la herramienta `img restore` de arraypress; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| GFPGAN v1.4 (esta conversión) | Restauración facial StyleGAN2 | 512x512 alineado FFHQ | Apache-2.0 | Core AI, Apple Silicon |
| GFPGAN v1.4 original (TencentARC) | Restauración facial StyleGAN2 | 512x512 alineado FFHQ | Apache-2.0 | PyTorch, requiere CUDA para kernels StyleGAN2 |
| CodeFormer | Restauración facial con transformer | 512x512 | S-Lab License 1.0 (no comercial en ciertos usos) | PyTorch |
| RestoreFormer | Restauración facial con transformer | 512x512 | Apache-2.0 | PyTorch |

La comparación se limita a nivel de categoría y licencia: no se dispone de datos de benchmarks comunes entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo solo restaura rostros alineados a la plantilla FFHQ de cinco puntos; no procesa imágenes completas ni escenas sin cara.
- La resolución de trabajo está fijada en 512x512; rostros muy pequeños o muy grandes requieren recorte y reescalado previos.
- Riesgo de alteración de identidad: como todo modelo generativo de restauración, puede inventar detalle facial no presente en la imagen original, especialmente con entradas muy degradadas.
- Sesgos conocidos: al haberse validado sobre CelebA-HQ y FFHQ, el comportamiento puede degradarse en rostros con rasgos poco representados en esos conjuntos.
- No se documentan limitaciones idiomáticas ni de contexto porque el modelo no procesa texto.
- Licencia Apache-2.0, que permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio, que incluye avisos de terceros.
- La conversión es específica de Core AI y Apple Silicon; no es portable directamente a otros runtimes sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se han publicado datos de latencia ni throughput, lo que impide estimar costes operativos con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arraypress/restore-gfpgan
- Repositorio de conversión (arraypress/swift-upscale): https://github.com/arraypress/swift-upscale
- GFPGAN original (TencentARC): https://github.com/TencentARC/GFPGAN
