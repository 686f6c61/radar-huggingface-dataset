# FINAL-Bench/POCKET-35B-GGUF

## Resumen

POCKET-35B-GGUF es la distribucion cuantizada en formato GGUF de Darwin-36B-Opus, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por FINAL-Bench (VIDRAFT). El artefacto contiene los 34.660.610.688 parametros completos del modelo base en un unico fichero GGUF, con aproximadamente 3.000 millones de parametros activos por token, y esta pensado para ejecutarse en PC sin GPU mediante llama.cpp, incluyendo una ruta de ejecucion exclusivamente en CPU.

El modelo se presenta como una alternativa de IA local para equipos de sobremesa y portatiles, con builds que van desde Q2_K (unos 13 GB) hasta cuantizaciones superiores, y se comercializa con la etiqueta "on-device" y referencias a moviles (iPhone, Android) en sus tags, aunque la model card centra el uso en PC. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el repositorio ocupa 59,1 GB en total al alojar multiples variantes de cuantizacion.

La relevancia actual del modelo radica en su propuesta de ejecutar un MoE de 35B parametros en hardware de consumo sin GPU dedicada, apoyandose en la dispersion del MoE para mantener un coste computacional por token bajo (unos 3B activos) y en la cuantizacion agresiva para reducir el footprint de memoria. La model card incluye referencias a la familia Darwin y a resultados de SuperCLUE de noviembre de 2026 para el modelo insignia de la familia (Darwin-180B-RSI-R3), no para este artefacto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer; tag qwen3_5_moe |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K (recomendada, ~13 GB), Q4_K_M (21,2 GB), Q6_K (22,43 GB en la variante POCKET-27B; para este modelo no se detalla), otras builds en el repo |
| Idiomas soportados | No disponible (la model card menciona "Korean-tuned", es decir, ajustado para coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base Darwin-36B-Opus esta en safetensors |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de 34,66B parametros totales con aproximadamente 3B parametros activos por token, construido sobre una base etiquetada como qwen3_5_moe, lo que sugiere una arquitectura derivada de la familia Qwen3.5 MoE. La model card indica que Darwin-180B-RSI (modelo insignia de la misma familia) heredo sus capas de expertos de Qwen3.8-Flash-Next y reconstruyo solo las capas de atencion y de expertos compartidos mediante un proceso de auto-mejora recursiva; no se especifica si Darwin-36B-Opus siguio exactamente el mismo procedimiento.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card menciona el tag "reasoning", lo que apunta a un ajuste orientado a razonamiento, y el tag "vidraft" como marca del desarrollador. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal para este artefacto.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de multiples pasos (tag reasoning).
- Ejecucion local en CPU mediante llama.cpp, sin necesidad de GPU.
- Despliegue en dispositivos de borde (tags on-device, edge, mobile, iphone, android), aunque la model card orienta el uso a PC.
- Ajuste para coreano ("Korean-tuned"), segun la descripcion de la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Asistente conversacional local en PC sin GPU: el modelo puede ejecutarse en llama.cpp con la build Q2_K (~13 GB) en equipos con RAM suficiente, lo que permite desplegar un asistente privado sin depender de servicios en la nube.
- Procesamiento de texto en entornos air-gapped: al ser un artefacto GGUF autonomo y con licencia Apache 2.0, puede instalarse en maquinas sin conexion a internet para tareas de redaccion, resumen o clasificacion.
- Prototipado de aplicaciones de razonamiento en hardware de consumo: los ~3B parametros activos por token reducen el coste computacional por token frente a un modelo denso de 35B, lo que facilita iterar en portatiles.
- Atencion al cliente en coreano: el ajuste "Korean-tuned" lo hace adecuado para conversaciones multi-turno en ese idioma, aunque la longitud de contexto no esta documentada.
- Educacion y experimentacion: investigadores pueden estudiar el comportamiento de un MoE cuantizado en CPU y comparar builds Q2_K frente a cuantizaciones mayores en terminos de calidad y velocidad.
- Despliegue en entornos con restricciones de GPU: la ruta CPU-only permite usar el modelo en servidores sin aceleradores, integrandolo en pipelines de generacion de texto por lotes.
- Desarrollo de agentes locales: el tag reasoning sugiere uso en tareas de planificacion, aunque la ausencia de documentacion sobre tool calling limita su integracion en flujos con herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para POCKET-35B-GGUF en la informacion disponible. La model card incluye puntuaciones de SuperCLUE de noviembre de 2026 para Darwin-180B-RSI-R3 (73,68 en razonamiento matematico y cientifico, primer modelo de pesos abiertos), pero no para este artefacto ni para su modelo base Darwin-36B-Opus.

## Requisitos de hardware

- VRAM estimada: no aplica para la ruta CPU-only; para ejecucion en GPU, el footprint depende de la cuantizacion (Q2_K ~13 GB, Q4_K_M ~21,2 GB).
- RAM recomendada: al menos el tamano del fichero GGUF mas overhead; la build Q2_K (~13 GB) requiere aproximadamente 16 GB de RAM del sistema.
- GPU recomendadas: no especificadas en la informacion; con Q4_K_M (21,2 GB) cabria en GPUs de 24 GB como RTX 4090 o A100 40 GB, aunque no se documenta soporte oficial de offload a GPU.
- Cabe en GPU de consumo: si, en el caso de Q2_K en GPUs de 16 GB o superiores; Q4_K_M requiere 24 GB.
- Opciones de despliegue: llama.cpp (libreria oficial del artefacto), con compatibilidad declarada con endpoints; Ollama, vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| POCKET-35B-GGUF | 34,66B (MoE) | ~3B | No disponible | Apache 2.0 | GGUF |
| POCKET-27B-GGUF | 27B (Qwen3.8-27B) | No disponible | No disponible | No disponible | GGUF Q6_K (22,43 GB) |
| POCKET-27B-Pi-GGUF | 27B | No disponible | No disponible | No disponible | GGUF (16,5 GB) |
| POCKET-Darwin-180B-GGUF | 180B | No disponible | No disponible | No disponible | GGUF |

La comparativa se limita a otros artefactos de la misma familia POCKET, ya que la informacion proporcionada no incluye modelos externos comparables. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- El ajuste esta orientado al coreano ("Korean-tuned"); el rendimiento en castellano u otros idiomas no esta verificado.
- La cuantizacion Q2_K, recomendada por el autor, es agresiva y puede degradar la calidad respecto al modelo base en safetensors.
- No se documentan sesgos conocidos, pero al ser un modelo derivado de Qwen3.5 MoE y ajustado para un idioma concreto, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- La model card incluye abundante material promocional (resultados de SuperCLUE del modelo insignia, avisos de nuevos lanzamientos) que no constituye evidencia de rendimiento para este artefacto.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las obligaciones de atribucion y las condiciones del modelo base Darwin-36B-Opus.
- No hay informacion sobre soporte de tool calling, lo que limita su uso en pipelines de agentes con herramientas externas.
- El tag "on-device" y las referencias a iPhone y Android no se corresponden con la recomendacion de la model card de ejecutar en PC con RAM suficiente; el uso en moviles no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Ficheros descargables: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF/tree/main
- Guia de instalacion: https://vidraft.net/p/pocket.html?model=pocket_35b
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-Darwin-180B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- POCKET-27B: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- POCKET-27B-Pi: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-Darwin-35B-ZTC-ColdWeight-GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Darwin-180B-RSI-R3: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Leaderboard SuperCLUE: https://www.superclueai.com/homepage
