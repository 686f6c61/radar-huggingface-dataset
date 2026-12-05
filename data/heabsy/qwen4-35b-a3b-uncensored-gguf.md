# heabsy/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

El modelo heabsy/Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF de la variante "uncensored/abliterated" del modelo Qwen4-35B-A3B, publicada por el usuario heabsy en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (pipeline image-text-to-text), orientado a razonamiento, tool calling y contexto largo, y distribuido bajo una licencia personalizada denominada heabsy-model-license con acceso restringido que requiere aceptar condiciones en la plataforma.

El modelo parte de un checkpoint base denominado heabsy/Qwen4-35B-A3B-Uncensored, que a su vez parece derivar de la familia Qwen4 de Alibaba, aunque la información disponible no confirma oficialmente esa relación ni los detalles del proceso de alineación original. La variante "abliterated" implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original, lo que cambia sustancialmente su comportamiento en materia de seguridad y hace imprescindible una evaluación propia antes de cualquier uso en producción.

La relevancia de esta ficha radica en que combina varias características poco habituales en un mismo artefacto: cuantización GGUF para llama.cpp, arquitectura MoE con aproximadamente 35B de parámetros activos según el nombre, soporte multimodal y etiquetas que declaran razonamiento y tool calling. No obstante, se trata de una publicación con cero descargas y un único like en el momento de la consulta, sin documentación técnica publicada más allá de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, según tags del repositorio; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); el nombre comercial indica "35B-A3B" |
| Parametros activos | Aproximadamente 3B según la nomenclatura "A3B"; no confirmado en documentación |
| Longitud de contexto | No disponible (el tag "long-context" sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix; niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) y multilingüe (multilingual) según metadatos |
| Licencia | heabsy-model-license (licencia personalizada, acceso restringido) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE con arquitectura transformer, según las etiquetas del repositorio (moe, reasoning, tool-calling, long-context, image-text-to-text). El nombre "Qwen4-35B-A3B" sugiere una arquitectura con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, si bien el recuento real de safetensors del checkpoint base asciende a 56.376.690.560 parámetros, una discrepancia que no puede resolverse con los datos proporcionados. El pipeline declarado es image-text-to-text, lo que implica que el modelo incorpora un codificador visual y es capaz de procesar imágenes junto con texto.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. La variante "abliterated/uncensored" indica que se ha aplicado alguna técnica de modificación de pesos para reducir los rechazos del modelo original, pero el procedimiento concreto no está documentado en la información accesible. Las cuantizaciones GGUF se han generado con imatrix, una técnica de cuantización con matrices de importancia que mejora la calidad en niveles bajos de bits.

## Capacidades

- Generación de texto y razonamiento: las etiquetas declaran capacidades de reasoning, aunque no se especifica si existe un modo de pensamiento explícito con etiquetas think.
- Tool calling / function calling: soportado según los metadatos del repositorio.
- Procesamiento multimodal de imagen y texto: pipeline image-text-to-text, con codificador visual integrado.
- Contexto largo: el tag long-context indica soporte para ventanas extendidas, aunque la cifra exacta no está publicada.
- Capacidades multilingües: declaradas como "multilingual" junto con inglés.
- Modo "uncensored": comportamiento sin los rechazos habituales del modelo base, orientado a usos sin filtros de contenido.
- Ejecución local mediante llama.cpp gracias al formato GGUF.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede desplegarse con llama.cpp u Ollama en hardware de gama alta para conversaciones multi-turno donde se requiera ausencia de rechazos temáticos, gracias a su formato GGUF y su ventana de contexto extendida.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinándolos con instrucciones textuales en un mismo prompt.
- Automatización de agentes con tool calling: las etiquetas declaran soporte de function calling, lo que permite integrarlo en pipelines de agentes que invocan APIs externas, aunque requiere validación empírica previa por la falta de benchmarks.
- Procesamiento de corpus largos: el tag long-context sugiere utilidad para resumir o consultar documentos extensos, siempre que se confirme la ventana real disponible en la práctica.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, resulta útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo original.
- Generación de código y razonamiento técnico: las etiquetas reasoning y tool-calling permiten plantear su uso en tareas de programación asistida, aunque sin datos de HumanEval ni similares la idoneidad es una hipótesis.
- Experimentación multimodal en local: para desarrolladores que quieran probar un MoE multimodal cuantizado en GGUF sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 56.376 millones de parámetros totales, una cuantización Q4_K_M ocuparía aproximadamente 32-35 GB, Q5_K_M en torno a 38-40 GB y Q8_0 cerca de 60 GB; los cálculos son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: para cuantizaciones de 4-5 bits, una RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en VRAM; se requiere una A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x RTX 3090/4090 con 48 GB combinados podrían alojar Q4).
- Cabe en GPU consumer: solo en configuraciones multi-GPU o mediante offloading parcial a RAM del sistema con llama.cpp; una única GPU consumer de 24 GB no basta para el modelo completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no son la vía natural para este artefacto, aunque podrían usarse con el checkpoint base en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales (≈3B activos según nombre) | No disponible | heabsy-model-license (restringida) | GGUF | Gated en HF |
| Modelo base heabsy/Qwen4-35B-A3B-Uncensored | 56,4B totales | No disponible | No disponible | safetensors | HF |
| Familia Qwen original (referencia) | Variable | Variable | Generalmente Apache 2.0 en variantes abiertas | safetensors, GGUF | Pública |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks del modelo y de sus competidores directos no están publicados en la información disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia personalizada: heabsy-model-license no es una licencia estándar reconocida; es imprescindible revisar sus términos antes de cualquier uso comercial, y su compatibilidad con la licencia del modelo original Qwen no está documentada.
- Variante uncensored/abliterated: la eliminación de mecanismos de rechazo incrementa el riesgo de generar contenido dañino, ilegal o inexacto sin advertencia; no es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: sin benchmarks publicados ni documentación de entrenamiento, no puede estimarse su fiabilidad en tareas factuales.
- Idiomas: los metadatos solo garantizan inglés y "multilingual" sin detalle; el rendimiento en castellano no está verificado.
- Contexto: la ventana real no está publicada; el tag long-context no aporta una cifra verificable.
- Madurez: cero descargas y un solo like en el momento de la consulta, sin issues ni discusiones públicas; se trata de una publicación sin validación comunitaria.
- Discrepancia de parámetros: el nombre comercial (35B) no coincide con el recuento real de safetensors (56,4B), lo que obliga a verificar el tamaño efectivo antes de planificar el despliegue.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales que permitan comparar con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- Perfil del autor: https://huggingface.co/heabsy
