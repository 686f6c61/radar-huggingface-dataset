# local-factories/writer-gguf

## Resumen

writer-gguf es una conversión al formato GGUF y cuantización a 4 bits del modelo black-forest-labs/flux-3-image-klein-pup, publicado por el usuario local-factories. El modelo original lo desarrolla Black Forest Labs bajo licencia Apache 2.0 y es, a su vez, un fine-tune de Qwen/Qwen3.5-9B, también bajo Apache 2.0. La conversión se realizó con llama.cpp (tag b11215) sin reentrenar ni fusionar pesos, por lo que el comportamiento del modelo es el del checkpoint original.

El resultado es un modelo de aproximadamente 8.950 millones de parámetros en precisión completa, empaquetado en un fichero GGUF Q4_K_M de unos 5,6 GB, más un proyector multimodal mmproj en Q8_0 de unos 624 MB. La presencia del fichero mmproj indica que el modelo conserva capacidades multimodales (entrada de imágenes) heredadas del modelo base, aunque la model card no detalla la arquitectura exacta ni la composición del entrenamiento.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo de casi 9B con capacidades conversacionales y presumiblemente multimodales en hardware de consumo mediante llama.cpp u Ollama; por otro, al derivar de Qwen3.5-9B, se sitúa en la franja de modelos densos de tamaño medio con contexto potencialmente largo. La información publicada es escasa: no hay datos de benchmarks, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos principales), Q8_0 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (flux3-writer-Q4_K_M.gguf, flux3-writer-mmproj-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo original flux-3-image-klein-pup es un fine-tune de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. La conversión a GGUF no altera la arquitectura: mantiene la pila de capas del modelo base y añade un proyector multimodal separado (mmproj) que sugiere la integración de un codificador visual para entrada de imágenes, aunque la model card no especifica qué codificador ni cómo se entrena esa parte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del fine-tune, ni si se aplicaron técnicas de RLHF, DPO o similares. La conversión se realizó con llama.cpp tag b11215, lo que garantiza compatibilidad con el ecosistema GGUF actual (llama.cpp, Ollama, LM Studio, entre otros). No se han publicado innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y su base Qwen3.5 indican soporte de diálogo multi-turno.
- Entrada multimodal: la presencia del fichero mmproj-Q8_0 apunta a procesamiento de imágenes junto con texto, aunque no se detalla la naturaleza exacta (comprensión de imagen, no generación).
- Razonamiento y código: presumiblemente heredados de Qwen3.5-9B, si bien no hay confirmación explícita en la model card.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingüismo: no disponible; no se declaran idiomas.
- Modo thinking: no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue en infraestructuras tipo Inference Endpoints.

## Casos de uso

- Asistente conversacional local: con ~5,6 GB en Q4_K_M, puede desplegarse en un portátil con GPU de 8 GB o incluso en CPU con llama.cpp, gestionando diálogos multi-turno sin conexión a servicios externos.
- Procesamiento de documentos con imágenes: el proyector mmproj permite combinar texto e imagen, útil para extraer información de capturas, formularios escaneados o diagramas en un pipeline local.
- Prototipado rápido de aplicaciones de IA: al ser GGUF y Apache 2.0, se puede integrar en demos y pruebas de concepto sin coste de licencia ni dependencia de API externa.
- Investigación sobre cuantización: sirve como caso de estudio para medir la degradación de un modelo de ~9B al pasar a Q4_K_M frente al checkpoint original en BF16.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es apto para datos sensibles que no pueden salir de la infraestructura propia.
- Evaluación comparativa de fine-tunes: permite comparar el comportamiento de este fine-tune de Qwen3.5-9B con el modelo base en tareas de escritura y conversación, usando el mismo runtime llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5,6 GB para los pesos Q4_K_M, más ~0,6 GB del proyector mmproj y el espacio de caché KV (dependiente del contexto configurado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en el ámbito profesional, A100 o H100 para lotes grandes o contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M; con 8 GB conviene limitar el contexto para dejar margen a la caché KV.
- Opciones de despliegue: llama.cpp (versión b11215 o superior), Ollama, LM Studio, y servidores compatibles con GGUF; para el proyector multimodal se requiere un runtime que soporte mmproj (llama.cpp con soporte multimodal).
- Latencia y throughput: no disponibles; dependerán del hardware y de la longitud de contexto. En una RTX 4090 se espera un throughput interactivo típico para un modelo denso de ~9B en Q4, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| writer-gguf (este) | ~8,95B | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune de Qwen3.5-9B con mmproj |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva |
| black-forest-labs/flux-3-image-klein-pup | ~9B | no disponible | Apache 2.0 | safetensors | Checkpoint original antes de la conversión |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta idiomas, contexto, dataset de entrenamiento ni evaluación, lo que dificulta estimar su calidad real.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; sin benchmarks no puede acotarse su fiabilidad.
- Sesgos: no documentados; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base y del fine-tune, que no se han evaluado públicamente.
- Cuantización Q4_K_M: introduce pérdida de precisión respecto al checkpoint original; tareas sensibles (matemáticas, código complejo) pueden degradarse.
- Multimodalidad: el proyector mmproj requiere un runtime con soporte específico; no todos los clientes GGUF lo manejan.
- Licencia: Apache 2.0 permite uso comercial, pero la model card aclara que la conversión no está avalada por Black Forest Labs ni por el equipo de Qwen, y que FLUX es marca registrada de Black Forest Labs.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de comunidad ni validación independiente del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/local-factories/writer-gguf
- Modelo base original: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- Modelo del que deriva el base: https://huggingface.co/Qwen/Qwen3.5-9B
