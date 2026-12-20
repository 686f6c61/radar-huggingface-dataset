# alklaf-audio/alfareed-separation-onnx

## Resumen

`alfareed-separation-onnx` es un repositorio de artefactos ONNX que contiene el modelo de separación de voz y música (vocal/music separation) empleado por **Alfareed (الفريد)**, una aplicación gratuita para Windows que separa voces de pistas musicales. El modelo subyacente es una exportación del conocido BS-RoFormer en su variante de separación de voces, convertido a ONNX en dos versiones: fp32 y cuantización dinámica int8.

El repositorio no aloja un modelo de lenguaje ni un sistema multimodal generativo, sino un modelo de procesamiento de audio orientado a una tarea concreta: aislar la pista vocal de una mezcla estéreo a 44,1 kHz. Su relevancia práctica radica en que ofrece los pesos en formato ONNX, lo que permite ejecutar la separación en CPU o GPU mediante ONNX Runtime sin depender del ecosistema PyTorch, algo útil para integrar la funcionalidad en aplicaciones de escritorio o pipelines ligeros.

La información pública disponible es muy limitada: no se detallan parámetros, contexto, idiomas ni benchmarks, y la licencia figura como `other` sin texto adicional en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoFormer) para separación de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa fragmentos fijos de 5 segundos a 44100 Hz estéreo) |
| Tipos de cuantizacion | fp32 y int8 dinámico |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | other (sin detalle en la model card) |
| Formato de pesos | ONNX (`model.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de BS-RoFormer, una arquitectura basada en transformer con división por bandas de frecuencia (band-split) diseñada específicamente para separación de fuentes musicales. El grafo procesa fragmentos fijos de 5 segundos de audio estéreo a 44,1 kHz y devuelve la pista vocal separada.

No se dispone de información sobre el número de parámetros, los datos de entrenamiento, el número de tokens o frames vistos, ni sobre si hubo ajuste fino adicional por parte de Alfareed. Los archivos se generan mediante el flujo de trabajo de GitHub Actions `Export ONNX` del repositorio `Mohamed1000578/alfareed-app`, a partir del checkpoint incluido en el instalador de Alfareed. Se incluye un `sha256.txt` con las sumas de verificación de ambos ficheros.

## Capacidades

- Separación de voz y música: extrae la pista vocal de una mezcla estéreo a 44,1 kHz.
- Procesamiento por fragmentos fijos de 5 segundos, lo que implica troceado y ensamblado externo para pistas completas.
- Ejecución mediante ONNX Runtime en CPU o GPU, sin necesidad de PyTorch.
- Versión cuantizada int8 dinámica para reducir tamaño y coste de cómputo.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Karaoke y pistas de acompañamiento: el modelo aísla la voz de una canción para generar versiones instrumentales o vocales por separado, procesando la pista en bloques de 5 segundos y concatenando el resultado.
- Limpieza de grabaciones musicales: útil para recuperar la voz limpia de maquetas o directos antes de aplicar mezcla o masterización.
- Integración en aplicaciones de escritorio: al estar en ONNX, puede incrustarse en programas nativos Windows (como hace Alfareed) sin arrastrar dependencias de PyTorch.
- Pipelines de postproducción de audio: la versión int8 permite ejecutar la separación en equipos sin GPU dedicada dentro de flujos automatizados de edición.
- Creación de datasets de voz para entrenamiento: separar voces de material musical licenciado para construir corpus de audio vocal.
- Análisis y transcripción previa: aislar la voz antes de pasar el audio a un sistema de reconocimiento de habla o de análisis musical, mejorando la relación señal-ruido del habla.
- Prototipado en servidores sin acelerador: la variante cuantizada reduce requisitos de memoria y permite desplegar la separación en contenedores CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de audio de tamaño moderado (BS-RoFormer), la versión fp32 suele requerir del orden de 1-2 GB de memoria, y la int8 aproximadamente la mitad, pero no hay cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) debería poder ejecutarlo; no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el formato ONNX y la cuantización int8, aunque no se confirma en la model card.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa en aplicaciones de escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfareed-separation-onnx | Separación vocal (BS-RoFormer) | ONNX fp32 / int8 | other | Hugging Face |
| BS-RoFormer original (checkpoint de referencia) | Separación vocal | PyTorch | no disponible | Repositorios de la comunidad |
| Demucs (v4) | Separación de fuentes (voz, batería, bajo, otros) | PyTorch | MIT (según versión) | GitHub / PyTorch Hub |
| Spleeter | Separación de fuentes (2/4/5 stems) | TensorFlow | MIT | GitHub |

La ventaja diferencial de este repositorio es el formato ONNX listo para usar y la versión int8, orientada a despliegue ligero en aplicaciones de escritorio. Frente a Demucs o Spleeter, no se dispone de métricas comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- La licencia figura como `other` sin texto explicativo en la model card; es imprescindible consultar el repositorio de Alfareed o contactar con el autor antes de cualquier uso comercial.
- El modelo procesa fragmentos fijos de 5 segundos, por lo que la calidad en los bordes de cada bloque depende del troceado y solapamiento que implemente la aplicación que lo use.
- No hay información sobre sesgos, calidad en distintos géneros musicales ni comportamiento con audio mono o con frecuencias de muestreo distintas de 44,1 kHz.
- No se publican benchmarks objetivos (SDR, SIR, SAR) que permitan evaluar su rendimiento frente a alternativas.
- El repositorio solo aloja los archivos del modelo; no es un servicio alojado ni ofrece API.
- No se especifica la procedencia exacta del checkpoint BS-RoFormer ni sus términos de uso originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alklaf-audio/alfareed-separation-onnx
- Aplicación Alfareed (GitHub): https://github.com/Mohamed1000578/alfareed-app
