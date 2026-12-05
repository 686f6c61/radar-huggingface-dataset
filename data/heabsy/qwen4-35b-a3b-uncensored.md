# heabsy/Qwen4-35B-A3B-Uncensored

## Resumen

heabsy/Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen/Qwen4-35B-A3B publicado por el usuario heabsy en Hugging Face. Se distribuye como un modelo "uncensored" (abliterated), es decir, con las capas de rechazo mitigadas mediante técnicas de edición de pesos, orientado a usos donde el modelo base aplicaría filtros de contenido. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto), y la arquitectura es de tipo MoE (mixture of experts) bajo el identificador qwen4_moe.

El nombre comercial sugiere 35B de parámetros totales con 3B activos, pero el recuento real de safetensors asciende a 56.823.261.843 parámetros, una discrepancia notable que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 113,7 GB, coherente con pesos en precisión alta (bf16/fp16) de un modelo de ese tamaño. Soporta etiquetas de razonamiento (reasoning), tool calling y contexto largo según los tags declarados.

La relevancia de esta ficha es limitada pero informativa: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, con acceso restringido (gated) y licencia propia del autor (heabsy-model-license), lo que exige revisar condiciones antes de cualquier uso. No hay información publicada sobre datos de entrenamiento, benchmarks ni detalles del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (identificador qwen4_moe), transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B |
| Parametros activos | 3B segun el nombre (no verificado en metadatos) |
| Longitud de contexto | no disponible (tag long-context, sin cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (licencia propia del autor, "other") |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica una arquitectura de mezcla de expertos (MoE) derivada de Qwen/Qwen4-35B-A3B, con pipeline image-text-to-text, lo que implica un codificador visual y un decodificador de lenguaje. El modelo es un fine-tune del modelo base, etiquetado como "uncensored" y "abliterated", termino que describe la supresion de la direccion de rechazo en el espacio de activaciones o pesos para reducir las negativas del modelo a ciertas peticiones. No se especifican el numero de tokens de entrenamiento, la composicion del dataset de fine-tune ni si se aplicaron tecnicas de RLHF o DPO adicionales.

Tampoco hay informacion sobre innovaciones tecnicas especificas del fine-tune (decodificacion especulativa, atencion lineal, etc.) ni sobre el proceso exacto de abliteration empleado. Los tags declaran soporte de razonamiento, tool calling y contexto largo, pero sin detalles cuantitativos. Cualquier afirmacion sobre el entrenamiento mas alla de lo anterior seria especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas (tag multilingual).
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Razonamiento (tag reasoning), presumiblemente con etiquetas think, aunque no se detalla el formato exacto.
- Tool calling / function calling segun los tags del repositorio.
- Soporte de contexto largo (tag long-context), sin cifra concreta publicada.
- Modo "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base filtraria, segun la descripcion del autor.
- Capacidades multilingues declaradas de forma generica, sin lista de idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad general, comparandolo con el Qwen4-35B-A3B original en tareas controladas.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o sensibles donde el modelo base aplicaria rechazos, siempre que la licencia lo permita.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en pipelines internos.
- Asistente de codigo en entornos cerrados: con tool calling declarado, puede integrarse en flujos de edicion y ejecucion de codigo, aunque sin benchmarks que validen su calidad.
- Analisis de contenido sensible para moderacion: usar el modelo sin censura como generador de casos adversarios para entrenar o evaluar clasificadores de seguridad propios.
- Experimentacion con MoE y contexto largo: probar tecnicas de despliegue (vLLM, TGI) sobre una arquitectura MoE multimodal de ~57B parametros totales en laboratorio.
- Traduccion y tareas multilingues: el tag multilingual permite experimentar con traduccion o generacion cross-lingue, con la cautela de que no hay evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56.823.261.843 parametros, en bf16/fp16 se necesitan aproximadamente 114 GB solo para pesos, mas overhead de KV cache y activaciones. En cuantizacion de 8 bits rondaria 57-60 GB; en 4 bits, unos 29-32 GB, aunque no se confirman cuantizaciones publicadas para este modelo.
- GPU recomendadas: para precision completa, multiples A100 80GB o H100 80GB (2-4 GPUs). Para 8 bits, una o dos A100 80GB. Para 4 bits, potencialmente una RTX 4090 24GB o RTX 6000 Ada 48GB, con margen ajustado.
- Cabe en GPU de consumo: solo en cuantizaciones agresivas (4 bits) y con contexto limitado; no hay GGUF ni cuantizaciones oficiales listadas.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI o llama.cpp no estan confirmados para esta arquitectura qwen4_moe, por lo que habria que verificar compatibilidad.
- Latencia y throughput: no disponibles. El caracter MoE con 3B activos (segun nombre) podria ofrecer throughput favorable frente a un denso de 57B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored | 56,8B totales (3B activos segun nombre) | no disponible | heabsy-model-license | Gated, 0 descargas | Fine-tune uncensored multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nombre | no disponible | licencia Qwen (no confirmada) | Publico en HF | Modelo original, con filtros |
| Alternativas uncensored de la familia Qwen | no disponible | no disponible | variable | variable | No se dispone de datos verificados |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades generales (razonamiento, codigo, matematicas) respecto al modelo base; no hay evaluaciones que lo cuantifiquen.
- Riesgo elevado de generar contenido danino, ofensivo o inexacto al haberse reducido los rechazos; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion no medido y probablemente similar o superior al del modelo base.
- Discrepancia entre el nombre (35B) y los parametros reales (56,8B): planificar hardware segun el dato de safetensors.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; las descargas y el uso comercial dependen de la heabsy-model-license, que debe revisarse integramente.
- Idiomas: solo "en" y "multilingual" generico; el rendimiento en castellano no esta verificado.
- Sin datos de benchmarks, contexto real, cuantizaciones ni compatibilidad con frameworks de inferencia: no recomendable para decisiones de produccion sin evaluacion propia.
- Publicacion reciente (diciembre de 2026) con cero descargas: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
