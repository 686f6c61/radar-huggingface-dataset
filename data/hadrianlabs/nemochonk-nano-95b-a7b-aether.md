# HadrianLabs/NemoChonk-Nano-95B-A7B-Aether

## Resumen

NemoChonk-Nano-95B-A7B-Aether es una version cuantizada y empaquetada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por HadrianLabs. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con unos 7.000 millones activos por token, orientado a tareas de razonamiento, generacion de codigo, tool calling e imagen-texto. Su propuesta principal es ejecutar un modelo de ese tamano en una unica GPU de consumo Blackwell (RTX 50-series) con 16 GB de VRAM, apoyandose en memoria del sistema y en decodificacion especulativa integrada (MTP drafter).

El modelo se distribuye en un unico archivo de 47,10 GB (43,87 GiB) con el formato propietario `.aether`, que incluye pesos, drafter y codificador de imagenes. Solo es compatible con el motor Aether (v1.1.0 o superior), un fork de Basalt desarrollado por Hadrian Labs, por lo que no puede abrirse con llama.cpp, Ollama ni LM Studio. El autor declara resultados de 82,8% en GPQA Diamond, 98,8% en MATH-500, 81,9% en MMLU-Pro y 92,6% en IFEval (strict) con `reasoning_effort=low`, y un rendimiento global del 89,5% (1.771/1.979) identico al del modelo original de Mistral en el mismo hardware.

La relevancia de la ficha radica en que ejemplifica una nueva linea de despliegue de modelos MoE de gran escala en hardware de consumo mediante cuantizacion agresiva combinada con offload a RAM y decodificacion especulativa, un patron cada vez mas comun en 2026. No obstante, el model-index no incluye comparaciones formales con otros modelos y la disponibilidad publica es practicamente nula (0 descargas, 0 likes al momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer con decodificacion especulativa (MTP drafter) y codificador de imagenes |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | Hasta 32.768 tokens (`--max-context 32768` en el ejemplo de despliegue); maximo nativo no disponible |
| Tipos de cuantizacion | Formato propietario `.aether` cuantizado (archivo de 47,10 GB); esquema de bits no detallado en la informacion disponible |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`, archivo `LICENSE.md`) |
| Formato de pesos | `.aether` (propietario de Aether, no compatible con GGUF ni safetensors) |
| Relacion con modelo base | Cuantizado a partir de mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria / motor | aether-lib (motor Aether v1.1.0+) |
| Pipeline declarado | image-text-to-text |
| Tamano del repositorio | 47.1 GB |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) derivada del modelo de Mistral NemoChonk-Nano-95B-A7B-Preview, con 95B parametros totales y 7B activos por token, lo que permite un coste de inferencia comparable al de un modelo denso de 7B pese a la capacidad latente de 95B. El paquete `.aether` agrega dos componentes clave: un drafter de decodificacion especulativa basado en Multi-Token Prediction (MTP) integrado en el mismo archivo, y un codificador de imagenes habilitable via `--vision dynamic`. Segun el autor, el drafter eleva el throughput de ~95 a ~130 tokens/s en una RTX 5060 Ti de 16 GB.

El modelo base emplea razonamiento obligatorio en la generacion: no existe un modo "sin pensar", y `reasoning_effort` admite tres niveles (`low`, `high` por defecto y `max`). La model card no detalla el corpus de entrenamiento, el numero de tokens vistos, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento. Tampoco documenta innovaciones de atencion ni mecanismos adicionales mas alla del drafter MTP. Los benchmarks publicados se ejecutaron con `reasoning_effort=low` y hasta 8.192 tokens de respuesta, con `temperature=0` y `seed=42` usando `hadrian-labs/evals v2.2`.

## Capacidades

- Generacion de texto con razonamiento obligatorio en tres niveles de esfuerzo (`low`, `high`, `max`).
- Razonamiento cientifico avanzado (GPQA Diamond 82,8%) y resolucion de problemas matematicos (MATH-500 98,8%).
- Conocimiento amplio y razonamiento multidisciplinar (MMLU-Pro 81,9%).
- Seguimiento estricto de instrucciones (IFEval strict 92,6%).
- Tool calling y function calling: 97,5% en la suite interna de 40 pruebas de JSON y tool calls del autor.
- Entrada de imagenes (image-text-to-text) mediante `--vision dynamic`; el autor reporta 32/33 aciertos en pruebas propias (24/24 en dibujos simples, 8/9 en imagenes reales, con un fallo al leer un numero en una tabla pequena).
- Decodificacion especulativa integrada (MTP drafter) para acelerar la generacion.
- Compatibilidad con API OpenAI y Anthropic a traves del servidor integrado de Aether (`aether serve`).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no se detalla explicitamente, aunque el tool calling y el modo de razonamiento son compatibles con flujos multi-paso.

## Casos de uso

- Razonamiento cientifico asistido en local: investigadores que necesitan un asistente para revisar hipotesis, interpretar resultados o resolver preguntas de nivel doctoral en dominios de quimica, fisica y biologia, aprovechando el 82,8% en GPQA Diamond sin enviar datos a la nube.
- Resolucion de problemas matematicos de competicion o nivel avanzado: el 98,8% en MATH-500 lo hace adecuado para tutoria y validacion de soluciones algebraicas o de calculo en entornos privados.
- Automatizacion con tool calling en pipelines internos: su 97,5% en JSON y tool calls permite integrarlo como planificador que invoca APIs o funciones en flujos de datos personales y corporativos sensibles, siempre que no se requiera despliegue en cluster.
- Asistente multimodal para lectura de tablas, diagramas y documentacion tecnica: con `--vision dynamic` puede extraer texto de imagenes y responder preguntas sobre esquemas sencillos o capturas, util en tareas de auditoria documental a pequena escala.
- Desarrollo asistido en una estacion de trabajo individual: al caber en una RTX 5060 Ti de 16 GB con offload a RAM, permite a desarrolladores con una sola GPU de consumo disponer de un modelo de 95B para asistencia de codigo, revision y generacion de tests sin infraestructura en nube.
- Laboratorio de investigacion sobre decodificacion especulativa y motores de inferencia: el paquete incluye el drafter MTP en el mismo archivo y es reproducible con `hadrian-labs/evals v2.2`, siendo un caso ideal para experimentar con tecnicas de aceleracion.
- Evaluacion comparativa de cuantizacion en MoE: al distribuir el original de Mistral y esta version cuantizada, permite a investigadores medir perdida de calidad por cuantizacion sobre el mismo hardware (el autor reporta 89,5% identico en el total agregado).

## Benchmarks y rendimiento

Datos declarados por el autor, ejecutados con `hadrian-labs/evals v2.2`, `temperature=0`, `seed=42`, `reasoning_effort=low` y hasta 8.192 tokens de respuesta. Cada puntuacion procede de una unica ejecucion en una RTX 5060 Ti de 16 GB (Aether v1.1.0 para esta version, Basalt v0.11.0 para el original de Mistral).

| Test | Esta version | Original de Mistral | p (McNemar) |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 82,8% (164) | 85,4% (169) | 0,359 |
| MATH-500 (n=500) | 98,8% (494) | 98,8% (494) | 1,000 |
| MMLU-Pro, 50 por materia (n=700) | 81,9% (573) | 81,9% (573) | 1,000 |
| IFEval, strict (n=541) | 92,6% (501) | 91,7% (496) | 0,473 |
| JSON y tool calls (n=40) | 97,5% (39) | 97,5% (39) | 1,000 |
| **Total agregado (n=1.979)** | **89,5% (1.771)** | **89,5% (1.771)** | 1,000 |

Notas del autor: cada modelo acerto 53 preguntas que el otro fallo, por lo que la diferencia real se estima entre -1,0 y +1,0 puntos (rango del 95%); la brecha mayor es la de GPQA (2,5 puntos) y podria deberse al azar. No se han publicado resultados de benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- GPU: RTX 50-series o RTX PRO Blackwell con al menos 16 GB de memoria. El autor ha probado en una RTX 5060 Ti 16 GB.
- Memoria del sistema: alrededor de 47 GB libres para ejecucion en modo texto y 50 GB si se habilita vision. El autor recomienda equipos con al menos 64 GB de RAM; el resultado con esa configuracion no esta probado (su equipo de pruebas tiene 96 GB).
- CPU: requiere AVX2, FMA y F16C. AVX-512 (con VBMI2 y GFNI) mejora el rendimiento (aprox. +11% con drafter, +6% sin el, segun medicion en Ryzen 9 9900X). No compatible con procesadores ARM.
- VRAM estimada para inferencia: gran parte del modelo reside en memoria del sistema; el reparto exacto entre VRAM y RAM no esta disponible en la informacion.
- Latencia y throughput: ~130 tokens/s con drafter y ~95 tokens/s sin drafter en una RTX 5060 Ti 16 GB (Ryzen 9 9900X, 96 GB RAM). No se reportan latencias p50/p95.
- Motor de despliegue: unicamente Aether v1.1.0 o superior (servidor propio con interoperabilidad OpenAI y Anthropic). No compatible con vLLM, llama.cpp, Ollama ni LM Studio.
- Configuracion recomendada: `--max-running 1` para maxima velocidad de escritura; `temperature=1.0`, `top_p=1.0`, `min_p=0.005` son los valores por defecto segun Mistral.
- Opciones de despliegue: servidor local en `http://127.0.0.1:8090` accesible por apps via API OpenAI o Anthropic.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Aether (esta ficha) | 95B totales / 7B activos | Hasta 32.768 tokens en la config de ejemplo | 89,5% agregado en suite hadrian-labs (1.979 pruebas) | mistral-5-ecosystem-open-weight-license | Solo via Aether, RTX 50-series / Blackwell 16 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | No disponible | 89,5% agregado en la misma suite | Licencia de Mistral (no disponible en detalle) | Ejecutable en Basalt v0.11.0; otras distribuciones no disponibles |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor no publica comparaciones con otras familias de modelos (p. ej. Llama, Qwen, DeepSeek) en la informacion disponible.

## Limitaciones y advertencias

- Dependencia total de un unico motor: no se puede abrir con llama.cpp, Ollama, LM Studio ni vLLM; el despliegue en produccion exige mantener Aether v1.1.0 o superior.
- Compatibilidad de hardware muy estrecha: solo RTX 50-series o RTX PRO Blackwell con 16 GB o mas; sin soporte para ARM; requiere AVX2, FMA y F16C en CPU.
- Requisito elevado de RAM del sistema (47-50 GB); configuraciones con 64 GB no han sido probadas por el autor y podrian degradar el rendimiento.
- Razonamiento siempre activo: el modelo piensa obligatoriamente antes de responder (no existe modo sin razonamiento). Con `reasoning_effort=low` y configuracion estricta el autor documenta casos de "pensar en circulos", con repeticiones hasta agotar el presupuesto de tokens.
- Estadistica limitada: los benchmarks publicados se ejecutaron con una sola tirada por test y n relativamente bajo (198 en GPQA, 40 en tool calls). El propio autor advierte que diferencias de hasta 2,5 puntos pueden ser ruido.
- Riesgo de alucinacion no documentado en la model card; al ser cuantizado, puede acumular perdidas de calidad no captadas por los tests publicados.
- Vision poco testeada: solo 33 imagenes evaluadas por el autor, con un fallo en lectura de numeros en tablas pequenas.
- Idiomas soportados: no disponibles en la informacion; no asumir multilingue sin verificar.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license`, con condiciones de uso comercial sujetas al `LICENSE.md` del autor. Revisar antes de uso en produccion.
- Repositorio recien creado (26-12-2026) con 0 descargas y 0 likes; comunidad nula, sin verificación externa de los resultados.
- Modelo con relacion `quantized` respecto a `mistralai/NemoChonk-Nano-95B-A7B-Preview`; el autor no detalla el esquema de cuantizacion (bits por peso, Calibracion, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/NemoChonk-Nano-95B-A7B-Aether
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Aether: https://github.com/hadrian-labs/aether
- Releases de Aether: https://github.com/hadrian-labs/aether/releases
- Basalt (fork origen): https://github.com/jesdga95/basalt
- Suite de evaluacion: https://github.com/hadrian-labs/evals
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
- Descarga directa (comando `hf download` documentado en la model card)
