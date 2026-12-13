# monk4dunk/vehiclegpt-models

## Resumen

VehicleGPT es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por el desarrollador independiente monk4dunk (equipo "Highest in the Room", KPRIET Coimbatore) como parte del caso de estudio 5 de TELIPORT Season 4, un programa de Tata Elxsi. Se distribuye como checkpoints GGUF cuantizados a Q4_0 (364 MiB) y está diseñado especificamente para ejecucion offline en hardware de borde automotriz: dos nucleos ARM y un cgroup de 2 GiB de RAM. El modelo base Qwen3-0.6B es un transformer denso de 596 millones de parametros con licencia Apache-2.0.

La propuesta tecnica es deliberadamente limitada y eso es precisamente su interes: el modelo no calcula numeros ni genera respuestas libres, sino que selecciona una herramienta de solo lectura tipada y sus argumentos (entre 3 y 12 tokens de salida) bajo una gramatica GBNF que restringe la decodificacion. Los calculos deterministas (SQLite en modo WAL, invariantes fisicas) y un Claim-Evidence Ledger (CEL) verifican cada afirmacion numerica, de unidad, signo o fecha antes de renderizar la respuesta final. Es un ejemplo de arquitectura SLM + herramientas + verificacion para dominios donde la alucinacion es inaceptable.

El ajuste fino se orienta a Hinglish (code-mixing hindi-ingles) y a la seleccion robusta de herramientas con distractores, con resultados reportados de 87,0 % de exactitud exacta y 95,0 % de afirmaciones seguras en el conjunto `hinglish_codemix`, y 91,2 % de afirmaciones seguras en Indic-500. Los idiomas declarados son ingles e hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con tool calling restringido por gramatica GBNF |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en la configuracion de despliegue recomendada (`-c 2048`) |
| Tipos de cuantizacion | Q4_0 (GGUF, 364 MiB por checkpoint) |
| Idiomas soportados | en, hi (incluye code-mixing Hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. Sobre esa base se realizo un ajuste fino supervisado (SFT) orientado a dos objetivos: seleccion de herramientas tipadas de solo lectura y robustez frente a distractores, con enfasis en Hinglish. Se publican dos checkpoints: `qwen3_06b_v3-Q4_0.gguf` (checkpoint principal, con SFT de Hinglish y distractores) y `Qwen3-0.6B-fastcall-Q4_0.gguf` (linea base de fast-call que permite reproducir la ablacion v1 a v3, con +12,0 pp de exactitud y 3,4 veces menos errores silenciosos). La model card menciona ademas un checkpoint v4.1 entrenado con RLVR (verifiable rewards) usado en la certificacion en Raspberry Pi 5, alojado por separado y no incluido en este repositorio.

La innovacion principal no esta en el entrenamiento sino en el patron de inferencia: decodificacion restringida por gramatica GBNF que limita la salida a una llamada de herramienta valida (3 a 12 tokens), ejecucion determinista de los calculos en SQLite WAL con invariantes fisicas, y verificacion posterior de cada afirmacion mediante el Claim-Evidence Ledger antes de renderizar. El modelo nunca produce cifras por si mismo; solo elige que herramienta invocar y con que argumentos. El despliegue de referencia usa `llama-server` con 2 hilos, contexto de 2048 y flash attention activada.

## Capacidades

- Seleccion de herramientas tipadas de solo lectura con argumentos estructurados, restringida por gramatica GBNF.
- Tool calling / function calling en el sentido estricto de elegir herramienta y parametros, no de generar texto libre extenso.
- Razonamiento de un solo paso orientado a intencion del usuario en dominio automotriz.
- Comprension de Hinglish (code-mixing hindi-ingles) y de consultas con distractores.
- Generacion de respuestas finales solo tras verificacion CEL de afirmaciones numericas, de unidad, signo y fecha.
- Capacidades multilingues limitadas a ingles e hindi.
- No dispone de vision, audio, modo thinking extendido ni razonamiento multi-paso autonomo.

## Casos de uso

- Asistente de a bordo offline en vehiculo: el modelo interpreta la consulta del conductor y emite una llamada a herramienta (por ejemplo, consulta de estado de bateria o presion de neumaticos) que se resuelve contra SQLite local, sin conexion a red.
- Consultas de fisica del vehiculo con verificacion: cualquier cifra mostrada al usuario pasa por el CEL, lo que evita que el SLM invente valores de autonomia, temperatura o consumo.
- Despliegue en Raspberry Pi 5 o ECU de gama baja: los 364 MiB del GGUF y un pico de cgroup de 582,64 MiB permiten ejecucion en 2 GiB de RAM con 2 nucleos, dentro de presupuestos de hardware automotriz.
- Interfaz de voz en Hinglish para mercados indios: el ajuste especifico en code-mixing permite interpretar ordenes mezcladas hindi-ingles con seleccion correcta de herramienta.
- Enrutador de intenciones en pipelines de agentes: dado su bajo coste, puede actuar como primer clasificador que decide que herramienta o subsistema debe atender la peticion antes de invocar un modelo mayor.
- Pruebas de regresion y evaluacion de tool calling: los checkpoints fastcall y v3 permiten reproducir la ablacion de Hinglish y medir tasas de error silencioso en entornos con recursos acotados.
- Prototipado de asistentes de dominio con garantias de verificacion: sirve como referencia de patron SLM + herramientas + ledger para otros dominios regulados.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Exactitud exacta en `hinglish_codemix` (v3) | 87,0 % |
| Afirmaciones seguras (claim-safe) en `hinglish_codemix` (v3) | 95,0 % |
| Afirmaciones seguras en Indic-500 (v3) | 91,2 % |
| Brief-5 Oracle + CEL | 5/5 PASS |
| Ablacion v1 a v3 (Hinglish) | +12,0 pp exactitud, 3,4 veces menos errores silenciosos |
| Certificacion Raspberry Pi 5 `cert_616` (checkpoint v4.1, no incluido aqui) | 479/616 = 77,76 %; errores silenciosos 74 a 29 |
| Pico de memoria en cgroup (v3) | 673,4 MiB VmHWM |
| Pico de memoria en cgroup (v4.1, certificacion) | 582,64 MiB |
| Latencia p50 / p95 (v4.1 en Raspberry Pi 5) | 1357,53 ms / 1778,16 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 364 MiB de pesos Q4_0; pico de proceso reportado de 673,4 MiB (v3) y 582,64 MiB (v4.1) en cgroup de 2 GiB.
- CPU: disenado para 2 nucleos ARM; funciona igualmente en x86 con `llama.cpp`.
- GPU: no requiere GPU; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe holgadamente en cualquier GPU de consumo, aunque su objetivo es ejecucion en CPU de borde.
- Despliegue: `llama.cpp` (`llama-server`) con `-t 2 -c 2048 -fa on`; compatible con endpoints OpenAI segun los tags del repositorio.
- Latencia reportada: p50 de 1357,53 ms y p95 de 1778,16 ms en Raspberry Pi 5 con el checkpoint v4.1; no se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VehicleGPT (este) | 596 M | 2048 | Apache-2.0 | SLM automotriz con tool calling restringido y verificacion CEL |
| Qwen/Qwen3-0.6B | 596 M | no disponible en la informacion | Apache-2.0 | Modelo base generalista, sin ajuste de dominio |
| Qwen3-0.6B-fastcall (incluido) | 596 M | 2048 | Apache-2.0 | Linea base de fast-call para ablacion |
| Alternativas de 0,5 a 1 B de proposito general | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: no es un asistente general; su salida esta restringida a llamadas de herramienta de 3 a 12 tokens.
- Ventana de contexto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles e hindi; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion mitigado por el CEL, pero no eliminado: la verificacion depende de que el ledger cubra todas las categorias de afirmacion.
- El checkpoint usado en la certificacion Raspberry Pi 5 (v4.1) no esta incluido en el repositorio; los benchmarks de certificacion no son directamente reproducibles con los pesos publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia ni soporte del autor.
- La integracion con SQLite WAL e invariantes fisicas es responsabilidad del despliegue; el modelo por si solo no garantiza correccion numerica.

## Enlaces

- Hugging Face: https://huggingface.co/monk4dunk/vehiclegpt-models
- Repositorio de la submission publica: https://github.com/vhmaadhav/vehiclegpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper o blog del modelo: no disponible
- Demo: no disponible
