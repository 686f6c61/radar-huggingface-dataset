# loom-draft/llmfan46-gemma-4-31B-it-uncensored-heretic-v1-loom

## Resumen

Este repositorio publica un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `gemma-4-31B-it-uncensored-heretic-Q4_K_M`, una variante afinada de Gemma 4 de 31B en modo instrucción, sin censura ("uncensored-heretic"), derivada del checkpoint de `llmfan46`. El autor del paquete es `loom-draft`, que lo genera con la herramienta `loom-port` sin intervención de un LLM en el bucle, y lo orienta a la plataforma AMD Loom (entorno ROCm/hrx-system) sobre hardware Strix Halo.

El interes practico no esta en el modelo en si, sino en el motor: el paquete permite servir el GGUF a traves de `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`) y con mejoras de rendimiento medidas frente a llama.cpp ROCm sobre el mismo checkpoint y el mismo runner. Se trata, por tanto, de un artefacto de despliegue experimental (runtime en estado de borrador) mas que de un modelo nuevo.

El checkpoint base es un ajuste fino de 31B orientado a eliminar filtros de rechazo, con soporte de contexto de 40.960 tokens por peticion en la configuracion del paquete y cuantizacion Q4_K_M. La licencia declarada es MIT, aunque conviene revisar la licencia efectiva del modelo Gemma subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del checkpoint base) |
| Parametros totales | 31B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp medido con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repo) |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repo | 0,1 GB (solo el paquete Loom, no los pesos completos) |
| Modelo base | `llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF` |
| Descargas / likes | 149 / 0 |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-20 |

## Arquitectura y entrenamiento

No hay informacion en el repositorio sobre la arquitectura interna del checkpoint (tipo de transformer, atencion, cabezas, etc.) ni sobre el proceso de entrenamiento o ajuste fino que produjo la variante "uncensored-heretic". El paquete Loom no reentrena ni modifica los pesos: segun la model card, se genera a partir del GGUF "sin modificar" mediante `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system `cffb8e5e85` con backports del runtime.

La innovacion tecnica relevante esta en el runtime Loom: programas `.loom` generados para el checkpoint, con opciones de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No se ha publicado un drafter ni existe cabeza MTP en el GGUF, por lo que la decodificacion especulativa no aplica. La model card advierte de que el paquete proviene de un runtime en borrador y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset de Loom.
- Salida limitada a 4.096 tokens por peticion en el preset.
- Soporte de tool calling: no determinado en la model card.
- Modo de razonamiento / thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom (el modelo original si la soporta).
- Entrada/salida de audio: no soportada por Loom (el modelo original si la soporta).
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se despliega con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo de aplicacion.
- Evaluacion comparativa de motores de inferencia: al incluir benchmarks frente a llama.cpp ROCm sobre el mismo GGUF y el mismo runner, sirve para reproducir y auditar diferencias de rendimiento entre runtimes en hardware AMD.
- Procesamiento de documentos largos en local: los 40.960 tokens de contexto por peticion permiten resumir o consultar documentos extensos en una sola pasada, con prefill medido de 216-386 tok/s segun el tamano del documento.
- Asistentes conversacionales sin filtros de rechazo: la variante "uncensored-heretic" esta pensada para escenarios donde se requiere que el modelo no decline peticiones por politicas de contenido; debe usarse con supervision humana en produccion.
- Entornos de investigacion sobre seguridad y alineamiento: permite estudiar el comportamiento de un modelo afinado para reducir rechazos, comparandolo con el Gemma 4 original.
- Pruebas de integracion de infraestructura de IA en AMD: util para validar pipelines ROCm/hrx-system y el formato `.loom` antes de adoptar versiones estables del runtime.
- Prototipado de agentes con contexto largo: aunque el tool calling no esta confirmado, el endpoint OpenAI permite experimentar con orquestadores externos que gestionen las llamadas a herramientas.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D08, limite de 85 W) el 2026-12-20, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y las mismas prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 11,4 | +4 % |
| Decode, contexto de 2k | 10,8 | +8 % |
| Decode, contexto de 32k | 9,3 | +8 % |
| Prefill, documento de 1k | 376,6 | +37 % |
| Prefill, documento de 2k | 386,0 | +35 % |
| Prefill, documento de 8k | 344,6 | +24 % |
| Prefill, documento de 16k | 287,2 | +16 % |
| Prefill, documento de 32k | 216,0 | +7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Notas de metodologia: valores mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; margen calculado frente al mejor backend disponible (ROCm o Vulkan); un margen dentro de +-3 % se considera empate. La model card indica que la roofline no se ha calculado. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; un checkpoint de 31B en Q4_K_M suele requerir del orden de 18-20 GB, pero el repositorio no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks del autor.
- GPU recomendadas: no disponible; el paquete esta generado para el backend `amdgpu://` de Loom y no se documenta compatibilidad con NVIDIA.
- Cabe en GPU de consumo: no disponible; el hardware de referencia es Strix Halo, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde `loom-port` commit `85a695125d`), Lemonade (`lemonade pull loom-draft/...`), y llama.cpp ROCm como referencia comparativa.
- Latencia y throughput: decode de 9,3-11,4 tok/s y prefill de 216-386 tok/s en Strix Halo a 85 W, segun la tabla anterior.
- Concurrencia: 1 peticion simultanea en el preset actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Gemma 4 31B uncensored Q4_K_M) | 31B | 40.960 tokens por peticion | Paquete Loom + GGUF | MIT (declarada) | Runtime en borrador, solo AMD Loom |
| `llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF` | 31B | no disponible | GGUF | no disponible | Checkpoint base sin modificar; sirve en llama.cpp y otros motores GGUF |
| Gemma 4 31B instruccion (original) | 31B | no disponible | safetensors / GGUF | licencia Gemma | Modelo de referencia con filtros de seguridad y soporte multimodal |
| llama.cpp ROCm (motor, no modelo) | no aplica | 65.536 en la configuracion medida | GGUF | MIT | Referencia de rendimiento: 4-37 % por debajo de Loom segun la metrica |

No se dispone de datos de benchmarks de calidad para establecer comparaciones adicionales con modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Solo backend AMD (`amdgpu://`); no se documenta soporte para NVIDIA ni CPU.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios multiusuario.
- La variante "uncensored-heretic" reduce los rechazos por politicas de contenido; en produccion requiere filtros y supervision adicionales, y puede generar contenido inapropiado.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de calidad ni de fidelidad publicadas.
- Tool calling, modo de razonamiento y muestreo figuran como "no determinados" en la model card.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`) aparecen sin evidencia o con resultado no concluyente en la informacion disponible.
- La licencia MIT declarada en el repo puede no reflejar las restricciones de la licencia Gemma del modelo subyacente; conviene verificar antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- El tamano del repositorio (0,1 GB) indica que el paquete Loom no incluye los pesos completos; es necesario descargar el GGUF base por separado o mediante `loom-fetch`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/llmfan46-gemma-4-31B-it-uncensored-heretic-v1-loom
- Checkpoint base GGUF: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50579512796

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, sin relacion con este proyecto; no se han incluido como fuentes.
