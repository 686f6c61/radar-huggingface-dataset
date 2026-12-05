# CharlieBT/kd31-spvp

## Resumen

kd31-spvp es un modelo de 31.273 millones de parametros publicado por el usuario CharlieBT en Hugging Face, distribuido en formato safetensors y compatible con la libreria transformers. Se trata de un merge de dos modelos base: popstar2026/popstar-r2-final y Victory61/dm-31b-c, y esta etiquetado con la arquitectura gemma4 y la tarea image-text-to-text, aunque su pipeline declarado es text-classification. La licencia es Apache 2.0 y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en la plataforma antes de descargarlo.

El modelo resulta relevante por su tamano (31B) y por su naturaleza de merge, una practica habitual para combinar capacidades de distintos checkpoints sin reentrenar desde cero. Sin embargo, la informacion publica disponible es muy limitada: no hay model card sustantiva, no se documentan idiomas soportados, no hay resultados de benchmarks y el repositorio no registra descargas ni interacciones. Esto lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

La ficha que sigue recoge unicamente los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no se ha publicado. Cualquier evaluacion de capacidades reales requeriria descargar los pesos y ejecutar pruebas propias, algo condicionado por el acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun tag del repositorio) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification |
| Tarea declarada en tags | image-text-to-text |
| Tamano del repositorio | 62,6 GB |
| Modelos base | popstar2026/popstar-r2-final, Victory61/dm-31b-c |
| Acceso | restringido (gated) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tag de arquitectura indica gemma4, lo que sugiere una familia de transformers decoder-only con attention estandar, pero no se ha publicado ninguna especificacion sobre numero de capas, dimensiones ocultas, cabezas de atencion ni tipo de normalizacion. El modelo es un merge de dos checkpoints (popstar2026/popstar-r2-final y Victory61/dm-31b-c), una tecnica que combina pesos de modelos con el mismo linaje para agregar capacidades, pero no se documenta el metodo de merge empleado (SLERP, TIES, DARE, linear, etc.) ni los hiperparametros.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos, ni si hubo fases de RLHF, DPO o instruction tuning. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, attention lineal o modos de razonamiento. La unica informacion estructural fiable es el recuento de parametros (31.273 millones) y el tamano del repositorio (62,6 GB), coherente con pesos en bf16/fp16 sin cuantizar.

## Capacidades

- Generacion de texto: el pipeline declarado es text-classification, pero los tags incluyen image-text-to-text, lo que apunta a un modelo multimodal con capacidad de generar texto a partir de imagenes.
- Procesamiento de imagenes: la tarea image-text-to-text sugiere soporte de entrada visual, aunque no se detalla el tipo de encoder ni la resolucion soportada.
- Clasificacion de texto: el pipeline text-classification indica que el modelo puede usarse para tareas de clasificacion, aunque no se especifica el formato de salida.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking o razonamiento extendido: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Experimentacion con merges de modelos: el caso mas realista es usar kd31-spvp como punto de partida para estudiar como se comporta un merge de dos checkpoints de 31B, comparando sus salidas con las de los modelos base en tareas controladas.
- Clasificacion de texto a escala media: dado el pipeline declarado, se puede emplear para tareas de clasificacion (sentimiento, topicos, moderacion) siempre que se valide su calidad con un conjunto de evaluacion propio, ya que no hay benchmarks publicados.
- Prototipos multimodales image-text-to-text: si el tag refleja la capacidad real, serviria para experimentar con descripcion de imagenes o respuesta a preguntas visuales, aunque requiere validacion previa del encoder y del formato de entrada.
- Investigacion sobre licencias permisivas: al ser Apache 2.0, es util para proyectos que necesitan un modelo de 31B con licencia laxa, sujeto a la aceptacion de las condiciones de acceso.
- Fine-tuning supervisado: los pesos en safetensors permiten partir de este checkpoint para ajuste con LoRA o QLoRA en dominios especificos, aprovechando el tamano de 31B como base.
- Evaluacion comparativa de checkpoints: util para laboratorios que quieran medir el impacto de un merge frente a sus modelos originales en tareas de generacion y clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 32-34 GB, viable en una A100 40 GB o H100 40 GB.
- VRAM estimada en cuantizacion 4 bits: en torno a 17-19 GB, potencialmente viable en una RTX 4090 de 24 GB, aunque con margen ajustado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para inferencia en precision completa; A100 40 GB o L40S para 8 bits.
- Consumer GPU: una RTX 4090 de 24 GB podria ejecutar cuantizacion 4 bits, pero no hay confirmacion de que existan pesos GGUF publicados.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados por el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kd31-spvp | 31,27B | no disponible | Apache 2.0 | gated | merge de dos checkpoints, sin benchmarks |
| Gemma 2 27B | 27B | 8K | Gemma license | publica | modelo oficial de Google, benchmarks publicados |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | publica | benchmarks publicados, amplio ecosistema |
| Yi 34B | 34B | 200K | Apache 2.0 | publica | benchmarks publicados, orientado a contexto largo |

La comparativa se ofrece como referencia de categoria (modelos densos de 27-34B con licencia permisiva); no se dispone de datos de rendimiento de kd31-spvp para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre entrenamiento, datos, evaluacion ni uso previsto.
- Sin benchmarks publicados: no es posible estimar su calidad frente a alternativas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion y para auditoria.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Merge sin documentar: se desconoce el metodo de combinacion y los hiperparametros, lo que dificulta reproducir o auditar el modelo.
- Riesgo de alucinacion: no evaluado; al no haber datos de entrenamiento ni evaluaciones, no se puede acotar.
- Idiomas no declarados: no se puede garantizar soporte multilingue ni calidad en castellano.
- Ambiguedad de tarea: el pipeline declarado (text-classification) no coincide con los tags (image-text-to-text), lo que puede generar confusion en el despliegue.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que conviene revisar antes de integrar en produccion.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificar la ventana real.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-spvp
- Modelo base 1: https://huggingface.co/popstar2026/popstar-r2-final
- Modelo base 2: https://huggingface.co/Victory61/dm-31b-c
