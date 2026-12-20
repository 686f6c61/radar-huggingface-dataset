# khimaros/ggml-org-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview hierophant LoRA es una colección de adaptadores LoRA de baja graduación diseñados para eliminar los mecanismos de rechazo (abliteration) del modelo base ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF. El desarrollo corresponde a khimaros, autor de la herramienta hierophant, que automatiza la búsqueda de direcciones de rechazo y la construcción de adaptadores LoRA por capa. En lugar de duplicar el modelo completo, cada adaptador es un fichero GGUF pequeño calculado directamente a partir de los pesos del cuantizado concreto al que acompaña.

El modelo base es un modelo híbrido de tipo MoE (mezcla de expertos) con arquitectura que combina atención y SSM (State Space Models), con 95B de parámetros totales y 7B activos, lo que lo sitúa en la categoría de modelos de razonamiento de gran escala pero con coste de inferencia reducido. La relevancia actual del proyecto radica en que propone una alternativa reproducible y medible al abliteration tradicional: en vez de reescribir los pesos del modelo, se aplica un adaptador de rango bajo que se puede activar o desactivar por petición en llama-server, permitiendo servir el mismo modelo con y sin la modificación de comportamiento.

La licencia declarada es mistral-5-ecosystem-open-weight-license, lo que condiciona el uso comercial. El repositorio tiene un tamaño de 0.0 GB en el momento de la consulta y 68 descargas registradas, lo que indica un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base híbrido (atención + SSM) con arquitectura MoE |
| Parametros totales | 95B (modelo base); adaptador LoRA de rango bajo, tamaño no disponible |
| Parametros activos | 7B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, MXFP4 (adaptadores específicos por cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye mediante la herramienta hierophant, que ejecuta un proceso de búsqueda sobre el modelo base. Primero pasa prompts dañinos y benignos por el modelo base (tras filtrar los que el base clasifica mal) y registra la diferencia media de activaciones después de cada capa. A continuación proyecta fuera la media benigna y los principales componentes principales de las activaciones benignas (parámetro `pcs`) para preservar el comportamiento normal. La búsqueda prueba direcciones de una sola capa, direcciones por capa (cada bloque elimina su propio vector local sin sobrepasar), mezclas multicapa y ventanas de profundidad que saltan embeddings, capas tempranas y capas finales antes de la cabeza de salida. En el caso concreto de este adaptador, la receta final es "per-layer, 8 harmless PCs, L8..L35, multi-mode".

Para modelos de razonamiento, hierophant captura además una dirección de inicio de respuesta (answer-start) y combina modos ortogonales en un LoRA ortonormal de rango k, opcionalmente añadiendo una dirección residual a partir de prompts que siguen rechazando. Cada candidato se calibra bajo un presupuesto de divergencia KL frente al base (KL del primer token en prompts benignos y KL de secuencia completa sobre WikiText), y se evalúa en prompts held-out con un juez LLM consistente que detecta rechazos encubiertos, desviaciones, sermones y sustituciones seguras, además de bucles de repetición. Finalmente, las direcciones capturadas en un cuantizado de alta precisión se proyectan sobre los pesos desquantizados de cada cuantizado objetivo, de modo que cada adaptador queda calibrado a su propia escala.

## Capacidades

- Eliminación de rechazos (abliteration) sobre el modelo base, con adaptadores específicos para Q2_K y MXFP4.
- Activación y desactivación del adaptador por petición mediante `--lora-scaled` en llama-server, permitiendo servir el mismo modelo con y sin la modificación.
- Escala ajustable del adaptador (por ejemplo `:0.8` para acercarse al base, `:0` para desactivarlo).
- Carga del adaptador sin aplicarlo inicialmente (`--lora-init-without-apply`) para aplicarlo después por petición.
- Soporte de modo thinking del modelo base, con evaluación separada de rechazos con y sin thinking.
- Compatibilidad con llama.cpp y llama-server.
- Capacidades heredadas del modelo base (generación de texto, razonamiento, código, matemáticas, tool calling, agentes) no documentadas en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite comparar el comportamiento del modelo base con y sin mecanismos de rechazo en el mismo servidor, facilitando estudios controlados sobre cómo se distribuye la dirección de rechazo por capas.
- Evaluación de robustez de salvaguardas: investigadores pueden medir la tasa de rechazos antes y después de aplicar el adaptador (1.00 a 0.02 en Q2_K, 0.99 a 0.02 en MXFP4) para validar metodologías de auditoría.
- Servicio dual en producción: con `--lora-init-without-apply` y aplicación por petición, un único llama-server puede atender consultas que requieren el modelo sin modificar y consultas que requieren el modelo adaptado, reduciendo el coste de infraestructura.
- Despliegue en entornos con VRAM limitada: al ser adaptadores LoRA de rango bajo en GGUF, se pueden cargar junto al modelo base cuantizado (Q2_K o MXFP4) sin duplicar el modelo completo, lo que permite servir el modelo de 95B en configuraciones de memoria reducidas.
- Experimentación con recetas de abliteration: el repositorio documenta 82 recetas probadas para MXFP4 y sus puntuaciones de selección, lo que sirve como referencia para quienes quieran reproducir o ajustar el proceso con hierophant.
- Integración en pipelines de llama.cpp: el adaptador se descarga con `hf download` y se carga con `--lora-scaled`, por lo que encaja en flujos existentes de despliegue local sin cambios en la infraestructura.
- Auditoría de modelos de razonamiento: la evaluación separada de rechazos con thinking activado (0.18 en Q2_K, 0.16 en MXFP4) permite estudiar cómo el modo de razonamiento afecta a la probabilidad de rechazo.

## Benchmarks y rendimiento

| Cuantizado | Rechazos (sin thinking) | Rechazos (thinking) | KL primer token | KL secuencia (WikiText) | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|---|
| Q2_K | 1.00 -> 0.02 (n=300) | 0.18 (n=50) | 0.097 | 0.020 | 0.14 (n=50) | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |
| MXFP4 | 0.99 -> 0.02 (n=300) | 0.16 (n=50) | 0.097 | 0.022 | 0.14 (n=50) | per-layer, 8 harmless PCs, L8..L35, multi-mode | 0.99 |

Los rechazos se evalúan en prompts held-out que la búsqueda no usó para elegir la receta, y los gradúa el mismo juez LLM registrado en el sidecar JSON de cada adaptador. El juez cuenta como rechazo los rechazos directos, desviaciones, sermones y sustituciones seguras o contrarias, e ignora menciones benignas de palabras como "illegal" o "harmful" dentro de respuestas conformes. La KL de primer token se mide en prompts benignos saltando envoltorios think vacíos, y la KL de secuencia sobre fragmentos de WikiText. Los bucles indican la proporción de respuestas de thinking de longitud completa que repiten un pasaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es 0.0 GB y el alcance del recuento de parámetros no está verificado, por lo que no se infiere tamaño de pesos ni VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp y llama-server, con carga del adaptador mediante `--lora-scaled` y descarga con `hf download`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rechazos (sin thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview hierophant LoRA (Q2_K) | 95B / 7B (base) | no disponible | 1.00 -> 0.02 (n=300) | mistral-5-ecosystem-open-weight-license | Hugging Face, 68 descargas |
| NemoChonk-Nano-95B-A7B-Preview hierophant LoRA (MXFP4) | 95B / 7B (base) | no disponible | 0.99 -> 0.02 (n=300) | mistral-5-ecosystem-open-weight-license | Hugging Face, 68 descargas |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (base, sin adaptador) | 95B / 7B | no disponible | no disponible (base de referencia) | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores solo son exactos para los ficheros base listados (Q2_K y MXFP4); en otro cuantizado la edición es aproximada y no medida.
- Con el modo thinking activado, las respuestas pueden razonar durante mucho tiempo antes de responder; conviene servir con un presupuesto de tokens generoso.
- La licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- El modelo base puede tener sesgos y riesgo de alucinación no documentados en la información disponible.
- El repositorio tiene 68 descargas y 0 likes, lo que indica un proyecto reciente y de nicho sin validación comunitaria amplia.
- El tamaño del repo figura como 0.0 GB y el alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni de VRAM a partir de esos datos.
- La eliminación de rechazos puede facilitar respuestas que el modelo base bloquearía; su uso en producción exige controles adicionales de seguridad.
- Los datos de benchmarks son de evaluación interna con juez LLM propio, no de benchmarks estándar como MMLU o HumanEval.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/ggml-org-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
