# joseveda/Inkling-2-Mini-REAP-E96-MTPLX

## Resumen

Inkling-2-Mini-REAP-E96-MTPLX es un pack de pesos listo para ejecutar el modelo Inkling 2 Mini (desarrollado por Thinking Machines) en Apple Silicon mediante la librería MTPLX. Se trata de una versión podada del MoE original: se han eliminado 32 de los 128 expertos enrutados de cada capa MoE (quedan 96, con 8 activos por token), seleccionados por saliencia REAP (Lasby et al. 2025) sin reentrenamiento. El checkpoint resultante tiene 20.320.655.664 parámetros totales y se distribuye en 12,6 GB de pesos cuantizados.

La relevancia de este pack es práctica: el modelo completo apenas cabe en un Mac de 24 GB, dejando margen para solo 25-30k tokens de contexto. Con la poda del 25% de expertos y la recodificación NVFP4, el mismo equipo planifica hasta 135k tokens de contexto, manteniendo una concordancia top-1 del 87-92% con el modelo sin podar. Es, por tanto, una solución de compromiso entre fidelidad y viabilidad en hardware de consumo.

El modelo es multimodal (image-text-to-text), con torre de visión, cabeza de borrador DSpark para decodificación especulativa y soporte de contexto largo. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el ecosistema de despliegue está fuertemente orientado a macOS y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos (REAP), torre de visión y cabeza MTP DSpark |
| Parametros totales | 20.320.655.664 |
| Parametros activos | 8 expertos activos por token (de 96 retenidos por capa) |
| Longitud de contexto | Hasta ~135k tokens planificados en Mac de 24 GB (50k+ reales); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), 4-bit group size 64 (atención, vocab head, embeddings), precisión publicada (router, norms, convoluciones), MXFP8 recodificado a NVFP4 en capas 20-23 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack MTPLX, `mtplx-pack.json`); versión oficial en transformers/vLLM/SGLang disponible en el repo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 128 expertos enrutados por capa, de los cuales 8 se activan por token. Incluye una torre de visión para entrada de imágenes y una cabeza de predicción multi-token (MTP) denominada DSpark, que habilita decodificación especulativa. La poda REAP elimina 32 expertos por capa según su saliencia, sin reentrenamiento: en el checkpoint fuente, los códigos y escalas NVFP4/MXFP8 de cada experto retenido son copias bit-exactas del original, y solo se recortan las filas del router y los sesgos para ajustarse.

La cuantización del pack es mixta: los expertos enrutados usan NVFP4 (capas 0-19 conservan los códigos publicados; capas 20-23 se recodifican de MXFP8 a NVFP4), mientras que las proyecciones de atención, la cabeza de vocabulario y el embedding de entrada usan 4 bits con grupo de 64. Router, controladores de bucle, normas y convoluciones mantienen la precisión publicada; la torre de visión y la cabeza DSpark quedan intactas. El resultado lee unos 3 GB de pesos por token en lugar de 5,5 GB, lo que explica la mejora de velocidad. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión.
- Razonamiento con modo "thinking" activado por defecto, desactivable mediante `chat_template_kwargs` (`enable_thinking: false`).
- Decodificación especulativa mediante la cabeza DSpark MTP (configurable con `--depth`).
- Soporte de API compatible con OpenAI a través de MTPLX (`/v1`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto largo y el modo thinking lo hacen viable.

## Casos de uso

- Asistencia de código en local sobre Mac: el pack permite servir un modelo de 20B parámetros con contexto de hasta 135k tokens en un MacBook Air M4 de 24 GB, suficiente para cargar repositorios medianos y mantener conversaciones largas con el editor (pi, Cline) sin depender de la nube.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto en una misma conversación, útil para revisión de documentación técnica o extracción de datos.
- Prototipado de agentes con API OpenAI-compatible: MTPLX expone `http://127.0.0.1:8000/v1`, de modo que frameworks que hablan el protocolo OpenAI pueden apuntar al servidor local para pruebas de agentes con contexto largo.
- Desarrollo offline y privacidad de datos: al ejecutarse íntegramente en Apple Silicon sin conexión, es adecuado para entornos donde no se pueden enviar datos a servicios externos (sanidad, legal, investigación).
- Evaluación de técnicas de poda y cuantización: el repo documenta métricas de KL y concordancia top-1 frente al modelo sin podar, lo que lo convierte en un banco de pruebas para estudiar el impacto de REAP y NVFP4 en calidad.
- Generación de texto con razonamiento controlado: el modo thinking por defecto y su desactivación por petición permiten alternar entre respuestas razonadas y respuestas rápidas según la carga, útil en pipelines por lotes donde la latencia importa.
- Sustitución de modelos en flujos de CI/CD de documentación: con contexto largo y licencia Apache 2.0, puede integrarse en la generación automática de changelogs o resúmenes de PRs sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas comparativas de fidelidad frente al modelo sin podar:

| Metrica | Sin podar | E112 | E96 (este) |
|---|---|---|---|
| Tamano del checkpoint (formato MTPLX) | 19,5 GB | 17,6 GB | 15,6 GB |
| Pesos del pack MTPLX | 16,0 GB | 14,27 GB | 12,55 GB |
| Contexto ejecutable en 24 GB | ~25-30k | 50k+ (94k planificado) | 50k+ (135k planificado) |
| KL vs sin podar (código / prosa) | 0 | 0,032 / 0,022 | 0,092 / 0,058 |
| Concordancia top-1 (código / prosa) | 100% | 91,8% / 95,2% | 86,9% / 92,3% |

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 12,55 GB de pesos; en un Mac de 24 GB se recomienda `--memory-limit 19.5G` para maximizar contexto.
- GPU recomendadas: Apple Silicon (M4 probado en MacBook Air de 24 GB). En Mac de 16 GB no cabe; en Mac de 32 GB o más cabe el modelo sin podar.
- GPU de consumo: no está pensado para GPU NVIDIA/AMD; para esas plataformas debe usarse el repo base en formato oficial con transformers/vLLM/SGLang.
- Opciones de despliegue: MTPLX (recomendado, servidor OpenAI-compatible), oMLX 0.8.4 (prefill más rápido, requiere podar la cuantización con `prune_omlx.py`), transformers/vLLM/SGLang solo con el checkpoint oficial.
- Ajustes clave: `sudo sysctl iogpu.wired_limit_mb=20480` para reservar 20 GB a la GPU; `--depth 1` para decodificación especulativa; variable `MTPLX_SYSTEM_MEMORY_ABORT_FLOOR_BYTES=402653184` para reducir el margen de seguridad de macOS.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que la receta 4-bit lee ~3 GB por token frente a ~5,5 GB del modelo completo, lo que constituye la mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-REAP-E96-MTPLX (este) | 20,3B (8 activos) | ~135k planificados en 24 GB | Apache 2.0 | Apple Silicon vía MTPLX |
| Inkling-2-Mini-REAP-E96 (oficial) | 20,3B (8 activos) | no disponible | Apache 2.0 | transformers/vLLM/SGLang |
| Inkling-2-Mini (sin podar) | mayor que 20,3B (128 expertos) | ~25-30k en 24 GB | Apache 2.0 | MTPLX y oficial |
| Inkling-2-Mini-oQ4e-mtp (mlx-community) | no disponible | no disponible | no disponible | oMLX |

## Limitaciones y advertencias

- La poda introduce degradación medible: KL de 0,092 en código y 0,058 en prosa, con concordancia top-1 de 86,9% y 92,3% respectivamente frente al modelo sin podar.
- El pack no funciona con transformers; para GPU es obligatorio usar el checkpoint oficial `joseveda/Inkling-2-Mini-REAP-E96`.
- Requiere configuración manual delicada (límite de memoria, abort floor, depth); sin ella el contexto disponible se reduce drásticamente o las peticiones largas se rechazan.
- Dos servidores de modelos no caben simultáneamente en 24 GB; hay que detener otros (por ejemplo, Ollama) antes de arrancar.
- El cliente debe configurarse con una ventana de contexto igual o inferior al contexto planificado (~135k) o el servidor rechazará prompts largos.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Soporte de tool calling no confirmado; verificar antes de usarlo en pipelines de agentes.
- El ecosistema está centrado en macOS/Apple Silicon; el soporte en otras plataformas depende del repo base.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E96-MTPLX
- Repo base en formato oficial: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E96
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MTPLX (GitHub): https://github.com/youssofal/mtplx
- Cuantización oMLX de referencia: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
