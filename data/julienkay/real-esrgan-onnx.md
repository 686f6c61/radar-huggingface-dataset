# julienkay/Real-ESRGAN-onnx

## Resumen

Real-ESRGAN-onnx es una exportación no oficial a formato ONNX de tres modelos de superresolución de imágenes de la familia Real-ESRGAN, originalmente desarrollados por Xintao Wang, Liangbin Xie, Chao Dong y Ying Shan. La exportación la mantiene julienkay y está pensada para su uso con Unity Inference Engine, en concreto para la herramienta Crisp, que escala texturas dentro del editor de Unity.

El repositorio incluye tres variantes: Real-ESRGAN General x4v3 (2,3 MiB), Real-ESRGAN x4plus (32,2 MiB) y Real-ESRGAN x4plus anime 6B (8,6 MiB). Todos aplican un factor de escala x4 sobre imágenes RGB de entrada con altura y anchura dinámicas, y los pesos se almacenan en float16 aunque el grafo calcula en float32.

Es relevante para desarrolladores que necesiten superresolución de imágenes en pipelines locales sin depender de PyTorch en tiempo de inferencia, especialmente en entornos Unity o en aplicaciones que requieran modelos ONNX ligeros y con licencia permisiva (BSD-3-Clause).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (x4plus, x4plus anime 6B) y SRVGGNetCompact (General x4v3) |
| Parametros totales | no disponible (pesos en float16: 2,3 MiB / 32,2 MiB / 8,6 MiB segun variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision image-to-image) |
| Tipos de cuantizacion | float16 en pesos con Cast a float32 en el grafo; existe version GGUF cuantizada en julienkay/Real-ESRGAN-gguf |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 17), con pesos almacenados en float16 |

## Arquitectura y entrenamiento

Los modelos originales emplean dos arquitecturas distintas. Real-ESRGAN x4plus y x4plus anime 6B usan RRDBNet, una red residual densa con bloques RRDB orientada a superresolución de alta calidad. Real-ESRGAN General x4v3 usa SRVGGNetCompact, una arquitectura más ligera basada en convoluciones y pixel shuffle (implementado en la exportación como reshape más transpose en lugar de un nodo DepthToSpace). La exportación define ambas arquitecturas en PyTorch plano, carga los pesos `params_ema` con `strict=True` y exporta con `torch.onnx.export` en opset 17 con altura y anchura dinámicas.

El entrenamiento original de Real-ESRGAN se basa en degradaciones sintéticas de alta orden para robustez ante imágenes reales, pero los detalles concretos de dataset, número de pasos y técnicas de ajuste no están disponibles en la información proporcionada. La exportación no reentrena: solo convierte los checkpoints publicados en los releases oficiales de Real-ESRGAN a ONNX y transforma los pesos float32 de 16 o más valores a float16, seguidos de un Cast a float32 para que el grafo opere en precisión completa.

## Capacidades

- Superresolución de imágenes con factor de escala x4 sobre entradas RGB en rango [0, 1].
- Entrada con altura y anchura dinámicas (tensor `input` de forma [1, 3, H, W]) y salida [1, 3, 4H, 4W].
- Tres variantes especializadas: general (x4v3, ligera), fotografía real (x4plus) y anime/ilustración (x4plus anime 6B).
- Ejecución en Unity Inference Engine mediante la herramienta Crisp, con API C# (`Upscaler.LoadAsync`, `UpscaleAsync`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión image-to-image.

## Casos de uso

- Escalado de texturas en el editor de Unity: Crisp carga los modelos ONNX y aplica superresolución x4 a texturas de baja resolución antes de empaquetarlas, aprovechando la integración nativa con Unity Inference Engine.
- Mejora de material fotográfico en aplicaciones de escritorio: la variante x4plus permite aumentar la resolución de fotografías de usuario en local sin depender de servicios en la nube.
- Reescalado de ilustraciones y sprites de anime: la variante x4plus anime 6B está específicamente entrenada para arte de estilo anime, con un tamaño reducido (8,6 MiB) adecuado para distribución dentro de un juego.
- Restauración de capturas y assets en pipelines de contenido: la variante General x4v3 (2,3 MiB) es lo bastante ligera para procesar lotes de imágenes en tiempo casi real en CPU o GPU modesta.
- Integración en herramientas de edición de imagen o videojuegos: al ser ONNX con dimensiones dinámicas, se puede incrustar en aplicaciones .NET, Unity o cualquier runtime con soporte ONNX Runtime.
- Prototipado de pipelines de visión en investigación: sirve como bloque de superresolución previo a modelos de detección o segmentación cuando las imágenes de entrada tienen baja resolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los modelos pesan entre 2,3 MiB y 32,2 MiB en disco y el grafo opera en float32, por lo que la memoria necesaria depende principalmente del tamaño de la imagen de entrada y de las activaciones intermedias.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o Unity Inference Engine; no se requieren aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para imágenes de tamaño moderado.
- Opciones de despliegue: Unity Inference Engine (vía Crisp), ONNX Runtime en Python, C#, C++ u otros lenguajes con bindings; existe una versión GGUF cuantizada en julienkay/Real-ESRGAN-gguf para runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN-onnx (este repo) | 2,3 / 32,2 / 8,6 MiB en float16 | x4 | ONNX | BSD-3-Clause | Hugging Face |
| Real-ESRGAN-gguf (julienkay) | no disponible | x4 | GGUF cuantizado | BSD-3-Clause | Hugging Face |
| Real-ESRGAN original (xinntao) | checkpoints .pth originales | x4 | PyTorch | BSD-3-Clause | GitHub releases |
| Otros modelos de superresolución (ESRGAN, SwinIR) | no disponible en la informacion | variable | variable | variable | no disponible |

La principal diferencia frente a los checkpoints originales de Real-ESRGAN es el formato (ONNX frente a PyTorch) y la reducción de tamaño por el almacenamiento en float16. La versión GGUF del mismo autor ofrece cuantización adicional para runtimes que la soporten.

## Limitaciones y advertencias

- Es una exportación no oficial: no está mantenida por los autores originales de Real-ESRGAN y puede divergir de los checkpoints oficiales en el futuro.
- Los pesos se almacenan en float16 pero el grafo calcula en float32, por lo que el ahorro de memoria es solo en disco, no en cómputo.
- Al ser un modelo de superresolución, puede introducir artefactos o alucinaciones visuales en imágenes con ruido extremo o contenido fuera de su dominio de entrenamiento.
- No hay información sobre sesgos del dataset de entrenamiento original ni sobre su comportamiento en dominios específicos (médico, satelital, etc.).
- La licencia BSD-3-Clause permite uso comercial, pero exige mantener el aviso de copyright y la cláusula de no endoso.
- No se proporcionan métricas de calidad (PSNR, SSIM, LPIPS) en la información disponible, por lo que la evaluación comparativa debe hacerse por cuenta del usuario.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/Real-ESRGAN-onnx
- Versión GGUF: https://huggingface.co/julienkay/Real-ESRGAN-gguf
- Repositorio original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Releases de Real-ESRGAN (checkpoints): https://github.com/xinntao/Real-ESRGAN/releases
- Herramienta Crisp: https://github.com/julienkay/tools.doji.crisp
- Script de exportación: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/export_realesrgan.py
- Script de conversión a float16: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/onnx_weights_fp16.py
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@2.6/manual/index.html
