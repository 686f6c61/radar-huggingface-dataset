# mobilint/NanoDet_Plus_m_320

## Resumen

NanoDet_Plus_m_320 es un modelo de deteccion de objetos ligeros publicado por mobilint, derivado de la implementacion original NanoDet-Plus de RangiLyu. El modelo se distribuye como un artefacto compilado en formato MXQ (MXQv7) para el runtime aries-rb de mobilint, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. Su proposito es ofrecer deteccion de objetos en tiempo real en entornos con recursos limitados, manteniendo una huella de memoria muy reducida (el artefacto MXQ ocupa 3.948.000 bytes, aproximadamente 3,8 MB).

El modelo esta entrenado y evaluado sobre el conjunto COCO y obtiene un mAP@[0.5:0.95] de 0,26782 sobre las 5000 muestras de `coco/val2017/all`, con una retencion del 99,13 % respecto al modelo de referencia tras la compilacion. La licencia declarada es Apache-2.0, heredada del proyecto upstream. No se dispone de informacion sobre el numero de parametros, la arquitectura interna detallada ni los idiomas soportados en la documentacion proporcionada.

Es relevante ahora porque los artefactos MXQ compilados para el runtime aries-rb permiten desplegar detectores ultraligeros en hardware de mobilint con un protocolo de evaluacion reproducible (release check 1.5.1, run `20261205T091459Z-b110df42`), lo que facilita la verificacion de integridad mediante SHA-256 y la comparacion de rendimiento entre versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de NanoDet-Plus; detector de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7); origen ONNX segun tags del repositorio |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento. El modelo se presenta como un derivado de NanoDet-Plus (repositorio upstream `RangiLyu/nanodet`), un detector de objetos de una sola etapa disenado para ser ligero y rapido. El artefacto distribuido es un fichero MXQv7 de 3.948.000 bytes con SHA-256 `ffd44943ead69b4120a7107f885e24623bf4d42ae3e44cfb01227e264088ff5a`, compilado por la toolchain `2ce0bc8a4676` en el release check 1.5.1.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un detector de objetos). La unica metrica de evaluacion publicada es el mAP@[0.5:0.95] sobre COCO val2017, con una retencion del 99,13 % tras la compilacion a MXQ, lo que indica que la cuantizacion/compilacion introduce una perdida minima de precision.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes) sobre las clases de COCO.
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime aries-rb.
- Ejecucion en el runtime aries-rb de mobilint mediante artefacto MXQv7.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni multilingue.

## Casos de uso

- Deteccion de objetos en dispositivos edge con el runtime aries-rb: el artefacto MXQ de 3,8 MB y los modos `single`/`multi` permiten desplegar el detector en hardware de mobilint con baja huella de memoria.
- Verificacion de integridad en pipelines de despliegue: el SHA-256 y el JSON de release check permiten validar que el modelo desplegado coincide con la version evaluada.
- Monitorizacion de video en tiempo real: al ser un detector ligero derivado de NanoDet-Plus, es adecuado para procesar flujos de camara en escenarios con restricciones de computo.
- Sistemas de conteo y localizacion de objetos en entornos industriales: las bounding boxes de COCO cubren categorias comunes (personas, vehiculos, objetos cotidianos) utiles para analitica visual.
- Prototipado de aplicaciones de vision en investigacion: la licencia Apache-2.0 y la trazabilidad del release check facilitan la reproducibilidad experimental.
- Comparacion de rendimiento entre versiones del runtime: el protocolo `coco/coco-bbox-map@1` con 5000 muestras permite medir el impacto de cambios en la toolchain sobre la precision.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras |
|---|---|---|---|
| mAP@[0.5:0.95] | 0,26782 | COCO (coco/val2017/all) | 5000 |
| Retencion mAP@[0.5:0.95] | 99,13 % | COCO | 5000 |

Protocolo: `coco/coco-bbox-map@1`. Release check 1.5.1, run `20261205T091459Z-b110df42`, toolchain `2ce0bc8a4676`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQ ocupa 3,948 MB, lo que sugiere requisitos de memoria muy bajos.
- GPU recomendadas: no disponible; el modelo esta compilado para el runtime aries-rb de mobilint.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: runtime aries-rb de mobilint (formato MXQv7); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la familia de detectores ligeros derivados de NanoDet-Plus, pero no se incluyen metricas de alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni analisis de sesgo del modelo.
- Riesgo de alucinacion no aplicable (modelo de deteccion, no generativo); sin embargo, puede producir falsos positivos y falsos negativos en deteccion.
- Limitaciones de contexto o idioma: no aplica a un modelo de vision; no se documentan limitaciones de resolucion de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- El modelo esta compilado especificamente para el runtime aries-rb (MXQv7) y los modos `single`, `multi`, `global4` y `global8`; su portabilidad a otros runtimes no esta documentada.
- No se dispone de informacion sobre el numero de parametros, la arquitectura exacta ni el proceso de entrenamiento, lo que limita la evaluacion tecnica independiente.
- El mAP@[0.5:0.95] de 0,26782 es moderado; debe validarse en el dominio de aplicacion concreto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_Plus_m_320
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_Plus_m_320
