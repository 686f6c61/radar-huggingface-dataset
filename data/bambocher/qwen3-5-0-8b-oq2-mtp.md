# bambocher/Qwen3.5-0.8B-oQ2-mtp

## Resumen

Qwen3.5-0.8B-oQ2-mtp es una cuantización mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. El checkpoint original pertenece a la familia Qwen3.5 de Alibaba, pero esta versión concreta no es un modelo entrenado desde cero, sino una conversión de precisión reducida orientada al ecosistema MLX de Apple, con el objetivo de ejecutar el modelo en hardware con memoria unificada limitada (Macs con chip Apple Silicon). El repositorio ocupa 1,0 GB y contiene 873.438.784 parámetros reales en safetensors.

La particularidad del checkpoint es el uso de cuantización de precisión mixta mediante la herramienta oQ (oMLX v0.7.3), que asigna distintos anchos de bit por tensor en lugar de aplicar una cuantización uniforme. El resultado es una media efectiva de 4,685 bits por peso, con bloques que van desde 2 bits (grupo 64) hasta BF16 sin cuantizar, lo que permite comprimir el modelo hasta unos 0,512 GB de almacenamiento lógico manteniendo partes críticas en mayor precisión.

El sufijo "mtp" hace referencia a una cabeza de predicción multi-token (multi-token prediction) incluida en el checkpoint, con 0,020B parámetros adicionales. El modelo también incluye un módulo de visión de 0,101B parámetros, lo que sugiere que el Qwen3.5-0.8B original es multimodal. Es relevante ahora porque demuestra la viabilidad de ejecutar modelos multimodales pequeños en portátiles Apple con un consumo de memoria muy reducido, aunque con las limitaciones propias de una cuantización tan agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabeza MTP y módulo de visión |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, 3-bit grupo 128, 3-bit grupo 64, 4-bit grupo 64, 5-bit grupo 64 y BF16; media efectiva 4,685 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repositorio | 1,0 GB |
| Almacenamiento del checkpoint | 0,512 GB (0,476 GiB) |
| Desglose por componente | LM 0,752B (0,296 GB); visión 0,101B (0,201 GB); cabeza MTP 0,020B (0,015 GB) |
| Herramienta de cuantizacion | oQ / oMLX v0.7.3 |
| Fecha de creacion | 2026-10-20 |
| Ultima actualizacion | 2026-11-01 (recuantizado) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base, solo el proceso de cuantización. Se sabe que el checkpoint deriva de Qwen3.5-0.8B, un transformer de la familia Qwen3.5, y que conserva tres componentes diferenciados: el modelo de lenguaje (0,752B parámetros lógicos), un módulo de visión (0,101B) y una cabeza de predicción multi-token (0,020B). La presencia de la cabeza MTP indica que el modelo base incorpora decodificación especulativa multi-token, una técnica que permite proponer varios tokens por paso y verificarlos en paralelo para acelerar la generación.

La innovación técnica de esta ficha no está en el entrenamiento sino en el esquema de cuantización. oQ aplica precisión mixta por tensor: los pesos menos sensibles se almacenan en affine 2-bit con grupo de 64 (35,676% de los pesos lógicos, 2,50 bits efectivos), mientras que otros bloques suben a 3-bit (grupo 128 y grupo 64), 4-bit, 5-bit o incluso BF16 completo (11,815% de los pesos, 16 bits efectivos). Esta distribución busca preservar la calidad en capas críticas (probablemente embeddings, normas y partes del módulo de visión) mientras comprime agresivamente el resto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del Qwen3.5-0.8B base, aunque degradadas por la cuantización agresiva en parte de los tensores.
- Procesamiento de imágenes: el checkpoint incluye un módulo de visión de 0,101B parámetros, por lo que el modelo base es multimodal (visión-lenguaje).
- Decodificación especulativa mediante la cabeza MTP incluida, que puede acelerar la inferencia en implementaciones que la soporten.
- Ejecución nativa en MLX, lo que permite aprovechar la memoria unificada de los chips Apple Silicon.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: el checkpoint ocupa unos 0,5 GB lógicos y se ejecuta con MLX, por lo que permite probar un modelo multimodal pequeño en un MacBook sin GPU dedicada ni servicios en la nube.
- Experimentación con cuantización mixta: sirve como referencia para evaluar el impacto de esquemas de 2 a 5 bits por tensor en la calidad de salida, comparándolo con el modelo base en BF16.
- Aplicaciones de visión-lenguaje ligeras: descripción de imágenes, extracción de texto de capturas o clasificación visual simple en local, aprovechando el módulo de visión incluido.
- Generación de texto de baja latencia en dispositivos: al caber holgadamente en memoria unificada, es adecuado para asistentes de escritorio o tareas de autocompletado en entornos sin conexión.
- Investigación sobre decodificación especulativa: la cabeza MTP permite estudiar el rendimiento de la predicción multi-token en modelos pequeños cuantizados.
- Pruebas de integración en pipelines MLX: útil para validar flujos de inferencia en Apple Silicon antes de escalar a checkpoints mayores de la familia Qwen3.5.
- Docencia y demos: el tamaño reducido facilita ejecutar ejemplos de multimodalidad y cuantización en portátiles de estudiantes sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint lógico ocupa 0,476 GiB; en la práctica, la inferencia en MLX requiere espacio adicional para cachés de atención y activaciones, por lo que conviene reservar al menos 1-2 GB de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA, ya que la librería es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también en iPhone/iPad recientes mediante MLX si la implementación lo permite.
- Opciones de despliegue: MLX (librería indicada en la model card) y oMLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors MLX no es directamente portable a esos motores sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ2-mtp (este) | 0,873B (0,752B LM + 0,101B visión + 0,020B MTP) | no disponible | Mixta 2-5 bits + BF16, media 4,685 bits | no disponible | Hugging Face (24 descargas) |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | BF16 | no disponible | no disponible en la información |
| Otros checkpoints cuantizados de Qwen3.5 en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Cuantización muy agresiva: el 35,676% de los pesos lógicos está en 2 bits, lo que puede degradar la coherencia, el razonamiento y la precisión factual frente al modelo base en BF16.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del Qwen3.5-0.8B original antes de usarlo en producción.
- Idiomas no declarados: no hay información sobre el soporte multilingüe real de esta versión.
- Riesgo de alucinación: inherente a los modelos de lenguaje pequeños y acentuado por la compresión de pesos; no debe usarse como fuente de verdad sin verificación.
- Dependencia del ecosistema Apple: al estar en formato MLX, no es directamente utilizable en GPU NVIDIA ni en la mayoría de stacks de servidor convencionales.
- Repositorio de autor individual con 24 descargas y 0 likes: no hay validación comunitaria ni garantías de mantenimiento.
- Fecha de actualización reciente (2026-11-01) con recuantización: las copias anteriores pueden diferir en calidad; hay que asegurarse de descargar la versión vigente.
- No se documentan sesgos, contexto máximo ni comportamiento en tool calling; cualquier uso en agentes requiere evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ2-mtp
- Herramienta de cuantización oQ / oMLX: https://github.com/jundot/omlx
