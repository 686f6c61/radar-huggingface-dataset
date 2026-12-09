# ay44n04712/kadaster-eurobert

## Resumen

Kadaster-eurobert es un modelo de clasificación multietiqueta derivado de EuroBERT-210m mediante ajuste fino, publicado por el usuario ay44n04712 en Hugging Face. Su propósito es clasificar documentos notariales del sistema jurídico neerlandés en más de 90 categorías distintas, automatizando una tarea que de otro modo requiere revisión manual por parte de expertos legales. El modelo parte de la arquitectura encoder de EuroBERT, un transformer de tipo BERT adaptado a múltiples lenguas europeas, y ha sido sometido a un preentrenamiento adicional sobre un corpus de 20.000 escrituras neerlandesas.

El modelo cuenta con 211.766.016 parámetros (aproximadamente 212 millones) y un tamaño de repositorio de 0,9 GB. Está especializado exclusivamente en neerlandés y su ámbito de aplicación es muy concreto: la clasificación de escrituras notariales dentro del ordenamiento jurídico de los Países Bajos. No se trata de un modelo generativo ni conversacional, sino de un encoder para tareas de clasificación.

La relevancia de este modelo radica en su carácter sectorial: aplica un modelo de lenguaje de propósito general a un dominio vertical (documentación notarial neerlandesa) con una taxonomía amplia de etiquetas. Sin embargo, la información pública disponible es muy limitada: no se especifican métricas de evaluación, detalles del dataset de ajuste, ni la licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia BERT, EuroBERT) |
| Parametros totales | 211.766.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en EuroBERT-210m, un encoder de la familia BERT orientado a lenguas europeas. Sobre esa base, el autor ha realizado un ajuste fino para una tarea de clasificación multietiqueta: dado un documento notarial, el modelo asigna una o varias de las más de 90 etiquetas definidas en el sistema jurídico neerlandés. La model card indica que el modelo fue "preentrenado adicionalmente" sobre un corpus de 20.000 escrituras neerlandesas, aunque no se detalla la composición exacta del dataset, el número de tokens procesados ni si se aplicaron técnicas de desbalanceo de clases.

No se dispone de información sobre el proceso de entrenamiento: no se especifican hiperparámetros, función de pérdida, estrategia de validación ni si hubo anotación humana de las etiquetas. El repositorio incluye código personalizado (custom_code), lo que sugiere que la arquitectura de clasificación requiere una implementación específica para cargar el modelo. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Clasificación multietiqueta de documentos notariales neerlandeses en más de 90 categorías del sistema jurídico de los Países Bajos.
- Procesamiento de texto en neerlandés exclusivamente.
- Asignación de múltiples etiquetas simultáneas por documento (multietiqueta, no multiclase).
- Ajuste específico sobre corpus de escrituras notariales (20.000 documentos).
- No soporta generación de texto, razonamiento conversacional, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del neerlandés.

## Casos de uso

- Clasificación automatizada de archivos notariales: el modelo puede procesar escrituras y asignarles las etiquetas correspondientes dentro de la taxonomía jurídica neerlandesa, reduciendo el trabajo manual de catalogación en notarías y archivos.
- Triaje documental en despachos notariales: dado un lote de documentos entrantes, el modelo permite agruparlos por tipo (compraventa, hipoteca, testamento, etc.) para derivarlos al especialista adecuado.
- Digitalización de archivos históricos: aplicable a fondos documentales notariales ya escaneados y transcritos, donde la clasificación automática facilita la indexación y búsqueda posterior.
- Validación de expedientes: como paso previo a la revisión humana, el modelo puede señalar documentos que no encajan en las categorías esperadas dentro de un expediente, actuando como filtro de anomalías.
- Enriquecimiento de metadatos en gestores documentales: integración en sistemas de gestión de documentos (DMS) para etiquetar automáticamente escrituras al ingerirlas, mejorando la recuperación de información.
- Investigación jurídica cuantitativa: análisis de grandes corpus de escrituras notariales para estudiar la distribución de tipos documentales a lo largo del tiempo o por región.
- Automatización de flujos de trabajo en fedatarios públicos: clasificación previa de documentación recibida para enrutarla a los circuitos internos correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,85 GB solo para pesos (212 M de parámetros × 4 bytes), más memoria para activaciones y overhead.
- VRAM estimada en FP16/BF16: aproximadamente 0,43 GB para pesos.
- VRAM estimada en INT8: aproximadamente 0,21 GB para pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para producción: cualquier GPU con al menos 2 GB de VRAM; para alto throughput, A10, L4 o T4 son suficientes.
- Opciones de despliegue: al requerir custom_code, es necesario usar `trust_remote_code=True` con la librería Transformers. No se documenta compatibilidad con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera un throughput alto en GPU moderna para clasificación por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kadaster-eurobert | 211,8 M | no disponible | Clasificación multietiqueta jurídica (nl) | no disponible | Hugging Face |
| EuroBERT-210m (base) | ~210 M | no disponible | Encoder multilingüe europeo | no disponible | Hugging Face (EuroBERT) |
| Legal-BERT (variantes) | ~110 M | 512 tokens (típico) | Clasificación jurídica (en) | MIT/Apache según variante | Hugging Face |
| RobBERT (neerlandés) | ~117 M | 512 tokens (típico) | Encoder neerlandés general | MIT | Hugging Face |

La comparación directa es limitada porque kadaster-eurobert está especializado en una taxonomía notarial neerlandesa muy concreta. EuroBERT-210m es su base y carece de la cabeza de clasificación específica. Legal-BERT y RobBERT son alternativas de tamaño similar, pero orientadas a inglés jurídico y neerlandés general respectivamente, sin la especialización en escrituras notariales.

## Limitaciones y advertencias

- El autor reconoce explícitamente limitaciones en la precisión y fiabilidad del modelo, como en cualquier sistema de clasificación.
- No se publican métricas de evaluación (F1, precisión, recall) ni detalles del conjunto de validación, por lo que no es posible cuantificar su rendimiento real.
- El modelo solo procesa neerlandés; no es aplicable a documentos en otras lenguas.
- La licencia no está especificada, lo que impide determinar si su uso comercial está permitido. Es imprescindible contactar con el autor antes de usarlo en producción.
- Al requerir `custom_code`, la carga del modelo depende de código del autor que debe auditarse antes de desplegarlo.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí existe riesgo de clasificaciones erróneas o de etiquetas asignadas con baja confianza.
- No se documenta el tratamiento de sesgos ni la representatividad del corpus de 20.000 escrituras respecto a la diversidad de documentos notariales neerlandeses.
- El número de descargas (7) y likes (0) indica que es un modelo muy reciente y con escasa validación por parte de la comunidad.
- No se especifica la longitud máxima de secuencia soportada, lo que es crítico para documentos notariales que pueden ser extensos.

## Enlaces

- Hugging Face: https://huggingface.co/ay44n04712/kadaster-eurobert
- Modelo base EuroBERT-210m: https://huggingface.co/EuroBERT/EuroBERT-210m
- Repositorio EuroBERT (referencia del proyecto base): no disponible en la información proporcionada.
