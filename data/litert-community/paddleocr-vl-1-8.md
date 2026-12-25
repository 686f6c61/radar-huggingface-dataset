# litert-community/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 en formato LiteRT-LM es la conversión del modelo de reconocimiento del parser de documentos PaddleOCR-VL-1.8 de PaddlePaddle a un único fichero `.litertlm` de 1,39 GB, empaquetado por la comunidad `litert-community` para ejecución en dispositivo (on-device) y en el borde (edge). El modelo recibe una imagen (una página completa o un recorte de una fórmula o bloque de ecuaciones) junto con un prompt de tarea y devuelve el contenido leído en texto estructurado: texto plano para `OCR:`, tablas para `Table Recognition:`, texto con coordenadas de caja para `Spotting:` y LaTeX para `Formula Recognition:`.

Es relevante porque demuestra que un VLM especializado en parsing documental puede ejecutarse íntegramente en un móvil (Pixel 11 Pro, Galaxy S26) o en un portátil con Apple M4 Max sin conexión a la nube, con salidas idénticas en texto e IDs de token a las del modelo original en Transformers (float32) sobre las cinco páginas de prueba en inglés evaluadas. La conversión no incluye el modelo de layout PP-DocLayoutV4 que el pipeline completo de PaddleOCR-VL-1.8 ejecuta en primer lugar, por lo que el fichero cubre únicamente la etapa de reconocimiento.

El runtime aplica un redimensionado fijo a 560×560 píxeles al componente de visión; el repositorio ocupa 2,8 GB e incluye el fichero de pesos cuantizado de 1,39 GB, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM multimodal (image-text-to-text) de PaddleOCR-VL-1.8; arquitectura interna exacta no disponible en la información proporcionada |
| Parámetros totales | No disponible. El nombre del fichero (`PaddleOCR-VL-1.8-560.litertlm`) sugiere 560, pero no se confirma en la model card |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los tests usaron un límite de 512 tokens generados) |
| Tipos de cuantización | Cuantizado a LiteRT-LM (el tag `base_model:quantized` lo confirma); esquema de cuantización concreto no disponible |
| Idiomas soportados | No disponibles (los cinco tests publicados son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (fichero único `.litertlm`, 1,39 GB) |
| Librería | `litert-lm` (versión 0.19.2, Python ≥3.10) |
| Entrada | Una imagen por conversación (primera página o recorte), redimensionada a 560×560 por el runtime |
| Backends | GPU para el LLM y CPU para el encoder de visión; también modo solo CPU |

## Arquitectura y entrenamiento

La model card de la conversión no describe detalles de entrenamiento (tokens, composición del dataset, etapas de RLHF o DPO) del modelo base PaddlePaddle/PaddleOCR-VL-1.8; esa información corresponde a la card original en Hugging Face, que la información proporcionada no incluye. Lo que sí documenta la conversión es el pipeline de inferencia: el fichero combina el encoder de visión y el modelo de lenguaje en un único artefacto LiteRT-LM, con el encoder de visión alimentando al LLM a partir de la imagen redimensionada a 560×560.

La innovación práctica más destacable es el propio empaquetado on-device: el fichero se ejecuta con `litert-lm run` sobre GPU móvil (Pixel 11 Pro) o GPU de escritorio (Apple M4 Max) o en CPU, y se ha verificado que las salidas en texto e IDs de token coinciden con el modelo original en Transformers float32 para `OCR:` en las cinco páginas de prueba y para `Table Recognition:` en la página con tabla. En `Spotting:` el texto coincide pero algunas coordenadas de caja difieren en 1 o 2 unidades respecto al modelo original. Comparado con el modelo original a su resolución nativa, el texto de `OCR:` coincide en cuatro de cinco páginas; en la quinta este fichero inserta un espacio donde el original pone un salto de línea.

## Capacidades

- `OCR:`: extracción de texto de una imagen (página o recorte), con salida verificada idéntica al modelo original.
- `Table Recognition:`: reconocimiento de tablas con salida de todas las celdas; en la página de prueba recupera todos los conteos de unidades que `OCR:` omite (cuatro en el caso documentado).
- `Spotting:`: texto con coordenadas de caja (con pequeñas desviaciones de 1-2 unidades en algunas cajas respecto al modelo original).
- `Formula Recognition:`: fórmulas a LaTeX, verificada en ecuaciones de tiza y con limitaciones documentadas en manuscrito y formulas impresas mal encuadradas.
- `Chart Recognition:` y `Seal Recognition:`: listadas en la card del modelo original, no probadas con este fichero.
- Soporte multimodal limitado a una imagen por conversación; no hay soporte de tool calling, agentes ni multi-turno funcional (se probó con seguimiento y el fichero devolvió una respuesta errónea sin error).
- Decodificación greedy (`--top-k 1`) para resultados deterministas reproducibles.
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Digitalización de facturas y recibos en móvil: el modelo extrae el texto (`OCR:`) y las tablas de importes (`Table Recognition:`) de una foto de página o recorte, lo que permite construir un escáner offline en Android (probado en Pixel 11 Pro y Galaxy S26) sin enviar documentos a la nube.
- Lectura de fórmulas matemáticas en papel o pizarra: la app de ejemplo Formula Reader encuadra una fórmula en una foto y obtiene su LaTeX tipografiado en el propio teléfono; útil para estudiantes o investigadores que quieran capturar ecuaciones de artículos o apuntes.
- Digitalización de etiquetas de paquete y avisos de biblioteca: se ha verificado con precisión sobre estos tipos de página (todos los strings comprobados de una página de informe y todas las celdas de una tabla), adecuado para logística o gestión documental de borde.
- Extracción estructurada de actas y notas de reunión: sobre las notas de reunión probadas el modelo devuelve el texto completo con la misma salida que el modelo original, lo que permite indexar notas manuscritas o impresas localmente.
- Procesamiento por lotes de páginas escaneadas en escritorio: con M4 Max o Linux x86-64 en CPU se abre una conversación por página con prompt `OCR:` o `Table Recognition:` y greedy decoding, apto para pipelines de archivado donde no se quiera depender de servicios externos.
- Recorte de regiones concretas para spotting de texto: para flujos donde se necesita la posición de cada fragmento (por ejemplo, verificación de documentos o extracción de campos con cajas), `Spotting:` devuelve texto y coordenadas con desviaciones pequeñas y conocidas.
- Prototipos de investigación sobre evaluación de VLM cuantizados en borde: el repositorio documenta comparaciones sistemáticas contra el modelo original en float32, útil para reproducir resultados de cuantización en Android o macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de evaluación disponibles son comparativas de fidelidad de salida frente al modelo original en Transformers float32, no benchmarks estandarizados:

| Configuración | Runtime | `OCR:` (5 páginas) | `Table Recognition:` (página de tabla) |
|---|---|---|---|
| Linux x86-64, CPU | litert-lm 0.19.2, Python | mismo texto e IDs de token que el original, token de fin incluido | mismo texto e IDs de token |
| Mac, Apple M4 Max (LLM en GPU, visión en CPU) | LiteRT-LM 0.19.1, C API | mismo texto | mismo texto |
| Pixel 11 Pro, CPU | LiteRT-LM 0.19.1, C API | mismo texto | mismo texto |
| Pixel 11 Pro (LLM en GPU, visión en CPU) | LiteRT-LM 0.19.1, C API | mismo texto | mismo texto |

Con `Spotting:` sobre la página de informe, el texto es idéntico pero algunas coordenadas de caja difieren en 1 o 2 unidades respecto al original.

## Requisitos de hardware

- Tamaño del fichero: 1,39 GB (`PaddleOCR-VL-1.8-560.litertlm`); el repositorio completo ocupa 2,8 GB.
- VRAM/RAM: no disponible como cifra oficial; el fichero se ejecuta en móviles de gama alta (Pixel 11 Pro, Galaxy S26), lo que implica un presupuesto de memoria del orden de 2 GB o menos.
- GPU probadas: Apple M4 Max (con LLM en GPU y encoder de visión en CPU), Pixel 11 Pro (GPU y CPU), Galaxy S26; Linux x86-64 en CPU. No se reportan pruebas en A100, H100 ni RTX 4090; el formato LiteRT-LM está orientado a borde, por lo que el despliegue en esos aceleradores no está documentado.
- Cabe en móvil de gama alta y en portátiles Apple Silicon; el requisito crítico es mantener `--vision-backend cpu`, porque el encoder de visión en GPU falla con `CONV_2D: Unsupported quantization scale size` en el Mac GPU y en la primera versión del fichero en el Pixel 11 Pro GPU.
- Opciones de despliegue: `litert-lm` 0.19.2 (Python ≥3.10) vía CLI o C API de LiteRT-LM; app de ejemplo Android Formula Reader. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación se hizo con `--top-k 1` y límite de 512 tokens por respuesta.
- Requisito de almacenamiento adicional: la caché en `~/.litert-lm/cache/huggingface/litert-community/PaddleOCR-VL-1.8/` puede conservar una descarga incompleta sin comprobar su tamaño; conviene verificar el SHA-256 del fichero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (LiteRT-LM, esta conversión) | No disponible (el nombre del fichero indica 560; sin confirmar) | No disponible | VLM OCR/table/formula/spotting, una imagen | Apache 2.0 | `.litertlm`, litert-lm en móvil/escritorio |
| PaddlePaddle/PaddleOCR-VL-1.8 (original) | No disponible | No disponible | Mismo VLM; el pipeline completo añade PP-DocLayoutV4 | Apache 2.0 (modelo base) | Transformers float32; requiere más memoria y no está optimizado para móvil |
| Modelos OCR de borde típicos (no se proporcionan modelos comparables específicos) | No disponible | No disponible | — | — | no disponible |

No se dispone de datos de comparativas con alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Una única imagen al principio de una conversación nueva: con un prompt solo de texto o una pregunta de seguimiento el fichero no da error pero responde incorrectamente. No se probaron system prompts ni una segunda imagen.
- El encoder de visión falla en GPU (`CONV_2D: Unsupported quantization scale size`); es obligatorio usar `--vision-backend cpu`.
- No incluye el modelo de layout PP-DocLayoutV4 del pipeline completo; el usuario debe recortar o segmentar por su cuenta las regiones (fórmulas, tablas, bloques).
- Fórmulas impresas y manuscritas: un recorte que incluya la línea punteada posterior añadió `\dots\dots` a la respuesta; un recorte que cortaba la V de un `dV` se leyó como `dY`; una mota en un escaneo se leyó como punto sobre β; una línea manuscrita se leyó mal en los tres intentos, mientras que dos ecuaciones cortas en pizarra salieron correctas en minúsculas. Se recomienda encuadrar la fórmula completa, centrada sobre fondo blanco y con borde blanco.
- En tablas, usar `Table Recognition:`; `OCR:` omite cuatro conteos de unidades en la página de prueba, igual que el modelo original.
- Riesgo de alucinación: no cuantificado en la información; la única evidencia de fidelidad son las cinco páginas de prueba en inglés y coincidencia exacta con el modelo original en cuatro de cinco páginas.
- Idiomas: no disponibles; toda la evaluación publicada es en inglés.
- Descargas incompletas en `litert-lm 0.19.2`: la caché puede reutilizar un fichero truncado sin comprobar su tamaño (errores como `too large for file size` o exit status 138 en Mac); hay que borrar el fichero y verificar el SHA-256.
- Licencia Apache 2.0: permite uso comercial, con la obligación habitual de conservar avisos de licencia y no reclamar respaldo del autor; sin restricciones de uso documentadas adicionales.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/PaddleOCR-VL-1.8
- Modelo base PaddlePaddle/PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- App de ejemplo Android Formula Reader: https://github.com/john-rocky/LiteRT-Models/tree/main/paddleocr-formula
