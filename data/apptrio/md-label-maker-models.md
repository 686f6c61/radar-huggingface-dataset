# apptrio/md-label-maker-models

## Resumen

`apptrio/md-label-maker-models` no es un modelo de lenguaje, sino un repositorio de artefactos ONNX que empaqueta copias sin modificar de modelos de terceros utilizados por la aplicacion web MD Label Maker. El repositorio agrupa dos modelos de inpainting (LaMa y MI-GAN) y dos modelos de OCR de la familia PP-OCRv5 de PaddlePaddle (deteccion de texto y reconocimiento en coreano), todos ellos en formato ONNX para ejecutarse en el navegador del usuario mediante ONNX Runtime Web.

El objetivo es garantizar la disponibilidad de las dependencias de la aplicacion sin depender de los repositorios originales: los ficheros solo se han renombrado con el prefijo del hash SHA-256 para trazabilidad, y el credito corresponde integramente a los autores originales. El repositorio ocupa aproximadamente 0,3 GB y se distribuye bajo una licencia compuesta MIT y Apache-2.0 segun el modelo de origen.

Es relevante para desarrolladores que necesiten ejecutar tareas de inpainting y OCR localmente en el navegador, sin enviar imagenes a servidores externos, y que quieran reproducir exactamente las mismas dependencias con verificacion criptografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mezcla de modelos: inpainting tipo LaMa y MI-GAN; OCR PP-OCRv5 mobile det/rec) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (LaMa); el resto no disponible |
| Idiomas soportados | Reconocimiento OCR en coreano (diccionario `korean_ppocrv5_mobile_rec.f757fa1c.yml`); deteccion independiente del idioma |
| Licencia | MIT y Apache-2.0 (compuesta; ver README del repositorio) |
| Formato de pesos | ONNX (con un fichero YAML de diccionario de caracteres) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye artefactos ONNX de terceros. LaMa (`lama_fp32.1faef530.onnx`, 208 MB) es un modelo de inpainting de imagenes basado en una red fully convolutional con percepcion de Fourier, portado a ONNX desde el repositorio `advimman/lama` (variante big-lama). MI-GAN (`migan_pipeline_v2.6f1f3530.onnx`, 28 MB) es un generador de inpainting ligero orientado a dispositivos de baja capacidad, desarrollado por Picsart AI Research.

Los dos modelos de OCR proceden de PaddleOCR: `ppocrv5_mobile_det.a4319856.onnx` (4,8 MB) es el detector de regiones de texto de PP-OCRv5 en su variante mobile, y `korean_ppocrv5_mobile_rec.92f0b778.onnx` (13,4 MB) es el reconocedor mobile especializado en coreano, acompanado del diccionario de caracteres en YAML. Todos los ficheros se renombran con los primeros 8 caracteres de su SHA-256, y el README incluye la tabla completa de hashes y tamanos en bytes para verificacion de integridad. No se dispone de informacion sobre datasets de entrenamiento, numero de tokens ni tecnicas de ajuste, ya que corresponden a los proyectos originales.

## Capacidades

- Inpainting de imagenes: relleno de regiones enmascaradas mediante LaMa (alta calidad, FP32) o MI-GAN (variante ligera).
- Deteccion de texto en imagenes mediante PP-OCRv5 mobile det.
- Reconocimiento optico de caracteres en coreano mediante PP-OCRv5 mobile rec.
- Ejecucion en el navegador con ONNX Runtime Web, sin salida de datos del dispositivo del usuario.
- Verificacion de integridad de los artefactos mediante los hashes SHA-256 documentados.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Etiquetado de imagenes en el navegador: la aplicacion MD Label Maker usa LaMa o MI-GAN para eliminar o rellenar regiones marcadas por el usuario antes de anadir etiquetas, manteniendo la imagen en local.
- Edicion de capturas y fotos con privacidad: al ejecutarse con ONNX Runtime Web, ninguna imagen abandona el dispositivo, lo que resulta adecuado para documentos sensibles o entornos con requisitos de RGPD.
- Digitalizacion de texto coreano en el cliente: la combinacion det + rec de PP-OCRv5 permite extraer texto de imagenes en coreano directamente en el navegador, sin backend.
- Preprocesado OCR en pipelines de etiquetado: detectar regiones de texto para generar cajas o anotaciones automaticas antes de la revision humana.
- Aplicaciones web offline o PWA: al estar los modelos empaquetados en el repositorio, la aplicacion puede precargarlos y funcionar sin conexion una vez descargados.
- Reproducibilidad de builds: los hashes SHA-256 permiten fijar versiones exactas de los modelos y auditar que el binario desplegado coincide con el esperado.
- Prototipado de inpainting ligero: MI-GAN (28 MB) es adecuado para pruebas en dispositivos de gama baja o moviles donde LaMa (208 MB) resulta demasiado pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de ficheros, LaMa FP32 ronda los 208 MB de pesos y MI-GAN los 28 MB, por lo que la inferencia cabe holgadamente en memoria de GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime Web, el respaldo habitual es WebGPU o WebAssembly en el navegador del usuario.
- Cabe en GPU consumer: si, cualquier GPU con unos pocos cientos de MB libres; en la practica depende del backend de ONNX Runtime Web disponible en el navegador.
- Opciones de despliegue: ONNX Runtime Web (navegador); tambien es posible usar ONNX Runtime en servidor o escritorio, aunque el repositorio esta pensado para el cliente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `apptrio/md-label-maker-models` | Paquete ONNX (inpainting + OCR) | ~0,3 GB | MIT + Apache-2.0 | Hugging Face |
| `Carve/LaMa-ONNX` | Inpainting ONNX | ~208 MB (lama_fp32) | Apache-2.0 | Hugging Face |
| `andraniksargsyan/migan` | Inpainting ONNX | ~28 MB | MIT | Hugging Face |
| `PaddlePaddle/PP-OCRv5_mobile_det_onnx` | Deteccion de texto ONNX | ~4,8 MB | Apache-2.0 | Hugging Face |
| `PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx` | Reconocimiento OCR coreano ONNX | ~13,4 MB | Apache-2.0 | Hugging Face |

La diferencia principal frente a los repositorios originales es que este paquete agrupa todas las dependencias en un unico lugar con nombres versionados por hash, a costa de no incluir documentacion tecnica propia ni resultados de evaluacion.

## Limitaciones y advertencias

- No es un modelo entrenado por `apptrio`: es un espejo de artefactos de terceros; cualquier problema de calidad o sesgo proviene de los modelos originales.
- El reconocedor OCR incluido esta especializado en coreano; no se incluye reconocimiento para otros idiomas en este repositorio.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad en la model card.
- La licencia es compuesta (MIT y Apache-2.0): es necesario respetar las condiciones de cada modelo de origen, documentadas en los ficheros LICENSE-LaMa, LICENSE-MI-GAN y LICENSE-PaddleOCR.
- El campo `inference: false` en la model card indica que el repositorio no esta pensado para su uso directo mediante la Inference API de Hugging Face.
- Al ejecutarse en el navegador, el rendimiento dependera del soporte de WebGPU/WASM del cliente y de la memoria disponible en el dispositivo.
- La fecha de creacion indicada (2026-12-21) y el contador de descargas (0) sugieren un repositorio reciente o de uso interno; conviene verificar su mantenimiento antes de depender de el en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/apptrio/md-label-maker-models
- LaMa-ONNX (origen): https://huggingface.co/Carve/LaMa-ONNX
- LaMa (repositorio original): https://github.com/advimman/lama
- MI-GAN ONNX (origen): https://huggingface.co/andraniksargsyan/migan
- MI-GAN (repositorio original): https://github.com/Picsart-AI-Research/MI-GAN
- PP-OCRv5 mobile det ONNX: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx
- PP-OCRv5 mobile rec coreano ONNX: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx
- Licencias en el repositorio: https://huggingface.co/apptrio/md-label-maker-models/blob/main/README.md
