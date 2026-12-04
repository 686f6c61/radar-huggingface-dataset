# master-is-six/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

`master-is-six/Qwen4-35B-A3B-Abliterated-GGUF` es una publicación de cuantizaciones GGUF (formatos `Q4_K_M` y `Q8_0`) del modelo `master-is-six/Qwen4-35B-A3B-Abliterated`, un derivado "abliterated" (uncensored) del `Qwen/Qwen4-35B-A3B` de Alibaba. El autor de la cuantización y del modelo base es el usuario de Hugging Face `master-is-six`, no el equipo oficial de Qwen. La publicación se etiqueta como "Day-0" respecto al modelo base, lo que indica que las cuantizaciones se generaron el mismo día del lanzamiento del modelo original.

El modelo sigue una arquitectura MoE (Mixture of Experts) con 35B de parámetros nominales y 3B activos por token, según se deduce del nombre `35B-A3B`. Sin embargo, el recuento real de parámetros en safetensors asciende a 55.518.065.792 (unos 55,5B), lo que sugiere que la nomenclatura "35B" no refleja el total real o que la ablación/expansión alteró el recuento. La model card menciona una arquitectura nativa `qwen4exp` en llama.cpp y hace referencia a una "engram table" incluida en el GGUF, lo que explicaría el tamaño desproporcionado de los ficheros (33 GiB en Q4_K_M para un modelo de 35B nominales).

La relevancia de esta ficha es doble: por un lado, documenta una variante sin censura de un modelo reciente de Qwen; por otro, expone las particularidades técnicas de un GGUF con arquitectura experimental y tabla de engramas, cuyos requisitos de memoria no siguen las reglas habituales de cuantización. La información disponible es escasa y proviene casi exclusivamente de la model card del autor y de un hilo de Reddit, por lo que muchos datos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, arquitectura nativa `qwen4exp` en llama.cpp; incluye "engram table" según la model card |
| Parametros totales | 55.518.065.792 (55,5B) según safetensors; el nombre indica 35B nominales |
| Parametros activos | 3B (según nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (33,07 GiB) y Q8_0 (55,01 GiB); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), designado en llama.cpp como `qwen4exp`, lo que indica una variante experimental del formato Qwen4. La model card menciona explícitamente una "engram table" incluida en el GGUF, y el hilo de Reddit confirma que esa tabla forma parte del fichero y explica el tamaño de 30-40 GB del GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

El proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) se describe en la model card como "Hyper-Connection-Aware, Zero-Lobotomy", con métricas declaradas de `KL=0.01186` y `0% Creative Edge Refusal`. Estas cifras las aporta el autor sin metodología detallada. No hay información sobre innovaciones de decodificación especulativa, atención lineal ni otras técnicas de eficiencia más allá de la propia arquitectura MoE.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento explícito (la smoke test muestra "Start thinking" y etiquetas think).
- Razonamiento matemático: la model card declara 96,0% en GSM8K.
- Generación de código: declara 95,0% en HumanEval.
- Razonamiento de sentido común y knowledge: declara 99,0% en ARC.
- Capacidades de visión: la model card indica "VLM PASS", lo que sugiere soporte multimodal, aunque la smoke test muestra `modalities: text`.
- Comportamiento sin censura ("uncensored"): el proceso de abliteration elimina rechazos creativos, según el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue vía Hugging Face Inference Endpoints.

## Casos de uso

- Generación creativa sin restricciones de contenido: el proceso de abliteration elimina los rechazos creativos, lo que lo hace adecuado para ficción noir, cyberpunk y narrativa adulta donde los modelos alineados suelen negarse. La smoke test del autor demuestra este uso con un prompt de "cyberpunk noir".
- Razonamiento matemático en producción: con un 96,0% declarado en GSM8K, puede emplearse en pipelines de resolución de problemas aritméticos y verificación de cálculos, siempre que se valide la cifra de forma independiente.
- Generación de código asistida: el 95,0% declarado en HumanEval permite integrarlo en asistentes de programación y revisión de código, con la cautela de que los datos provienen del autor.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como caso de estudio para analizar qué direcciones de rechazo se eliminan y cómo afecta al comportamiento del modelo.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M (33 GiB) permite ejecución en GPUs de 48 GB o en configuraciones multi-GPU, y potencialmente en Mac con 32 GB+ según el hilo de Reddit.
- Experimentación con arquitecturas MoE experimentales: la arquitectura `qwen4exp` y la engram table lo convierten en un banco de pruebas para estudiar el comportamiento de llama.cpp con formatos no estándar.
- Chat conversacional con contexto largo: aunque la longitud de contexto no está documentada, la naturaleza MoE y el modo thinking lo orientan a diálogos multi-turno con razonamiento intermedio.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado declarado |
|---|---|
| ARC | 99,0% |
| GSM8K | 96,0% |
| HumanEval | 95,0% |
| Macro | 96,67% |
| KL divergence | 0,01186 |
| Creative Edge Refusal | 0% |
| VLM | PASS |

No se dispone de comparación con otros modelos en la información proporcionada. Las cifras deben tratarse con cautela: no se especifica el tamaño de muestra, la versión del benchmark ni el método de evaluación. La smoke test reporta 159,7 t/s de prompt y 191,0 t/s de generación en una GPU no especificada con Q4_K_M.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 33 GiB de pesos más overhead de contexto y la engram table; se recomienda un mínimo de 40-48 GB de VRAM.
- VRAM estimada para Q8_0: aproximadamente 55 GiB de pesos; requiere 64 GB de VRAM o más.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB para Q4_K_M; para Q8_0 se necesitan A100/H100 de 80 GB o configuraciones multi-GPU.
- Consumer GPU: el hilo de Reddit indica que la configuración cómoda es una GPU de 24 GB o un Mac con 32 GB+ de memoria unificada, aunque la engram table complica el ajuste; en la práctica, Q4_K_M no cabe en una RTX 4090 de 24 GB sin offloading.
- Opciones de despliegue: llama.cpp (`llama-cli` verificado por el autor con CUDA), y por extensión Ollama y otros frontends basados en llama.cpp; vLLM y TGI no están confirmados para la arquitectura `qwen4exp`.
- Latencia y throughput: 159,7 t/s de prompt y 191,0 t/s de generación en Q4_K_M según la smoke test del autor, en hardware no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-GGUF (este) | 55,5B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Variante uncensored, cuantización comunitaria |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | Apache 2.0 (presumible) | safetensors | Modelo oficial alineado, sin abliteration |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | safetensors/GGUF | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría. La comparación con el modelo original de Qwen es la más directa, pero no se han publicado métricas del original en la información disponible.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o dañino sin advertencia; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Los benchmarks declarados (ARC 99%, GSM8K 96%, HumanEval 95%) provienen del autor y no han sido verificados de forma independiente; deben tratarse con escepticismo.
- El recuento real de parámetros (55,5B) no coincide con la nomenclatura "35B", lo que puede inducir a error en la planificación de recursos.
- La arquitectura `qwen4exp` es experimental en llama.cpp; puede haber incompatibilidades con versiones antiguas del runtime o con otras herramientas de inferencia.
- La engram table incluida en el GGUF incrementa el tamaño del fichero y complica el ajuste en GPUs de consumo; el hilo de Reddit advierte que no necesita caber completamente en VRAM, pero el comportamiento exacto no está documentado.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para producción multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated; el usuario asume la responsabilidad legal del contenido generado.
- Riesgo de alucinación no cuantificado; al ser un modelo abliterated, la supresión de rechazos puede correlacionar con menor calibración en dominios sensibles.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated
- Hilo de Reddit (megathread day-one): https://www.reddit.com/r/hermesagent/comments/1ych5yi/qwen435ba3b_dayone_megathread_whats_out_what_it/
- Modelo original de Qwen: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
