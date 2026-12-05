# lion-ai/wilga

## Resumen

Wilga es un modelo de síntesis de voz (text-to-speech) de pequeno tamano desarrollado por lion-ai, disenado especificamente para polaco (7 voces) e ingles (3 voces). Cada modelo de idioma cuenta con 5,95 millones de parametros y se distribuye como un archivo ONNX de 24 MB, lo que permite su ejecucion en CPU convencional o directamente en el navegador mediante WebAssembly, sin necesidad de GPU ni de dependencias como PyTorch.

El modelo resuelve el problema de la sintesis de voz ligera y desplegable en entornos con recursos limitados: aplicaciones web, dispositivos embebidos o clientes de escritorio. Incluye su propio front end de normalizacion de texto (numeros, fechas, abreviaturas y reglas de pronunciacion), por lo que no requiere eSpeak ni motores externos de fonemizacion. Genera audio a 24 kHz y procesa el texto frase a frase, admitiendo entradas de longitud arbitraria.

Su relevancia actual radica en la combinacion de un tamano minimo (24 MB por idioma), licencia CC BY-NC 4.0, soporte nativo para navegador y una API Python sencilla (`pip install wilga`). Es una opcion practica para prototipos de TTS en polaco e ingles donde el coste computacional y la privacidad (procesamiento local) son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en formato ONNX; arquitectura interna no detallada en la model card) |
| Parametros totales | 5,95 M por idioma (pl y en) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa texto frase a frase, longitud arbitraria) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX de 24 MB por idioma) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX (`pl/model.onnx`, `en/model.onnx`) |
| Frecuencia de muestreo | 24 kHz |
| Voces | 7 en polaco (dorota, marta, zosia, nela, tomasz, kuba, jerzy), 3 en ingles (emma, james, henry) |
| Tamano del repositorio | 0,2 GB |
| Dependencias Python | numpy, onnxruntime, huggingface_hub |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo mas alla de indicar que se trata de un sistema TTS en formato ONNX con 5,95 millones de parametros por idioma. El modelo incorpora un front end propio de normalizacion de texto que convierte numeros, fechas, abreviaturas y reglas de pronunciacion en fonemas, eliminando la dependencia de eSpeak. El procesamiento se realiza frase a frase, lo que permite sintetizar textos de cualquier longitud sin una ventana de contexto fija.

En cuanto a los datos de entrenamiento, la model card referencia dos datasets: `czyzi0/the-mc-speech-dataset` y `MikhailT/hifi-tts`. No se especifica el numero total de horas de audio, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion principal declarada es la ligereza del modelo y su capacidad de ejecucion en CPU y navegador mediante WebAssembly.

## Capacidades

- Sintesis de voz en polaco e ingles a 24 kHz.
- Siete voces en polaco con perfiles diferenciados (mujer madura, mujer calida, mujer joven, mujer joven melancolica, hombre baritono, hombre joven, hombre mayor).
- Tres voces en ingles (emma, james, henry).
- Normalizacion de texto integrada: numeros, fechas, abreviaturas y reglas de pronunciacion.
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`, 0,058 equivale aproximadamente a un semitono), rango de tono (`pitch_range`) y pausa entre frases (`sentence_gap`).
- Procesamiento de texto de longitud arbitraria frase a frase.
- Ejecucion en CPU sin GPU.
- Ejecucion en navegador mediante WebAssembly y ONNX Runtime Web.
- API Python (`wilga.speak`, `wilga.save`, `wilga.voices`), CLI (`wilga`) y modulo JavaScript (`web/wilga.js`, `web/worker.js`).
- No soporta tool calling, function calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura por voz de articulos o paginas web en polaco e ingles: el modelo procesa el texto frase a frase, por lo que puede narrar contenido de cualquier longitud sin limite de contexto, ejecutandose en el propio navegador del usuario.
- Asistentes de voz en aplicaciones de escritorio: con 24 MB por idioma y dependencias minimas (numpy, onnxruntime), se integra en clientes ligeros que necesiten sintesis local sin conexion.
- Accesibilidad web: el archivo `web/wilga.js` permite anadir lectura por voz a sitios web cargando el modelo desde el repositorio y cacheandolo en el navegador, con procesamiento en el dispositivo del usuario.
- Prototipado rapido de interfaces conversacionales: la API `wilga.speak(text, language, voice)` devuelve un array numpy float32 a 24 kHz, facil de integrar en pipelines de audio existentes.
- Generacion de avisos y notificaciones habladas: el front end normaliza fechas, horas y numeros (por ejemplo, "14:30" o "45 minutos"), lo que resulta adecuado para sistemas de anuncios automatizados.
- Sistemas embebidos y dispositivos con recursos limitados: al no requerir GPU ni PyTorch y caber en 24 MB, es viable en entornos con restricciones de memoria y computo.
- Dooblaje o locucion automatizada de contenido en polaco con multiples perfiles de voz (siete voces) para variar el registro segun el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no necesarias. El modelo funciona en CPU convencional.
- Cabe en cualquier GPU consumer, aunque no la requiere; el consumo de memoria es minimo (modelo ONNX de 24 MB por idioma).
- Opciones de despliegue: ONNX Runtime (Python), ONNX Runtime Web (navegador via WebAssembly), paquete Python `wilga` (PyPI), CLI `wilga`, ejecucion sin instalacion con `uvx wilga`, y el archivo JavaScript `web/wilga.js` para integracion web.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento es frase a frase y depende del hardware de CPU del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Ejecucion en CPU/navegador |
|---|---|---|---|---|---|---|
| Wilga (lion-ai) | 5,95 M por idioma | pl, en | longitud arbitraria (frase a frase) | CC BY-NC 4.0 | ONNX | Si (CPU y WebAssembly) |
| Alternativas de TTS ligeras | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Solo soporta polaco e ingles; no hay soporte para castellano ni otros idiomas.
- El modelo es exclusivamente TTS: no realiza comprension de texto, razonamiento, codigo, vision ni tool calling.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo TTS, el riesgo principal es la pronunciacion incorrecta de terminos no cubiertos por el front end.
- La calidad de la sintesis en textos con vocabulario tecnico, nombres propios o abreviaturas no documentadas puede degradarse.
- No se especifican los datos exactos de entrenamiento (horas de audio, composicion), lo que limita la evaluacion de cobertura y sesgos de voz.
- No hay benchmarks publicados que permitan comparar su calidad con otros sistemas TTS.
- El modelo se distribuye unicamente en ONNX; no hay pesos en safetensors ni GGUF.
- La fecha de creacion del repositorio (2026-11-24) y la de actualizacion (2026-12-04) son las indicadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/wilga
- Demo en navegador: https://huggingface.co/spaces/lion-ai/wilga-demo
- Paquete PyPI: https://pypi.org/project/wilga/
- Dataset de referencia: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Dataset de referencia: https://huggingface.co/datasets/MikhailT/hifi-tts
