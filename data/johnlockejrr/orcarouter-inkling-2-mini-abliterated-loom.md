# johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-loom

## Resumen

`orcarouter-Inkling-2-Mini-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Inkling-2-Mini-abliterated-UD-Q4_K_XL.gguf`, una variante "abliterated" del modelo base Inkling-2-Mini. Lo publica el usuario de Hugging Face `johnlockejrr` y está orientado a la ejecución local en hardware AMD, concretamente en el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con GPU Radeon 8060S.

El paquete no es un modelo nuevo: es una receta de inferencia lista para usar con el runtime Loom (`hrx-loom`), con soporte de decodificación especulativa DFlash, servidor compatible con la API de OpenAI y ajustes de memoria preconfigurados. Su relevancia radica en que ofrece mejoras medidas frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF: hasta +112 % en decodificación de prompt corto y +889 % en prefill de documentos de 8k tokens.

La información disponible sobre arquitectura interna, número de parámetros, contexto nativo e idiomas es escasa: la model card se centra en el empaquetado y las mediciones de rendimiento, no en las características del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `inkling2_loop` sugiere una arquitectura con bucle; el paquete indica que el modelo es de mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones del paquete cubren hasta 32k tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete incluye un preset concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el número de parámetros, los datos de entrenamiento ni si hubo fases de RLHF o DPO. Los únicos indicios técnicos son los tags del repositorio: `inkling2_loop` (que apunta a un diseño con bucle) y una referencia explícita en la metodología de benchmarks a que se trata de un "mixture-of-experts model". El sufijo "abliterated" indica que el checkpoint base ha sido modificado para eliminar o atenuar mecanismos de rechazo, aunque no se detalla el procedimiento.

El componente diferencial del paquete es la capa de inferencia: Loom ejecuta el GGUF con decodificación especulativa DFlash (profundidad 3 en las mediciones de un solo flujo), un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El repositorio base declara un modelo "drafter" asociado (`base_model:drafter:johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF`), que es el que propone tokens en la decodificación especulativa. No se publica la tasa de aceptación de tokens redactados ("drafted tokens accepted": no medida en este paquete).

## Capacidades

- Generación de texto en modo chat mediante un servidor compatible con el endpoint `/v1/chat/completions` de la API de OpenAI.
- Modo de razonamiento opcional: la plantilla de chat acepta `enable_thinking` (desactivado en el ejemplo de la model card).
- Decodificación especulativa con DFlash, que acelera la generación en un solo flujo.
- Procesamiento de contexto largo: el paquete se ha medido con prompts de hasta 32k tokens y el servidor de comparación se lanzó con `-c 32768`.
- Servicio concurrente: se han medido 4 flujos paralelos con un rendimiento agregado de 99,5 tok/s.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en un PC con Strix Halo: el paquete se despliega con `loom-serve` y expone una API compatible con OpenAI, de modo que cualquier cliente que hable con `/v1/chat/completions` puede conectarse sin adaptadores. Los 48,1 tok/s de decodificación en prompt corto hacen viable una conversación interactiva fluida en hardware integrado.
- Procesamiento de documentos largos en local: el prefill de 2.205 tok/s con documentos de 8k tokens (frente a 223 tok/s en llama.cpp ROCm) permite resumir o extraer información de contratos, informes o artículos sin salir del equipo.
- Servidor multiusuario de baja concurrencia: con 4 flujos en paralelo y 99,5 tok/s agregados, es adecuado para un equipo pequeño de desarrollo que comparta un único nodo con GPU integrada.
- Evaluación de modelos "abliterated" en investigación: al eliminar los mecanismos de rechazo, el checkpoint sirve para estudiar comportamientos de seguridad, sesgos y alineación en entornos controlados, siempre con las cautelas de la sección de limitaciones.
- Prototipado de pipelines de generación de texto con contexto de 32k tokens: útil para experimentar con recuperación aumentada (RAG) sobre corpus medianos antes de migrar a infraestructura mayor.
- Benchmarking de runtimes de inferencia en AMD: el propio paquete incluye metodología reproducible (mismo GGUF, misma máquina, mismos prompts) frente a llama.cpp ROCm, por lo que sirve como referencia para comparar motores en gfx1151.
- Generación de código y razonamiento de uso general: el modelo es de propósito general con modo de pensamiento opcional, aunque no hay datos publicados que cuantifiquen su rendimiento en código o matemáticas.

## Benchmarks y rendimiento

Mediciones del paquete frente a llama.cpp ROCm (`unsloth-llama.cpp/b13602`) en AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0, medidas el 2026-11-25:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,7 | 48,1 | +112 % | 98,5 | 49 % |
| Decode tok/s, contexto 2k | no disponible | no disponible | no disponible | 93,8 | no disponible |
| Decode tok/s, contexto 32k | no disponible | no disponible | no disponible | 78,0 | no disponible |
| Prefill tok/s, documento 1k | no disponible | no disponible | no disponible | 9583,4 | no disponible |
| Prefill tok/s, documento 2k | no disponible | no disponible | no disponible | 9283,9 | no disponible |
| Prefill tok/s, documento 8k | 223,0 | 2205,0 | +889 % | 8991,6 | 25 % |
| Prefill tok/s, documento 16k | no disponible | no disponible | no disponible | 8642,8 | no disponible |
| Prefill tok/s, documento 32k | no disponible | no disponible | no disponible | 8020,5 | no disponible |
| 4 flujos, decode agregado tok/s | 44,0 | 99,5 | +126 % | 379,1 | 26 % |
| Decodificación especulativa, tokens aceptados | no disponible | no disponible | no disponible | n/a | n/a |

Notas de metodología relevantes: las filas de un solo flujo usan DFlash profundidad 3 en Loom y sin drafting en llama.cpp (no es la misma configuración en ambos motores); los 4 flujos se midieron sin drafting en ambos. El roofline se calcula para 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. No se han publicado benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint es un GGUF cuantizado en UD-Q4_K_XL y el paquete está pensado para ejecutarse en memoria unificada de un Ryzen AI Max+ 395; el tamaño exacto del archivo no se indica en la model card.
- GPU recomendadas: AMD Radeon 8060S (gfx1151) integrada en el Ryzen AI Max+ 395 es el objetivo declarado y la plataforma donde se han hecho las mediciones. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el paquete está diseñado para hardware integrado de AMD, no para GPU discretas de consumo; no se documenta compatibilidad con NVIDIA.
- Opciones de despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` y `loom-serve`). El GGUF subyacente es estándar, por lo que en principio también es ejecutable con llama.cpp, aunque el paquete no lo distribuye con esa configuración.
- Latencia y throughput: 48,1 tok/s de decode en prompt corto, 2.205 tok/s de prefill con 8k tokens y 99,5 tok/s agregados con 4 flujos, según las mediciones del autor en Strix Halo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada. La única comparación publicada es la del motor de inferencia (Loom frente a llama.cpp ROCm) con el mismo checkpoint, recogida en la sección de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| orcarouter-Inkling-2-Mini-abliterated-loom | no disponible | no disponible | MIT | Hugging Face, paquete Loom |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint es "abliterated": se ha modificado para eliminar o reducir los mecanismos de rechazo del modelo original. Esto implica un riesgo elevado de generar contenido que el modelo base rechazaría, y no debe desplegarse en aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de tasas de alucinación; al ser un modelo pequeño cuantizado a Q4, cabe esperar degradación frente al modelo original en tareas de razonamiento complejo.
- La cuantización UD-Q4_K_XL introduce pérdida de precisión respecto al checkpoint sin cuantizar; no se documenta la magnitud de esa degradación.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento de normativas de contenido.
- Sesgos conocidos: no disponibles; no hay documentación sobre la composición del dataset de entrenamiento.
- Idiomas soportados: no disponibles; no hay garantía de buen rendimiento fuera del inglés.
- El paquete Loom está atado a hardware AMD (gfx1151) y a la versión `hrx-loom 0.2.0`/`0.3.0`; fuera de ese entorno hay que recurrir al GGUF con otro runtime, perdiendo las optimizaciones medidas.
- Las mediciones de rendimiento provienen de una única sesión y de una única máquina ("named machine"), por lo que la varianza y la reproducibilidad en otros equipos no están caracterizadas.
- La comparación con llama.cpp no usa la misma configuración de drafting en ambos motores en las filas de un solo flujo, lo que favorece a Loom en esas filas.
- El repositorio tiene un tamaño de 0,0 GB y solo 1 like y 931 descargas en el momento de la consulta: es un artefacto de autor individual, sin revisión comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
