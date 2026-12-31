# CladeTeam/Ouroboros-1.2B

## Resumen

Ouroboros-1.2B es un checkpoint bidireccional de CladeTeam pensado para unificar el diseño de proteínas de novo y su comprensión funcional mediante la conexión entre lenguaje natural y lenguaje molecular. El modelo resuelve dos tareas complementarias: anotación funcional proteína-a-texto (protein-to-text) y diseño de secuencias condicionado por texto (text-to-protein). Su relevancia radica en que combina ambas direcciones en un único backbone entrenable y adaptable con LoRA, algo poco habitual en modelos de proteínas de este tamaño.

Arquitectura T5 dual con dos stacks (uno para secuencia proteica y otro para texto), ancho de 1024, FFN de 4096, 24 capas de encoder y 24 de decoder, y 16 cabezas de atención. El modelo publica 1.242.241.024 parámetros independientes de entrenamiento, aunque el total de pesos serializados en el Hub asciende a 1.543.755.776. El contexto de entrada es de 512 tokens. Se distribuye en FP32 con licencia no disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 dual (encoder-decoder) bidireccional con proyección cruzada entre modalidades |
| Parametros totales | 1.543.755.776 pesos serializados en el Hub (1.242.241.024 parámetros independientes de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada |
| Tipos de cuantizacion | No disponible (inferencia por defecto en FP32; soporta bfloat16 en GPUs compatibles) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `ouroboros-dual-v1`), FP32 |

## Arquitectura y entrenamiento

Ouroboros emplea dos stacks T5 paralelos, uno para la modalidad proteica y otro para texto, cada uno con ancho 1024, FFN 4096, 24 capas de encoder, 24 de decoder y 16 cabezas de atención. Dentro de cada modalidad, los pesos Q/K/V/O de self-attention y las LayerNorm del encoder y del decoder están compartidos, mientras que los pesos FFN permanecen independientes. La proyección cross-modal inversa se define como la transpuesta de la proyección hacia delante, lo que reduce el número de parámetros entrenables y refuerza la consistencia bidireccional.

El modelo se describe como el checkpoint completo asociado al trabajo "Unifying protein de novo design and comprehension by bridging natural and molecular languages". Los tokenizadores se distribuyen por separado: `Rostlab/prot_t5_xl_uniref50` para secuencias proteicas y `google-t5/t5-base` para texto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. Tampoco se documenta ningún mecanismo de decodificación especulativa o atención lineal.

## Capacidades

- Anotación funcional de proteínas (protein-to-text): dada una secuencia de aminoácidos, genera una descripción textual de su función.
- Diseño de secuencias proteicas condicionado por texto (text-to-protein): dada una descripción en lenguaje natural, genera una secuencia proteica candidata.
- Adaptación mediante LoRA: existen adaptadores publicados, como el de PETase, que permiten especializar el backbone a tareas concretas.
- Procesamiento bidireccional en un mismo modelo: comparte representaciones entre ambas direcciones en lugar de usar dos sistemas independientes.
- Soporte de inferencia en FP32 y bfloat16 (este último en GPUs compatibles).
- Sin capacidades documentadas de tool calling, agentes, visión o audio.

## Casos de uso

- Anotación a gran escala de bases de datos metagenómicas: procesar secuencias proteicas en lote con el modo protein-to-text para generar descripciones funcionales preliminares que después se validan con herramientas de homología.
- Priorización de candidatos en pipelines de diseño de enzimas: usar text-to-protein con una descripción de la actividad deseada (por ejemplo, una enzima que degrade un sustrato concreto) para generar secuencias candidatas que se filtran posteriormente con AlphaFold o docking.
- Fine-tuning con LoRA para familias proteicas específicas: partir del backbone congelado y entrenar adaptadores pequeños sobre un subconjunto etiquetado, como demuestra el adaptador PETase distribuido por CladeTeam.
- Generación de descripciones para curación de anotaciones en repositorios tipo UniProt: usar protein-to-text como generador de borradores de anotación que un curador humano revisa.
- Búsqueda semántica inversa sobre catálogos de proteínas: convertir cada secuencia en descripción textual con protein-to-text y aplicar recuperación basada en embeddings de texto para localizar proteínas con funciones parecidas.
- Exploración de espacio de diseño condicionado en investigación: generar variantes de una secuencia base dado un texto que describa cambios funcionales deseados (estabilidad, especificidad de sustrato) para su posterior cribado experimental.
- Adaptación a dominios específicos con LoRA sin rediseñar la arquitectura: reentrenar un adaptador para una tarea nueva (clasificación funcional, generación condicionada) manteniendo el tronco compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32: alrededor de 6,2 GB solo para los pesos (1.543.755.776 parámetros a 4 bytes), más overhead de activaciones; se recomienda reservar al menos 8-10 GB.
- VRAM estimada en bfloat16: aproximadamente 3,1 GB para los pesos; cabe en GPUs consumer con 8 GB o más (RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090).
- GPU recomendadas: A100, H100 o L40S para inferencia en lote; RTX 4090 para desarrollo y pruebas puntuales.
- Cabe en GPU consumer siempre que se use bfloat16 o FP32 con al menos 10 GB de VRAM disponibles.
- Opciones de despliegue: el modelo requiere el runtime propio de Ouroboros (`CladeTeam/ouroboros`), no funciona con `AutoModel.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bidireccional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-1.2B | ~1.242 M entrenables (1.544 M serializados) | 512 tokens | Sí (texto ↔ proteína) | no disponible | Hugging Face + runtime propio |
| ProtT5-XL-UniRef50 | ~3 B | 512 tokens | No (solo protein-to-text) | no disponible en la información | Hugging Face |
| ProGen2 | entre 151 M y 6,4 B | no disponible | No (solo generación) | no disponible en la información | Hugging Face |
| ESM-2 | entre 8 M y 15 B | 512 tokens | No (representaciones) | no disponible en la información | Hugging Face |

Nota: la comparativa se basa en categorías generales de modelos de proteínas; no se dispone de resultados de benchmarks de Ouroboros que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si está permitido el uso comercial.
- Solo soporta inglés (`en`) en la parte textual.
- Contexto limitado a 512 tokens, insuficiente para proteínas largas por encima de ese número de residuos sin truncado.
- El modelo requiere el runtime específico de CladeTeam; no es compatible con la API estándar de Transformers.
- Los tokenizadores se distribuyen por separado y deben referenciarse manualmente.
- Las secuencias generadas y las anotaciones requieren evaluación específica de la tarea: la model card advierte explícitamente de que se necesita validación aguas abajo.
- Al ser un modelo de tamaño moderado (1,2 B), es previsible una tasa apreciable de secuencias inviables o anotaciones imprecisas; conviene filtrar con comprobaciones estructurales y de homología.
- Modelo con 0 descargas y 0 likes en el Hub en el momento del análisis: no hay evidencia pública de uso extendido ni validación independiente.
- No hay información publicada sobre datos de entrenamiento, sesgos o régimen de reproducción.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Adaptador LoRA PETase: https://huggingface.co/CladeTeam/Ouroboros-1.2B-PETase
- Repositorio de código: https://github.com/CladeTeam/ouroboros
- Tokenizer proteico: https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Tokenizer textual: https://huggingface.co/google-t5/t5-base
