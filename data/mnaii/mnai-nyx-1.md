# MNAII/mnai-nyx-1

## Resumen

MNAI Nyx 1 es un repositorio de código de entrenamiento publicado por MNAII bajo el identificador `MNAII/mnai-nyx-1`. No contiene pesos preentrenados: es una plantilla de 504.508.754.192 parámetros (504,5B) que el usuario debe entrenar desde cero en su propio clúster. El modelo objetivo es un transformer multimodal any-to-any (texto, imagen y audio de entrada y salida) con arquitectura Llama decoder (GQA, SwiGLU, RoPE, RMSNorm), un codificador ViT para visión, un decodificador de imagen DiT y codificador/decodificador de audio.

La propuesta del autor es radical: el repositorio incluye el modelo, el pipeline de datos y el tokenizador, pero ningún checkpoint. El entrenamiento se plantea sobre el corpus completo de FineWeb (15 billones de tokens) más FineWeb-Edu, con opción de mezcla por dominios (web, libros, código, académico y sintético). El núcleo de texto es de 496,4B parámetros, con 8.192 tokens de contexto, 112 capas y dimensión oculta de 20.480.

Es relevante como artefacto de ingeniería (FSDP, MoE opcional, cuantización GGUF, análisis de escalado Chinchilla), pero no como modelo utilizable de forma inmediata: sin entrenamiento previo, no produce ninguna capacidad funcional. La licencia es MIT y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama decoder (GQA, SwiGLU, RoPE, RMSNorm) + ViT + DiT + audio encoder/decoder |
| Parametros totales | 504.508.754.192 (504,5B): texto 496,4B + visión 1,94B + decodificador imagen 5,82B + audio 0,37B |
| Parametros activos | 496,4B en denso; 891,0B por token en variante MoE (8 expertos, top-2, 3.258,6B totales) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M (~273 GB) y Q8_0 (~496 GB) vía llama.cpp; bf16 ~1 TB |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors/PyTorch para el checkpoint completo; GGUF solo para el núcleo de texto |

Otros datos técnicos: dimensión oculta 20.480, 112 capas, 160 cabezas de consulta y 8 de clave/valor, FFN de 57.344, vocabulario de 152.064 tokens, embeddings atados.

## Arquitectura y entrenamiento

El bloque base es un transformer decoder estilo Llama, lo que permite que el conversor estándar de llama.cpp genere GGUF a partir de un checkpoint entrenado. Sobre ese núcleo se acoplan módulos específicos de modalidad: un codificador ViT para imagen de entrada, un decodificador DiT para imagen de salida y un par codificador/decodificador de audio. La variante MoE sustituye cada MLP SwiGLU por una capa `MoELayer` con router top-2 sobre 8 expertos y pérdida auxiliar de balanceo de carga.

El entrenamiento previsto usa FSDP sobre el corpus FineWeb completo (15T tokens) más FineWeb-Edu, intercalados 80/20. El pipeline (`data.py`) aplica filtrado (documentos de menos de 200 caracteres, boilerplate, baja proporción de letras), deduplicación exacta por SHA-256 y casi-duplicados por shingles de 8 palabras con similitud Jaccard, y permite mezclas por dominio (web 50%, libros 15%, código 15%, académico 10%, sintético 10%). Incluye generación de datos sintéticos a partir de checkpoints intermedios y un script `scaling.py` que ajusta una ley de potencia tipo Chinchilla sobre modelos proxy de 1M, 5M y 20M parámetros. No se documenta RLHF, DPO ni ninguna fase de alineación.

## Capacidades

- El repositorio no incluye pesos entrenados, por lo que no hay capacidades funcionales verificables hoy.
- El diseño objetivo contempla entrada y salida en texto, imagen y audio (any-to-any).
- Generación de texto y razonamiento sobre el núcleo Llama de 496,4B parámetros, condicionado a que el usuario complete el entrenamiento.
- Codificación de imagen (ViT) y generación de imagen (DiT) como módulos acoplados.
- Codificación y decodificación de audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés declarado.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación en entrenamiento a gran escala: el repositorio sirve como esqueleto reproducible para estudiar FSDP, sharding y estabilidad en un modelo de 500B, usando los scripts de escalado como validación previa.
- Estudio comparativo denso vs MoE: permite medir empíricamente el coste de routing y balanceo de expertos frente a un denso equivalente, con conteo de parámetros sin asignar memoria (`python model.py --moe-experts 8 --moe-topk 2`).
- Construcción de pipelines de datos a escala web: `data.py` implementa filtrado, deduplicación y mezcla por dominios reutilizable en otros proyectos que ingieran FineWeb o corpus similares.
- Generación de datos sintéticos: `synthetic.py` permite que un checkpoint intermedio produzca texto de entrenamiento adicional, útil para estudiar dinámicas de autoentrenamiento.
- Cuantización y despliegue en llama.cpp: `quantize.py` genera GGUF Q4_K_M y Q8_0 desde cualquier checkpoint, incluso de prueba, para validar la cadena de conversión antes de invertir en un entrenamiento completo.
- Formación y docencia: el material documenta de extremo a extremo el ciclo de vida de un modelo frontera (datos, arquitectura, escalado, cuantización) sin requerir acceso a pesos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos entrenados ni evaluaciones sobre MMLU, HumanEval, GSM8K u otros conjuntos. `scaling.py` produce predicciones de pérdida por ley de potencia, no métricas de tarea.

## Requisitos de hardware

- Entrenamiento: el checkpoint en bf16 ocupa aproximadamente 1 TB; el entrenamiento requiere un clúster multi-nodo con FSDP (el ejemplo de la model card usa 8 procesos por nodo y 32 nodos para la variante MoE).
- Inferencia en bf16: no viable en hardware de consumo; requiere agregados de GPU de alta capacidad.
- Inferencia cuantizada: Q4_K_M ~273 GB y Q8_0 ~496 GB para el núcleo de texto, tamaños que exceden la VRAM de cualquier GPU de consumo individual.
- GPU recomendadas: no disponible de forma explícita; por tamaño, se requiere hardware tipo A100/H100 en configuración multi-GPU.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en ninguna cuantización publicada.
- Despliegue: llama.cpp para el núcleo de texto en GGUF; PyTorch para los módulos multimodales. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos incluidos | Licencia | Multimodal |
|---|---|---|---|---|---|
| MNAI Nyx 1 | 504,5B (496,4B texto) | 8.192 | No (solo código) | MIT | Sí (texto, imagen, audio) |
| Llama 3.1 405B | 405B | 128.000 | Sí | Llama 3.1 Community | No |
| Qwen2.5 72B | 72B | 131.072 | Sí | Apache 2.0 | No |

La comparación es estructural: MNAI Nyx 1 es el único de los tres que no distribuye pesos y el único con contexto de 8.192 tokens, muy por debajo de las alternativas citadas. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- No contiene pesos preentrenados: sin un entrenamiento completo por parte del usuario, el modelo no genera ninguna salida útil.
- El coste de entrenamiento a 504,5B parámetros es prohibitivo para la mayoría de equipos; la model card no cuantifica horas-GPU ni presupuesto.
- Contexto de solo 8.192 tokens, corto frente a los estándares actuales de 128K o más.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- No se documenta alineación (RLHF/DPO), por lo que un checkpoint entrenado solo con datos web heredaría sesgos y toxicidad del corpus sin mitigación.
- Riesgo elevado de alucinación en cualquier checkpoint resultante, al no existir fase de ajuste supervisado documentada.
- La cuantización GGUF cubre solo el núcleo de texto; los módulos de imagen y audio permanecen en PyTorch y no se benefician de llama.cpp.
- El pipeline de datos requiere descargar y procesar 15 TB de texto; la infraestructura de almacenamiento y red no está cuantificada.
- La licencia MIT permite uso comercial, pero la ausencia de pesos y de evaluación impide certificar calidad o seguridad en producción.
- El repositorio tiene 48 descargas y 2 likes en el momento de la consulta, sin evidencia de que alguien haya completado el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MNAII/mnai-nyx-1
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
