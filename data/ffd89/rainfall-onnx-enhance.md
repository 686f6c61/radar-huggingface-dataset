# FFD89/rainfall-onnx-enhance

## Resumen

`FFD89/rainfall-onnx-enhance` es un repositorio de pesos ONNX, no un modelo de lenguaje: agrupa en una sola página tres redes de restauración de imagen convertidas desde PyTorch a ONNX (opset 17) por el autor del repositorio, FFD89. Los tres componentes son Real-ESRGAN x4plus (superresolución x4 con arquitectura SRVGGNetCompact, en precisión float), DocRes (restauración de documentos) e InstructIR (restauración guiada por instrucciones en lenguaje natural).

El interés práctico del paquete es que evita la dependencia de PyTorch en el despliegue: los grafos se ejecutan con ONNX Runtime, lo que facilita integrarlos en aplicaciones de escritorio, móvil o servidores ligeros en CPU. El autor declara haber convertido los pesos sin alterar la arquitectura ni la semántica de los parámetros, y haber verificado cada modelo localmente en CPU el 25 y 26 de diciembre de 2026.

Es relevante como ejemplo de redistribución trazable: se publican SHA-256 por archivo, se conservan las licencias originales (BSD-3-Clause para Real-ESRGAN, MIT para DocRes e InstructIR) y se incluyen scripts de demostración (`demo_docres.py`, `demo_instructir.py`). El repositorio ocupa 0,6 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres redes convolucionales independientes: SRVGGNetCompact (Real-ESRGAN x4plus), DocRes (restauración de documentos) e InstructIR (restauración condicionada por texto) |
| Parámetros totales | No disponible de forma agregada; pesos ONNX de entre 3,3 MB (`real_esrgan_x4plus.onnx`) y 69 MB (`instructir_text_encoder.onnx`); el conjunto de ficheros de pesos suma unos 0,32 GB |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de imagen variable, con variante `instructir_512x512.onnx` para 512x512 |
| Tipos de cuantización | FP32 (float). No se publican variantes int8, FP16 ni Q4 |
| Idiomas soportados | No aplica a la tarea de visión; InstructIR procesa instrucciones en texto, pero el repositorio no declara lista de idiomas |
| Licencia | BSD-3-Clause (Real-ESRGAN) y MIT (DocRes, InstructIR); el campo `license` del Hub figura como `other` con nombre `bsd-3-clause-mit` |
| Formato de pesos | ONNX (opset 17) con ficheros de pesos externos `.data` en el caso de Real-ESRGAN |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el autor declara explícitamente que los ONNX se obtuvieron exportando pesos PyTorch públicos de los proyectos upstream con opset 17, «sin modificar la estructura de red ni la semántica de los parámetros». Real-ESRGAN x4plus emplea SRVGGNetCompact, una red de superresolución compacta con escala x4; DocRes aborda la restauración de documentos (eliminación de sombras, doblado, desenfoque y degradaciones similares); e InstructIR incorpora un codificador de texto de unos 69 MB que condiciona la restauración según la instrucción recibida.

Las innovaciones prácticas del repositorio son de ingeniería de despliegue, no de modelado: grafos ONNX listos para ONNX Runtime en CPU, variantes dinámicas (`docres_dynamic.onnx`) y de tamaño fijo (`instructir_512x512.onnx`), separación del codificador de texto y de la cabeza LM de InstructIR (`instructir_lm_head.onnx`, 402 KB) y scripts de demostración. El autor publica además hashes SHA-256 por archivo y menciona una incidencia corregida: un `.data` con md5 incorrecto que sustituyó por el ZIP oficial de QAI Hub.

## Capacidades

- Superresolución de imagen x4 con Real-ESRGAN x4plus sobre entrada de tamaño variable.
- Restauración de documentos con DocRes (eliminación de degradaciones como sombras o doblado, según el proyecto upstream).
- Restauración guiada por instrucciones en lenguaje natural con InstructIR, mediante el codificador de texto incluido.
- Ejecución vía ONNX Runtime, con backend CPU verificado por el autor.
- Soporte de dos modos de entrada en DocRes (grafo estático y grafo con formas dinámicas) y de tamaño fijo 512x512 en InstructIR.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: Real-ESRGAN x4plus aplicado en un pipeline de procesado por lotes local con ONNX Runtime, sin GPU ni PyTorch, adecuado para archivos fotográficos digitalizados.
- Digitalización de documentos escaneados: DocRes reduce sombras y degradaciones en capturas de móvil antes de pasarlas a OCR, mejorando la calidad de entrada de un motor de reconocimiento.
- Escaneo móvil en dispositivo: la versión ONNX ejecuta en CPU, lo que permite integrar la restauración en una aplicación de escritorio o móvil sin dependencias pesadas.
- Restauración selectiva por instrucción: InstructIR permite indicar el tipo de mejora deseada (por ejemplo, desenfoque o ruido) sobre un lote heterogéneo sin entrenar modelos específicos por degradación.
- Preprocesado en pipelines de visión por computador: normalizar tamaño y calidad de imágenes antes de un clasificador o detector, usando la variante `instructir_512x512.onnx` para entradas de tamaño fijo.
- Reproducción y auditoría de modelos: los SHA-256 y las licencias adjuntas permiten verificar integridad y cumplimiento en repositorios corporativos que exijan trazabilidad de pesos.

## Benchmarks y rendimiento

El autor no publica benchmarks comparativos estándar (PSNR frente a otros modelos, LPIPS, etc.). Las únicas cifras son de autoaceptación local en CPU con ONNX Runtime los días 25 y 26 de diciembre de 2026:

| Modelo | Métrica | Antes | Después |
|---|---|---|---|
| Real-ESRGAN x4plus | Laplacian | no disponible | 605,2 |
| DocRes | MAE | 75,14 | 5,12 |
| InstructIR | PSNR | 25,17 | 37,07 |

No se indica el conjunto de imágenes de prueba, el número de muestras ni la configuración de ejecución, por lo que estas cifras deben tratarse como verificación de funcionamiento, no como evaluación comparativa.

## Requisitos de hardware

- VRAM estimada: los grafos suman unos 0,32 GB en FP32; la memoria efectiva depende de la resolución de entrada. Con entrada de 512x512 en InstructIR, el conjunto de pesos (text encoder 69 MB + 64 MB + cabeza 0,4 MB) requiere del orden de 0,2 GB solo en pesos, más activaciones.
- CPU: el autor verificó los tres modelos en ONNX Runtime sobre CPU, por lo que funcionan sin GPU.
- GPU recomendadas: no disponible; al ser grafos ONNX de pocos cientos de MB, cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente, aunque no hay datos publicados de latencia.
- Consumer GPU: cabe con holgura en cualquier GPU de consumo actual, incluso en tarjetas de 4 GB, a falta de mediciones oficiales.
- Opciones de despliegue: ONNX Runtime (CPU verificado, proveedores CUDA/DirectML no declarados), así como cualquier runtime compatible con opset 17.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FFD89/rainfall-onnx-enhance | ONNX de restauración de imagen | ~0,32 GB de pesos en FP32 | No aplica | BSD-3-Clause + MIT | Hugging Face, 0 descargas |
| xinntao/Real-ESRGAN | PyTorch, superresolución | SRVGGNetCompact x4plus | No aplica | BSD-3-Clause | GitHub y releases oficiales |
| ZZZHANG-jx/DocRes | PyTorch, documento | No disponible | No aplica | MIT | GitHub |
| mv-lab/InstructIR | PyTorch, restauración por instrucción | Incluye codificador de texto | No disponible | MIT | GitHub |

La aportación del paquete frente a los tres upstream es exclusivamente de formato y empaquetado: los mismos pesos en ONNX con verificación de integridad y demos, sin mejora de calidad declarada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite tareas de texto, razonamiento ni tool calling.
- No hay benchmarks comparativos ni datos de latencia; las cifras publicadas son de autoaceptación local sin protocolo documentado.
- El autor no declara el conjunto de datos de conversión ni pruebas en GPU (CUDA, DirectML); solo CPU está verificado.
- El campo `license` del Hub indica `other` con nombre `bsd-3-clause-mit`, lo que puede complicar el filtrado automático de licencias en herramientas de cumplimiento.
- Aunque las licencias permiten uso comercial y redistribución, se exige conservar los avisos de copyright y no atribuir el respaldo de los autores originales a esta conversión.
- No se publican variantes cuantizadas, por lo que el despliegue en dispositivos muy limitados depende de ONNX Runtime y no de pesos reducidos.
- Existe constancia de una incidencia previa en un fichero `.data` con md5 incorrecto; conviene verificar los SHA-256 publicados antes de usar los pesos en producción.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de comunidad que valide el uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FFD89/rainfall-onnx-enhance
- Real-ESRGAN (upstream, licencia BSD-3-Clause): https://github.com/xinntao/Real-ESRGAN
- DocRes (upstream): https://github.com/ZZZHANG-jx/DocRes
- InstructIR (upstream): https://github.com/mv-lab/InstructIR
- Enlace de licencia declarado en la model card: https://github.com/xinntao/Real-ESRGAN
