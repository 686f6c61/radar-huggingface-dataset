# anguoyang/esrgan-qcs6490

## Resumen

ESRGAN-qcs6490 no es un modelo de lenguaje, sino una ficha de medicion publicada por el usuario anguoyang sobre el modelo ESRGAN (Enhanced Super-Resolution Generative Adversarial Network) de superresolucion 4x, ejecutado sobre el SoC Qualcomm QCS6490 del kit Dragonwing RB3 Gen 2 Vision Kit. El repositorio no contiene pesos ni artefactos compilados: unicamente documenta el resultado de un perfilado de inferencia realizado con la API de Qualcomm AI Hub sobre la definicion del modelo incluida en `qai-hub-models` 0.66.0.

La relevancia es acotada pero concreta: se trata de la primera medicion publica de ESRGAN en ese hardware segun el autor, que indica que la version 0.66.0 de `qai-hub-models` no incluye entrada para el Dragonwing RB3 Gen 2 Vision Kit en su `perf.yaml` para este modelo. El dato publicado es un tiempo de inferencia estimado de 1.638,1 ms para una entrada de 1x3x128x128 y una salida 1x3x512x512 en precision fp32.

Al ser una ficha de medicion y no un modelo entrenado, los campos de parametros, contexto, idiomas o cuantizacion no aplican en el sentido habitual de un LLM y se marcan como no disponibles cuando la informacion no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESRGAN (red generativa adversarial para superresolucion de imagen), definicion de `qai-hub-models` 0.66.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 ONNX con opciones de compilacion por defecto de AI Hub, sin cuantizacion explicita |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 (licencia del modelo upstream ESRGAN); la ficha en si no publica pesos |
| Formato de pesos | no se distribuyen pesos; el perfilado se hizo sobre ONNX exportado (67.146.072 bytes) |

## Arquitectura y entrenamiento

ESRGAN es una red generativa adversarial disenada para superresolucion de imagenes con factor 4x. La ficha no describe la arquitectura interna ni los datos de entrenamiento, y remite a la definicion del modelo en `qai-hub-models` 0.66.0 como origen del grafo ONNX exportado. No se aportan datos sobre numero de tokens, composicion del dataset, ni sobre procesos de RLHF o DPO, que en cualquier caso no aplican a este tipo de modelo.

La innovacion documentada en esta ficha no es arquitectonica sino de medicion: se realizo un perfilado de un unico grafo mediante `submit_inference_job(..., profile=True)` de la API de Qualcomm AI Hub, tomando el valor `execution_summary.estimated_inference_time`. El autor advierte explicitamente de que se trata de una estimacion por grafo y no de una latencia de aplicacion de extremo a extremo. La medicion forma parte de un barrido de amplitud con un harness uniforme (tres rondas, 14 categorias).

## Capacidades

- Superresolucion de imagen 4x: transforma una entrada de 1x3x128x128 en una salida de 1x3x512x512.
- Ejecucion en hardware edge Qualcomm: perfilada sobre el QCS6490 con runtime QNN.
- Exportacion a ONNX: el grafo se obtiene a partir de la definicion del modelo en `qai-hub-models`.
- Perfilado reproducible: se documentan los identificadores de trabajo de compilacion (`j5693kq05`) y de perfilado (`jp3l4yqlp`).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades adicionales como vision de alto nivel, audio o modo de razonamiento.

## Casos de uso

- Restauracion de imagenes en dispositivos edge: el modelo puede integrarse en el QCS6490 del Dragonwing RB3 Gen 2 Vision Kit para aumentar la resolucion de capturas de camara en tiempo de ejecucion, con un coste medido de aproximadamente 1,6 s por imagen de 128x128 a 512x512.
- Preprocesado para pipelines de vision: la salida 4x puede alimentar etapas posteriores de deteccion o segmentacion que requieran mayor resolucion, siempre que la latencia de 1,6 s por fotograma sea aceptable en el flujo.
- Prototipado y validacion de hardware: sirve como referencia de rendimiento para comparar el QCS6490 con otros SoC en tareas de superresolucion antes de comprometerse con un diseno.
- Planificacion de capacidad: el dato de 1.638,1 ms permite dimensionar el numero de dispositivos o la frecuencia de captura necesaria para un despliegue de superresolucion en campo.
- Reproduccion de benchmarks: los identificadores de trabajo y el metodo documentado permiten a otros equipos replicar la medicion bajo condiciones identicas o comparables.
- Integracion en colecciones de modelos medidos: el resultado se incorpora al repositorio `qcs-model-zoo` y al seguimiento de `qcs-bench`, util para equipos que evaluan un catalogo amplio de modelos en hardware Qualcomm.
- Evaluacion bajo condiciones propias: el autor ofrece un canal de solicitudes de evaluacion para medir el modelo con otros parametros de compilacion o cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 1.638,1 ms (1.638.122 µs) |
| Entrada | 1x3x128x128 |
| Salida | 1x3x512x512 (4x) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-25 |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) ni comparaciones con otros modelos en la informacion disponible. El unico dato de rendimiento es el tiempo de inferencia estimado por grafo.

## Requisitos de hardware

- Hardware de referencia: Qualcomm QCS6490 en el kit Dragonwing RB3 Gen 2 Vision Kit, con runtime QNN.
- VRAM estimada: no disponible; el modelo se ejecuta en un SoC edge, no en GPU de escritorio.
- GPU recomendadas: no aplica al perfil publicado; no se documentan alternativas en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible para este modelo en el contexto de la ficha.
- Opciones de despliegue: Qualcomm AI Hub (compilacion y perfilado), runtime QNN en el dispositivo; el grafo ONNX exportado podria ejecutarse en otros runtimes, pero no se documenta.
- Latencia y throughput estimados: 1.638,1 ms por imagen de 128x128 a 512x512 en el QCS6490; el autor advierte de que es una estimacion por grafo y no una latencia de aplicacion completa.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye mediciones de otros modelos de superresolucion en el mismo hardware ni datos que permitan una comparacion fiable de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo contiene numeros medidos y metodologia.
- El dato de 1.638,1 ms es una estimacion por grafo (`estimated_inference_time`), no una latencia de aplicacion de extremo a extremo.
- La medicion se realizo en fp32 sin cuantizacion explicita; los resultados con cuantizacion int8 u otras opciones de compilacion no se documentan.
- No hay datos de calidad de imagen (PSNR, SSIM, LPIPS) que permitan evaluar la fidelidad de la superresolucion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia Apache-2.0 corresponde al modelo upstream ESRGAN; conviene verificar los terminos exactos antes de un uso comercial, ya que la ficha no los reproduce.
- El modelo upstream ESRGAN puede generar artefactos o alucinaciones visuales en imagenes con texturas complejas; la ficha no aporta evaluacion al respecto.
- La fecha de publicacion indicada (2026-11-25) y la de creacion del repositorio (2026-11-24) son futuras respecto a la mayoria de referencias; conviene tratar las cifras como preliminares hasta su verificacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/esrgan-qcs6490
- Coleccion de modelos medidos qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
- Qualcomm AI Hub y `qai-hub-models` 0.66.0: no disponible en la informacion proporcionada (referenciado por nombre, sin URL)
