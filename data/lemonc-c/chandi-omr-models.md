# lemonC-C/chandi-omr-models

## Resumen

`chandi-omr-models` es un repositorio espejo publicado por el usuario lemonC-C que aloja los ficheros ONNX necesarios para ejecutar reconocimiento óptico de partituras (OMR, *optical music recognition*) íntegramente en el navegador. No es un modelo entrenado por el autor del repositorio, sino una copia sin modificar de los artefactos publicados por los proyectos upstream `homr` (Christian Liebhardt) y `homr-web` (jymen), junto con modelos OCR de RapidOCR 3.9.2.

El repositorio existe para servir los pesos con CORS habilitado a la aplicación web estática `chandi-web`, que consume estos ficheros a través del paquete npm `homr-web@0.6.3`, un port a navegador de `homr` 0.7.0. Los ficheros se almacenan direccionados por contenido en rutas `<sha256>/<filename>`, y el cliente verifica el digest SHA-256 tras la descarga.

El conjunto ocupa 338.960.224 bytes (aproximadamente 339 MB) repartidos en 10 ficheros: un encoder y un decoder transformer (en variantes fp16 para WebGPU y fp32 para WebAssembly), un modelo de segmentación `segnet` (también en fp16 y fp32), tres modelos OCR de RapidOCR (detección, reconocimiento y clasificación de orientación de línea) y un modelo auxiliar `tab-digits` para dígitos de tablatura. La relevancia actual radica en que permite OMR de partituras sin servidor ni GPU dedicada, usando WebGPU o WebAssembly en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (origen Polyphonic-TrOMR) para OMR, más red de segmentación `segnet` (origen oemer) y modelos OCR PP-OCR (detección, reconocimiento y clasificación) |
| Parametros totales | No disponible (el repo solo publica tamaños de fichero ONNX; el decoder fp32 pesa 47,3 MB, el encoder fp32 52,9 MB, `segnet` fp32 57,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 y FP16 (variantes `_fp16.onnx` para WebGPU); no se publican cuantizaciones INT8/INT4 |
| Idiomas soportados | No disponible (la salida es notación musical, no texto libre; los modelos OCR están orientados a texto latino/números) |
| Licencia | AGPL-3.0 (código y modelos `homr`/`homr-web`); componentes OCR bajo Apache-2.0; `tab-digits` bajo CC BY-SA 3.0 |
| Formato de pesos | ONNX (un único formato, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El pipeline OMR combina tres etapas. Primero, un modelo de segmentación `segnet` (57,3 MB en fp32, 28,7 MB en fp16) derivado de `oemer` (MIT) localiza los símbolos musicales en la imagen de la partitura. Segundo, un transformer encoder-decoder (origen `Polyphonic-TrOMR`, Apache-2.0) convierte esa representación en tokens de notación musical; el encoder pesa 52,9 MB en fp32 / 26,5 MB en fp16 y el decoder 47,3 MB en fp32 / 94,1 MB en fp16 (la variante fp16 del decoder es solo experimental para benchmarks WebGPU y no se usa en el reconocimiento normal). Tercero, un bloque OCR basado en RapidOCR 3.9.2 (PP-OCRv6 det/rec y PP-OCRv4 cls, Apache-2.0) extrae texto auxiliar de la partitura, y un modelo `tab-digits` (0,47 MB, derivado de MNIST, CC BY-SA 3.0) reconoce los dígitos de tablatura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; la model card no documenta el proceso de entrenamiento, solo la procedencia y el uso de los artefactos. La innovación técnica relevante no está en el entrenamiento sino en el despliegue: los pesos se exportan a ONNX y se ejecutan en navegador mediante `onnxruntime-web`, con dos backends (WebGPU con fp16 y WebAssembly con fp32), verificación de integridad SHA-256 en cliente y carga desde un CDN con CORS.

## Capacidades

- Reconocimiento óptico de partituras (OMR): convierte imágenes de partituras en notación musical estructurada.
- Segmentación de símbolos musicales sobre la imagen de entrada.
- OCR auxiliar de texto presente en la partitura (títulos, anotaciones, números) mediante PP-OCRv6.
- Reconocimiento de dígitos de tablatura de guitarra mediante `tab-digits`.
- Ejecución íntegra en navegador: WebGPU (fp16) o WebAssembly (fp32), sin backend servidor.
- Verificación de integridad de pesos en cliente (SHA-256 por fichero).
- No soporta generación de texto libre, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido habitual de un LLM.

## Casos de uso

- Digitalización de partituras en el navegador: un músico sube una foto o escaneo de una partitura a una web estática y obtiene notación musical sin instalar software ni enviar la imagen a un servidor, gracias a que todo el pipeline ONNX corre en WebGPU o WebAssembly.
- Aplicación web sin backend: `chandi-web` consume estos ficheros desde un CDN con CORS habilitado, de modo que el reconocimiento funciona en una página estática desplegada en un servicio de hosting de ficheros.
- Integración en editores de partituras online: el pipeline puede alimentar un editor que cargue la notación reconocida para corrección manual, aprovechando la segmentación y el decoder transformer.
- Procesado por lotes en cliente para archivos de un usuario: al ejecutarse en WebAssembly, funciona en equipos sin GPU, útil para portátiles modestos o entornos restringidos.
- Reconocimiento de tablaturas de guitarra: el modelo `tab-digits` permite extraer los números de traste de tablaturas junto con la notación detectada por el transformer.
- Extracción de metadatos textuales de partituras: el bloque PP-OCRv6 permite recuperar títulos, números de compás y anotaciones que acompañan a la notación musical.
- Benchmark de inferencia WebGPU: la variante fp16 del decoder está pensada para medir rendimiento en WebGPU frente a WebAssembly, útil para desarrolladores que optimizan el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el pipeline corre en navegador. El conjunto completo de pesos ronda los 339 MB en disco, pero la inferencia carga solo el subconjunto necesario (encoder, decoder, `segnet` y modelos OCR).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta fp16; la ruta WebAssembly funciona en CPU sin GPU.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; no requiere VRAM dedicada significativa porque los modelos son pequeños (el mayor es de 94 MB en fp16).
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WebAssembly) a través de `homr-web@0.6.3`; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chandi-omr-models` (espejo de homr/homr-web) | Pipeline OMR en ONNX para navegador | 339 MB en 10 ficheros ONNX | No aplica | AGPL-3.0 (con componentes Apache-2.0 y CC BY-SA 3.0) | Hugging Face, copia sin modificar |
| `homr` (upstream) | Pipeline OMR en Python | No disponible | No aplica | AGPL-3.0 | GitHub `liebharc/homr` |
| `homr-web` (upstream) | Port a navegador de homr 0.7.0 | No disponible | No aplica | AGPL-3.0 | GitHub `jymen/homr-web` |
| `oemer` | Segmentación OMR | No disponible | No aplica | MIT | GitHub `BreezeWhite/oemer` |
| `Polyphonic-TrOMR` | Transformer OMR | No disponible | No aplica | Apache-2.0 | GitHub `NetEase/Polyphonic-TrOMR` |

## Limitaciones y advertencias

- El repositorio es un espejo de artefactos de terceros: no se documenta entrenamiento propio ni mejoras sobre los modelos upstream.
- La licencia AGPL-3.0 de `homr` y `homr-web` es copyleft fuerte; cualquier uso comercial o distribución derivada debe revisarse con cuidado, y la model card remite explícitamente a los NOTICE de los proyectos upstream.
- Los componentes tienen licencias distintas (AGPL-3.0, Apache-2.0, CC BY-SA 3.0, MIT); es necesario verificar cada una antes de un uso comercial.
- La variante fp16 del decoder está marcada como experimental y solo para benchmarks WebGPU; no debe usarse en reconocimiento normal.
- No hay información sobre sesgos, tasa de alucinación ni cobertura de idiomas; al ser un modelo de notación musical, el riesgo de "alucinación" se traduce en símbolos musicales mal reconocidos en partituras de baja calidad o con notación poco común.
- El rendimiento depende del navegador y del soporte WebGPU; en entornos sin WebGPU se recurre a WebAssembly, con menor velocidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni idiomas en los metadatos de Hugging Face.
- No se documentan límites de longitud de contexto ni de tamaño de imagen de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lemonC-C/chandi-omr-models
- Aplicación web `chandi-web`: https://chandi-web.pages.dev
- `homr` (upstream): https://github.com/liebharc/homr
- `homr-web` (upstream): https://github.com/jymen/homr-web
- `oemer`: https://github.com/BreezeWhite/oemer
- `Polyphonic-TrOMR`: https://github.com/NetEase/Polyphonic-TrOMR
