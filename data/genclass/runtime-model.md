# genclass/runtime-model

## Resumen

GenClass runtime model es un encoder de 8,8 millones de parametros desarrollado por genclass, afinado a partir del backbone `jhu-clsp/ettin-encoder-17m` (con vocabulario podado a 16.364 tokens). Su proposito es diagnosticar condiciones de carrera y otros fallos de concurrencia en aplicaciones web en tiempo de ejecucion, clasificando una descripcion textual de lo que el runtime acaba de observar (una "situation") en una de diez categorias de diagnostico (`expected`, `stale`, `duplicate`, `conflict`, `failing`, etc.) y sugiriendo una accion generica asociada.

El modelo se distribuye en formato ONNX y esta disenado para ejecutarse integramente en el dispositivo del usuario, dentro de un Web Worker mediante `onnxruntime-web` sobre WebGPU o WASM. No accede al codigo fuente de la aplicacion ni envia datos a ningun servidor. Forma parte de la libreria open source `@genclass/runtime`, publicada en npm, que monitoriza peticiones, respuestas y escrituras de estado de una aplicacion web y consulta al modelo cuando detecta patrones anómalos.

Su relevancia actual radica en que demuestra un caso de uso de IA en el navegador con un modelo de tamano muy reducido (10,2 MB en cuantizacion q8 para WASM, 13,6 MB en fp16 para WebGPU con `shader-f16`), lo que permite despliegue sin infraestructura de servidor y con latencias de cientos de milisegundos por pasada en un solo hilo WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (backbone `jhu-clsp/ettin-encoder-17m`, vocabulario podado a 16.364 tokens) |
| Parametros totales | 8,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2.048 posiciones |
| Tipos de cuantizacion | q8 (10,2 MB, para WASM) y fp16 (13,6 MB, para WebGPU con `shader-f16`) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecucion via `onnxruntime-web`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/ettin-encoder-17m`, afinado para clasificacion de texto con un vocabulario reducido a 16.364 tokens. La entrada es una "situation": una descripcion textual corta de lo que el runtime ha observado (peticiones, respuestas, escrituras de estado), acompanada de preguntas tipadas (eleccion multiple, si/no, puntuacion). El modelo responde a todas las preguntas en una sola pasada hacia delante, con salidas calibradas e invariantes al orden de las opciones.

El entrenamiento se realizo exclusivamente con datos generados para el proyecto: un simulador, 158 aplicaciones web reales ejecutadas en Chromium headless y un curriculum programatico. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales mas alla del diseno de preguntas tipadas y la invarianza al orden de opciones.

## Capacidades

- Clasificacion de texto en diez clases de diagnostico de runtime: `expected`, `stale`, `duplicate`, `conflict`, `failing` y otras no detalladas en la informacion disponible.
- Respuesta a preguntas tipadas en una sola pasada: eleccion multiple, si/no y puntuacion.
- Salidas calibradas con probabilidades por pregunta.
- Invarianza al orden de las opciones en preguntas de eleccion multiple.
- Ejecucion en navegador mediante `onnxruntime-web` en Web Worker, sobre WebGPU o WASM.
- Modo observacion (perfil por defecto): informa de lo observado sin modificar peticiones, respuestas ni escrituras de estado.
- Modo guardia: puede actuar sobre casos claros, con baja tasa de intervenciones falsas.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Deteccion de condiciones de carrera en aplicaciones web en produccion: el runtime monitoriza peticiones y escrituras de estado y consulta al modelo para clasificar situaciones anomalas (respuestas obsoletas que sobrescriben datos nuevos, peticiones concurrentes que compiten). El modelo cabe en el navegador y no requiere servidor.
- Diagnostico de doble envio en formularios: el modelo identifica patrones de `duplicate` cuando un usuario pulsa dos veces un boton de envio y sugiere una accion generica, integrándose en el modo observacion para registrar el incidente.
- Monitorizacion de aplicaciones offline o con Content-Security-Policy estricta: al ejecutarse en WebGPU o WASM dentro del navegador, el modelo funciona sin conexion a servicios externos y sin CDN de terceros.
- Telemetria local de calidad sin fuga de datos: el modelo procesa descripciones de situacion en el dispositivo del usuario y no envia informacion a ningun servidor, lo que facilita el cumplimiento de requisitos de privacidad.
- Prototipado de asistentes de depuracion en el navegador: la demo publica muestra un caso de busqueda con condicion de carrera y un boton de doble envio, y el modelo clasifica en vivo lo que ocurre con sus probabilidades.
- Integracion en pipelines de pruebas end-to-end: el runtime puede cargarse en aplicaciones de prueba para registrar diagnosticos durante ejecuciones automatizadas en Chromium headless, aprovechando que el modelo fue entrenado con 158 aplicaciones reales ejecutadas en ese entorno.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Runtime diagnosis (10 clases) | real3e (aplicaciones web reales held-out, situation-v2.3) | Diagnosis accuracy | 86,4 % |
| Runtime diagnosis (10 clases) | real3e (aplicaciones web reales held-out, situation-v2.3) | Action accuracy | 71,9 % |
| Runtime diagnosis (10 clases) | sim3e (aplicaciones simuladas held-out, situation-v2.3) | Diagnosis accuracy | 84,2 % |
| Runtime diagnosis (10 clases) | sim3e (aplicaciones simuladas held-out, situation-v2.3) | Action accuracy | 70,7 % |

Rendimiento operativo declarado en la model card:

| Metrica | Valor |
|---|---|
| Velocidad (WASM, un hilo, ajustado desde ejecuciones en Node) | ~182 ms / 330 ms / 599 ms por pasada a 500 / 780 / 1.170 tokens |
| Modo observacion (perfil por defecto, apps reales held-out) | Detecta el 75 % de doble envio, el 30 % de sobrescrituras obsoletas y el 6 % de roturas genuinas, con diagnostico correcto |
| Modo guardia (perfil por defecto) | Actua en el 7,8 % de los casos claros donde actuar ayudaria; intervenciones falsas del 0,13 % en simuladas y 0,00 % en reales held-out |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como requisito de GPU dedicada; el modelo pesa 10,2 MB (q8) o 13,6 MB (fp16) y se ejecuta en el navegador del usuario.
- GPU recomendadas: no aplica en el sentido habitual; se ejecuta sobre WebGPU (requiere `shader-f16` para fp16) o WASM en CPU.
- Cabe en cualquier GPU consumer con soporte WebGPU, y en CPU mediante WASM en un solo hilo.
- Opciones de despliegue: `onnxruntime-web` en Web Worker (WebGPU o WASM); la libreria `@genclass/runtime` (npm) carga el modelo automaticamente cuando el navegador esta inactivo, lo cachea y verifica el sha256 de cada archivo. Para aplicaciones offline o CSP estricta, los archivos pueden servirse desde el propio repositorio.
- Latencia y throughput estimados: ~182 / 330 / 599 ms por pasada a 500 / 780 / 1.170 tokens en un hilo WASM (ajustado desde ejecuciones en Node). El trafico normal no genera llamadas al modelo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un encoder de clasificacion de 8,8 M de parametros afinado para diagnostico de condiciones de carrera en navegador, una categoria muy especifica sin alternativas documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| genclass/runtime-model | 8,8 M | 2.048 posiciones | Apache-2.0 | Hugging Face, npm (`@genclass/runtime-model`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta afinado para "no estorbar": rara vez actua y pierde la mayoria de problemas. En modo observacion detecta el 75 % de doble envio, el 30 % de sobrescrituras obsoletas y solo el 6 % de roturas genuinas en aplicaciones reales held-out, por lo que su valor principal hoy es el modo observacion.
- En modo guardia actua en solo el 7,8 % de los casos claros donde actuar ayudaria, aunque con tasas de intervencion falsa muy bajas (0,13 % en simuladas, 0,00 % en reales).
- Solo soporta ingles; no hay soporte multilingue.
- No ve codigo fuente: depende exclusivamente de la descripcion textual de la situacion que le proporciona el runtime.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador con salidas calibradas, el riesgo se limita a clasificaciones erroneas dentro de las diez clases.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica un proyecto muy reciente o poco adoptado.
- La fecha de creacion registrada (2026-12-08) debe tratarse con cautela como metadato de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/genclass/runtime-model
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Demo en vivo: https://huggingface.co/spaces/genclass/runtime-demo
- Sitio del proyecto: https://genclass.dev
- Documentacion: https://genclass.dev/docs
- Benchmarks: https://genclass.dev/benchmarks
- Repositorio GitHub: https://github.com/genclass-dev/GenClass
- Licencia en GitHub: https://github.com/genclass-dev/GenClass/blob/main/LICENSE
- Paquete npm del runtime: https://www.npmjs.com/package/@genclass/runtime
- Paquete npm del modelo: https://www.npmjs.com/package/@genclass/runtime-model
- Discord: https://discord.gg/KyKbg6HR76
