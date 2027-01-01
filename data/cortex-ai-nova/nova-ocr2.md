# cortex-ai-nova/NOVA-OCR2

## Resumen

NOVA-OCR2 es un modelo de visión-lenguaje especializado en OCR (reconocimiento óptico de caracteres) sobre imágenes de documentos, desarrollado por cortex-ai-nova como un ajuste fino (finetune) de deepseek-ai/DeepSeek-OCR-2. Resuelve la conversión de imágenes de documentos a texto estructurado, típicamente en formato Markdown, mediante una arquitectura de tipo deepseek_vl_v2 con un total de 3.389.119.360 parámetros almacenados en BF16.

El modelo se publica en Hugging Face con licencia Apache-2.0, un tamaño de repositorio de 6,8 GB repartido en cinco shards de safetensors más un índice, y está orientado a tareas de extracción de características y generación de texto condicionada por imagen. Su relevancia práctica reside en que ofrece una alternativa autoalojable para pipelines documentales (facturas, formularios, escaneos) con pesos abiertos y cuantizables.

La model card no documenta el conjunto de datos, la procedencia de los datos de ajuste ni los cambios concretos respecto al modelo base, por lo que cualquier evaluación de calidad debe hacerse empíricamente sobre documentos propios antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekOCR2ForCausalLM (familia deepseek_vl_v2, visión-lenguaje con codificador visual y modelo de lenguaje) |
| Parametros totales | 3.389.119.360 (~3,39 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan cuantizaciones GGUF/AWQ/GPTQ publicadas por el autor |
| Idiomas soportados | inglés (`en`) según los metadatos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cinco shards + `model.safetensors.index.json`), con `custom_code` y tokenizador en el repositorio |

## Arquitectura y entrenamiento

NOVA-OCR2 es un modelo de visión-lenguaje de la familia deepseek_vl_v2 expuesto como `DeepseekOCR2ForCausalLM`. Combina un codificador visual con un modelo de lenguaje causal para producir texto a partir de una imagen más un prompt textual; la configuración declara un candidato de resolución de 1024×1024. El repositorio incluye código Python propio del modelo (`custom_code`), por lo que su carga requiere `trust_remote_code` y conviene fijar una revisión concreta del repositorio antes de usarlo.

El ajuste fino se realizó partiendo de deepseek-ai/DeepSeek-OCR-2 usando Unsloth y la librería TRL, según declara la model card, con un entrenamiento indicado como 2x más rápido gracias a Unsloth. No se publican el número de tokens de entrenamiento, la composición del conjunto de datos, si hubo refuerzo con feedback humano, DPO u otras fases de alineamiento, ni la naturaleza exacta de los cambios introducidos sobre el modelo base.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de documentos, orientado a la conversión a Markdown mediante la instrucción «Convert the document to markdown» del ejemplo de la modelo base.
- Generación de texto condicionada por imagen a partir de un marcador de imagen y un prompt textual.
- Extracción de características (`feature-extraction`), que es el pipeline declarado en los metadatos del Hub.
- Integración con el ecosistema Transformers y con text-generation-inference (TGI), según las etiquetas del repositorio.
- Capacidad de ejecución vía `model.infer` con una ruta de imagen y un directorio de salida, según el uso de referencia del modelo base.
- Soporte de tool calling, function calling, modo razonamiento o agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos; el comportamiento sobre documentos en castellano no está documentado.

## Casos de uso

- Digitalización de archivo administrativo: convertir escaneos de expedientes y actas en Markdown o texto plano para indexarlos en un buscador interno; el modelo recibe la imagen y el prompt de conversión y devuelve el texto estructurado.
- Extracción de datos de facturas y albaranes: procesar lotes de documentos contables y volcar el contenido a un pipeline de parseo posterior; al ser pesos abiertos de 6,8 GB, puede desplegarse en infraestructura propia sin enviar documentos a terceros.
- Construcción de corpus para RAG documental: transcribir manuales, pliegos y normativa en formato de imagen para alimentar un sistema de recuperación aumentada, manteniendo el flujo dentro de la red corporativa.
- Accesibilidad y lectura asistida: generar transcripciones de documentos impresos o de baja calidad para usuarios con dificultades visuales, revisando manualmente el resultado en documentos críticos.
- Preprocesado de formularios históricos en proyectos de investigación: convertir series documentales a texto y aplicar corrección y validación humanas posteriores, dado que el modelo puede alterar números u orden de lectura.
- Prototipado de pipelines OCR con ajuste fino propio: partir de estos pesos como base y aplicar nuevos ajustes con Unsloth/TRL sobre dominios específicos (por ejemplo, documentos técnicos de la organización), aprovechando la licencia Apache-2.0.
- Verificación cruzada de OCR: ejecutar NOVA-OCR2 en paralelo a un OCR clásico y señalar discrepancias en campos numéricos para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas y los conjuntos de evaluación propios de NOVA-OCR2 no están publicados y que los resultados del modelo base deepseek-ai/DeepSeek-OCR-2 no deben transferirse automáticamente.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 6,8 GB solo para pesos, más la memoria de activaciones y del codificador visual; se recomienda un margen amplio, aproximadamente 10-12 GB para inferencia con una imagen de 1024×1024, aunque la model card advierte de que el peso del repositorio no garantiza requisitos de memoria concretos.
- GPUs de datacenter: A100 (40/80 GB), H100 y L40S son opciones holgadas para BF16 y para servir con TGI.
- GPUs de consumo: cabe en tarjetas con 12 GB o más en BF16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en tarjetas de 8 GB sería necesario recurrir a cuantización, que no está publicada por el autor y habría que generar con herramientas externas.
- Opciones de despliegue: Transformers con `trust_remote_code`, text-generation-inference (etiqueta declarada) y entornos de ajuste con Unsloth/TRL. La compatibilidad con llama.cpp, Ollama o vLLM no está documentada en la información disponible.
- Latencia y throughput: no disponible.
- Nota de entorno: las versiones de CUDA y librerías de los ejemplos de la modelo base no han sido verificadas para esta versión ajustada; conviene probar primero con un documento pequeño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cortex-ai-nova/NOVA-OCR2 | ~3,39 mil millones | no disponible | OCR de documentos / visión-lenguaje | Apache-2.0 | Hugging Face, 40 descargas, 1 like |
| deepseek-ai/DeepSeek-OCR-2 (modelo base) | no disponible en la información proporcionada | no disponible | OCR de documentos / visión-lenguaje | no disponible en la información proporcionada | Hugging Face |
| Otros modelos OCR de visión-lenguaje | no disponible | no disponible | OCR de documentos | no disponible | no disponible |

La única comparación documentada es con el modelo base declarado por los metadatos; no se dispone de datos de benchmarks de NOVA-OCR2 ni de cifras de modelos terceros equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Sin datos de entrenamiento ni de evaluación: no se conoce el conjunto de ajuste ni existen métricas publicadas, por lo que la calidad real es desconocida hasta que se valide en un conjunto propio.
- Alucinación y errores de transcripción: la model card advierte de que el OCR puede omitir caracteres, alterar números y cambiar el orden de lectura, especialmente en páginas complejas o poco nítidas. En documentos críticos es obligatoria la verificación contra el original.
- Idiomas: los metadatos declaran únicamente inglés; el rendimiento con documentos en castellano no está documentado ni validado.
- Código remoto: el repositorio usa `custom_code`, así que cargarlo exige `trust_remote_code`; se recomienda revisar los archivos Python y fijar una revisión concreta del repositorio antes de ejecutarlo.
- Licencia: los metadatos indican Apache-2.0, pero la model card pide comprobar las condiciones de esta versión y las del modelo base antes de redistribuir.
- Confidencialidad: los documentos introducidos como imagen deben tratarse como datos sensibles; conviene alojar el modelo en la propia infraestructura si los documentos son privados.
- Compatibilidad no verificada: las versiones de CUDA y librerías de los ejemplos del modelo base no han sido probadas para esta versión ajustada; el autor no detalla requisitos de contexto ni de memoria.
- Mínima tracción pública: 40 descargas y 1 like en el Hub, por lo que el soporte comunitario y la resolución de incidencias son muy limitados.

## Enlaces

- [cortex-ai-nova/NOVA-OCR2 en Hugging Face](https://huggingface.co/cortex-ai-nova/NOVA-OCR2)
- [Modelo base: deepseek-ai/DeepSeek-OCR-2](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Librería TRL de Hugging Face](https://huggingface.co/docs/trl)
- Documentación de text-generation-inference: no disponible en los enlaces proporcionados
