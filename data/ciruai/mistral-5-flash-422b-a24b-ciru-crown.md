# ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN

## Resumen

Mistral 5 Flash 422B A24B · Ciru CROWN es una cuantización de muy alta fidelidad del modelo multimodal Mistral 5 Flash 422B A24B, distribuida por el usuario ciruai sobre el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Emplea una arquitectura Mixture of Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, e incorpora un codificador visual Pixtral en BF16 sin pérdida, por lo que cubre tareas de texto e imagen (pipeline `image-text-to-text`).

El build está optimizado de forma explícita para ejecutarse en un único AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada y sin descarga desde SSD. Los expertos enrutados usan un cuantizador propio CVQ-v3 de 1,85 bits por peso, mientras que las capas densas y `lm_head` se mantienen en 6–7 bits (G6U/G7U). El peso total del repositorio es de 107,74 GiB (104,58 GiB del LLM más 3,16 GiB de visión), con caché KV en F16 exacto.

Es relevante porque combina un modelo MoE de gran escala y contexto largo con un empaquetado de bajo bit ancho para hardware de consumo profesional (Strix Halo), un motor propietario (`hrx-loom`) con decodificación especulativa MTP-3, y soporte multimodal con hasta 768 imágenes por conversación. El soporte multilingüe abarca diez idiomas y el modelo referencia decodificación especulativa y atención DSA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con torre de visión Pixtral; decodificación especulativa MTP (MTP-3) y atención DSA |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | No disponible como cifra oficial; verificado hasta 478K tokens de prompt / 543K tokens residentes en KV en pruebas del autor |
| Tipos de cuantizacion | CVQ-v3 trellis `P4 1.85 bpw` en expertos enrutados; capas densas y `lm_head` en `G6U`/`G7U` (6–7 bits); torre de visión Pixtral en BF16 sin pérdida; KV cache en F16 exacto |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | `mistral-5-ecosystem-open-weight-license` (otra, ver LICENSE.md) |
| Formato de pesos | safetensors (empaquetado y servido mediante `hrx-loom` / `model.json`; incluye `m5flash-shortlist64k.safetensors` y `model.json.lock`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con 512 expertos enrutados por capa de MoE, tal y como indica la model card al describir la cuantización de los expertos. Sobre esa base se añaden dos mecanismos de aceleración: decodificación especulativa con múltiples tokens de predicción (MTP-3, con una lista corta de 64K tokens y launcher-propuesta `m5flash-shortlist64k.safetensors` y fallback OOV de cabeza completa), y atención DSA con Top-2048 implementada con WMMA F16 sin spill. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF o DPO para el modelo base.

La contribución técnica del build CROWN es la cuantización CVQ-v3 con cuantizador trellis, ponderación Hessiana mediante LDLQ y asignación dinámica de tasa por losa sobre todos los expertos enrutados. Las capas densas y la proyección de salida mantienen 6–7 bits, la torre de visión Pixtral permanece en BF16 y el KV cache en F16. El motor `hrx-loom 0.3.0+ciru.6` añade kernels específicos para `gfx1151` (scatter paralelo de MoE en prefill, aliasado de scratch en 5 pools con `-2.62 GB` de GTT y estimación de espacio `prefill_capacity=4096`), reutilización de prefijo multimodal con puntos de retorno pre-imagen para sesiones largas, y soporte de hasta 768 imágenes por conversación.

## Capacidades

- Generación de texto y razonamiento en modo chat para diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Comprensión de imagen y texto combinados mediante la torre de visión Pixtral; pipeline `image-text-to-text`.
- Soporte de tool calling / function calling (cita la model card 5/5 pruebas de tool calling contra la especificación Mistral v15).
- Razonamiento multietapa y agentes: la model card reporta una sesión de 265 turnos con 53 capturas guiando una construcción Three.js.
- Decodificación especulativa MTP-3 (con ganancias de +30–45 % sobre decodificación plana en los experimentos del autor).
- Razonamiento matemático, código (HumanEval 164/164 en el build CROWN según la model card) y generación de JSON.
- Capacidad multilingüe y contexto largo verificado con pruebas de aguja en pajar (NIAH) a 23K, 47K y 96K tokens.

## Casos de uso

- Agentes de programación con ventanas de contexto largas: el modelo mantiene un contexto operativo verificado de hasta ~478K tokens de prompt y ~543K tokens de KV residente en una sola unidad Strix Halo de 128 GB, por lo que puede conservar el historial de un proyecto y su código en una sola sesión.
- Automatización de atención al cliente multimodal: al aceptar texto e imagen con hasta 768 imágenes por conversación y reutilización de prefijo multimodal, puede gestionar hilos con múltiples capturas y adjuntos sin reprocesar el prefijo.
- Generación de código en producción: soporta tool calling y se puede integrar en pipelines de CI/CD que requieran razonamiento sobre el repositorio, generación de parches y creación de JSON de salida estructurado.
- Análisis de documentación técnica y capturas: la torre de visión BF16 permite transcribir y leer diagramas, capturas de interfaz o planos con el mismo canal que el texto, útil en auditoría y soporte de software.
- Asistente de construcción de UI verificado visualmente: la model card documenta el caso de una sesión de 265 turnos con capturas de pantalla guiando la construcción de una aplicación Three.js sin errores de consola.
- Investigación y evaluación de cuantizaciones: al proporcionar métricas de fidelidad (KL, Top-1, Top-10) frente al modelo nativo, sirve como caso de estudio sobre cuantización de expertos MoE a muy bajo bit ancho (1,85 bpw).
- Despliegue en un solo nodo Strix Halo sin offload: con un único equipo de 128 GB y el motor `loom-serve`, es candidato para laboratorios y equipos de desarrollo con presupuesto de memoria estricto.

## Benchmarks y rendimiento

Los datos provienen únicamente de la model card del autor y comparan contra el modelo nativo (MXFP4 + BF16) y frente a EXL3 1.75bpw. No hay cifras de MMLU, GSM8K u otros benchmarks generalistas en la información disponible.

| Metrica | Ciru CROWN | Ciru MASTERCLASS | EXL3 1.75bpw |
|---|---:|---:|---:|
| Held-out KL vs nativo | 0,051 | 0,055 | 0,094 |
| Held-out Top-1 | 93,3 % | 92,9 % | 91,5 % |
| Held-out Top-10 | 99,9 % | 99,9 % | 99,6 % |
| Reasoning KL | 0,106 | 0,111 | 0,137 |
| Reasoning Top-1 | 91,6 % | 91,1 % | 90,1 % |
| HumanEval pass@1 (164 tareas) | 164/164 (100,0 %) | 163/164 (99,4 %) | no disponible |
| Peso total (con visión BF16) | 107,74 GiB | 103,39 GiB | no disponible |

Rendimiento medido por el autor en un Strix Halo de 128 GB:

| Escenario | Ciru CROWN | Ciru MASTERCLASS |
|---|---:|---:|
| Decodificación 1 usuario, MTP-3 64K | 24–27 t/s | 27–35 t/s |
| Agente de código 1 usuario, 2K / 50K / 122K | 20,0 / 17,7 / 16,2 t/s | 25,3 / 21,8 / 20,3 t/s |
| Decodificación agregada, 4 / 8 / 16 usuarios | 42,4 / 56,4 / 62,4 t/s | 50,5 / 63,3 / 71,1 t/s |
| Prefill sin caché, 3,7K / 7,4K / 16K / 65K | 517 / 531 / 589 / 574 t/s | 491 / 524 / 580 / 567 t/s |

Pruebas declaradas: batería rápida 22/22 PASS (5/5 tool calls, 10/10 matemáticas/código/JSON, 3/3 NIAH sin caché a 23K/47K/96K y 4/4 comprobaciones de visión BF16 Pixtral).

## Requisitos de hardware

- Memoria: la model card fija un requisito de 128 GB de RAM unificada en AMD Strix Halo (`gfx1151`) para ejecutar los 107,74 GiB de pesos sin descarga a SSD. En un equipo de escritorio se recomienda `--memory_bytes=124000000000`; en una máquina dedicada se puede subir hasta `128500000000` para alcanzar 450K–540K tokens de contexto residente sin swap.
- GPU recomendadas: AMD Strix Halo (gfx1151) con 128 GB de memoria unificada es la plataforma objetivo y la única verificada en la model card. No hay datos de despliegue en A100, H100 ni RTX 4090, y por tamaño de pesos (107,74 GiB) no cabe en tarjetas de consumo de 24 GB ni en la mayoría de configuraciones de 80 GB sin un reparto agresivo de capas u offload a RAM, opciones que no se describen.
- Cabe en consumer GPU: no en el sentido habitual (RTX 4090, 3090, etc.); únicamente en plataformas con memoria unificada de 128 GB como Strix Halo.
- Opciones de despliegue: el repositorio es específico para el motor `hrx-loom 0.3.0+ciru.6` (rueda incluida en `engine/`); no hay adaptadores para vLLM, llama.cpp, Ollama o TGI en la información disponible. El arranque se realiza con `loom-serve --model=./model.json --preset=chat --device='amdgpu://?completion_spin_ns=4294967295'`.
- Latencia y throughput: los valores de la tabla de benchmarks (24–27 t/s en decodificación individual, hasta 62,4 t/s agregados con 16 usuarios y 517–589 t/s de prefill sin caché) proceden de las pruebas del autor en esa plataforma concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash 422B A24B · Ciru CROWN | 422B totales / 24B activos | No disponible oficialmente; verificado a 478K prompt / 543K KV | Held-out KL 0,051; Top-1 93,3 %; HumanEval 164/164 | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 1 like en la fecha de consulta) |
| Mistral 5 Flash 422B A24B · Ciru MASTERCLASS | 422B / 24B activos | No disponible; mismo origen | Held-out KL 0,055; Top-1 92,9 %; HumanEval 163/164; mayor velocidad (27–35 t/s) | mistral-5-ecosystem-open-weight-license | Hugging Face (repo hermano de ciruai) |
| EXL3 1.75bpw (variante de referencia) | No disponible con detalle; origen 422B / 24B | No disponible | Held-out KL 0,094; Top-1 91,5 %; Top-10 99,6 % | No disponible | No disponible |
| Modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` (MXFP4 + BF16) | 422B / 24B activos | No disponible | Es la referencia contra la que se mide la fidelidad | No disponible en la información proporcionada | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada. Las alternativas mostradas son versiones cuantizadas del mismo modelo base.

## Limitaciones y advertencias

- Requisito de plataforma muy específico: el despliegue solo está documentado para Linux x86-64 con AMD Strix Halo (gfx1151) y 128 GB de memoria unificada; no hay instrucciones para CUDA ni para otros backends.
- Licencia restrictiva: la licencia `mistral-5-ecosystem-open-weight-license` puede imponer condiciones al uso comercial, a la redistribución y a los modelos derivados; debe revisarse `LICENSE.md` antes de emplearlo en producción.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni tasas de alucinación. En un modelo multimodal de 422B se debe asumir riesgo de alucinación y de error en lectura de imágenes y se recomienda validación humana en dominios críticos.
- Fidelidad no perfecta: la cuantización introduce divergencia respecto al modelo nativo (KL 0,051 en held-out y 0,106 en razonamiento, Top-1 de 91,6 % en razonamiento); no es intercambiable con el modelo en BF16 para tareas que dependan de precisión exacta.
- Las cifras de contexto largo (478K / 543K tokens) son resultados de una prueba concreta del autor, no una garantía de ventana de contexto declarada; el soporte oficial de contexto no se especifica en la información disponible.
- El throughput multi-usuario agregado cae cuando se usa MTP-3; la propia documentación indica que para 4 o más usuarios concurrentes se debe usar decodificación plana por lotes.
- El repositorio tenía 0 descargas y 1 like en la fecha de consulta; es un build comunitario sin validación externa publicada.
- La ventana de imágenes (hasta 768 imágenes por conversación) está condicionada al ajuste `control.loom` del motor y a la memoria disponible.

## Enlaces

- [Repositorio del modelo en Hugging Face](https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN)
- [Modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- [Build hermano Ciru MASTERCLASS](https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS)
- [Motor hrx-loom incluido en engine/README.md](https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN/blob/main/engine/README.md)
- [Licencia LICENSE.md](https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN/blob/main/LICENSE.md)
