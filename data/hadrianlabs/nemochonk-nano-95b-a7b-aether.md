# HadrianLabs/NemoChonk-Nano-95B-A7B-Aether

## Resumen

NemoChonk-Nano-95B-A7B-Aether es una distribucion cuantizada del modelo MoE NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por HadrianLabs el 26 de diciembre de 2026. Empaqueta en un unico archivo de 47,10 GB el modelo de mezcla de expertos, su drafter de decodificacion especulativa (MTP) y su codificador de imagenes, pensado para ejecutarse en una sola GPU RTX 50-series o RTX PRO Blackwell de 16 GB con el motor propio Aether.

La relevancia practica es concreta: segun el autor, 95.000 millones de parametros totales con 7.000 millones activos por token caben en una tarjeta de 16 GB, porque la mayor parte del modelo reside en memoria del sistema. El rendimiento declarado iguala al original de Mistral en la bateria de evaluacion del autor (89,5% global, 1.771 de 1.979 respuestas correctas), con unos 130 tokens/s con drafter y unos 95 sin el en una RTX 5060 Ti.

Es una pieza para entornos de desarrollo y prototipado de IA local, no un reemplazo de despliegues de servidor: exige memoria del sistema (unos 47 GB, 50 GB con vision), CPU x86 con AVX2/FMA/F16C y el motor Aether v1.1.0 o superior; no es compatible con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con drafter MTP para decodificacion especulativa y codificador de imagenes integrado; motor propietario Aether |
| Parametros totales | 95B (denominacion del modelo; el autor no publica desglose) |
| Parametros activos | 7B (segun la denominacion A7B; sin desglose publicado) |
| Longitud de contexto | Hasta 32.768 tokens configurados con `--max-context 32768` en el ejemplo oficial |
| Tipos de cuantizacion | Cuantizacion propietaria del formato .aether, disenada para volcado a memoria del sistema (factor de compresion no disponible); no hay GGUF, AWQ, GPTQ ni EXL2 |
| Idiomas soportados | No disponible (el campo de idiomas de la ficha de Hugging Face no esta cumplimentado) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.aether` (archivo unico de 47,10 GB, 43,87 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral: un transformer de mezcla de expertos con unos 95B parametros totales y 7B activos por token. Sobre ese esqueleto, HadrianLabs anade un drafter MTP (multi-token prediction) empaquetado en el mismo archivo, que impulsa la decodificacion especulativa dentro de Aether, y un codificador de imagenes para la modalidad image-text-to-text indicada en `pipeline_tag`.

El archivo no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y no se detallan aqui. El comportami­ento de razonamiento del modelo es fijo: siempre razona antes de responder y no existe ajuste para desactivarlo; el parametro `reasoning_effort` admite `low`, `high` (por defecto) y `max`. Todas las metricas publicadas se obtuvieron con `reasoning_effort=low`. La innovacion de producto es la propia cuantizacion y el motor Aether (fork de Basalt), que permite ejecutar un MoE de 95B con memoria del sistema como almacen principal de pesos y uso de GPU Blackwell para el computo.

## Capacidades

- Generacion de texto y razonamiento multietapa con modo de pensamiento obligatorio (`reasoning_effort` en `low`, `high`, `max`).
- Razonamiento matematico de nivel competitivo segun las cifras del autor (98,8% en MATH-500).
- Razonamiento cientifico y conocimiento general (82,8% en GPQA Diamond, 81,9% en MMLU-Pro con submuestreo).
- Seguimiento estricto de instrucciones (92,6% en IFEval, `prompt-level strict accuracy`).
- Tool calling y function calling, con salida JSON validada en el 97,5% de 40 casos de prueba segun el autor.
- Capacidad multimodal image-text-to-text: lectura de imagenes activable con `--vision dynamic`; el autor solo ha probado 33 imagenes (24 de dibujo simple, todas correctas; 8 de 9 reales, fallo en un numero de una tabla pequena).
- API compatible con OpenAI y Anthropic cuando se sirve con Aether.
- No se declaran capacidades de audio ni de sintesis.

## Casos de uso

- Asistente de programacion local: un 95B-MoE-A7B con tool calling y 32K de contexto sirve para generacion de codigo, explicacion de errores y ejecucion de llamadas a herramientas sin salir del portatil o la estacion de trabajo. La decodificacion especulativa integrada sube el throughput a unos 130 tokens/s, lo cual hace viable el bucle de edicion.
- Prototipado de agentes antes de mover a servidor: el modelo soporta conversaciones multi-turno y razonamiento encadenado con contexto de hasta 32.768 tokens, y expone API compatible con OpenAI y Anthropic, de modo que el mismo cliente puede apuntar despues a una instancia en la nube.
- Automatizacion de tareas con JSON y esquemas estrictos: la tasa declarada del 97,5% en JSON y tool calls permite usarlo en pipelines de extraccion estructurada y enrutado de peticiones donde la salida debe ser parseable.
- Tutoria y resolucion de problemas matematicos y cientificos: sienta bien en escenarios de demo o formacion interna donde se necesita razonamiento paso a paso que quede registrado en la traza.
- Extraccion de informacion de imagenes simple: capturas, diagramas e ilustraciones esquematicas, con la cautela de que la vision es dinamica y la validacion del autor se reduce a 33 imagenes.
- Banco de pruebas comparativo entre cuantizaciones y motores: al empaquetar drafter, codificador y pesos en un solo archivo, es una pieza comoda para reproducir evaluaciones con un runner propio (el autor usa `hadrian-labs/evals` v2.2 con `temperature=0` y `seed=42`).
- Evaluacion offline en una sola estacion de trabajo con 16 GB de VRAM: util para equipos que quieren medir modelos grandes sin cuotas de nube, siempre que el equipo tenga al menos 47 GB de memoria libre.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index). Ejecutados con `hadrian-labs/evals` v2.2, `temperature=0`, `seed=42`, `reasoning_effort=low` y hasta 8.192 tokens por respuesta, en una RTX 5060 Ti de 16 GB.

| Test | Este archivo | Original de Mistral | p |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 82,8% (164) | 85,4% (169) | 0,359 |
| MATH-500 (n=500) | 98,8% (494) | 98,8% (494) | 1,000 |
| MMLU-Pro, 50 por materia (n=700) | 81,9% (573) | 81,9% (573) | 1,000 |
| IFEval, strict (n=541) | 92,6% (501) | 91,7% (496) | 0,473 |
| JSON and tool calls (n=40) | 97,5% (39) | 97,5% (39) | 1,000 |
| Total (n=1.979) | 89,5% (1.771) | 89,5% (1.771) | 1,000 |

Nota del autor: la comparativa mezcla motores distintos (Aether sobre este archivo, Basalt v0.11.0 sobre el original de Mistral) en el mismo equipo, por lo que la diferencia incluye tambien las del propio motor. Cada puntuacion procede de una sola ejecucion.

Rendimiento medido: unos 130 tokens/s con el drafter y unos 95 tokens/s sin el en una RTX 5060 Ti 16 GB, segun el autor.

## Requisitos de hardware

- GPU: RTX 50-series o RTX PRO Blackwell con al menos 16 GB de VRAM. No hay soporte para tarjetas anteriores.
- Memoria del sistema: unos 47 GB libres, o 50 GB si se activa vision. El autor indica que un PC con 64 GB deberia bastar con poco mas abierto, pero no lo ha probado; su equipo de referencia tiene 96 GB.
- CPU: obligatoriamente x86 con AVX2, FMA y F16C. AVX-512 con VBMI2 y GFNI acelera; el autor midio un 11% mas lento con drafter y un 6% mas lento sin el al desactivar AVX-512 en un Ryzen 9 9900X. Los procesadores Arm no funcionan.
- Almacenamiento y descarga: archivo unico de 47,10 GB.
- Despliegue: exclusivamente el motor Aether v1.1.0 o superior (`v1.2.0` si se usa `aether start nemochonk`). No abre en llama.cpp, Ollama ni LM Studio. Servidor HTTP con API compatible con OpenAI y Anthropic; conviene mantener `--max-running 1` para maxima velocidad de escritura.
- Si la memoria libre es insuficiente, Aether no arranca y reporta la cantidad que falta.
- Latencia y throughput: solo se publica el rendimiento de generacion (130/95 tokens/s en RTX 5060 Ti); no hay datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Aether (este archivo) | 95B totales / 7B activos | 32.768 tokens (configurado) | 89,5% agregado en la bateria del autor | mistral-5-ecosystem-open-weight-license | Solo motor Aether, GPU Blackwell de 16 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | No disponible | 89,5% agregado en la misma bateria (Basalt v0.11.0) | no disponible | Motor Basalt; sin el drafter empaquetado |
| Otros MoE abiertos de ~90-100B (DeepSeek, Qwen) | No disponible | No disponible | No disponible | No disponible | No disponible como comparativa especifica |

La comparacion relevante es frente al modelo base de Mistral: el archivo de HadrianLabs iguala el total (1.771 de 1.979) y el resultado por prueba salvo GPQA Diamond (82,8% frente a 85,4%, sin significacion estadistica segun la p del propio autor), anadiendo drafter, vision y el formato de memoria desalojada a RAM del sistema.

## Limitaciones y advertencias

- No es portable: solo funciona con Aether v1.1.0 o superior; llama.cpp, Ollama y LM Studio quedan descartados. Quedas atado a un motor mantenido por el mismo autor del modelo.
- Dependencia de hardware muy especifica: GPU Blackwell de 16 GB y CPU x86 con AVX2/FMA/F16C; sin soporte para Arm ni para GPU anteriores.
- El razonamiento no se puede desactivar: el modelo siempre piensa antes de responder, lo que anade tokens de salida inevitables y complica el control de coste y latencia.
- Benchmarks autodeclarados y no verificados (`verified: false`), con una sola ejecucion por metrica y mezclando motores en la comparacion; la significacion estadistica no se ha comprobado de forma independiente.
- Vision poco validada: el autor solo ha probado 33 imagenes y reporta un fallo en la lectura de un numero en una tabla pequena.
- Riesgo de alucinacion propio de un modelo de 95B con razonamiento obligatorio: no se publican tasas de alucinacion ni evaluaciones de fidelidad.
- Idiomas soportados no declarados en la ficha: no hay garantia documentada sobre el comportamiento en castellano.
- Sin datos de sesgos, del dataset de entrenamiento ni del proceso de alineacion.
- Licencia `mistral-5-ecosystem-open-weight-license`: las condiciones (incluidos posibles umbrales de uso comercial) estan en `LICENSE.md` del repositorio y deben revisarse antes de produccion; la ficha no las detalla.
- Matiz de produccion: una sola peticion concurrente (`--max-running 1`) para maxima velocidad y memoria del sistema como almacen principal de pesos implican un perfil de servidor pobre frente a un despliegue con vLLM en GPU de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/NemoChonk-Nano-95B-A7B-Aether
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Aether: https://github.com/hadrian-labs/aether
- Motor Basalt (upstream del fork): https://github.com/jesdga95/basalt
- Suite de evaluacion del autor: https://github.com/hadrian-labs/evals
- Releases de Aether: https://github.com/hadrian-labs/aether/releases
- Instalacion en Windows: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Instalacion en Linux: https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
- Licencia (archivo del repositorio): LICENSE.md
