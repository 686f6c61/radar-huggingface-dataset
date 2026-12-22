# ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF

## Resumen

Bitig-Bilge-9B-Instruct-Tools-GGUF es la distribucion en formato GGUF (v1.2) del modelo Bitig-Bilge-9B-Instruct-Tools, un ajuste fino de Bilge-9B desarrollado por TÜBİTAK BİLGEM y adaptado por el usuario ardacik para llamada a herramientas (tool calling), conversacion en turco, modo de razonamiento opcional y lenguas turquicas historicas (chagatai, otomano y turco antiguo). El modelo base tiene 9.031.693.312 parametros y esta pensado para ejecutarse localmente con llama.cpp y LM Studio.

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para produccion (Q8_0 y Q5_K_M) de un modelo afinado especificamente para function calling en turco, un nicho poco cubierto por los modelos generalistas. El autor advierte explicitamente de que no es una version oficial de TÜBİTAK BİLGEM ni esta aprobada por ellos, y de que no guarda relacion con el proyecto `turkish-sa-asr/bitig`.

La ventana de contexto efectiva es de aproximadamente 8K tokens y el autor desaconseja extenderla con YaRN. La licencia es `bilge-community-1.0`, una licencia comunitaria propia con enlaces a LICENSE, NOTICE y TRADEMARK.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~8K tokens efectivos; no se recomienda extension con YaRN |
| Tipos de cuantizacion | Q8_0 (~9.6 GB) y Q5_K_M (~6.8 GB); embeddings y capa de salida en Q8_0 en ambos casos; no se publican cuantizaciones por debajo de Q5_K_M |
| Idiomas soportados | tr (turco), en (ingles); ademas chagatai, otomano y turco antiguo segun la model card |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 16.4 GB |
| Modelo base | ardacik/Bitig-Bilge-9B-Instruct-Tools (relacion: quantized) |
| Pre-tokenizer requerido | `bilge` (llama.cpp #34408, 2026-12-11 o posterior) |
| Runtime minimo LM Studio | llama.cpp runtime 2.87.0 o superior |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card remite a la tarjeta del modelo principal `ardacik/Bitig-Bilge-9B-Instruct-Tools` para obtener detalles sobre evaluacion, limitaciones y licencias de los datos de entrenamiento.

Lo que si se documenta es el proceso de cuantizacion: se publican dos variantes GGUF (Q8_0 y Q5_K_M) y se mantienen los embeddings de tokens y la capa de salida en Q8_0 en ambos ficheros. El autor indica que no se publicaron cuantizaciones por debajo de Q5_K_M por riesgo de perdida de calidad, aunque no se aportan mediciones concretas para respaldar esa decision. El modelo requiere un pre-tokenizer especifico (`bilge`) anadido a llama.cpp en diciembre de 2026, lo que implica que versiones anteriores del runtime no pueden cargarlo correctamente.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Llamada a herramientas y function calling, activado mediante la plantilla de chat embebida en el GGUF y el flag `--jinja` en llama-server.
- Modo de razonamiento opcional (etiquetas think), que puede desactivarse por peticion con `"chat_template_kwargs": {"enable_thinking": false}`; llama-server puede enviarlo activado por defecto.
- Soporte de lenguas turquicas historicas: chagatai, otomano y turco antiguo.
- Capacidad de conversacion multi-turno dentro de la ventana efectiva de ~8K tokens.
- No se documentan capacidades de vision, audio, agentes multi-paso ni razonamiento matematico avanzado en la informacion proporcionada.

## Casos de uso

- Asistentes de atencion al cliente en turco con integracion de herramientas: el modelo puede invocar funciones (consultas a bases de datos, gestion de pedidos, comprobacion de estado) mediante function calling nativo, con la ventaja de que la plantilla de chat ya esta embebida en el GGUF y solo requiere `--jinja` en llama-server.
- Automatizacion de flujos internos con llama.cpp en servidores sin GPU dedicada: la cuantizacion Q5_K_M (~6.8 GB) permite ejecutar el modelo en CPU o en GPU de gama media, integrándolo en pipelines que necesiten llamadas a APIs internas.
- Procesamiento de documentacion historica en turco otomano o chagatai: el modelo declara soporte para estas variantes, lo que lo hace util para transcripcion asistida, resumen o traduccion de textos historicos dentro de la ventana de ~8K tokens.
- Prototipado rapido de agentes con tool calling en LM Studio: con el runtime 2.87.0 o superior, un desarrollador puede cargar el GGUF y probar esquemas de herramientas sin infraestructura adicional.
- Chatbot embebido en aplicaciones de escritorio o movil con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles en turco.
- Evaluacion comparativa de modelos turcos en entornos de investigacion: el par Q8_0/Q5_K_M permite medir el impacto de la cuantizacion en tareas de function calling y generacion en turco sin depender de pesos bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9.6 GB para Q8_0 y 6.8 GB para Q5_K_M, segun el tamano de los ficheros publicados; hay que anadir el overhead de la cache KV para el contexto de ~8K tokens.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, Q5_K_M encaja en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y Q8_0 requiere 10-12 GB (RTX 3080, RTX 4070 Ti, RTX 4080). Para servidores, A100 o H100 permiten ejecutar Q8_0 con margen amplio.
- Ejecucion en CPU: viable con Q5_K_M (~6.8 GB) en equipos con 16 GB o mas de RAM, aunque la latencia sera mayor.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), LM Studio (runtime llama.cpp 2.87.0 o superior). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoria (9B, orientado a tool calling en turco) con otros ajustes finos de modelos de 9B, pero no se aportan cifras de rendimiento, contexto ni licencia de esos alternativas en el material disponible.

## Limitaciones y advertencias

- El modelo no es una version oficial de TÜBİTAK BİLGEM ni esta aprobado por ellos; es un ajuste fino comunitario derivado de Bilge-9B.
- No guarda relacion con el proyecto `turkish-sa-asr/bitig`.
- La ventana de contexto efectiva es de ~8K tokens; con entradas mas largas el modelo empieza a perder informacion, y el autor desaconseja explicitamente extenderla con YaRN.
- Requiere llama.cpp con el pre-tokenizer `bilge` (#34408 o posterior) o LM Studio con runtime llama.cpp 2.87.0 o superior; versiones anteriores no cargan el modelo.
- El modo de razonamiento puede venir activado por defecto en llama-server; es necesario desactivarlo explicitamente por peticion si no se desea.
- El repeat penalty debe mantenerse en 1.0 (desactivado): el autor advierte de que penaliza la repeticion de numeros de la pregunta y rompe calculos sencillos. En LM Studio puede venir activado por defecto.
- La licencia `bilge-community-1.0` es una licencia comunitaria propia; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- No se han publicado mediciones de calidad para cuantizaciones por debajo de Q5_K_M, y el autor no las publica por riesgo de perdida de calidad.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF
- Modelo base (bf16): https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools
- Demo en navegador: https://huggingface.co/spaces/ardacik/Bitig-Bilge-9B-Instruct-Tools
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo Bilge-9B-base: BILGEM-AI/Bilge-9B-base (referenciado en la model card)
- Pull request de llama.cpp con pre-tokenizer `bilge`: #34408 (2026-12-11)
