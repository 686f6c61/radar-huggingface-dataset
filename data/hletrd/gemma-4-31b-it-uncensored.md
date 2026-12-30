# hletrd/gemma-4-31B-it-Uncensored

## Resumen

`gemma-4-31B-it-Uncensored` es un fine-tune del modelo `google/gemma-4-31B-it` publicado por el usuario hletrd en Hugging Face. Se trata de una variante "abliterated" y "uncensored", es decir, un ajuste cuyo objetivo declarado es eliminar o reducir los mecanismos de rechazo del modelo base para que responda a peticiones que el modelo original rechazaría por política de seguridad. Los metadatos del Hub indican 31.273.088.876 parámetros y un tamaño de repositorio de 62,6 GB, coherente con pesos en precisión de 16 bits.

El modelo se distribuye como pipeline `image-text-to-text`, lo que indica que hereda del base la capacidad de procesar entradas multimodales (imagen y texto). Está etiquetado como compatible con `vllm` y `endpoints_compatible`, se publica bajo licencia apache-2.0 y requiere aceptar condiciones (acceso restringido) en el Hub. La relevancia de esta ficha es evaluativa: un desarrollador o investigador que se plantee usar este checkpoint debe entender que se trata de una modificación de terceros, sin documentación técnica publicada, sin resultados de benchmarks y con implicaciones de seguridad y licencia que conviene analizar antes de desplegarlo.

No se ha publicado en la información disponible ni model card técnica, ni datos de entrenamiento, ni resultados de evaluación. Esta ficha refleja únicamente lo que los metadatos del Hub permiten afirmar y marca explícitamente como "no disponible" todo lo demás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como gemma4; arquitectura concreta no documentada en el Hub) |
| Parametros totales | 31.273.088.876 (según metadatos del Hub) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors; se asume fp16/bf16 por el tamaño de 62,6 GB, pero no está confirmado) |
| Idiomas soportados | no disponibles (campo `languages` vacío en el Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline declarado | image-text-to-text (multimodal) |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Modelo base | google/gemma-4-31B-it |
| Fecha de creación | 2026-12-24 |
| Última actualización | 2026-12-29 |
| Descargas | 107 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base ni sobre las modificaciones aplicadas en este fine-tune. Los metadatos del Hub indican que el modelo deriva de `google/gemma-4-31B-it` mediante una operación de ajuste (`base_model:finetune:google/gemma-4-31B-it`) y que se encuadra en la categoría de checkpoints "abliterated" y "uncensored".

El término "abliterated" describe una técnica de modificación de pesos orientada a suprimir direcciones de activación asociadas a la negativa a responder, sin necesidad de un ajuste supervisado completo. Sin embargo, la ficha del modelo no documenta qué método se empleó, qué capas o direcciones se intervinieron, con qué dataset ni con cuántos tokens. Tampoco se documenta si el proceso de eliminación de censura preservó las capacidades multimodales del modelo base ni si se realizó algún tipo de reentrenamiento posterior para mitigar la degradación. Toda esta información figura como no disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base `gemma-4-31B-it`, en la medida en que el ajuste no haya degradado estas capacidades (no verificado).
- Procesamiento multimodal imagen-texto, según el pipeline declarado `image-text-to-text` en los metadatos del Hub.
- Capacidad declarada de responder a peticiones que el modelo base rechazaría, por el etiquetado `uncensored` / `abliterated` del repositorio.
- Compatibilidad declarada con `vLLM` y con endpoints (etiquetas `vllm` y `endpoints_compatible`).
- Soporte de conversación multi-turno por la etiqueta `conversational`.
- Tool calling / function calling, soporte de agentes, modo de razonamiento explícito, capacidades de audio y multilingüismo: no disponible (no documentado en los metadatos del Hub).

## Casos de uso

- **Investigación sobre técnicas de ablitación y seguridad de LLM**: el checkpoint sirve como artefacto de estudio para medir cómo el método de eliminación de la negativa afecta a la tasa de rechazo, a la calidad de las respuestas y a las capacidades originales del modelo base. Requiere establecer un conjunto de evaluación controlado, ya que no hay benchmarks publicados.
- **Evaluación comparativa frente al modelo base**: para equipos que quieran cuantificar la degradación introducida por el ajuste, el uso razonable es desplegar ambos modelos (`google/gemma-4-31B-it` y esta variante) y comparar con evaluaciones propias (MMLU, seguimiento de instrucciones, seguridad) antes de considerar cualquier uso en producción.
- **Generación de datos sintéticos en dominios sensibles con revisión posterior**: en entornos de investigación cerrados, el modelo puede usarse para generar corpus sobre temáticas donde el modelo base devuelve rechazos sistemáticos, con revisión humana obligatoria de las salidas antes de cualquier uso.
- **Despliegue en infraestructura compatible con vLLM**: la etiqueta `vllm` permite integrar el checkpoint en servidores de inferencia estándar de tipo OpenAI-compatible para pruebas controladas de latencia y throughput a 31B con precisión de 16 bits.
- **Análisis de robustez y red-teaming**: como objetivo de pruebas adversariales en un entorno aislado, para medir la facilidad con la que el modelo produce contenido que el base rechaza, y así documentar riesgos de despegue.
- **Estudio de plagado multimodal**: al declarar pipeline `image-text-to-text`, permite evaluar si la intervención de pesos mantiene la comprensión de imágenes recibida del base; la ausencia de documentación obliga a validar esta capacidad experimentalmente antes de usarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay, además, datos de latencia, throughput ni de la tasa de rechazo conseguida tras el ajuste.

## Requisitos de hardware

- **VRAM estimada (fp16/bf16)**: en torno a 62 GB solo para pesos (31,27 mil millones de parámetros × 2 bytes), más la caché KV y activaciones. No cabe en una RTX 4090 de 24 GB ni en GPUs de 48 GB sin cuantizar.
- **VRAM estimada con cuantización**: no disponible como dato publicado del repo; en cuantizaciones de 8 bits los pesos ocuparían aproximadamente 31 GB y en 4 bits, aproximadamente 16 GB, pero el repositorio no publica versiones GGUF ni cuantizadas.
- **GPU recomendadas**: para ejecución sin cuantizar en una sola GPU, se necesita al menos una A100 80GB, H100 80GB o equivalente; en configuración multi-GPU, dos A100 40GB o dos RTX 3090/4090 de 24 GB con tensor parallelism (la longitud de contexto y el uso de `vLLM` determinan el reparto real).
- **GPU de consumo**: no cabe en consumer GPU de forma directa en fp16; requeriría cuantización a 4 bits (aún no publicada en el repo) para encajar en una RTX 4090 de 24 GB.
- **Opciones de despliegue**: se declara compatible con `vLLM` y con pipelines de `transformers`. No se mencionan llama.cpp, Ollama ni TGI en los metadatos.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored | 31,27 B | no disponible | apache-2.0 | restringido (gated) | Fine-tune "abliterated/uncensored" de gemma-4-31B-it, sin documentación técnica |
| google/gemma-4-31B-it | 31 B (según referencia del base) | no disponible | no disponible en esta ficha | no disponible | Modelo base oficial de Google del que deriva el anterior |
| Modelos abliterated de terceros (familia genérica) | normalmente 7 B – 70 B | no disponible | habitualmente licencias heredadas del base | variable | Misma categoría de ajuste; no se dispone de comparativas publicadas rigurosas |

## Limitaciones y advertencias

- **Ausencia total de documentación**: la ficha del Hub no incluye model card técnica, detalles del método de ablitación, datos de entrenamiento ni evaluaciones. Cualquier afirmación sobre su comportamiento debería validarse empíricamente.
- **Riesgo de seguridad elevado**: el checkpoint está explícitamente etiquetado como `uncensored` y `abliterated`; se espera que produzca contenido que el modelo base rechaza, incluidas respuestas potencialmente dañinas.
- **Degradación no medida**: no hay datos sobre cuánto se deterioran el razonamiento, la precisión factual o el seguimiento de instrucciones tras el ajuste.
- **Riesgo de alucinación**: desconocido; sin evaluación pública y con modificaciones de pesos no verificadas, el riesgo de alucinación es una incertidumbre relevante.
- **Sesgos conocidos**: no disponibles; no hay análisis de sesgos publicado.
- **Idiomas**: no disponibles; el campo `languages` del Hub está vacío.
- **Contexto**: no disponible; no se documenta longitud de ventana.
- **Licencia**: el Hub declara apache-2.0, pero conviene revisar si el modelo base `google/gemma-4-31B-it` impone condiciones adicionales (los modelos Gemma de Google suelen publicarse bajo su propia licencia de Gemma, con términos de uso distintos de Apache 2.0). Existe riesgo de conflicto de licencias entre el base y el fine-tune; la etiqueta apache-2.0 del Hub no sustituye a la licencia del modelo original.
- **Acceso restringido**: el repositorio es gated; la descarga exige aceptar condiciones en el Hub, lo que limita su distribución automatizada en pipelines y despliegues.
- **Madurez del repositorio**: 107 descargas, 0 likes y menos de una semana de vida en el Hub. No hay señales de uso real ni de mantenimiento que permitan confirmar estabilidad.
- **Cuantizaciones no publicadas**: no existen versiones GGUF ni cuantizadas oficiales, lo que dificulta el despliegue en hardware de consumo.
- **Producción**: no recomendado para uso en producción sin una batería de evaluaciones propia, sin revisión legal de licencias y sin filtros de contenido externos.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored)
- [Modelo base google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
- Referencia arXiv incluida en las etiquetas del Hub: `arxiv:2607.02770` (no verificada en la información disponible)
