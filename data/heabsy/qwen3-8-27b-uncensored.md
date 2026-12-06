# heabsy/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es un fine-tune del modelo Qwen/Qwen3.8-27B publicado por el usuario heabsy en Hugging Face. Se presenta como una variante "abliterated" y "uncensored", es decir, un ajuste fino orientado a eliminar o atenuar los mecanismos de rechazo y las restricciones de contenido del modelo base, manteniendo las capacidades originales de razonamiento, tool calling y contexto largo. El modelo conserva la arquitectura del Qwen3.8-27B original, con aproximadamente 27.781 millones de parametros segun los pesos en safetensors, y se distribuye en formato transformers con pesos safetensors.

El pipeline declarado es image-text-to-text, lo que indica que hereda capacidades multimodales (vision-lenguaje) del modelo base, aunque la informacion disponible no detalla la arquitectura interna ni la composicion exacta del entrenamiento. El repositorio tiene un tamano de 55,6 GB, coherente con pesos en precision alta (probablemente bf16/fp16) para un modelo de este tamano.

Es relevante ahora porque combina tres tendencias: modelos de ~27B con contexto largo y soporte de agentes, variantes "uncensored" para investigacion sobre alineamiento y seguridad, y despliegues multimodales. No obstante, el acceso es restringido (gated), requiere aceptar condiciones y la licencia es propietaria ("heabsy-model-license"), lo que limita su uso comercial sin revision legal previa. La ausencia de descargas y likes en el momento de la consulta sugiere un modelo muy reciente o de baja difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag "long-context" sugiere contexto extendido, sin cifra confirmada) |
| Tipos de cuantizacion | no disponible (solo se publican safetensors; sin GGUF/AWQ/GPTQ confirmados) |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (licencia "other", propietaria) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Qwen3.5 (tag `qwen3_5`) y del pipeline image-text-to-text, que implica un codificador visual acoplado a un modelo de lenguaje. El modelo base es Qwen/Qwen3.8-27B, del que hereda la estructura, el tokenizador y las capacidades multimodales y de razonamiento. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se documentan los datos de entrenamiento del fine-tune: no hay informacion sobre el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o abliteration (proyeccion de direcciones de rechazo). Los tags "uncensored", "abliterated" y "reasoning" indican la intencion del ajuste, pero no se aportan detalles metodologicos verificables. Se desconoce igualmente si el fine-tune preserva integramente las capacidades del modelo base o si introduce regresiones.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Razonamiento (tag "reasoning"), presumiblemente con modo de pensamiento extendido segun la convencion de la familia Qwen, aunque no se confirma el uso de etiquetas think.
- Tool calling / function calling (tag "tool-calling").
- Capacidades multimodales image-text-to-text: entrada de imagenes junto con texto.
- Soporte de contexto largo (tag "long-context"), sin cifra confirmada.
- Multilingue (tag "multilingual"), con ingles como idioma principal declarado.
- Comportamiento "uncensored"/"abliterated": menor propension a rechazar peticiones, orientado a investigacion.
- Uso potencial en agentes y razonamiento multi-paso, derivado del soporte de tool calling y razonamiento.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo "uncensored" frente al Qwen3.8-27B original para estudiar como el ajuste afecta a los rechazos y a la calidad general, en entornos controlados.
- Evaluacion de robustez de filtros: usar el modelo como generador adversarial para probar clasificadores de contenido y sistemas de moderacion en pipelines de investigacion.
- Prototipado de asistentes multimodales: al ser image-text-to-text, permite construir demos que combinan descripcion de imagenes con dialogo multi-turno y contexto largo.
- Agentes con tool calling en entornos de laboratorio: integrar el modelo en frameworks de agentes para probar planificacion multi-paso y llamadas a funciones, siempre en sandbox por la licencia restrictiva.
- Generacion de codigo y texto tecnico en ingles: aprovechar las capacidades del modelo base para tareas de redaccion y programacion, verificando que el fine-tune no degrade la calidad.
- Analisis de documentos extensos con imagenes: escenarios de contexto largo donde se combinan capturas, diagramas y texto, adecuado por la ventana extendida y la entrada multimodal.
- Experimentacion con tecnicas de abliteration: servir como referencia practica para investigadores que estudian la eliminacion de direcciones de rechazo en modelos de ~27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 55-56 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 80 GB o mas para contexto largo.
- Cuantizacion a 8 bits: alrededor de 28-30 GB de pesos; a 4 bits: alrededor de 14-16 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para precision completa; RTX 6000 Ada / L40S para cuantizaciones agresivas.
- Consumer GPU: no cabe en precision completa en ninguna consumer; en 4 bits podria intentarse en RTX 4090 (24 GB) o RTX 3090 (24 GB), con contexto reducido y sin garantia por falta de GGUF oficial.
- Opciones de despliegue: transformers (soporte declarado); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored | ~27,8B | no disponible | heabsy-model-license (propietaria, gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.8-27B (base) | ~27,8B | no disponible | licencia del modelo base Qwen (consultar) | Hugging Face |
| Otras variantes "uncensored" de la familia Qwen | variable | variable | variable (a menudo Apache 2.0 o similar) | Hugging Face |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": mayor probabilidad de generar contenido ofensivo, ilegal o danino; no apto para produccion orientada al publico general sin moderacion adicional.
- Riesgo elevado de alucinacion, agravado por la posible degradacion de la alineacion tras el fine-tune.
- Licencia propietaria "heabsy-model-license": revisar condiciones antes de cualquier uso comercial; el acceso gated anade requisitos de aceptacion.
- Idiomas: solo ingles y "multilingual" generico; el rendimiento en castellano no esta verificado y puede degradarse respecto al modelo base.
- Longitud de contexto no confirmada: el tag "long-context" no aporta cifra; validar empiricamente antes de disenar pipelines.
- Sin pesos cuantizados oficiales (GGUF, AWQ, GPTQ): el despliegue eficiente en consumer GPU requiere cuantizar manualmente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el fine-tune preserve las capacidades del Qwen3.8-27B original.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad; tratar como experimental.
- Posibles sesgos heredados del modelo base y del dataset de fine-tune, no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
