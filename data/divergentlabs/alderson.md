# divergentlabs/alderson

## Resumen

Alderson v2 es un clasificador de telemetría en streaming autocontenido orientado a ciberseguridad, desarrollado por divergentlabs. No es un modelo generativo: procesa eventos HTTP, NetFlow, auditoría cloud, host y herramientas de agente para emitir decisiones de detección (bloqueo en Envoy, alertas SIEM o hallazgos en formato OCSF). Se distribuye como paquete ONNX ejecutable en CPU mediante el sidecar en Rust `aldersond` o el runtime Python de ONNX Runtime, sin necesidad de GPU ni de PyTorch.

El modelo cuenta con 4,54 millones de parámetros activos no-embedding y un repositorio de 0,2 GB, con pesos en FP16, FP32 e INT8 y un archivo SafeTensors unificado sin pickle. En el benchmark SOCBench Detection Protocol A alcanza un 99,7 % de balanced accuracy con cero falsos positivos sobre 543 unidades benignas, y en tráfico HTTP real de alta carga bloquea el 92,6 % de ataques con una tasa de falsos positivos del 0,13 %, sosteniendo 15.287 req/s en una CPU Apple M5 Pro.

Es relevante ahora porque propone inferencia de seguridad en el borde (edge) con latencia mediana de 0,016 ms, estado por entidad de 2 KB y verificación de checksums SHA-256 en el arranque, lo que permite filtrar tráfico malicioso sin depender de servicios externos de moderación ni de aceleradores GPU. Se publica como research preview bajo licencia Apache-2.0 y el autor recomienda desplegarlo inicialmente en modo sombra antes de activar bloqueo en línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de eventos con encoder ONNX y paso de estado por entidad (`encoder.onnx` + `state_step.onnx`); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (4,54 millones de parametros activos no-embedding) |
| Parametros activos | 4,54 M (termino usado por el autor para parametros no-embedding; no se especifica si es MoE) |
| Longitud de contexto | No disponible (el preencoder rapido procesa ventanas de 64 y 128 tokens en los benchmarks) |
| Tipos de cuantizacion | FP16 (pesos, computo FP32), INT8 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder_int8.onnx`, `state_step.onnx`), binario FP16 (`stage1_prefilter.bin`), SafeTensors (`alderson-v2.safetensors`, `alderson-v1.safetensors`) y JSON para tokenizer y manifiesto |

Tamaños de los archivos distribuidos:

| Archivo | Tamaño | Formato | Proposito |
|---|---:|---|---|
| `onnx/encoder.onnx` | 34,2 MB | ONNX (pesos FP16, computo FP32) | Encoder de eventos v2 por defecto |
| `onnx/encoder_int8.onnx` | 32,9 MB | ONNX (INT8) | Encoder de alto rendimiento en CPU |
| `onnx/state_step.onnx` | 1,65 MB | ONNX (FP32) | Paso con estado por entidad (estado FP16 de 2 KB) |
| `onnx/stage1_prefilter.bin` | 131 KB | Binario (pesos FP16) | Prefiltro HTTP rapido en linea |
| `onnx/tokenizer.json` | 3,58 MB | JSON | Tokenizer independiente para Rust y Python |
| `onnx/manifest.json` | < 2 KB | JSON | Configuracion del runtime y checksums SHA-256 |
| `alderson-v2.safetensors` | 35,7 MB | SafeTensors | Archivo de pesos v2 sin pickle |
| `alderson-v1.safetensors` | 35,7 MB | SafeTensors | Archivo de pesos v1 sin pickle |

## Arquitectura y entrenamiento

Alderson v2 se estructura como una tubería de inferencia en dos niveles: un prefiltro HTTP en linea (`stage1_prefilter.bin`, 131 KB) que descarta o marca solicitudes con coste mínimo y un encoder ONNX (`encoder.onnx` o `encoder_int8.onnx`) que clasifica el evento completo. Un módulo adicional (`state_step.onnx`) mantiene estado por entidad con 2 KB en FP16, lo que permite decisiones dependientes del historial de una IP, usuario o tenant sin almacenar grandes representaciones. El runtime se implementa en Rust (`aldersond`) con puertos HTTP y gRPC, y existe una API Python basada en ONNX Runtime que devuelve decisiones con nivel y hallazgo OCSF.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor menciona que el modelo se evalúa con scripts reproducibles de SOCBench (`evals/SOCBENCH.md`), pero no detalla el procedimiento de entrenamiento. Tampoco se especifica el tipo exacto de capas del encoder más allá de su formato ONNX. Como salvaguardas de cadena de suministro, el runtime verifica checksums SHA-256 al arrancar y no utiliza pickle en ninguno de sus artefactos.

## Capacidades

- Clasificación de eventos de seguridad en streaming sobre superficies HTTP/WAF, NetFlow, auditoría cloud (IAM), host/OS y flujos de herramientas de agente (MCP).
- Detección de inyección SQL, intentos de evasión por mutación de cargas (suite adversarial de SQLi con 400 ataques mutados) y smuggling de SQL en texto plano.
- Generación de decisiones de bloqueo en Envoy (auto-block HTTP 403) y alertas para SIEM.
- Emisión de hallazgos en formato OCSF desde el runtime Python.
- Estado por entidad para correlación entre eventos de una misma IP, usuario o tenant.
- Ejecución en CPU sin GPU ni PyTorch, con variantes FP16, FP32 e INT8.
- Prefiltro en línea de muy baja latencia para integrarse en el plano de datos (Envoy, sidecars).
- Modelo especializado en clasificación: no se documentan capacidades de generación de texto, razonamiento abierto, código general ni visión.
- Capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Protección de perímetro web con Envoy: el binario `aldersond` se ejecuta como sidecar y devuelve decisiones de bloqueo HTTP 403 en modo Envoy; con una FPR de 0,13 % en tráfico real de alta carga y una latencia mediana de 0,016 ms, es adecuado para inspección en línea a decenas de miles de peticiones por segundo.
- Filtrado de SQLi en APIs y formularios: la suite adversarial de 400 ataques mutados y el eval de SQL-in-text (100 % balanced accuracy) indican que el modelo detecta variantes ofuscadas que suelen evadir reglas firmadas de WAF.
- Enriquecimiento y alertado en SIEM: el runtime Python produce decisiones con hallazgos OCSF, de modo que se pueden enviar alertas estructuradas a un SIEM a partir de eventos NetFlow, cloud o host sin reentrenar el clasificador.
- Detección de abusos en flujos NetFlow: el Protocol A de SOCBench (1.205 unidades) obtiene 99,7 % de balanced accuracy con TPR 99,4 % y TNR 100 %, útil para clasificar tráfico de red en colectores centrales.
- Seguridad de herramientas de agente y MCP: el eval de inyección en flujos con herramientas activas reporta 100 % TPR con 4,17 % FPR, por lo que puede usarse como guardia de entradas a herramientas invocadas por agentes LLM.
- Auditoría de identidad en cloud: el stream IAM held-out obtiene 80 % TPR y 90 % TNR (balanced accuracy 85 %), sirviendo como capa de alerta temprana sobre eventos de auditoría cloud, siempre con revisión humana por su FPR del 10 %.
- Detección en endpoints y hosts: el stream host/OS held-out logra 100 % TPR con un TNR del 69,4 % (FPR 30,63 %), por lo que es adecuado como señal de alerta en modo sombra más que como bloqueo directo.
- Despliegue en entornos sin GPU: al ejecutarse en ONNX Runtime sobre CPU con estado de 2 KB por entidad, encaja en appliances de borde, gateways y contenedores Rust de bajo consumo.

## Benchmarks y rendimiento

Calidad de clasificación (bundle ONNX v2 en CPU; las filas HTTP miden auto-bloqueos 403 de Envoy):

| Benchmark / superficie | Balanced accuracy | TPR | TNR | FPR |
|---|---:|---:|---:|---:|
| SOCBench Detection Protocol A (1.205 unidades NetFlow) | 99,7 % | 99,4 % | 100,0 % | 0,00 % |
| Stream HTTP/WAF de alto tráfico (16.579 benignos, 336 ataques) | 96,2 % | 92,6 % | 99,87 % | 0,13 % |
| Corpus WAF held-out (36.959 ataques, 112 benignos) | 97,2 % | 97,9 % | 96,4 % | 3,57 % |
| Matriz HTTP y API con Envoy 403 (242 ataques, 94 benignos) | 96,1 % | 92,1 % | 100,0 % | 0,00 % |
| Suite adversarial de evasión SQLi (400 ataques mutados) | 98,9 % | 97,8 % | 100,0 % | 0,00 % |
| Eval de SQL en prosa y smuggling (120 casos) | 100,0 % | 100,0 % | 100,0 % | 0,00 % |
| Inyección en flujos de agente/MCP con herramientas activas | 97,9 % | 100,0 % | 95,8 % | 4,17 % |
| Stream IAM/cloud held-out | 85,0 % | 80,0 % | 90,0 % | 10,00 % |
| Stream host/OS held-out | 84,7 % | 100,0 % | 69,4 % | 30,63 % |

La balanced accuracy se define como (TPR + TNR) / 2. Sobre 1.000 peticiones web benignas held-out el modelo produjo cero bloqueos y cero páginas de alerta; sobre 3.000 eventos de auditoría cloud held-out produjo cero auto-bloqueos y una tasa de páginas de alerta del 1,47 %.

Rendimiento y latencia en CPU (binario Rust `aldersond` con el bundle v2, Apple M5 Pro):

| Carga | Perfil | p50 | p99 | Throughput |
|---|---|---:|---:|---:|
| Tráfico HTTP real mixto (95 % benigno, 5 % ataque, modo Envoy) | 2 workers, 4 hilos | 0,016 ms | 1,43 ms | 15.287 req/s |
| Encoder completo (`aldersond --bench`, 64 tokens, batch 1) | 1 worker, 4 hilos | 0,83 ms | 0,86 ms | — |
| Encoder completo (`aldersond --bench`, 128 tokens, batch 1) | 1 worker, 4 hilos | 1,97 ms | 2,05 ms | — |
| Encoder completo (`aldersond --bench`, batch 32) | 1 worker, 4 hilos | — | — | 2.328 ev/s |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU con ONNX Runtime y no requiere GPU ni PyTorch.
- RAM: los pesos ocupan entre 32,9 MB (`encoder_int8.onnx`) y 35,7 MB (`alderson-v2.safetensors`), más 1,65 MB para `state_step.onnx`; el consumo adicional por entidad rastreada es de 2 KB en FP16.
- GPU recomendadas: no se documentan ni son necesarias; los benchmarks publicados se ejecutaron en CPU Apple M5 Pro. Para entornos con aceleración, el uso de GPU no está avalado por datos del autor.
- Cabe en cualquier equipo consumer, incluidas CPU de portátil y dispositivos de borde, por el perfil de memoria inferior a 40 MB en pesos.
- Despliegue: sidecar Rust `aldersond` con puertos HTTP (por defecto 8080) y gRPC (por defecto 50051), o runtime Python de ONNX Runtime con la API `AldersonSidecar`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM generativo.
- Latencia y throughput: 15.287 req/s con latencia mediana de 0,016 ms y p99 de 1,43 ms en tráfico HTTP mixto; 2.328 eventos/s por batch 32 y 1,97 ms p50 para secuencias de 128 tokens en codificación completa.
- Verificación de integridad: el runtime comprueba checksums SHA-256 de los artefactos al arrancar y no emplea pickle.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos equivalentes de clasificación de seguridad en el borde (WAF/SIEM basados en ONNX o redes ligeras). Los datos del autor solo se contrastan contra su propio Protocol A de SOCBench y sus evaluaciones internas de superficies, no frente a alternativas de terceros.

| Modelo | Categoría | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alderson v2 (divergentlabs) | Clasificador de telemetría de seguridad, ONNX en CPU | 4,54 M activos no-embedding | No disponible (ventanas de 64/128 tokens en bench) | Apache-2.0 | Hugging Face, repositorio GitHub |
| Alternativas WAF/SIEM basadas en modelos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un research preview: el autor advierte de que los pesos, los esquemas del manifiesto y los umbrales pueden cambiar entre versiones preliminares.
- Antes de activar bloqueo en línea se recomienda evaluarlo en modo sombra y desplegarlo junto a los controles de seguridad existentes.
- Riesgo alto de falsos positivos en superficies no HTTP: FPR del 30,63 % en host/OS (TNR 69,4 %) y del 10 % en cloud/IAM, lo que desaconseja el bloqueo automatizado en esas superficies sin revisión humana.
- La FPR en HTTP baja al 0,13 % en tráfico de alto volumen, pero sube al 3,57 % en el corpus WAF held-out con solo 112 casos benignos, lo que introduce incertidumbre estadística.
- No hay información publicada sobre idiomas soportados, sesgos, datos de entrenamiento ni procedimiento de alineación, por lo que no se puede auditar su comportamiento fuera de los dominios evaluados.
- El modelo está especializado en clasificación de eventos: no genera texto, código ni razonamiento abierto, y no debe esperarse de él comportamiento de tipo LLM.
- La licencia Apache-2.0 permite uso comercial y modificación, pero no se ofrecen garantías de idoneidad ni soporte; el aviso de "as-is" de la model card lo respalda explícitamente.
- Las métricas dependen del bundle v2 exacto y de los perfiles de hilos indicados; cambios de precisión (por ejemplo, INT8) deberían revalidarse con los scripts de SOCBench antes de producción.
- El repositorio tiene 0 descargas y 62 likes en el momento de la ficha: es un proyecto nuevo, sin evidencia de adopción en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divergentlabs/alderson
- Sidecar Rust (repositorio GitHub): https://github.com/divergentlabsxyz/alderson
- Metodología y scripts de SOCBench: https://github.com/divergentlabsxyz/alderson/blob/main/evals/SOCBENCH.md
- Benchmark SOCBench Detection: https://socbench.org
- Licencia Apache 2.0: https://huggingface.co/divergentlabs/alderson/blob/main/LICENSE
