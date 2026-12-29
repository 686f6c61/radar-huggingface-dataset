# FFD89/rainfall-onnx-enhance

## Resumen
RainFall ONNX enhance es un repositorio de pesos convertidos a ONNX que agrupa tres modelos de restauración y mejora de imagen: Real-ESRGAN x4plus para superresolución, DocRes para restauración de documentos e InstructIR para restauración guiada por instrucciones en lenguaje natural. Lo publica el usuario FFD89 en Hugging Face y no aporta entrenamiento propio: los ONNX se exportan desde los pesos PyTorch públicos de los proyectos originales con opset 17, sin modificar la arquitectura ni la semántica de los parámetros.

El paquete resulta relevante porque permite desplegar los tres modelos con onnxruntime sin depender de PyTorch, con un tamaño de repositorio de 0,6 GB y licencias permisivas (BSD-3-Clause y MIT) que admiten uso comercial. Incluye archivos de verificación SHA256 y scripts de demostración para DocRes e InstructIR.

Los modelos cubren tareas de visión por computador, no de generación de texto: no hay parámetros de lenguaje general ni ventana de contexto textual más allá del codificador de texto de InstructIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres redes independientes de visión: SRVGGNetCompact (Real-ESRGAN x4plus), DocRes e InstructIR con codificador de texto y LM head |
| Parametros totales | No disponible de forma agregada; los ficheros ONNX individuales oscilan entre 3,7 MB y ~69 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen); longitud de prompt de texto de InstructIR no disponible |
| Tipos de cuantizacion | Float32 en ONNX (opset 17); no se incluyen variantes cuantizadas |
| Idiomas soportados | No disponibles; InstructIR acepta instrucciones en texto, idiomas no especificados |
| Licencia | BSD-3-Clause (Real-ESRGAN) y MIT (DocRes, InstructIR); declarada como bsd-3-clause-mit |
| Formato de pesos | ONNX con datos externos (.onnx + .onnx.data) y ficheros .onnx individuales |

## Arquitectura y entrenamiento
Real-ESRGAN x4plus emplea SRVGGNetCompact, una red convolucional compacta orientada a superresolución x4; el fichero `real_esrgan_x4plus.onnx` (3,3 MB) usa un `.data` externo de 66,7 MB. DocRes es una red de restauración de documentos publicada en dos variantes ONNX (estática de 61,4 MB y dinámica de 62,2 MB). InstructIR es un modelo de restauración guiada por instrucciones que se distribuye en cuatro ficheros: `instructir.onnx` (~64 MB), `instructir_512x512.onnx` (~64 MB), `instructir_text_encoder.onnx` (~69 MB) e `instructir_lm_head.onnx` (~0,4 MB), lo que separa el codificador de texto y la proyección final.

No se han publicado datos de entrenamiento, número de tokens, composición del dataset ni etapas de ajuste por refuerzo o preferencias en la información disponible; los modelos heredan el entrenamiento de sus proyectos upstream.

## Capacidades
- Superresolución de imagen x4 mediante Real-ESRGAN x4plus, con el modelo en float y datos externos.
- Restauración de documentos (DocRes), con variantes de resolución fija y dinámica.
- Restauración guiada por instrucciones en lenguajo natural (InstructIR), con codificador de texto separado.
- Inferencia en CPU con onnxruntime, sin dependencia de PyTorch.
- Verificación de integridad mediante SHA256 de cada fichero.
- Scripts de demostración incluidos: `docres/demo_docres.py` e `instructir/demo_instructir.py`.
- No incluye capacidades de generación de texto, tool calling, agentes ni visión general.

## Casos de uso
- Restauración de archivo fotográfico: aplicar Real-ESRGAN x4plus para ampliar fotografías antiguas o de baja resolución en un pipeline de digitalización, con la ventaja de ejecutarse en ONNX sin GPU dedicada.
- Digitalización de documentos escaneados: usar DocRes para eliminar sombras, ruido y artefactos en escaneos de oficina antes de OCR, con la variante dinámica para páginas de tamaños variables.
- Mejora de miniaturas y material de catálogo: superresolución x4 en lotes mediante onnxruntime para productos y publicaciones web.
- Restauración semiautomática con instrucciones: emplear InstructIR para aplicar ajustes descriptivos (por ejemplo, mejora de contraste o eliminación de desenfoque) en un editor de imagen ligero que embebe los tres ficheros ONNX.
- Despliegue en dispositivos sin PyTorch: integrar los ONNX en aplicaciones de escritorio o servidores ligeros con onnxruntime para evitar el peso de las dependencias de aprendizaje profundo.
- Verificación de integridad en pipelines de CI: comprobar los SHA256 publicados antes de desplegar los pesos en producción.

## Benchmarks y rendimiento
Los únicos datos cuantitativos son los de la aceptación local del autor con onnxruntime en CPU (2026-12-25/26):

| Modelo | Metrica | Resultado |
|---|---|---|
| Real-ESRGAN x4plus | Laplacian (`tools/onnx_enhance_run.py`) | 605,2 |
| DocRes | MAE | 75,14 -> 5,12 |
| InstructIR | PSNR | 25,17 -> 37,07 |

No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Requisitos de hardware
- El modelo más pequeño, Real-ESRGAN x4plus, es de 3,3 MB de grafo con 66,7 MB de datos; DocRes e InstructIR ocupan entre 61 MB y 69 MB por fichero, por lo que el uso de memoria depende de la resolución de entrada y no de los parámetros del modelo.
- Inferencia verificada en CPU con onnxruntime; no se han publicado requisitos de VRAM ni latencias.
- Al ser modelos convolucionales de decenas de megabytes, son candidatos a ejecutarse en GPU de consumo, aunque la información proporcionada no reporta pruebas en RTX, A100 o H100.
- Opciones de despliegue: onnxruntime (CPU y GPU), y los scripts `demo_docres.py` e `demo_instructir.py` incluidos en el repositorio. No se indica soporte de vLLM, llama.cpp ni Ollama, que no son aplicables a modelos de visión de este formato.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| RainFall ONNX enhance (este repositorio) | Paquete ONNX de Real-ESRGAN, DocRes e InstructIR | ONNX (opset 17) | BSD-3-Clause / MIT | Hugging Face |
| xinntao/Real-ESRGAN | Superresolución | PyTorch | BSD-3-Clause | GitHub |
| ZZZHANG-jx/DocRes | Restauración de documentos | PyTorch | MIT | GitHub |
| mv-lab/InstructIR | Restauración guiada por textos | PyTorch | MIT | GitHub |

El repositorio no añade mejoras de calidad frente a sus fuentes: es una conversión de formato que facilita el despliegue en entornos ONNX. No se dispone de comparativas de rendimiento con otros paquetes ONNX similares.

## Limitaciones y advertencias
- Es un paquete de conversión, no un modelo entrenado por el autor; la calidad depende íntegramente de los modelos upstream.
- No se han publicado métricas de sesgo, ni comportamiento en idiomas distintos de los probados en InstructIR.
- Riesgo de artefactos en superresolución con imágenes muy degradadas o fuera de dominio; no hay validación publicada al respecto.
- Las licencias BSD-3-Clause y MIT permiten uso comercial y redistribución, pero exigen conservar avisos de copyright y no atribuir el modelo a los autores originales como respaldo de esta conversión; deben incluirse los ficheros `LICENSE-Real-ESRGAN.txt`, `LICENSE-DocRes.txt` y `LICENSE-InstructIR.txt`.
- La model card está en chino y no incluye documentación de parámetros de entrada/salida; se recomienda revisar los scripts de demostración antes de integrar.
- El repositorio declara el uso de `tools/onnx_enhance_run.py` fuera del paquete, por lo que ese script no está incluido en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/FFD89/rainfall-onnx-enhance
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- DocRes: https://github.com/ZZZHANG-jx/DocRes
- InstructIR: https://github.com/mv-lab/InstructIR
