# alea-institute/alea-qwen35-1b-foundations-v2-125b

## Resumen
ALEA Qwen 3.5 1.07B Foundations v2 (125B) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 1.072 millones de parametros totales (364 millones activos) publicado por alea-institute en Hugging Face. Se trata de un run experimental de preentrenamiento que parte de un "warm-start expanded run" (16 capas, 32 expertos) desde el paso cero de la familia foundations-v2, entrenado sobre el curriculum smoothstep del dataset alea-institute/alea-foundations con 125.000 millones de tokens y tokenizador SW64K nativo de 65.536 entradas.

El modelo sigue una arquitectura hibrida que alterna capas GatedDeltaNet (estado recurrente lineal) y capas de atencion completa en un patron [3x GatedDeltaNet, 1x FullAttn] repetido cuatro veces, con un ancho de 1.280 en el bloque Transformer. Su relevancia actual radica en que ejemplifica la tendencia de modelos MoE compactos con mecanismos de atencion hibrida, pensados para entornos experimental y de investigacion sobre recepciones de router, curriculum de entrenamiento y eficiencia en inferencia con baja activacion de parametros.

La informacion publica disponible es escasa: la model card apenas documenta la arquitectura, el tokenizador y las notas de carga, sin resultados de benchmarks, idiomas declarados ni licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: [3x GatedDeltaNet, 1x FullAttn] x 4 (16 capas), width 1.280 |
| Parametros totales | 1.071.972.288 |
| Parametros activos | 364.183.488 |
| Longitud de contexto | 65.536 (vocabulario SW64K de 65.536 entradas); ventana de contexto efectiva no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (cargable con transformers; safetensors presumible pero no confirmado) |

## Arquitectura y entrenamiento
El modelo combina capas recurrentes lineales GatedDeltaNet con capas de atencion completa en proporcion 3:1, una estructura pensada para obtener capacidad de contexto largo con un coste computacional reducido en comparacion con la atencion clasica. En cada bloque hay 32 expertos enrutados con top-2 activacion y dimension de feed-forward `ff=384`, ademas de un experto compartido de `ff=768`. El vocabulario es SW64K con embeddings no ligados (65.536 entradas) y tokens especiales nativos: 0=<|start|>, 1=<|end|>, 2=<|pad|>, 7=<|eot|>, 8=<|system|>, 9=<|user|> y 10=<|assistant|>.

El entrenamiento parte de un warm-start expandido desde el paso cero de foundations-v2, sobre el curriculum smoothstep de 125B tokens del dataset alea-institute/alea-foundations. El balanceo del router se realiza mediante sesgo auxiliar sin termino auxiliar (auxiliary-free router bias balancing), una tecnica que evita la perdida auxiliar tipica de MoE. Las notas de carga indican que se debe usar `PreTrainedTokenizerFast.from_pretrained` para garantizar la pre-tokenizacion exacta SW64K y la paridad con `apply_chat_template`, y detener la generacion con `eos_token_id=[7, 1]` para conversacion o `eos_token_id=1` para tareas de completado y documento. No se documentan fases de RLHF, DPO ni SFT.

## Capacidades
- Generacion de texto autoregresiva con pipeline `text-generation` en la libreria transformers.
- Razonamiento y completado de documentos, con soporte nativo de plantilla de chat mediante los tokens especiales system/user/assistant.
- Posible soporte de tool calling a traves de los tokens especiales nativos, aunque no se documenta de forma explicita.
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Capacidades especiales: no disponibles (sin modo thinking, vision ni audio documentados).
- Experimental: etiqueta `experimental` en la model card, orientada a investigacion en arquitectura y entrenamiento mas que a uso en produccion.

## Casos de uso
- Investigacion sobre arquitecturas MoE hibridas: el modelo sirve como referencia reproducible para estudiar el patron 3:1 de GatedDeltaNet y atencion completa con 32 expertos y top-2.
- Estudio de enrutamiento sin perdida auxiliar: permite analizar el comportamiento de auxiliary-free router bias balancing con los 32 expertos enrutados.
- Experimentos de curriculum smoothstep: ofrece un checkpoint alineado con el schedule de 125B tokens para comparar con otros pasos del mismo curriculum.
- Evaluacion de tokenizacion SW64K: util para probar pipelines que dependen de la paridad exacta de pre-tokenizacion y plantilla de chat con `PreTrainedTokenizerFast`.
- Prototipado de modelos compactos con baja activacion: con 364M parametros activos y embeddings no ligados de 65.536 entradas, es adecuado para tests de inferencia con presupuesto reducido de computo.
- Base para fine-tuning controlado: al ser un run warm-start experimental, se usa como punto de partida en investigacion sobre expansion de capas y expertos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 1.072M parametros totales, en FP16 rondaria los 2,1 GB de pesos; en INT8 aproximadamente 1,1 GB; en INT4 cerca de 0,5 GB. La activacion de 364M parametros reduce la carga por token.
- GPU recomendadas: GPU consumer de gama media y alta (por ejemplo RTX 3090/4090) sobran para los pesos en precision reducida; para FP16 se recomienda una GPU con 8-16 GB de VRAM. GPU de datacenter como A100 o H100 no son necesarias.
- Caben en consumer GPU en cuantizaciones de 8 y 4 bits, y probablemente en FP16 en tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se confirma soporte de llama.cpp, vLLM, Ollama ni TGI, y el formato de pesos no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma familia, tamano o tarea. No se dispone de datos de rendimiento para establecer comparaciones fiables.

## Limitaciones y advertencias
- Licencia no declarada: no puede asumirse uso comercial; debe verificarse con el autor antes de cualquier despliegue productivo.
- Modelo marcado como experimental: no hay garantias de estabilidad, calidad ni soporte.
- Sin benchmarks publicados: no se puede evaluar su rendimiento frente a alternativas.
- Idiomas no declarados: el comportamiento multilingue es desconocido; el curriculum y el tokenizador SW64K estan orientados a un uso no especificado.
- Ventana de contexto efectiva no documentada: aunque el vocabulario tiene 65.536 entradas y el modelo se entrena con tokens especiales de chat, la longitud de contexto real no se indica; no conviene asumir el valor del vocabulario como ventana.
- Riesgo de alucinacion: al ser un modelo de preentrenamiento sin fases de alineamiento documentadas (sin RLHF/DPO/SFT), es propenso a generar contenido incoherente o inventado en usos conversacionales.
- Notas de carga criticas: usar `PreTrainedTokenizerFast.from_pretrained` y `eos_token_id=[7, 1]` en conversacion o `eos_token_id=1` en completado; ignorarlas puede degradar la paridad del chat.
- Sesgos conocidos: no disponibles, aunque el dataset de entrenamiento (alea-foundations) no describe su composicion en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-1b-foundations-v2-125b
- Dataset: https://huggingface.co/datasets/alea-institute/alea-foundations/tree/747b78e711e6dab6367ef55469c99da25ed3c1dd
- Resultados de busqueda web no relacionados con el modelo: www.aleaoffice.com (mobiliario), www.mathalea.fr (ejercicios de matematicas), aleaonline.com (videojuego roguelite). No son enlaces tecnicos del modelo y se incluyen solo por fidelidad a la busqueda.
