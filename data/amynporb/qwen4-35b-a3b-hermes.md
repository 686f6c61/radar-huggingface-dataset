# amynporb/Qwen4-35B-A3B-Hermes

## Resumen

Qwen4-35B-A3B-Hermes es una reproduccion cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) con capacidad de vision, a la que se ha fusionado un adaptador de instrucciones de la comunidad Hermes (`harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview`, LoRA r=32 sobre las proyecciones de atencion). El resultado se empaqueta en dos formatos: un artefacto propietario para el runtime NInfer (`.ninfer`) con vision y cabeza MTP (multi-token prediction), y un GGUF compatible con llama.cpp.

El modelo esta pensado para despliegue en una unica GPU consumer de 24 GB (RTX 3090) con contexto de hasta 262.144 tokens, cuantizacion IQ3_S en los pesos de texto y una tabla n-gram/PLE separada en BF16 servida desde RAM del host. La ficha la publica el usuario `amynporb` como build de reproduccion, no como modelo oficial de Qwen.

Su relevancia practica es que demuestra un flujo completo de merge + cuantizacion + despliegue con vision y contexto largo en hardware asequible, con benchmarks medidos (throughput, concurrencia, Terminal-Bench 2.1) y scripts de reproduccion publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`), 40 capas, hidden 2048, 256 expertos por capa (top-k 8), `full_attention_interval=4`, `ngram_size=3` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B nominales en el nombre del modelo |
| Parametros activos | no disponible (top-k 8 sobre 256 expertos por capa; el numero exacto de parametros activos no se indica) |
| Longitud de contexto | 262.144 tokens (servido con KV int8, 2 slots) |
| Tipos de cuantizacion | IQ3_S (pesos de texto), vision tower en bf16 (Q8_0 en origen), tabla n-gram/PLE separada en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base Qwen4-35B-A3B) |
| Formato de pesos | `.ninfer` (runtime NInfer), GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas, dimension oculta 2048 y 256 expertos por capa con enrutado top-k 8. Incluye atencion completa cada 4 capas (`full_attention_interval=4`), una tabla de recuperacion n-gram/PLE de 20,48B parametros con forma `[128, 160003584]` que se sirve como artefacto BF16 separado (no va empaquetada en los pesos de texto), una torre de vision de ~0,45B parametros (333 tensores, bf16) tomada de `ponzles/Qwen4-35B-A3B-mmproj-GGUF`, y un bloque MTP (multi-token prediction) para decodificacion especulativa.

El adaptador Hermes es un LoRA r=32, alpha=64, escala 2.0, aplicado solo a atencion (`q/k/v/o_proj` en las capas 3, 7, 11, ..., 39; 40 tensores en total). El merge se hizo en BF16 con Scale-QLoRA: 40/40 objetivos parcheados, 1426/1426 tensores no objetivo byte-identicos y error relativo maximo de 1,042e-04. La cuantizacion a IQ3_S se realizo con llama.cpp (`ggml 4897f07`) usando la imatrix de `roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix`. No se indica el numero de tokens de entrenamiento del modelo base ni la composicion del dataset, ni si hubo RLHF/DPO en el adaptador.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo agente.
- Procesamiento de imagen y texto (`image-text-to-text`): responde preguntas sobre imagenes (verificado con una imagen de un cuadrado rojo, respuesta "42").
- Soporte de tool calling y function calling, orientado al ecosistema Hermes agent.
- Razonamiento multi-paso dentro de un bucle de agente (Terminal-Bench 2.1 ejecutado con el agente `pi`).
- Contexto largo de hasta 262.144 tokens con KV en int8 y 2 slots concurrentes.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Recuperacion n-gram/PLE mediante tabla BF16 externa servida desde RAM del host.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de terminal y automatizacion de tareas de shell: el modelo se ha evaluado en Terminal-Bench 2.1 (89 tareas) con el agente `pi` y contexto de 262.144 tokens; es adecuado para entornos donde el agente necesita mantener el historial completo de comandos y salidas.
- Asistente de codigo con vision: al combinar torre de vision y tool calling, puede leer capturas de pantalla de errores o diagramas y proponer parches o comandos, integrándose en un flujo de depuracion en IDE o CI.
- Atencion al cliente multi-turno: los 262.144 tokens de contexto permiten mantener conversaciones largas con historial extenso y documentacion adjunta sin truncar, con 2 sesiones concurrentes a ~120 tok/s cada una en una RTX 3090.
- Analisis de documentos con imagenes: pipeline `image-text-to-text` para extraer informacion de capturas, formularios o graficos combinando OCR implicito con razonamiento textual.
- Despliegue local en estacion de trabajo con una sola GPU consumer: el artefacto `.ninfer` ocupa ~15,8 GiB y el runtime consume 23,1 GiB de 24 GiB en una RTX 3090, lo que permite servir el modelo en local sin infraestructura cloud.
- Evaluacion de agentes en entornos reproducibles: los scripts de merge, cuantizacion y verificacion en `github.com/aporb/qwen4-hermes-merge` permiten reproducir el build y comparar puntuaciones en Terminal-Bench con otras configuraciones.
- Prototipado de aplicaciones de vision y texto con contexto largo: util para experimentar con tecnicas de recuperacion n-gram/PLE y decodificacion especulativa MTP en un modelo MoE cuantizado a 3 bits.

## Benchmarks y rendimiento

Resultados medidos el 2026-12-15 en 1x RTX 3090 con `--max-context 262144 --kv-dtype int8 --max-concurrency 2 --vision --vision-residency overlay` y la tabla n-gram BF16 desde RAM del host:

| Prueba | Resultado |
|---|---|
| Contexto | 262.144 tokens; KV 524.288 int8; 2 slots |
| Texto | "PONG" a 210 tok/s |
| Vision | respondio "42" a una imagen de cuadrado rojo |
| Velocidad (un stream, 256 tokens generados) | 186,3 tok/s |
| Concurrencia 2 | ambas HTTP 200 en ~0,9 s, ~120 tok/s cada una (~240 tok/s agregados) |
| Memoria GPU | 23,1 GiB / 24 GiB (runtime 6,88 GiB, ~1,0 GiB libre) |
| Integridad del merge | 40/40 objetivos de atencion parcheados; 1426/1426 tensores no objetivo byte-identicos; peor error relativo 1,042e-04 |
| Transferencia de artefactos | `.ninfer` 16.922.504.960 B y tabla 40.960.921.600 B descargados byte-exactos (aria2c) |

Terminal-Bench 2.1 (Harbor 0.28.0, agente `pi` 1.10.0, 89 tareas, un intento cada una):

| Metrica | Resultado |
|---|---|
| Recompensa media (Harbor) | 0,0698 |
| Tareas aprobadas (recompensa 1.0) | 6 / 89 |
| Tareas con 0.0 | 80 |
| Excepciones | 4 (1 timeout de agente, 1 timeout de setup, 2 salidas no cero) |
| Tiempo total | 3 h 44 m 38 s |
| Tokens | 17.400.589 entrada (16.920.587 en cache), 551.117 salida |

Tareas aprobadas: `break-filter-js-from-html`, `build-pmars`, `cancel-async-tasks`, `configure-git-webserver`, `count-dataset-tokens`, `crack-7z-hash`. El harness Hermes CLI no llego a una ejecucion puntuada por fallos de compatibilidad del lado del harness; la puntuacion corresponde al agente Pi y se reporta tal cual.

## Requisitos de hardware

- VRAM estimada: 23,1 GiB usados de 24 GiB en RTX 3090 con IQ3_S, vision bf16, MTP, KV int8 y contexto 262.144; el runtime ocupa 6,88 GiB.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo declarado; cualquier GPU con >=24 GB deberia poder servir la configuracion medida.
- Cabe en GPU consumer: si, en RTX 3090 (24 GB) con la configuracion indicada; no hay datos para GPUs de 16 GB o menos.
- Opciones de despliegue: NInfer (`ninfer-serve 2026-12-14.12+5626d66` o release compatible con la GPU) para el artefacto `.ninfer`; llama.cpp para el GGUF de ~26 GiB (que incluye la tabla n-gram).
- Tabla n-gram/PLE: se sirve separada en BF16 desde RAM del host (`Qwen4-35B-A3B-ngram-table-BF16-ninfer-v3.ninfer`, 40.960.921.600 B, sha256 `e777baa9cd999d82c13ff4abefdf3ba2fe50be385ede6b959313bf99526536bd`), por lo que se necesita RAM del host adicional.
- Latencia y throughput: 210 tok/s en prueba de texto corta, 186,3 tok/s en generacion de 256 tokens a un stream, ~120 tok/s por sesion con 2 concurrentes (~240 tok/s agregados), ~0,9 s para completar dos peticiones HTTP 200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hermes (este) | 56,38B en metadatos Hub (~35B nominales) | 262.144 tokens | Si | other | Hugging Face (amynporb), 367 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | Si (torre mmproj) | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Es una reproduccion no oficial: el autor es `amynporb` y el modelo base es de Qwen; no hay validacion por parte del equipo de Qwen.
- Licencia "other" heredada del modelo base: es necesario revisar los terminos de Qwen4-35B-A3B antes de uso comercial; la ficha no detalla restricciones concretas.
- El rendimiento en tareas de agente es bajo: 6/89 tareas aprobadas en Terminal-Bench 2.1 y recompensa media de 0,0698; no es adecuado como agente autonomo de proposito general sin supervision.
- El harness Hermes CLI no completo una ejecucion puntuada por fallos de compatibilidad; la puntuacion reportada es con el agente Pi.
- La cuantizacion IQ3_S introduce perdida de precision respecto al BF16; el merge se verifico con error relativo maximo de 1,042e-04, pero no hay evaluacion de calidad post-cuantizacion frente al modelo base.
- La tabla n-gram/PLE debe servirse por separado en BF16 desde RAM del host (40,96 GB de artefacto), lo que anade requisitos de memoria del sistema y complejidad de despliegue.
- El artefacto `.ninfer` requiere el runtime NInfer; el GGUF de ~26 GiB es la alternativa para llama.cpp, pero no se han publicado mediciones de rendimiento con llama.cpp.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El contexto maximo de 262.144 tokens se ha medido con KV int8 y 2 slots; no hay datos sobre degradacion de calidad a esa longitud.
- La torre de vision proviene de un repositorio de terceros (`ponzles/Qwen4-35B-A3B-mmproj-GGUF`) y el adaptador de otro (`harness-hub/...`), por lo que la cadena de procedencia depende de varios autores.

## Enlaces

- Hugging Face: https://huggingface.co/amynporb/Qwen4-35B-A3B-Hermes
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Torre de vision (mmproj GGUF): https://huggingface.co/ponzles/Qwen4-35B-A3B-mmproj-GGUF
- Imatrix de cuantizacion: https://huggingface.co/roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix
- Tabla n-gram/PLE BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Scripts de reproduccion: https://github.com/aporb/qwen4-hermes-merge
