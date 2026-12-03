# dframes44/Arsenal-edge-4B

## Resumen

Arsenal-edge-4B es un modelo de lenguaje de 4.022 millones de parametros (4B) desarrollado por Ghost Labs y publicado en Hugging Face por el usuario dframes44. Se presenta como un modelo especializado en ciberseguridad de "pila completa", orientado a equipos defensivos (Blue Team/SOC), auditoria de nube e IAM, revision de codigo AppSec, ingenieria inversa y seguridad ofensiva. Su propuesta diferencial es haber sido "abliterado", es decir, con los vectores de rechazo ortogonalizados para eliminar negativas en analisis tecnico de seguridad.

El modelo se construye sobre la familia Qwen3 (segun los tags), lo que lo situa en la estirpe de transformers densos de Alibaba, y se distribuye tanto en safetensors BF16 como en GGUF Q4_K_M (~2,5 GB), pensado para ejecucion local en portatiles, agentes CLI de seguridad y flujos de triaje automatizado. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones habituales de atribucion.

Es relevante ahora porque cubre un nicho concreto: modelos pequenos, ejecutables en hardware de consumo, sin censura tecnica en dominios de seguridad, y con pesos en formato GGUF listos para Ollama o LM Studio. La informacion publica disponible es escasa y la model card es muy breve, por lo que muchos datos tecnicos (contexto, idiomas, datos de entrenamiento, benchmarks) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (según tags) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la referencia a Qwen3 en los tags, por lo que se asume una arquitectura transformer densa con atencion por grupos (GQA) y normalizacion RMSNorm, coherente con la familia Qwen3. El tamano declarado de 4.022 millones de parametros sugiere una variante compacta cercana a los 4B, adecuada para inferencia en GPU de consumo y CPU con cuantizacion.

Respecto al entrenamiento, la unica informacion disponible es que se ha realizado un "entrenamiento equilibrado en 5 pilares" (deteccion Blue Team/SOC, auditoria de nube e IAM, revision de codigo AppSec, ingenieria inversa y seguridad ofensiva) y que se han aplicado tecnicas de "abliteracion" mediante ortogonalizacion de direcciones de rechazo. No se especifican volumen de tokens, composicion del dataset, uso de RLHF/DPO ni detalles del pipeline de alineacion. Tampoco hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y asistencia tecnica en dominios de ciberseguridad.
- Analisis defensivo: deteccion y triaje de alertas SOC, redaccion de reglas de deteccion y playbooks.
- Auditoria de nube e IAM: revision de politicas, identificacion de permisos excesivos y configuraciones inseguras.
- Revision de codigo AppSec: deteccion de patrones vulnerables, explicacion de CWEs y propuestas de remediacion.
- Ingenieria inversa: analisis de binarios, interpretacion de desensamblado y explicacion de tecnicas de reversing a nivel conceptual.
- Seguridad ofensiva: apoyo a pruebas de penetracion, explicacion de tecnicas y desarrollo de PoCs en entornos autorizados.
- Capacidad de "no rechazo" (abliterated) en analisis tecnico sensible, segun declara el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Triaje automatizado en SOC: el modelo puede clasificar alertas, resumir evidencia y proponer siguientes pasos en un flujo de triaje, ejecutandose localmente para no enviar datos sensibles a la nube.
- Agente CLI de seguridad: integrado en herramientas de linea de comandos para explicar hallazgos de escaneos (por ejemplo, salidas de nmap, nuclei o Semgrep) y sugerir remediaciones, gracias a su formato GGUF ligero (~2,5 GB) que cabe en un portatil.
- Revision de codigo en pipelines CI/CD: analisis de diffs y ficheros de configuracion para detectar patrones inseguros antes del merge, con la ventaja de que el modelo puede ejecutarse en runners con GPU modesta.
- Auditoria de politicas IAM en la nube: interpretacion de documentos de politica (AWS IAM, GCP, Azure RBAC) para identificar permisos comodin y rutas de escalado de privilegios.
- Formacion y laboratorios de seguridad: asistente para explicar tecnicas de ataque y defensa en entornos de laboratorio (CTFs, rangos), sin las negativas tipicas de modelos alineados de forma estricta.
- Analisis de malware en sandbox aislado: resumen de comportamiento observado y correlacion con tecnicas MITRE ATT&CK, ejecutandose en una maquina sin conectividad externa.
- Soporte a equipos de respuesta a incidentes: generacion de borradores de informes post-incidente y timelines a partir de notas y logs, manteniendo la confidencialidad al ser local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda GPU con 12-16 GB para comodidad.
- VRAM estimada en Q4_K_M: aproximadamente 2,5-3,5 GB de pesos, por lo que cabe en GPUs de 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 o H100 para despliegues de mayor concurrencia. En Q4 puede ejecutarse en RTX 3050 8 GB o incluso en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M en practicamente cualquier GPU moderna con 6 GB o mas; en BF16 requiere gama media-alta.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF), y text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Arsenal-edge-4B | ~4B | no disponible | Apache 2.0 | Ciberseguridad, abliterated | HF (safetensors + GGUF) |
| Qwen3-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 | Proposito general | HF |
| WhiteRabbitNeo (variantes 7B-13B) | 7B-13B | no disponible | depende de la variante | Ciberseguridad ofensiva/defensiva, sin censura | HF |
| Dolphin (variantes 3B-8B) | 3B-8B | no disponible | Apache 2.0 en varias variantes | Proposito general sin censura | HF |

La comparativa es aproximada: no hay datos publicados de rendimiento para Arsenal-edge-4B que permitan una comparacion cuantitativa con Qwen3-4B, WhiteRabbitNeo o Dolphin. La principal ventaja diferencial de Arsenal-edge-4B es su tamano compacto (4B) combinado con pesos GGUF listos para uso local y licencia Apache 2.0.

## Limitaciones y advertencias

- La model card es extremadamente breve y no documenta dataset, proceso de entrenamiento ni evaluaciones; la trazabilidad es muy limitada.
- El modelo esta "abliterado", lo que elimina barreras de rechazo: puede generar contenido ofensivo o peligroso si se usa fuera de contextos autorizados. Requiere politicas de uso y supervision humana.
- Riesgo de alucinacion en dominios tecnicos: sin benchmarks publicados no hay evidencia de precision en tareas de seguridad; las salidas deben validarse.
- Idiomas soportados no documentados; se desconoce el rendimiento en castellano.
- Longitud de contexto no disponible; no se debe asumir una ventana grande para analisis de logs o codigo extenso.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura en ciberseguridad conlleva riesgos legales y de responsabilidad que deben evaluarse.
- El autor (dframes44) y Ghost Labs no tienen historial publico verificable en la informacion disponible; conviene tratar el modelo con cautela en produccion.
- El numero de descargas (388) y likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dframes44/Arsenal-edge-4B
- Repositorio o blog de Ghost Labs: no disponible
- Paper o informe tecnico: no disponible
- Demo o space: no disponible
