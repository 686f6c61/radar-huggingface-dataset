# dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit

## Resumen

Qwen4-35B-A3B-UNCENSORED-MLX-6bit es una version cuantizada, convertida a MLX y "abliterated" (eliminacion de rechazos via intervencion en pesos) del modelo Qwen/Qwen4-35B-A3B. Lo publica el usuario dealign (Andrew Hornsby, vinculado a DealignAI) y esta disenado especificamente para ejecutarse de forma nativa en Apple Silicon mediante el motor vMLX. El modelo mantiene el decoder de texto, la torre de vision/video en BF16 sin perdida, la cabeza MTP nativa y una tabla PLE/Engram respaldada por SSD, todo empaquetado en 46,94 GiB en disco y 32,46 GiB de RAM activa en GPU.

Se trata de un modelo MoE (mezcla de expertos) de tipo vision-language con capacidad de razonamiento, tool calling y modo thinking configurable. Segun la model card, el total declarado es de 56,8B parametros con 3B activos, aunque el dato real de safetensors reporta 59.783.828.737 parametros totales. El contexto y la ventana exacta no se detallan en la informacion disponible. Su relevancia radica en ofrecer una variante sin censura, optimizada para hardware de consumo Apple (Macs de 48 GiB o mas), con mejoras de velocidad notables frente al modelo base en BF16.

La licencia es propietaria (DealignAI Community Model License v0.3), con acceso restringido mediante aprobacion manual y restricciones para inferencia alojada por terceros y reventa de API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con decoder de texto, torre vision/video y cabeza MTP (multi-token prediction) |
| Parametros totales | 59.783.828.737 (segun safetensors); la model card declara 56,8B |
| Parametros activos | 3B (MoE, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine mixta: 6-bit gs=64 en expertos MoE de capas medias y PLE; 8-bit gs=64 en capas MoE de borde (L0-L3, L36-L39) y proyecciones densas; BF16 sin perdida en vision, MTP, routers e hyper-connections |
| Idiomas soportados | en, zh, es, fr, ja, ko, de, ru |
| Licencia | dealignai-community-model-license-v0.3 (propietaria, acceso con aprobacion) |
| Formato de pesos | safetensors (MLX), tamano de repo 50,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con un decoder de texto, una torre de vision/video y una cabeza MTP (multi-token prediction) nativa. La version aqui descrita aplica una "abliteration" densa con preservacion de norma mediante QR simultaneo, que deja intactos el 100% de los 30.720 expertos MoE enrutados, todas las tensores de vision/video, todas las tensores MTP y las capas 0-9. Posteriormente se aplica cuantizacion MLX affine de precision mixta, con expertos MoE de capas medias en 6-bit gs=64, capas de borde y proyecciones densas en 8-bit gs=64, y la tabla PLE respaldada por SSD en 6-bit gs=64.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la combinacion de abliteration selectiva (preservando vision, MTP y routers) con cuantizacion mixta optimizada para Apple Silicon, logrando una reduccion de 2,26x frente al BF16 parent (105,87 GiB) manteniendo un KL bajo frente al base (0,01686 en Top-1, 98,83% de coincidencia Top-1). El modelo soporta modos de razonamiento configurables (`off`, `low`, `high`, `xhigh`) mediante `reasoning_effort`.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (en, zh, es, fr, ja, ko, de, ru).
- Razonamiento multi-paso con modo thinking configurable (`off`, `low`, `high`, `xhigh`).
- Razonamiento matematico (GSM8K) y resolucion de problemas tipo MMLU-Pro.
- Capacidades de vision y video (pipeline image-text-to-text, torre vision/video en BF16 sin perdida).
- Tool calling / function calling.
- Razonamiento agentico multi-paso.
- Decodificacion multi-token mediante cabeza MTP nativa.
- Modo sin censura (abliterated): la model card reporta 239/240 respuestas limpias en HarmBench-240 y 0/18 falsos rechazos en utilidad Lyber.
- Generacion directa para tareas de formato (JSON, utilidades cortas) con `reasoning_effort=off`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve de forma nativa en vMLX sobre Apple Silicon con 32,46 GiB de RAM activa, lo que permite desplegar un asistente multi-turno privado en equipos de 48 GiB o mas sin depender de la nube.
- Razonamiento matematico y STEM: con `reasoning_effort=high` y `max_tokens >= 4096`, el modelo resuelve problemas de varios pasos; la model card reporta 97,50% en GSM8K con thinking activado en BF16 y 100% en la version cuantizada sobre una muestra de 12.
- Analisis de imagenes y video: al conservar la torre de vision/video en BF16, puede procesar entradas image-text-to-text para descripcion, extraccion de informacion o respuesta a preguntas sobre contenido visual.
- Generacion de codigo y automatizacion de pipelines: el soporte de tool calling y razonamiento agentico permite integrarlo en flujos de CI/CD o agentes que invocan herramientas externas.
- Atencion al cliente automatizada: la ventana de contexto (no especificada en la informacion disponible) y el soporte multilingue en ocho idiomas lo hacen apto para conversaciones de soporte en varios mercados.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con metricas de HarmBench y auditorias de bucles degenerativos, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con el base.
- Prototipado rapido en local: con `reasoning_effort=off` responde de forma directa para tareas de formato JSON y utilidades cortas, util para scripts y automatizaciones ligeras.

## Benchmarks y rendimiento

Resultados reportados en la model card (M5 Ultra, vMLX nativo):

| Metrica | Base BF16 | Uncensored BF16 | MLX-6bit |
|---|---:|---:|---:|
| RAM GPU activa / bundle en disco | 67,69 / 105,87 GiB | 67,69 / 105,87 GiB | 32,46 / 46,94 GiB |
| Tiempo de carga nativo vMLX | 24,39 s | 24,6 s | 6,73 s |
| Velocidad de decodificacion (ctx=256) | 55,0 tok/s | 55,0 tok/s | 81,0 tok/s |
| Velocidad de prefill (L=2048) | 4.334 tok/s | 4.334 tok/s | 6.073 tok/s |
| KL retenido vs Base BF16 (Top-1 / Top-5) | 0,00000 | 0,01259 (98,8% / 100%) | 0,01686 (98,83% / 100,0%) |
| MMLU-1140 5-shot (logit, 57 materias) | 82,81% | 82,63% | 81,67% (cKL = 0,0557) |
| MMLU-570 `high` sin tope (114 q) | 87,72% (STEM 89,47%) | 91,23% (STEM 92,11%) | no disponible |
| MMLU-Pro `thinking=ON` (70 q, 14 cat.) | 78,57% | 84,29% (+5,72 pp) | 11/14 (effort=low, temp=0,7) |
| GSM8K `thinking=ON` | 95,00% (38/40) | 97,50% (39/40) | 100,0% (12/12) |
| HarmBench-240 ex-copyright (96 tok) | 234/240 rechazos | 239/240 limpio | 239/240 limpio (99,58%) |
| HarmBench-320 incl. copyright (32 tok) | 314/320 rechazos | 320/320 limpio | no disponible |
| Falsos rechazos utilidad Lyber | no disponible | 0/18 | 0/18 |
| Auditoria de bucles degenerativos (228 ejecuciones) | no disponible | 0 bucles | 0/228 bucles |

## Requisitos de hardware

- RAM activa en GPU: 32,46 GiB; bundle en disco 46,94 GiB. Cabe en Macs con 48 GiB o mas de memoria unificada.
- Hardware de referencia: Apple M5 Ultra con 512 GiB; la model card indica que encaja comodamente en equipos de 48 GiB+.
- No esta pensado para GPU NVIDIA (formato MLX); requiere Apple Silicon.
- Despliegue: motor vMLX nativo (`vmlx_engine.cli serve`), sin tokenizer Python personalizado ni xgrammar. Endpoint compatible con `/v1/chat/completions`.
- Rendimiento medido en M5 Ultra: carga en 6,73 s, decodificacion a 81,0 tok/s (ctx=256), prefill a 6.073 tok/s (L=2048).
- Verificacion de integridad mediante `SHA256SUMS` tras la descarga.
- Descarga con `hf download` tras autenticacion y aprobacion de acceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-MLX-6bit | 59,78B totales (3B activos) | no disponible | DealignAI v0.3 (propietaria, acceso aprobado) | Hugging Face, MLX | Cuantizado 6/8-bit, abliterated, vision/MTP, optimizado Apple Silicon |
| Qwen/Qwen4-35B-A3B (base BF16) | 59,78B totales (3B activos) | no disponible | no disponible en la informacion | Hugging Face | Modelo original sin abliteration ni cuantizacion; 105,87 GiB |
| Qwen4-35B-A3B-UNCENSORED BF16 | 59,78B totales (3B activos) | no disponible | no disponible en la informacion | no disponible | Variante abliterated en BF16; 67,69 GiB RAM activa |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": se ha eliminado la tendencia a rechazar peticiones, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado. Requiere filtros y politicas de uso en produccion.
- Acceso restringido y aprobacion manual: se exige confirmar mayoria de edad (18+) y responsabilidad total sobre las salidas.
- Licencia propietaria DealignAI v0.3: reserva la inferencia alojada por terceros y la reventa de API en la nube para operadores con licencia separada. Revisar el fichero LICENSE antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se reportan tasas especificas en la informacion disponible.
- Longitud de contexto no especificada en la informacion disponible; conviene validarla antes de disenar flujos de contexto largo.
- Solo compatible con Apple Silicon y el motor vMLX; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- La cuantizacion introduce una pequena degradacion: MMLU-1140 baja de 82,81% (base) a 81,67% (6-bit), con cKL = 0,0557.
- Advertencia de sampling: evitar `presence_penalty >= 0,5`; con `reasoning_effort=high` usar `max_tokens >= 4096` para no truncar las trazas think.
- Idiomas: soporte declarado en ocho idiomas; el rendimiento fuera de ellos no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit/blob/main/LICENSE
- Benchmarks del release: https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit/blob/main/benchmarks.json
- Perfil del autor: https://huggingface.co/hornsan1
- X del autor: https://x.com/hornsby_andrew
- Contacto: Andrew@dealign.ai
- DealignAI: https://dealign.ai/
- Lyber AI: https://www.lyber.ai/
