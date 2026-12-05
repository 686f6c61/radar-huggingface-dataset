# CharlieBT/kd31-spkp13

## Resumen

kd31-spkp13 es un modelo de la familia Gemma 4 publicado por el usuario CharlieBT en Hugging Face. Se distribuye como un checkpoint de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) en formato safetensors, con la libreria transformers y una pipeline declarada de clasificacion de texto, aunque sus tags tambien lo etiquetan como image-text-to-text, lo que sugiere capacidades multimodales heredadas de su arquitectura base.

El modelo se presenta como un derivado (merge o fine-tune) de dos checkpoints: popstar2026/popstar-r2-final y draven123/sn92-gen-r2-k6. No se aporta informacion sobre el proceso de entrenamiento, el dataset utilizado ni los hiperparametros del merge, por lo que la trazabilidad tecnica es muy limitada. La model card publica no incluye detalles sobre contexto, cuantizaciones ni idiomas soportados.

Su relevancia actual es limitada: cuenta con cero descargas y cero likes, el repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face, y no se han publicado benchmarks ni documentacion adicional. Se trata, por tanto, de un checkpoint experimental de nicho cuya evaluacion practica requeriria acceso directo y pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (tag `gemma4`); detalles concretos no disponibles |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion disponible indica que el modelo pertenece a la familia Gemma 4 y que se distribuye en safetensors para transformers. Los tags de Hugging Face lo marcan simultaneamente como `image-text-to-text` y `text-classification`, lo que apunta a una arquitectura multimodal (probablemente un transformer decoder-only con encoder de vision, siguiendo el patron de las versiones multimodales de Gemma) reutilizada aqui para una tarea de clasificacion.

El modelo deriva de dos checkpoints base: popstar2026/popstar-r2-final y draven123/sn92-gen-r2-k6, con tags de merge en ambos casos. No se especifica si el resultado es un model merge (por ejemplo, mediante tecnicas tipo SLERP, TIES o DARE), un fine-tune posterior o una combinacion. Tampoco hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta seccion queda, por tanto, sin datos verificables.

## Capacidades

- Generacion de texto y clasificacion de texto: la pipeline declarada es `text-classification`, aunque el tamano y la familia sugieren capacidad generativa subyacente.
- Procesamiento image-text-to-text: el tag correspondiente indica soporte de entrada multimodal (imagen y texto), si bien no se documenta el formato exacto ni el rango de resoluciones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en el repositorio).
- Modo thinking, vision o audio: solo la parte de vision queda sugerida por el tag multimodal; no hay confirmacion documental.

## Casos de uso

- Clasificacion de documentos con contexto largo: al estar declarado como `text-classification` con 31,3 B de parametros, podria emplearse para etiquetar documentos extensos (contratos, informes) si su ventana de contexto resulta suficiente, aunque esta no se documenta y habria que verificarla empiricamente.
- Moderacion de contenido multimodal: el tag image-text-to-text permitiria, en teoria, clasificar publicaciones que combinan imagen y texto (por ejemplo, en plataformas sociales), aprovechando la componente de vision del modelo base Gemma 4.
- Etiquetado de datasets para pipelines de datos: un modelo de 31 B puede actuar como anotador de alta calidad en la construccion de datasets de entrenamiento, generando etiquetas que luego se filtran o se usan como pseudo-etiquetas.
- Investigacion sobre model merging: al ser un merge de dos checkpoints, resulta util como objeto de estudio para analizar como se comportan las tecnicas de fusion de pesos en modelos de ~31 B y evaluar la degradacion o mejora respecto a los originales.
- Experimentacion academica con modelos gated: su licencia Apache 2.0 facilita el uso en entornos de investigacion, aunque el acceso restringido obliga a solicitar permiso, lo que lo hace adecuado para estudios controlados con trazabilidad de acceso.
- Clasificacion especializada tras fine-tune: si el checkpoint ya incorpora una cabeza de clasificacion, podria servir como punto de partida para tareas verticales (por ejemplo, clasificacion de tickets de soporte) con un fine-tune adicional sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,5 GB solo para pesos (31,3 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 70-80 GB.
- VRAM estimada en cuantizacion de 8 bits: ~31 GB de pesos, factible en una A100 40 GB o H100 80 GB.
- VRAM estimada en cuantizacion de 4 bits: ~16 GB de pesos; podria caber en una RTX 4090 (24 GB) o RTX 3090, siempre que existan pesos cuantizados, cosa que no se documenta.
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para precision completa; consumer GPU solo con cuantizacion agresiva y no confirmada.
- Opciones de despliegue: transformers es la libreria declarada; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kd31-spkp13 | ~31,3 B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Gemma 3 27B (referencia de familia) | 27 B | 128 K (segun version) | Gemma Terms | Publico |
| Qwen2.5 32B | 32,5 B | 128 K | Apache 2.0 | Publico |
| Mistral Small 24B | 24 B | 128 K | Apache 2.0 | Publico |

Nota: los datos de los modelos comparables corresponden a especificaciones publicas conocidas de sus versiones estandar; no se dispone de informacion que permita comparar rendimiento real con kd31-spkp13, ya que este no publica benchmarks.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre dataset, proceso de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Riesgo de alucinacion no evaluado: al no existir benchmarks ni evaluaciones, no puede caracterizarse su fiabilidad en generacion ni en clasificacion.
- Idiomas no declarados: se desconoce si conserva el multilingueismo de la familia Gemma o si el merge lo ha degradado.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a cualquier despliegue automatizado o en CI/CD.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero conviene revisar si los modelos base imponen condiciones adicionales (Gemma suele distribuirse bajo Gemma Terms, no Apache 2.0), lo que podria generar ambiguedad juridica en el merge.
- Cero traccion comunitaria: sin descargas ni likes, no hay evidencia de validacion por terceros; tratarlo como experimental y no apto para produccion sin evaluacion propia.
- Tags contradictorios: `text-classification` e `image-text-to-text` a la vez sugieren que la metadata puede no reflejar fielmente el uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-spkp13
- Modelo base 1: https://huggingface.co/popstar2026/popstar-r2-final
- Modelo base 2: https://huggingface.co/draven123/sn92-gen-r2-k6
