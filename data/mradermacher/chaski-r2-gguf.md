# mradermacher/chaski-r2-GGUF

## Resumen

chaski-r2-GGUF es la distribucion en formato GGUF del modelo SZLHOLDINGS/chaski-r2, un ajuste fino (LoRA + SFT) sobre Qwen/Qwen3.5-0.8B. La cuantizacion la realiza mradermacher, un conocido generador de versiones GGUF de la comunidad, y esta pensada para ejecutar el modelo en llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) sin necesidad de GPU de datacenter.

El modelo original parte de una base de aproximadamente 752 millones de parametros (752.393.024 segun los pesos safetensors), lo que lo situa en la categoria de modelos pequenos orientados a despliegue local y bajo coste. El ajuste se ha realizado con tecnicas de SFT y LoRA (con TRL y Unsloth) sobre el dataset SZLHOLDINGS/verticals-sft-v1, y la model card lo etiqueta explicitamente como "proposal-only" y "research-only".

La relevancia de esta ficha esta en que permite evaluar rapidamente un modelo pequeno, con licencia Apache 2.0 y disponible en cuantizaciones desde Q2_K (0,5 GB) hasta f16 (1,6 GB), lo que lo hace accesible en hardware de consumo. No obstante, la informacion publica sobre arquitectura detallada, contexto y rendimiento es muy limitada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen/Qwen3.5-0.8B mediante LoRA y SFT. Las etiquetas del repositorio indican el uso de transformers, TRL y Unsloth, lo que sugiere un pipeline de entrenamiento supervisado sobre el dataset SZLHOLDINGS/verticals-sft-v1. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO posteriores.

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Qwen3.5, aunque la model card no detalla innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento. Tampoco se documenta la longitud de contexto nativa ni la estrategia de tokenizacion. La informacion disponible es insuficiente para describir con rigor el proceso de entrenamiento mas alla de la combinacion LoRA + SFT.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Ajuste supervisado orientado a dominios verticales (dataset verticals-sft-v1), aunque no se detallan las verticales concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Al ser un modelo de menos de 1.000 millones de parametros, su rendimiento en tareas complejas de razonamiento o codigo sera previsiblemente limitado, aunque no hay datos publicados que lo confirmen.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizaciones de 0,5-0,9 GB, el modelo puede ejecutarse en portatiles con CPU o GPU integrada para validar flujos de chat antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion en dominios verticales: el ajuste SFT sobre verticals-sft-v1 sugiere utilidad en tareas acotadas de un sector concreto, aunque las verticales no se documentan.
- Experimentacion academica con tecnicas LoRA y SFT: el repositorio sirve como ejemplo reproducible de cuantizacion GGUF de un adaptador sobre Qwen3.5-0.8B.
- Despliegue en entornos con restricciones de memoria: cabe en dispositivos de 2-4 GB de RAM, lo que permite integraciones en Raspberry Pi o contenedores ligeros.
- Generacion de texto de bajo coste en pipelines por lotes: el tamano reducido permite alto throughput en CPU para tareas de resumen o reescritura simple.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 12 variantes (Q2_K a f16) permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.
- Base para fine-tuning adicional: al ser Apache 2.0 y de pequeno tamano, puede servir como punto de partida para ajustes especificos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5-0,6 GB con Q2_K-Q4_K_M; 0,7 GB con Q5-Q6; 0,9 GB con Q8_0; 1,6 GB con f16.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en todas las GPU dedicadas modernas e incluso en graficas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chaski-r2-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | Ajuste SFT sobre Qwen3.5-0.8B, solo ingles |
| Qwen3.5-0.8B (base) | ~800 M | no disponible | no disponible | safetensors | Modelo base sin ajuste; referencia directa |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (segun su model card publica) | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con contexto documentado |
| Llama 3.2 1B | 1.240 M | 128.000 tokens (segun su model card publica) | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto y ecosistema, licencia mas restrictiva |

La comparativa se limita a parametros y licencia porque no hay benchmarks publicados de chaski-r2 que permitan contrastar calidad. Los datos de contexto de los modelos alternativos provienen de sus model cards publicas y pueden variar.

## Limitaciones y advertencias

- La model card etiqueta el modelo como "proposal-only" y "research-only", lo que sugiere que no esta pensado para uso en produccion sin validacion adicional.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinacion elevado por el tamano reducido (menos de 1.000 millones de parametros) y la falta de benchmarks que cuantifiquen su fiabilidad.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos eticos.
- Aunque la licencia es Apache 2.0, las etiquetas "proposal-only" y "research-only" de la model card deben revisarse antes de un uso comercial, ya que podrian reflejar restricciones del autor original.
- El modelo base Qwen3.5-0.8B no esta descrito en detalle en la informacion disponible; conviene consultar su model card para conocer limitaciones heredadas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/chaski-r2-GGUF
- Modelo base del ajuste: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de SFT: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#chaski-r2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
