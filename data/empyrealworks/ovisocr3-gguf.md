# empyrealworks/OvisOCR3-GGUF

## Resumen

OvisOCR3-GGUF es la versión cuantizada en formato GGUF del modelo multimodal ATH-MaaS/OvisOCR3, un modelo de 0,8 mil millones de parámetros (752.393.024 exactamente) orientado a tareas de OCR y análisis de documentos. Lo publica el usuario empyrealworks como conversión directa de los pesos BF16 originales del repositorio upstream, en la revisión 5b252386ba615bd464a5a26597560eaba87dae5c. El modelo base pertenece a la familia Qwen3_5 y se implementa como un Qwen3_5ForConditionalGeneration, lo que implica una arquitectura condicional de imagen a texto con codificador visual y proyector multimodal.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo mediante el ecosistema GGUF (llama.cpp y derivados), sin necesidad de infraestructura GPU de gran tamaño. Al tratarse de un modelo de menos de mil millones de parámetros, cabe en hardware de consumo y permite ejecutar pipelines de digitalización de documentos, extracción de texto en imágenes y parsing estructurado en entornos con recursos limitados.

La información disponible es escasa: la model card del repositorio GGUF no incluye datos sobre composición del entrenamiento, benchmarks, idiomas soportados ni detalles de la arquitectura interna más allá de la referencia a Qwen3_5. Esta ficha se limita, por tanto, a lo verificable en los metadatos y en la model card del autor de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal imagen-texto, con codificador visual y proyector) |
| Parámetros totales | 752.393.024 (0,75B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (tronco y codificador visual); normas, ssm_conv1d, ssm_a, ssm_dt, patch_embd, position_embd y sesgos en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base ATH-MaaS/OvisOCR3 se declara como un Qwen3_5ForConditionalGeneration, es decir, un transformer condicional de imagen a texto que combina un codificador visual con un tronco de lenguaje y un proyector que alinea ambos espacios. La presencia de tensores denominados ssm_conv1d, ssm_a y ssm_dt en los pesos cuantizados sugiere componentes de tipo state space model (SSM) integrados en el tronco, aunque la model card no detalla la proporción ni la disposición exacta de estas capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La conversión a GGUF se realizó directamente desde los pesos BF16 del repositorio upstream, manteniendo en F32 las capas de normalización, las convoluciones y parámetros del SSM, así como el codificador visual y el proyector. Se generan dos ficheros: el tronco principal (OvisOCR3-Q8_0.gguf, 811.841.696 bytes) y el módulo multimodal (mmproj-OvisOCR3-Q8_0.gguf, 115.923.712 bytes), ambos con hash SHA-256 publicado. Esta separación es la habitual en llama.cpp para modelos con visión, donde el proyector se carga como módulo aparte.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parsing de documentos: extracción de texto y estructura a partir de imágenes.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Conversación multi-turno: el repositorio incluye la etiqueta conversational.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante APIs compatibles.
- Generación de texto condicionada por imagen, orientada a tareas de transcripción y extracción.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización masiva de documentos escaneados: el modelo recibe la imagen de una página y devuelve el texto transcrito, adecuado para archivos históricos o facturas en papel donde no existe capa de texto.
- Extracción de datos de facturas y albaranes: integrado en un pipeline que convierte la imagen en texto estructurado, alimentando posteriormente un sistema contable; su tamaño reducido permite ejecutarlo en lote sobre servidores sin GPU dedicada.
- Procesamiento de formularios en la administración pública: lectura de campos manuscritos o impresos en formularios escaneados, con despliegue local para cumplir requisitos de soberanía del dato.
- Accesibilidad: conversión de imágenes de documentos o capturas en texto legible para lectores de pantalla, ejecutable en un portátil con una GPU de consumo.
- Preprocesado de corpus para entrenamiento de otros modelos: transcripción de PDFs e imágenes a texto plano en pipelines de curación de datos, donde el bajo coste por inferencia del Q8_0 es determinante.
- Digitalización en el borde (edge): despliegue con llama.cpp en dispositivos con poca memoria, como escáneres inteligentes o mini-PC, gracias a los aproximadamente 0,9 GB de pesos cuantizados.
- Extracción de texto en aplicaciones móviles o de escritorio: al caber en memoria de sistemas modestos, permite OCR sin enviar imágenes a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 suman aproximadamente 0,93 GB (811,8 MB del tronco más 115,9 MB del proyector); con overhead de contexto y activaciones, un despliegue típico requiere del orden de 1,5 a 3 GB de memoria, dependiendo de la longitud de contexto configurada (valor no publicado).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para despliegues en servidor, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp y sus envoltorios (Ollama, llama-cpp-python), así como servidores compatibles con la API de endpoints indicada en las etiquetas. vLLM y TGI no se documentan para este repositorio GGUF.
- Latencia y throughput: no disponibles; al ser un modelo de 0,75B en Q8_0, se espera una latencia baja por imagen en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OvisOCR3-GGUF (este) | 0,75B | no disponible | Apache-2.0 | GGUF Q8_0 | OCR y parsing de documentos, multimodal |
| ATH-MaaS/OvisOCR3 (base) | 0,75B | no disponible | Apache-2.0 | safetensors BF16 | Pesos originales sin cuantizar |
| Otros modelos OCR de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, modelos OCR especializados de otros autores) sin inventar datos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado sobre datos no especificados, puede reproducir sesgos presentes en corpus de documentos reales (por ejemplo, sesgos de formato o de idioma).
- Riesgo de alucinación inherente a los modelos generativos: en OCR puede producir texto plausible pero ausente en la imagen, especialmente en documentos degradados o con tipografías poco comunes.
- Idiomas soportados no declarados: no hay garantía de cobertura multilingüe más allá de lo que el modelo base haya aprendido.
- Longitud de contexto no publicada: no se puede planificar el procesamiento de documentos de muchas páginas sin validación previa.
- La cuantización Q8_0 introduce una pérdida de precisión respecto a BF16; aunque suele ser mínima, conviene validar la tasa de error de transcripción en el dominio concreto antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución del modelo base ATH-MaaS/OvisOCR3.
- El repositorio tiene muy pocas descargas (411) y ningún like en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/empyrealworks/OvisOCR3-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
