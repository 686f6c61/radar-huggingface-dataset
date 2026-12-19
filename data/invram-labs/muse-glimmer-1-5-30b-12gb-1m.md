# InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M

## Resumen

Muse-Glimmer-1.5-30B-12GB-1M es una distribucion comprimida del modelo denso de 30B parametros de Meta (`meta-models/Muse-Glimmer-1.5-30B` y su variante assistant), publicada por InVRAM Labs. El paquete empaqueta los pesos BF16 originales (55,46 GiB) en un unico fichero `.g8d` de 9,17 GiB, de modo que el modelo completo y una ventana de contexto de 1.048.576 tokens caben en una GPU consumer de 12 GB (RTX 3060, 4070 o 5070) sin offloading a CPU ni SSD.

La innovacion principal es la inclusión de un drafter especulativo DFlash-2 de 5 capas embebido en el mismo fichero, lo que permite decodificacion especulativa sin perdida de calidad y velocidades de 33-46 tokens por segundo en una RTX 3060 a 115 W. El modelo es solo texto: la torre de vision del modelo base de Meta se ha excluido para ajustar el presupuesto de VRAM. Se distribuye bajo una licencia binaria propia de InVRAM (con patente pendiente) para uso local y comercial interno gratuito, con licencia Apache-2.0 aplicable a los pesos base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base) + drafter especulativo DFlash-2 de 5 capas embebido |
| Parametros totales | 30B (modelo denso base) + drafter DFlash-2 (numero de parametros del drafter no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Formato propietario `.g8d` (compresion lossless de pesos BF16 a 9,17 GiB); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles en la model card |
| Licencia | `invram-binary-license` (formato `.g8d` y binario `invram-run`, patente pendiente); pesos base bajo Apache-2.0 |
| Formato de pesos | `.g8d` (fichero autocontenido de InVRAM); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros de Meta (`Muse-Glimmer-1.5-30B`), del que InVRAM Labs conserva el `language_model` y descarta la torre de vision. Sobre esos pesos se acopla un drafter especulativo DFlash-2 de 5 capas que se ejecuta en el mismo dispositivo y verifica las propuestas del modelo principal, de forma que la decodificacion especulativa es lossless (los tokens aceptados coinciden con la distribucion del modelo objetivo).

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La informacion proporcionada tampoco detalla innovaciones de atencion (linear attention, sliding window, etc.) mas alla del empaquetado `.g8d` y la decodificacion especulativa con DFlash-2.

## Capacidades

- Generacion de texto conversacional y de proposito general (chat en ingles verificado en benchmarks).
- Razonamiento matematico: 49/50 en GSM8K-50 (98,0%).
- Generacion de codigo: 36/40 en HumanEval-40 (90,0%).
- Tool calling / function calling con JSON estricto: 20/20 en ToolCall-20, sin bucles.
- Razonamiento sobre contextos largos: 4/4 en NIAH en 16K, 32K, 64K y 128K; ventana nominal de 1M tokens.
- Capacidades de agente multi-paso: la model card menciona integracion con agentes de codigo (Claude Code, Cursor, Codex, Antigravity, Cline) mediante API compatible con OpenAI y Anthropic.
- Multilingue: no disponible (no se documentan idiomas soportados).
- Vision: no soportada (torre de vision excluida deliberadamente).
- Audio: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: el modelo cabe en una RTX 3060 12GB y expone API compatible con OpenAI (`http://127.0.0.1:8088/v1`) y Anthropic, por lo que se puede conectar directamente a Claude Code, Cursor o Cline sin enviar codigo a la nube. Su HumanEval-40 del 90% y el tool calling 20/20 lo hacen adecuado para tareas de edicion y ejecucion de comandos.
- Analisis de repositorios y documentos largos: la ventana de 1M tokens permite cargar un repositorio o un corpus documental completo en una sola pasada sin troceado, algo inviable en GPUs de 12 GB con el modelo BF16 original.
- Atencion al cliente automatizada con contexto extenso: la ventana de 1M tokens y el tool calling estricto permiten mantener conversaciones multi-turno con historial largo e invocar APIs de consulta de pedidos o CRM sin salir del contexto.
- Razonamiento matematico en entornos air-gapped: con 98% en GSM8K-50 y despliegue local sin telemetria (la model card menciona zero-retention), encaja en entornos con requisitos de confidencialidad donde no se puede usar una API externa.
- Generacion aumentada por recuperacion (RAG) de gran escala: el NIAH 4/4 hasta 128K y la ventana de 1M permiten inyectar decenas de documentos recuperados en un unico prompt sin pipeline de re-ranking agresivo.
- Prototipado e investigacion en una sola GPU consumer: investigadores con una RTX 4070 o 5070 pueden evaluar un modelo de 30B con contexto de 1M sin alquilar instancias H100/A100, a coste cero de licencia para uso personal o de investigacion.
- Integracion en pipelines de CI/CD para revision de codigo: el tool calling con JSON estricto y sin bucles facilita invocar el modelo desde scripts que parsean respuestas estructuradas (por ejemplo, veredictos de revision o sugerencias de parche).

## Benchmarks y rendimiento

| Metrica | Meta BF16 (55,46 GiB) | InVRAM 12GB-1M (9,17 GiB con DFlash-2) |
|---|---|---|
| GPU objetivo | 1x 80 GB (H100/A100) | 1x 12 GB (RTX 3060 / 4070 / 5070) |
| Contexto completo 1M (1.048.576 tokens) | OOM en 12 GB | 11,30 GiB asignados / 11,63 GiB usables |
| RTX 3060 12GB (115W P2) Math / Coding | OOM | 45,63 tok/s / 39,04 tok/s |
| RTX 3060 12GB (115W P2) English Chat | OOM | 33,47 tok/s (pico 9,77 GiB) |
| GSM8K-50 | — | 49/50 (98,0%) |
| HumanEval-40 | — | 36/40 (90,0%) |
| ToolCall-20 (JSON estricto) | 20/20 (100%) | 20/20 (100%, sin bucles) |
| MMLU-200 | 84,5% | 75,0% |
| NIAH (16K / 32K / 64K / 128K) | — | 4/4 (100%) |
| WT2-8K Perplexity | 8,30 | 10,18 |

Los datos proceden de la model card del autor y estan verificados sobre una NVIDIA RTX 3060 12GB segun la misma. Se observa una caida de 9,5 puntos en MMLU-200 y un aumento de perplejidad de 8,30 a 10,18 respecto al BF16 de Meta; el resto de metricas reportadas (GSM8K, HumanEval, ToolCall, NIAH) no tienen valor BF16 de comparacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,17 GiB de pesos en GPU; 11,30 GiB asignados con contexto completo de 1M tokens; pico de 9,77 GiB en chat en ingles segun la model card.
- GPU recomendadas: RTX 3060 12GB, RTX 4070 y RTX 5070 (12 GB o mas). El modelo BF16 original requiere 1x 80 GB (H100/A100).
- Cabe en GPU consumer: si, en cualquier GPU con 12 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente `invram-run >= 0.2.9` (servidor compatible con OpenAI en `/v1` y compatible con Anthropic). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,63 tok/s en matematicas (media de 5,89 tokens por paso), 39,04 tok/s en codigo (5,05 tokens por paso) y 33,47 tok/s en chat en ingles (4,46 tokens por paso), medidos en RTX 3060 12GB a 115 W en modo P2. No se publican latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM minima | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-12GB-1M (este) | 30B denso + drafter DFlash-2 | 1M | 12 GB | invram-binary-license (pesos base Apache-2.0) | `.g8d` |
| Muse-Glimmer-1.5-30B BF16 (Meta) | 30B denso | no disponible | 80 GB | Apache-2.0 | no disponible |
| Otras alternativas de 30B en 12 GB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de terceros; la unica comparacion documentada es con el propio modelo base de Meta en BF16.

## Limitaciones y advertencias

- Solo texto: la torre de vision del modelo base se ha eliminado, por lo que no admite imagenes ni documentos escaneados.
- Degradacion medible frente al BF16: MMLU-200 baja de 84,5% a 75,0% y la perplejidad WT2-8K sube de 8,30 a 10,18; conviene validar en la tarea concreta antes de sustituir al modelo original.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; como cualquier LLM de 30B, puede generar contenido plausible pero incorrecto, especialmente en contextos muy largos.
- Idiomas: no se documenta la lista de idiomas soportados; los benchmarks reportados son en ingles, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: el formato `.g8d` y el binario `invram-run` estan bajo una licencia binaria propia con patente pendiente y sin concesion de patentes Apache-2.0 o MIT. El uso es gratuito para uso personal, investigacion y uso comercial interno en una sola GPU; el uso comercial en produccion o empresarial requiere contacto con InVRAM (`Crusher Pro`).
- Dependencia de herramienta propietaria: solo se puede ejecutar con `invram-run`, lo que limita la portabilidad a entornos que no puedan instalar el binario (por ejemplo, plataformas gestionadas o air-gapped con politicas de software restrictivas).
- Sin soporte de ecosistema estandar: no hay pesos en safetensors ni GGUF, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Sin datos de entrenamiento ni de sesgos: la model card no documenta composicion del dataset, sesgos conocidos ni evaluaciones de seguridad.
- Repositorio recien creado (19 de diciembre de 2026) con 0 descargas y 0 likes; no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M
- Sitio de InVRAM Labs: https://invram.ai
- Contacto empresarial: enterprise@invram.ai
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card)
- Variante assistant del modelo base: `meta-models/Muse-Glimmer-1.5-30B-assistant` (referenciada en la model card)
- Ficheros de licencia en el repo: `LICENSE`, `APACHE-2.0-UPSTREAM-LICENSE.txt`, `AGENTS.md`, `SHA256SUMS`
