# divergentlabs/alderson

## Resumen

Alderson v1 es un clasificador de telemetria en streaming desarrollado por divergentlabs, pensado para entornos de seguridad (WAF, SIEM y cloud security). No es un modelo generativo de lenguaje, sino un modelo discriminativo de deteccion de anomalias y eventos maliciosos que se ejecuta en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.

El modelo cuenta con 4,54 millones de parametros activos no de embedding y se distribuye como un sidecar en Rust (`aldersond`) o como runtime de Python sobre ONNX. Su propuesta de valor es el despliegue en el borde (edge inference) con latencias de milisegundos y un consumo de memoria por entidad de 2 KB, lo que permite inspeccionar trafico en linea sin depender de infraestructura de aceleracion.

Se publica como research preview bajo licencia Apache-2.0. El autor advierte de que los pesos, esquemas de manifiesto y umbrales pueden cambiar entre versiones de preview, y recomienda evaluarlo en modo sombra antes de activar bloqueo en linea sobre trafico de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo discriminativo de clasificacion de eventos con estado por entidad; no es un transformer generativo) |
| Parametros totales | No disponible (se reportan 4,54 M de parametros activos no de embedding) |
| Parametros activos | 4,54 M (no de embedding) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (encoder por defecto), INT8 (encoder de alto rendimiento), FP32 (state_step) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder_int8.onnx, state_step.onnx) y SafeTensors (alderson-v1.safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se compone de un encoder de eventos (`encoder.onnx`, 34,2 MB en FP16 con computo FP32) y un paso con estado por entidad (`state_step.onnx`, 1,65 MB en FP32, con un estado FP16 de 2 KB por entidad). El pipeline incluye un tokenizador independiente (`tokenizer.json`, 3,58 MB) utilizable tanto desde Rust como desde Python. El runtime verifica checksums SHA-256 al arrancar y no emplea pickle en ninguno de sus artefactos.

No se han publicado en la informacion disponible datos sobre el numero de tokens o eventos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica concreta mas alla del diseno stateful por entidad y la optimizacion para inferencia en CPU.

## Capacidades

- Clasificacion de eventos de telemetria de seguridad en streaming (HTTP/WAF, host/OS y cloud/IAM).
- Deteccion con estado por entidad: mantiene un estado de 2 KB por entidad rastreada.
- Salida estructurada con niveles de decision (`decision.tier`) y conversion a hallazgos en formato OCSF (`to_ocsf_finding()`).
- Ejecucion en CPU via ONNX Runtime, sin GPU ni PyTorch.
- Despliegue como sidecar en Rust con puertos HTTP y gRPC, o como runtime de Python.
- Verificacion de integridad de artefactos mediante SHA-256 en el arranque.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Proteccion perimetral con WAF: el modelo clasifica peticiones HTTP en linea y puede integrarse en un sidecar delante de Envoy para bloquear patrones de ataque (por ejemplo, inyeccion SQL) con una latencia p50 de 1,61 ms en CPU.
- Deteccion en SIEM: como clasificador de eventos de host/OS y cloud/IAM, permite enriquecer alertas con una puntuacion de decision y un hallazgo OCSF antes de enviarlo al SIEM.
- Bloqueo automatico de bajo riesgo: los datos reportados muestran cero falsos positivos en 21.645 peticiones HTTP y 10.000 eventos de auditoria cloud retenidos, lo que lo hace apto para reglas de auto-bloqueo en modo sombra previo.
- Inspeccion en el borde (edge): su ejecucion en CPU con 2 KB de estado por entidad permite desplegarlo en nodos con recursos limitados sin aceleradores.
- Monitorizacion de identidades cloud: la superficie Cloud/IAM obtiene un 82,5% de balanced accuracy, util para priorizar eventos de IAM sospechosos en revisiones manuales.
- Procesamiento de alto volumen: con 8 workers y cuantizacion INT8 alcanza 2.189 eventos por segundo, adecuado para pipelines de telemetria de gran caudal.
- Evaluacion de trafico retenido: permite reprocesar conjuntos historicos de peticiones HTTP para medir la tasa de deteccion antes de activar el bloqueo en produccion.

## Benchmarks y rendimiento

Calidad de clasificacion (balanced accuracy = (TPR + TNR) / 2):

| Benchmark / Superficie | Balanced accuracy | TPR | TNR | FPR |
|---|---:|---:|---:|---:|
| SOCBench Detection (1.205 unidades) | 99,6% | 99,2% | 100,0% | 0,00% |
| HTTP / WAF live stream | 100,0% | 100,0% | 100,0% | 0,00% |
| HTTP / WAF held-out traffic | 92,0% | 84,0% | 100,0% | 0,00% |
| Host / OS live stream | 91,0% | 82,0% | 100,0% | 0,00% |
| Cloud / IAM live stream | 82,5% | 65,0% | 100,0% | 0,00% |
| Multi-surface aggregate (385 entidades) | 91,4% | 82,9% | 100,0% | 0,00% |

Rendimiento en CPU:

| Perfil | Precision | p50 extremo a extremo | p99 extremo a extremo | Throughput |
|---|---|---:|---:|---:|
| 1 worker, 4 hilos | default | 1,61 ms | 3,20 ms | 1.087 ev/s |
| 8 workers, 1 hilo | default | 2,61 ms | 4,26 ms | 1.897 ev/s |
| 8 workers, 1 hilo | int8 | 2,53 ms | 4,51 ms | 2.189 ev/s |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica (no se documenta soporte de GPU).
- CPU: el rendimiento reportado se obtiene con configuraciones de 1 worker y 4 hilos o 8 workers y 1 hilo; no se especifica el modelo de CPU empleado.
- Memoria: 2 KB de estado por entidad rastreada; el bundle ONNX completo ocupa aproximadamente 0,1 GB.
- Opciones de despliegue: sidecar en Rust (`aldersond`) con puertos HTTP y gRPC, o runtime de Python sobre ONNX (`alderson`).
- Latencia y throughput: p50 de 1,61 ms y p99 de 3,20 ms con 1 worker y 4 hilos; hasta 2.189 eventos por segundo con 8 workers en INT8.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Alderson es un clasificador de telemetria de seguridad de 4,54 M de parametros activos no de embedding, una categoria distinta a la de los LLM generativos, y no se han incluido referencias a alternativas equivalentes en la model card.

## Limitaciones y advertencias

- Se trata de un research preview: los pesos, esquemas de manifiesto y umbrales pueden cambiar entre versiones.
- El autor recomienda evaluarlo en modo sombra antes de habilitar bloqueo en linea sobre trafico de produccion.
- La superficie Cloud/IAM presenta la precision mas baja (82,5% de balanced accuracy, TPR del 65%), por lo que su uso en bloqueo automatico en esa superficie requiere cautela.
- En trafico HTTP/WAF retenido la balanced accuracy baja al 92,0% (TPR 84,0%) frente al 100% del flujo en vivo, lo que sugiere posible sobreajuste a las condiciones del stream.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los dominios de seguridad evaluados.
- Licencia Apache-2.0: permite uso comercial, pero al ser un preview no hay garantias de estabilidad de la interfaz ni de los artefactos.
- No se documentan mecanismos de explicabilidad de las decisiones mas alla del nivel de decision y el hallazgo OCSF.

## Enlaces

- Hugging Face: https://huggingface.co/divergentlabs/alderson
- Repositorio del sidecar Rust: https://github.com/divergentlabsxyz/alderson
- Benchmark SOCBench: https://socbench.org
