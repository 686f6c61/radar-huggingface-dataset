# lieberlee/annotune-qwen3.5-4b-gguf

## Resumen

annotune-qwen3.5-4b-gguf es un ajuste fino (LoRA) del modelo Qwen/Qwen3.5-4B, publicado por el usuario lieberlee, especializado en una tarea muy concreta: la anotación de tipos celulares a nivel de clúster en datos de scRNA-seq (transcriptómica de célula única). Dado un conjunto de evidencias agregadas por clúster, el modelo emite una etiqueta de tipo celular o, alternativamente, se abstiene o escala cuando la evidencia es insuficiente. No es un modelo de propósito general ni un evaluador: la model card lo describe explícitamente como un asistente que acompaña a comprobaciones basadas en reglas.

El modelo base es un transformer denso de aproximadamente 4.326 millones de parámetros (4,3B), del que hereda la licencia Apache-2.0. La distribución se ofrece en formato GGUF cuantizado Q6_K listo para ejecutar con llama.cpp, además de los adaptadores LoRA en formato PEFT (safetensors) y en GGUF LoRA (f16). El repositorio ocupa 19,2 GB en total, aunque el fichero principal Q6_K pesa unos 3,56 GB.

Su relevancia es de nicho pero clara: automatiza parcialmente una fase tediosa del análisis bioinformático (la asignación manual de tipos celulares) con una métrica de cobertura explícita y una tasa de abstención medible, lo que permite integrarlo en flujos con revisión humana en lugar de sustituirlos. La model card reporta un 75,9 % de acierto exacto en un conjunto de test congelado de 999 filas, frente a un 62,7 % de la línea base basada en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (base Qwen3.5-4B), ajuste fino LoRA |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuración de uso recomendada (`-c 4096`) |
| Tipos de cuantizacion | Q6_K (fichero principal); LoRA en f16; KV-cache opcional q8_0 |
| Idiomas soportados | no disponibles (la tarea es de etiquetado técnico; la model card no detalla idiomas) |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | GGUF (merged Q6_K y LoRA GGUF f16) y safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de unos 4,3 mil millones de parámetros, y se especializa mediante un ajuste fino con LoRA (adaptador SFT de la versión v10.1). El adaptador PEFT ocupa 169,9 MB en safetensors y su versión LoRA GGUF f16 pesa 84,95 MB, lo que confirma que se trata de un ajuste de bajo rango sobre los pesos del modelo base, no de un reentrenamiento completo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica principal no está en la arquitectura, sino en el diseño de la tarea: el modelo está entrenado para producir tres comportamientos distintos (nombrar un tipo celular, abstenerse o escalar) y se evalúa con métricas específicas de cobertura y de recall de abstención. El uso recomendado desactiva el modo de razonamiento (`--reasoning off`) y emplea la plantilla de chat vía `--jinja`, lo que indica que el modelo base incorpora etiquetas think que aquí se desactivan deliberadamente para reducir latencia y evitar cadenas de razonamiento innecesarias en una tarea de clasificación.

## Capacidades

- Anotación de tipos celulares a nivel de clúster en scRNA-seq a partir de evidencia agregada.
- Abstención controlada: devuelve una salida de abstención cuando la evidencia es insuficiente, en lugar de forzar una etiqueta.
- Escalado: puede derivar casos ambiguos a revisión, comportamiento evaluado mediante la métrica de recall de abstención.
- Salida estructurada y validable: la métrica "Invalid" (0 en el test reportado) sugiere que el modelo produce etiquetas conformes al formato esperado.
- Conversacional: la model card lo etiqueta como conversational y se sirve mediante `llama-server` con plantilla de chat.
- Solo texto: no tiene capacidades de visión.
- No se documentan tool calling, function calling, soporte de agentes multi-paso ni capacidades multilingües explícitas.

## Casos de uso

- Anotación asistida de clústeres en pipelines de scRNA-seq: tras el clustering y el cálculo de marcadores por clúster, el modelo recibe la evidencia agregada y propone una etiqueta de tipo celular, reduciendo el trabajo manual del analista.
- Triaje con revisión humana: gracias a su capacidad de abstención (recall de abstención del 58,6 % en el test), los clústeres ambiguos se derivan automáticamente a revisión experta en lugar de recibir una etiqueta dudosa.
- Preetiquetado en estudios de gran volumen: en experimentos con decenas de clústeres, el modelo genera una primera pasada de anotaciones que el biólogo valida y corrige, acelerando la curación.
- Control de calidad frente a reglas: al compararse con una línea base de reglas (62,7 % de acierto exacto), puede usarse como segunda opinión que señala discrepancias entre la regla y la propuesta del modelo.
- Despliegue local en estaciones de análisis: el fichero Q6_K de 3,56 GB se ejecuta con llama.cpp en un servidor `llama-server` con contexto de 4096 tokens, sin necesidad de infraestructura GPU de gran escala.
- Integración en flujos reproducibles: los checksums SHA256 publicados y los adaptadores separados permiten fijar versiones exactas del modelo y del adaptador en pipelines bioinformáticos auditables.
- Prototipado rápido con LoRA sobre el base: el adaptador GGUF f16 (84,95 MB) puede aplicarse sobre un Qwen3.5-4B ya desplegado, evitando descargar el modelo fusionado completo.

## Benchmarks y rendimiento

Test congelado de 999 filas, según la model card:

| Modelo | Exact | Exact when named | Coverage | Abstain recall | Invalid |
|---|---|---|---|---|---|
| v10.1 (annotune) | 75,9 % | 76,0 % | 80,5 % | 58,6 % | 0 |
| Línea base de reglas | 62,7 % | — | — | — | — |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 3,56 GB; con contexto de 4096 tokens y KV-cache en q8_0 (`-ctk q8_0 -ctv q8_0`) el consumo adicional es reducido, por lo que cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060/4060 en adelante); en entornos profesionales, A100 o H100 son sobredimensionadas para este tamaño y solo tendrían sentido para servir muchas peticiones en paralelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de LoRA vía `--lora`; el formato GGUF es compatible con el ecosistema llama.cpp, incluido Ollama si se importa el fichero.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| annotune-qwen3.5-4b-gguf | ~4,3B | 4096 (uso recomendado) | Anotación scRNA-seq con abstención | Apache-2.0 | GGUF + LoRA PEFT |
| Qwen/Qwen3.5-4B (base) | ~4,3B | no disponible en la información | Propósito general | Apache-2.0 | safetensors y GGUF |
| Línea base de reglas (referencia de la model card) | no aplica | no aplica | Reglas heurísticas de anotación | no aplica | interna |

No se dispone en la información proporcionada de otros modelos especializados en anotación de scRNA-seq con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de nicho: está entrenado exclusivamente para anotación de tipos celulares a nivel de clúster; su uso fuera de esa tarea no está validado.
- No es un evaluador: la model card advierte explícitamente que debe usarse como asistente junto a comprobaciones basadas en reglas, no como scorer autónomo.
- Cobertura limitada: con un 80,5 % de cobertura, aproximadamente uno de cada cinco casos queda sin etiqueta, lo que exige un flujo de revisión o escalado posterior.
- Recall de abstención moderado (58,6 %): parte de los casos en los que debería abstenerse pueden acabar con una etiqueta, por lo que la supervisión humana sigue siendo necesaria.
- Solo texto: no procesa imágenes ni datos en bruto de expresión; requiere que la evidencia se le presente ya agregada por clúster.
- Idiomas no documentados: la model card no especifica idiomas soportados ni el comportamiento multilingüe.
- Riesgo de alucinación: como todo modelo generativo, puede producir etiquetas plausibles pero incorrectas; la métrica "Invalid" de 0 no garantiza corrección semántica.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar también la licencia y el NOTICE del modelo base Qwen3.5-4B.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el rendimiento puede variar según el tejido, la plataforma de secuenciación y la nomenclatura de tipos celulares del dataset de entrenamiento.
- Fecha de creación del repositorio (2026-11-09) y actualización (2026-12-04): verificar que la versión v10.1 sigue siendo la vigente antes de fijarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lieberlee/annotune-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
