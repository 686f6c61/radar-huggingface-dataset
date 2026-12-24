# matrixy/alderson

## Resumen

Alderson v1 es un clasificador de telemetria en streaming publicado por matrixy (con repositorio de codigo asociado bajo el proyecto divergentlabs/alderson). Con 4,54 M de parametros activos no pertenecientes a la capa de embeddings, el modelo esta disenado para detectar comportamiento anomalo o malicioso en trafico HTTP/WAF, eventos de host/OS y auditoria de IAM en la nube, emitiendo decisiones de bloqueo o alertas en linea.

El punto diferencial es su perfil de despliegue: se ejecuta en CPU mediante ONNX Runtime (a traves de un sidecar escrito en Rust o del runtime ONNX de Python), sin necesidad de GPU ni PyTorch, con 1,61 ms de latencia p50 por evento y hasta 2.189 eventos por segundo con 8 workers e int8. Ademas, el estado por entidad ocupa solo 2 KB, lo que permite mantener seguimiento de miles de entidades concurrentes en memoria.

Es relevante ahora porque se publica como research preview bajo Apache-2.0 con un enfoque de seguridad verificable: checksums SHA-256 al arranque, ausencia de pickle en los pesos y salida compatible con hallazgos OCSF. La advertencia del autor es explicita: no habilitar bloqueo en linea sin una fase previa en modo sombra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; red neuronal con codificador de eventos (encoder) mas paso de estado por entidad (state_step), ejecutada via ONNX Runtime |
| Parametros totales | No disponible |
| Parametros activos | 4,54 M (no-embedding) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos) con computo FP32 por defecto; INT8 en `encoder_int8.onnx` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder_int8.onnx`, `state_step.onnx`) y SafeTensors (`alderson-v1.safetensors`, archivo unificado sin pickle) |

Artefactos adicionales incluidos en el repositorio:

| Ruta | Tamano | Formato | Proposito |
|---|---:|---|---|
| `onnx/encoder.onnx` | 34,2 MB | ONNX (FP16 pesos, FP32 computo) | Codificador de eventos por defecto |
| `onnx/encoder_int8.onnx` | 32,9 MB | ONNX (INT8) | Codificador CPU de alto rendimiento |
| `onnx/state_step.onnx` | 1,65 MB | ONNX (FP32) | Paso con estado por entidad (estado FP16 de 2 KB) |
| `onnx/tokenizer.json` | 3,58 MB | JSON | Tokenizador independiente para Rust y Python |
| `onnx/manifest.json` | < 2 KB | JSON | Configuracion del runtime y checksums SHA-256 |
| `alderson-v1.safetensors` | 35,7 MB | SafeTensors | Archivo de pesos unificado sin pickle |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describirla como un clasificador de telemetria en streaming con un codificador de eventos y un paso de estado por entidad. El componente `state_step.onnx` mantiene un estado FP16 de 2 KB por entidad rastreada, lo que sugiere un mecanismo de memoria acotada por entidad en lugar de un transformer de contexto largo; sin embargo, el tipo exacto de bloque (transformer, SSM, red recurrente compacta) no se especifica.

No se publican datos sobre el conjunto de entrenamiento, el numero de tokens o eventos procesados, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Lo que si se indica es el entorno de ejecucion previsto: ONNX Runtime en CPU, con soporte de tokenizador independiente para Rust y Python, y un runtime que verifica checksums SHA-256 en el arranque y no utiliza pickle en ningun punto del flujo de carga de pesos.

Si se detalla el perfil de evaluacion: los resultados se reportan sobre SOCBench Detection (1.205 unidades) y sobre flujos en vivo de varias superficies (HTTP/WAF, host/OS y cloud/IAM), con umbrales y manifiestos sujetos a cambios entre releases de preview.

## Capacidades

- Clasificacion de eventos de seguridad en streaming sobre tres superficies: HTTP/WAF, host/OS y cloud/IAM.
- Mantenimiento de estado por entidad (2 KB por entidad) para decisiones dependientes del historial de la entidad.
- Salida estructurada con niveles de decision (`tier`) y conversion a hallazgos en formato OCSF (`to_ocsf_finding()`).
- Integracion con SIEM y controles de seguridad existentes mediante alertas derivadas de la clasificacion.
- Ejecucion en CPU sin GPU ni PyTorch, tanto en sidecar Rust (`aldersond`, con puertos HTTP 8080 y gRPC 50051) como en runtime ONNX de Python.
- Despliegue en el borde (edge inference) por el bajo consumo de memoria y el perfil de latencia.
- no disponible: generacion de texto, razonamiento generalista, codigo, matematicas, vision, audio, tool calling, agentes o capacidades multilingues; se trata de un clasificador, no de un modelo generativo.

## Casos de uso

- Deteccion de intentos de inyeccion SQL y XSS en el WAF: el modelo puntua cada peticion HTTP con un p50 de 1,61 ms y puede emitir hallazgos OCSF; en las pruebas del autor no produjo falsos positivos sobre 21.645 peticiones HTTP held-out, lo que lo hace adecuado para filtrado inline con reserva.
- Enriquecimiento y priorizacion en SIEM: clasificar eventos de host/OS y cloud/IAM en tiempo real antes de que lleguen al SIEM, reduciendo el volumen de alertas mediante decisiones por nivel (`tier`) y estado por entidad.
- Deteccion de anomalias en auditoria de IAM en la nube: el modelo alcanza 82,5% de balanced accuracy en el flujo en vivo de Cloud/IAM (TPR 65,0%, TNR 100,0%), util como primera capa de triaje con cero falsos positivos sobre 10.000 eventos de auditoria held-out.
- Proteccion de endpoints y hosts con despliegue en el borde: el sidecar Rust puede correr en la misma maquina que genera la telemetria, sin GPU, procesando hasta 2.189 eventos por segundo con 8 workers.
- Fase de validacion en modo sombra: el autor recomienda explicitamente evaluar el modelo en modo sombra antes de habilitar bloqueo inline, lo que encaja con pipelines de despliegue gradual con metricas de FPR controladas.
- Analisis retrospectivo de trafico almacenado: con el tokenizador independiente en Python (`onnx/tokenizer.json`), se pueden re-puntuar capturas historicas de HTTP o eventos cloud para calibrar umbrales.
- Integracion en gateways tipo Envoy: los tags `envoy` y `rust` y la exposicion via gRPC (puerto 50051) apuntan a un despliegue como servicio de decision en el plano de datos.

## Benchmarks y rendimiento

Calidad de clasificacion (datos del autor):

| Benchmark / superficie | Balanced accuracy | TPR | TNR | FPR |
|---|---:|---:|---:|---:|
| SOCBench Detection (1.205 unidades) | 99,6% | 99,2% | 100,0% | 0,00% |
| HTTP / WAF en vivo | 100,0% | 100,0% | 100,0% | 0,00% |
| HTTP / WAF trafico held-out | 92,0% | 84,0% | 100,0% | 0,00% |
| Host / OS en vivo | 91,0% | 82,0% | 100,0% | 0,00% |
| Cloud / IAM en vivo | 82,5% | 65,0% | 100,0% | 0,00% |
| Agregado multisuperficie (385 entidades) | 91,4% | 82,9% | 100,0% | 0,00% |

Pruebas de auto-bloqueo con evento unico: 0 falsos positivos sobre 21.645 peticiones HTTP held-out y 0 falsos positivos sobre 10.000 eventos de auditoria cloud held-out.

Rendimiento en CPU:

| Perfil | Precision | p50 extremo a extremo | p99 extremo a extremo | Throughput |
|---|---|---:|---:|---:|
| 1 worker, 4 hilos | default | 1,61 ms | 3,20 ms | 1.087 ev/s |
| 8 workers, 1 hilo | default | 2,61 ms | 4,26 ms | 1.897 ev/s |
| 8 workers, 1 hilo | int8 | 2,53 ms | 4,51 ms | 2.189 ev/s |

## Requisitos de hardware

- VRAM: 0; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- Memoria del proceso: el bundle ONNX completo suma aproximadamente 72 MB en disco (34,2 MB + 32,9 MB + 1,65 MB + tokenizador), con 2 KB por entidad rastreada en estado.
- GPU: no son necesarias. No se reportan pruebas con A100, H100 ni RTX 4090 porque el objetivo de despliegue es CPU/edge.
- Cabe en cualquier CPU moderna; el cuello de botella es el numero de hilos y workers, no la memoria.
- Opciones de despliegue: sidecar Rust `aldersond` (HTTP 8080 y gRPC 50051), runtime ONNX de Python (`AldersonSidecar`), y ONNX Runtime directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: p50 de 1,61 ms con 1 worker y 4 hilos; hasta 2.189 eventos por segundo con 8 workers y precision int8.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion disponible. Alderson es un clasificador compacto (4,54 M de parametros activos no-embedding) orientado a telemetria de seguridad, una categoria donde no se dispone de referencias con las que contrastar parametros, contexto, licencia y rendimiento.

| Modelo | Parametros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alderson v1 | 4,54 M (no-embedding) | no disponible | 99,6% balanced accuracy en SOCBench Detection | Apache-2.0 | ONNX + SafeTensors en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un research preview: los pesos, los esquemas del manifiesto y los umbrales pueden cambiar entre releases.
- El autor recomienda evaluar en modo sombra y no activar el bloqueo inline sobre trafico de produccion sin esa validacion previa.
- No sirve como filtro universal de ataques: la tasa de deteccion cae en Cloud/IAM (TPR 65,0%) y en HTTP/WAF con trafico held-out (TPR 84,0%), por lo que debe complementar controles existentes.
- Los resultados de benchmark son autoinformados y no se acompanan de datos de terceros ni de comparaciones independientes.
- No se publican datos de entrenamiento ni de composicion del dataset, lo que impide evaluar sesgos y cobertura de ataques no representados.
- No se especifican idiomas ni cobertura multilingue; el tokenizador esta pensado para telemetria tecnica, no para texto natural.
- No se han publicado limites de longitud de contexto mas alla del estado por entidad de 2 KB.
- Licencia Apache-2.0, permisiva para uso comercial, pero sin garantias y con la clausula habitual de exencion de responsabilidad; el uso en produccion de seguridad es responsabilidad del operador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-24: no hay evidencia publica de adopcion ni de mantenimiento continuado.
- La model card enlaza el bundle como `divergentlabs/alderson` mientras que el ID del modelo es `matrixy/alderson`; conviene verificar que los comandos de descarga apunten al repositorio correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matrixy/alderson
- Repositorio del sidecar Rust: https://github.com/divergentlabsxyz/alderson
- Benchmark SOCBench Detection: https://socbench.org
