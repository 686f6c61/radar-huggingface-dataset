# loom-draft/janhq-Jan-v3.5-4B-loom

## Resumen

Jan-v3.5-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `janhq/Jan-v3.5-4B-gguf`, concretamente la cuantización `Jan-v3.5-4B-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin LLM en el bucle), apuntando al ecosistema de ejecución Loom de ROCm/hrx-system y a hardware AMD Strix Halo. El modelo subyacente es un modelo de 4.000 millones de parámetros de la familia Jan v3.5 de JanHQ, orientado a chat e instrucciones.

Su relevancia es de infraestructura más que de modelado: demuestra la portabilidad de un GGUF ya existente a un runtime alternativo (Loom) sobre GPU AMD integrada, con un servidor compatible con la API OpenAI (`/v1/chat/completions`) y métricas comparadas frente a llama.cpp ROCm. Es una publicación en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

La ficha describe tanto el modelo base (4B, contexto de 40.960 tokens por petición según la tarjeta) como el paquete Loom que lo envuelve, ya que la información disponible procede casi toda de la model card del paquete y no del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; modelo base Jan-v3.5-4B de JanHQ) |
| Parametros totales | 4B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_XL (GGUF `Jan-v3.5-4B-Q4_K_XL.gguf`); no se listan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

No hay información en la documentación disponible sobre la arquitectura interna del modelo base Jan-v3.5-4B (tipo de atención, normalización, datos de entrenamiento, número de tokens, uso de RLHF/DPO o destilación). Lo único que se puede afirmar con rigor es que se trata de un transformer de 4.000 millones de parámetros distribuido en GGUF con cuantización Q4_K_XL, y que el paquete Loom no modifica los pesos: los programas `.loom` se generan automáticamente con `loom-port` a partir del GGUF original, sin intervención de un LLM.

La innovación técnica destacable está en la capa de ejecución, no en el modelo: Loom compila kernels específicos para el dispositivo AMD y expone un servidor con API OpenAI. El paquete permite dos modos de espera de finalización en GPU (`completion_spin_ns=4294967295` activa espera activa, consumiendo CPU mientras hay trabajo en vuelo) y dos estrategias de memoria (`--pool_backing=fixed` reserva el pool por adelantado frente a un crecimiento elástico). No se publica información sobre decodificación especulativa: la tarjeta indica que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la fila de decodificación especulativa queda como no aplicable.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición en el preset Loom, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta en la configuración por defecto.
- Tool calling / function calling: no determinado (la tarjeta marca la fila como "not determined").
- Modo de razonamiento o thinking: no aplicable según la tarjeta (no se activan etiquetas think).
- Ajuste de esfuerzo de razonamiento: no aplicable.
- Entrada de imagen: no aplicable (modelo solo texto).
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Muestreo: no determinado (la tarjeta no detalla parámetros de sampling).
- Capacidades multilingües: no disponible.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Casos de uso

- Asistente conversacional local en un PC con AMD Strix Halo: el paquete se sirve con `loom-serve` o con Lemonade (`lemonade pull loom-draft/janhq-Jan-v3.5-4B-loom`) y responde por API OpenAI, lo que permite conectar cualquier cliente compatible sin adaptar código. Es adecuado porque el modelo de 4B en Q4_K_XL cabe en la memoria unificada de una APU Strix Halo y no requiere GPU discreta.
- Chat con documentos largos de hasta 40k tokens: el contexto por petición de 40.960 tokens permite cargar informes, contratos o transcripciones completas y hacer preguntas sobre ellos en una sola llamada, con la salvedad de que el prefill a 32k rinde 110,1 tok/s en Loom (un 89 % por debajo del mejor llama.cpp), por lo que la latencia inicial será alta.
- Evaluación de runtimes alternativos en hardware AMD: el paquete incluye una comparativa reproducible frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts, útil para equipos que quieran medir Loom antes de adoptarlo en producción.
- Integración en pipelines de desarrollo con API OpenAI: al exponer `/v1/chat/completions` en `http://127.0.0.1:8080`, se puede apuntar un SDK de OpenAI o un framework de agentes al endpoint local para tareas de generación de texto y resumen sin depender de la nube.
- Prototipado de aplicaciones de chat en local para privacidad de datos: al ejecutarse íntegramente en el dispositivo con pesos MIT, permite procesar texto sensible sin enviarlo a un proveedor externo.
- Banco de pruebas de portabilidad GGUF a Loom: el flujo `loom-port` + `loom-fetch` + `loom-serve` sirve como referencia para portar otros checkpoints GGUF al runtime y validar su comportamiento con las puertas de corrección descritas en la tarjeta.
- Despliegue en Lemonade como backend de un asistente de escritorio: la instalación con `lemonade pull` simplifica la puesta en marcha, aunque la tarjeta advierte de que las versiones publicadas de Lemonade y `hrx-loom` 0.3.0 aún no pueden servir estos programas.

## Benchmarks y rendimiento

La tarjeta publica una comparativa de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 69,1 | +3 % | no calculado |
| Decode tok/s, contexto 2k | 62,4 | +2 % | no calculado |
| Decode tok/s, contexto 32k | 26,2 | -7 % | no calculado |
| Prefill tok/s, documento 1k | 1452,2 | -32 % | no calculado |
| Prefill tok/s, documento 2k | 1107,7 | -47 % | no calculado |
| Prefill tok/s, documento 8k | 435,1 | -75 % | no calculado |
| Prefill tok/s, documento 16k | 229,4 | -84 % | no calculado |
| Prefill tok/s, documento 32k | 110,1 | -89 % | no calculado |
| 4 streams, decode agregado tok/s | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Metodología declarada: Loom con espera activa (`completion_spin_ns=4294967295`) y preset por defecto; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto de compilación; sin barrido de ajuste en ninguno de los dos motores; mediana de 3 sesiones (cada sesión, mediana de sus muestras: 4 muestras para `decode_2k`, una muestra para el resto); márgenes dentro de ±3 % considerados empate; medido el 2026-12-20 en un runner AMD Strix Halo `X2-LA03-S03-D06` con Linux y `hrx-loom` compilado desde `loom-port` `85a695125d` (`hrx-system` `cffb8e5`). El roofline no se calculó.

En cuanto a corrección, la tarjeta lista cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) y todas aparecen sin evidencia ("no evidence") en la información disponible, por lo que no hay validación publicada del comportamiento numérico frente a la referencia de llama.cpp.

## Requisitos de hardware

- VRAM/memoria estimada: no se publica cifra explícita. Un GGUF de 4B en Q4_K_XL ocupa aproximadamente 2,5-3 GB de pesos, a los que hay que sumar la caché KV para hasta 40.960 tokens; la tarjeta no detalla el consumo medido. En Strix Halo se usa memoria unificada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), servida como `amdgpu://` en `loom-serve`. Las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: el paquete está orientado a APUs AMD Strix Halo; no se indica compatibilidad con NVIDIA ni con GPU AMD discretas. No hay datos para afirmar que quepa o no en tarjetas como RTX 4090.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/janhq-Jan-v3.5-4B-loom`), o `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`. Para usar este paquete es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas no lo sirven.
- Ajustes de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: decode de 69,1 tok/s con prompt corto y 26,2 tok/s a 32k de contexto; prefill de 1452,2 tok/s con 1k de documento y 110,1 tok/s con 32k. Con una sola petición concurrente, el throughput agregado coincide con el de un stream.

## Comparativa con modelos similares

No hay datos de calidad (benchmarks) del modelo base en la información disponible, por lo que la comparación se limita a parámetros, contexto, licencia y formato de despliegue.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| janhq/Jan-v3.5-4B-gguf (Q4_K_XL) | 4B | no disponible en la ficha (llama.cpp configurado a 65536) | MIT (segun el paquete derivado) | GGUF, servido con llama.cpp | Referencia frente a la que se mide Loom; mejor prefill en todos los tamanos de documento |
| janhq/Jan-v3.5-4B-loom (este paquete) | 4B | 40.960 tokens por peticion | MIT | `.loom` + `model.json`, runtime Loom sobre AMD | +3 % decode corto, -89 % prefill a 32k frente a llama.cpp; runtime en estado borrador |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan alternativas en la informacion |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las cuatro puertas de la tarjeta (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", de modo que no hay validación publicada de que la salida coincida con la referencia de llama.cpp.
- Prefill muy por debajo de llama.cpp en documentos largos: entre un 32 % (1k) y un 89 % (32k) menos de tokens por segundo, lo que penaliza cargas de trabajo con prompts extensos.
- Concurrencia limitada a una petición simultánea en el preset publicado, lo que descarta escenarios de servidor con múltiples usuarios.
- Límite de 4.096 tokens de salida por respuesta en el preset, insuficiente para generaciones largas sin reconfigurar.
- Tool calling y parámetros de muestreo sin determinar en la tarjeta; no conviene asumir soporte de function calling en producción sin verificarlo.
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Sesgos y riesgo de alucinación del modelo base: no documentados en la información disponible; al ser un modelo de 4B en cuantización de 4 bits, es esperable una fiabilidad inferior a modelos mayores, pero no hay mediciones que lo respalden.
- Licencia MIT en el paquete derivado; conviene verificar que la licencia del checkpoint base `janhq/Jan-v3.5-4B-gguf` sea compatible, ya que la tarjeta solo declara MIT a nivel de paquete.
- Tamaño de repo reportado como 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos no están alojados en este repositorio y se descargan del checkpoint base mediante `loom-fetch`.
- Compatibilidad de hardware restringida a AMD Strix Halo; no hay información sobre otros dispositivos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/janhq-Jan-v3.5-4B-loom
- Checkpoint base: https://huggingface.co/janhq/Jan-v3.5-4B-gguf
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50571341246
