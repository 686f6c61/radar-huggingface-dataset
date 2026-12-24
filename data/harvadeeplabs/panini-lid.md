# harvadeeplabs/Panini-LID

## Resumen

Panini-LID es un clasificador de audio para identificacion de idioma hablado (spoken language identification, LID) desarrollado por Harva Deep Labs bajo la marca Asimov Super Intelligence. Su funcion es determinar, antes de lanzar un sistema de reconocimiento automatico del habla (ASR), en que idioma se esta hablando un fragmento de audio, de modo que el pipeline pueda enrutar la peticion al modelo monolingue o multilingue adecuado sin ejecutar un decodificador grande sobre cada clip.

El modelo cubre 99 idiomas (desde `af` hasta `zu`, incluyendo `yue`, `fil`, `ckb` y una amplia representacion de lenguas africanas y del sur de Asia) y esta disenado para ejecucion en dispositivo (on-device / edge). Los pesos ocupan 14,0 MB en formato Safetensors, con un archivo ONNX autocontenido de 25,6 MB (opset 17) y un archivo propietario ASIKER v4 de 13,99 MB. El repo completo pesa 1,3 GB, lo que sugiere la presencia de artefactos adicionales no descritos en la model card.

Entre sus rasgos diferenciales destacan el enfoque por tasa de silabas (se puntuan ventanas candidatas de 30 s por energia de modulacion en 3-6 Hz), que evita que musica, silencios o tonos de espera sesguen la prediccion, y un mecanismo de abstencion con umbral de margen (`is_reliable = False` si la diferencia entre top-1 y top-2 es menor que 0,25, o si el idioma dominante pertenece al grupo nordico `no`/`sv`/`da`), pensado para que el router pueda delegar a un ASR multilingue cuando la confianza es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio con capa de salida lineal de 99 clases, identificada como `head_fc2`; se infiere un extractor de caracteristicas sobre STFT) |
| Parametros totales | no disponible (pesos en fp16 con normas en fp32; 14,0 MB en Safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada por ventanas de audio de hasta 30 s, con 1 a 3 ventanas analizadas |
| Tipos de cuantizacion | fp16 (pesos) y fp32 (normas); no se documentan otras cuantizaciones |
| Idiomas soportados | 99 clases: af, am, ar, as, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, ur, uz, vi, wo, xh, yo, yue, zh, zu |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (fp16/fp32), ONNX (opset 17, autocontenido, 25,6 MB) y ASIKER v4 (`.asiker`, kernel binario propietario de 13,99 MB) |
| Pipeline | `audio-classification` |
| Autor | harvadeeplabs (Asimov Super Intelligence) |
| Fecha de publicacion | 2026-12-18 |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la existencia de una capa de clasificacion lineal de 99 clases (`head_fc2` en Safetensors, `op13` en el grafo ONNX), de la que se eliminaron cuatro clases regionales poco frecuentes (`ast`, `kea`, `oc`, `umb`) para obtener una cabeza de 99 clases. El preprocesado descrito incluye carga de WAV, remuestreo, calculo de STFT y una etapa de "syllable-rate speech focusing" que puntua ventanas candidatas de 30 s segun su energia de modulacion de amplitud en la banda de 3-6 Hz, correspondiente a la tasa de silabas humana; las ventanas mejor puntuadas son las que se pasan al modelo (entre 1 y 3 por peticion).

No se documentan en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en un clasificador de este tipo). Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal. El sistema incorpora un mecanismo de abstencion por margen probabilistico y un caso especial para lenguas nordicas estrechamente relacionadas.

## Capacidades

- Identificacion del idioma hablado entre 99 clases, devolviendo idioma predicho, confianza y lista de candidatos con probabilidades.
- Salida estructurada con `language`, `confidence`, `is_reliable`, `windows_analyzed`, `latency_ms` y `candidates`.
- Filtrado de contenido no vocal (musica, silencio, tonos de espera) mediante la puntuacion por tasa de silabas.
- Abstencion controlada: marca `is_reliable = False` cuando el margen top1-top2 es inferior a 0,25 o cuando el idioma dominante es nordico (`no`, `sv`, `da`).
- Procesamiento por ventanas de hasta 30 s, con seleccion automatica de entre 1 y 3 ventanas.
- Entrada de audio en multiples formatos: ruta a fichero WAV, arrays NumPy con frecuencia de muestreo arbitraria (con remuestreo interno).
- Backend intercambiable: PyTorch con Safetensors, ONNX Runtime y cargador ASIKER, con paridad numerica documentada.
- Interfaz de linea de comandos (`panini-lid`) con salida JSON opcional y soporte de procesamiento por lotes.
- No es un modelo generativo: no hace transcripcion, traduccion, razonamiento, generacion de codigo ni tool calling.

## Casos de uso

- Enrutamiento previo a ASR: antes de transcribir un audio, Panini-LID determina el idioma y el sistema selecciona el modelo de reconocimiento adecuado. Es su proposito principal y evita ejecutar un decodificador multilingue grande sobre cada clip.
- Atencion al cliente multilingue: en un contact center con llamadas en 99 idiomas, el modelo clasifica la llamada en menos de 300 ms en CPU y dirige la cola al agente o al modelo ASR correspondiente.
- Subtitulado y transcripcion de archivos en lote: sobre un repositorio de grabaciones de origen desconocido, se etiqueta cada fichero con su idioma para alimentar pipelines de transcripcion y traduccion.
- Procesamiento en el dispositivo: con 14 MB de pesos en fp16 y un ONNX de 25,6 MB, cabe en moviles, Raspberry Pi y equipos de borde para clasificar audio localmente sin enviar datos a la nube.
- Moderacion y compliance de contenido: detectar automaticamente el idioma de audios subidos por usuarios para aplicar politicas por region o activar revisores humanos con el idioma correcto.
- Indexado y busqueda de archivos de audio: un archivo de podcast o de grabaciones de campo puede indexarse por idioma para busquedas facetadas y filtrado.
- Analisis de corpus linguistico o de investigacion: clasificar horas de grabacion para estimar la distribucion de lenguas en un corpus antes de un estudio o de un entrenamiento posterior.
- Verificacion de calidad en doblaje: comprobar que una pista de audio corresponde al idioma declarado en los metadatos antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta mediciones de latencia y paridad numerica entre backends:

| Backend | Artefacto | Hardware / runtime | Latencia por ventana de 30 s | Paridad frente a Safetensors |
|---|---|---|---|---|
| ONNX Runtime | `weights/panini_lid.onnx` (25,6 MB) | CPU (`CPUExecutionProvider`) | ~185,6 ms | < 3,2e-5 de diferencia absoluta maxima |
| PyTorch | `weights/panini_lid.safetensors` (14,0 MB) | CPU (`torch 2.13`) | ~240,0 ms | Referencia (0,0) |
| ASIKER | `weights/panini_lid.asiker` (13,99 MB) | CPU (binario ASIK v4) | ~290,3 ms | 0,0 exacta |

Las mediciones son de extremo a extremo (carga de WAV, remuestreo, STFT y forward) con una sola ventana de 30 s de voz, sobre Windows x64. No se publican metricas de exactitud (accuracy, F1 ni tasas por idioma).

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explicita; con 14,0 MB de pesos en fp16 y un ONNX de 25,6 MB, la huella de memoria es minima y no requiere GPU.
- GPU recomendadas: no se requiere GPU; las latencias publicadas son de CPU (185,6-290,3 ms por ventana de 30 s). En GPU, cualquier tarjeta (incluso integrada) es suficiente.
- Cabe en GPU de consumo: si, en cualquier tarjeta de consumo, e incluso en CPU de portatil, Raspberry Pi y dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` documentado), PyTorch con Safetensors, cargador ASIKER v4 y paquete Python instalable con `pip install -e .` y extras `[onnx]` y `[dev]`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador).
- Latencia y throughput estimados: 185,6 ms (ONNX), 240,0 ms (PyTorch) y 290,3 ms (ASIKER) por ventana de 30 s en CPU Windows x64. El throughput no se publica; en el resto de hardware no se documentan mediciones.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la documentacion disponible. Como referencia de categorias habituales en este tipo de tarea (identificacion de idioma hablado) se citan a continuacion alternativas conocidas, pero no se dispone de datos de rendimiento de Panini-LID frente a ellas para realizar una comparacion numerica.

| Modelo | Tipo | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panini-LID (harvadeeplabs) | Clasificador de audio (LID) | 99 | Ventanas de hasta 30 s, 1-3 ventanas | Apache-2.0 | Hugging Face, ONNX, ASIKER |
| Otros LID (Whisper encoder, SpeechBrain LID, VoxLingua107) | Clasificadores o encoders | Segun modelo, tipicamente 85-130 idiomas | Segmentos de 10-30 s | Segun modelo | Comunidad |
| ASR multilingue grande con deteccion de idioma integrada | Modelo generativo ASR | Variable | Contexto de audio variable | Segun modelo | Comunidad |

Los datos de los modelos de la columna comparativa no provienen de la informacion suministrada y se descartan como comparacion cuantitativa; no disponible como tabla de rendimiento.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos, pero con 99 idiomas y clases ampliamente distribuidas en representacion, es razonable esperar peor rendimiento en las lenguas con menos datos, especialmente las africanas y las del sudeste asiatico. La propia model card evita ciertas confusiones solo de forma explicita para el grupo nordico (`no`, `sv`, `da`).
- Riesgo de alucinacion: no aplica en sentido generativo (el modelo no produce texto), pero si a predicciones erroneas en audios cortos, ruidosos, musicales o fuera de la distribucion entrenada; el mecanismo `is_reliable` mitiga parcialmente este riesgo.
- Limitaciones de contexto e idioma: cobertura limitada a 99 clases; cuatro lenguas regionales (`ast`, `kea`, `oc`, `umb`) fueron eliminadas deliberadamente, de modo que un audio en asturiano, caboverdiano, occitano o umbundu puede asignarse erroneamente a un idioma cercano. El modelo no detecta codigo mezclado ni cambios de idioma dentro de una misma grabacion.
- La entrada se limita a ventanas de 30 s; grabaciones mas largas se analizan por seleccion de 1 a 3 ventanas puntuadas por tasa de silabas, lo que puede perder segmentos minoritarios de idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios. El formato `.asiker` es un kernel binario propietario; conviene revisar en el repositorio los terminos especificos de ese artefacto antes de integrarlo.
- Carga de documentacion: no se publican metricas de exactitud, confusiones por par de idiomas, ni resultados sobre datasets estandar (VoxLingua107, FLEURS u otros), por lo que la evaluacion previa a produccion debe hacerse con datos propios.
- Repo de 1,3 GB frente a pesos de 14-25 MB: el repositorio contiene artefactos adicionales no descritos en la model card; conviene revisarlos antes de descargarlo completo en entornos con espacio limitado.
- Advertencia de produccion: no usar la prediccion sin comprobar `is_reliable`; cuando es `False`, el sistema deberia delegar a un ASR multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harvadeeplabs/Panini-LID
- Demo en GitHub Pages: https://harvatechs.github.io/Panini-LID/
- Repositorio y documentacion del proyecto: https://harvatechs.github.io/Panini-LID/ (mencionado en la model card; no se proporcionan otras URL de repositorio)
- Fichero de idiomas: `languages.json` (referenciado en la model card)
- Pesos y artefactos: `weights/panini_lid.safetensors`, `weights/panini_lid.onnx`, `weights/panini_lid.asiker` (en la model card)
- Licencia: `LICENSE` (Apache-2.0, en la model card)
