# baiyunquan/ElectronicQwen

## Resumen

ElectronicQwen es una coleccion de modelos de lenguaje afinados a partir de Qwen/Qwen3.5-0.8B, desarrollada por baiyunquan (Universidad de Zhengzhou) para tareas industriales de reconocimiento de etiquetas OCR con ruido en componentes electronicos y arbitraje de exclusion de hardware. El repositorio incluye dos variantes: `v1-0.8b/`, un modelo unificado recomendado que combina extraccion y arbitraje en una sola red ajustada con LoRA en BF16, y `v1/`, un conjunto de dos modelos independientes (Extractor en Stage 1 y Reranker en Stage 2) en formato GGUF.

El modelo resuelve dos problemas concretos: extraer informacion estructurada en JSON a partir de texto OCR ruidoso de etiquetas de componentes, y arbitrar entre candidatos de hardware aplicando reglas de exclusion. Su relevancia radica en que demuestra que un modelo de aproximadamente 0,8 mil millones de parametros, afinado con LoRA de rango bajo, puede alcanzar tasas de validez JSON del 100 % en extraccion y una precision de decision del 96,7 % en arbitraje sobre conjuntos de prueba independientes, lo que lo hace viable en entornos de recursos limitados.

La arquitectura subyacente es la del modelo base Qwen3.5-0.8B (transformer denso), con adaptadores LoRA (r=16, alpha=32) entrenados sobre 37.356 muestras multtarea. La licencia Apache 2.0 y la disponibilidad en Safetensors y GGUF facilitan su despliegue tanto en servidores como en equipos locales mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-0.8B) con adaptadores LoRA |
| Parametros totales | No disponible (el modelo base es de 0,8B; el recuento exacto del adaptador no se especifica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parametros. Sobre el se aplican adaptadores LoRA con rango 16 y alpha 32, entrenados en BF16. El entrenamiento de la variante unificada `v1-0.8b` utiliza 37.356 muestras multtarea: 28.716 de extraccion (Stage 1) y 2.160 de arbitraje (Stage 2) con sobremuestreo x4 y mezcla aleatoria.

La configuracion de optimizacion emplea `adamw_8bit`, tasa de aprendizaje de 2e-4, weight decay de 0,01, 50 pasos de warmup lineal seguidos de decaimiento coseno, tamano de lote efectivo de 16 y un epoch completo (2.335 pasos). La perdida de entrenamiento descendio de 1,550 en el paso 20 a 0,172 en el paso 2.320, mientras que la perdida de validacion bajo de forma monotona desde 0,287 en el paso 300 hasta 0,2309. La variante `v1/` mantiene dos modelos separados (Extractor y Reranker) en lugar de uno unificado.

## Capacidades

- Extraccion de informacion estructurada en formato JSON a partir de texto OCR ruidoso de etiquetas de componentes electronicos.
- Arbitraje de decision entre candidatos de hardware aplicando reglas de exclusion (tarea de reranking).
- Generacion de texto en chino e ingles.
- Salida JSON con validacion estricta (100 % de validez en extraccion sobre el conjunto de prueba).
- Capacidad de razonamiento multi-paso limitada por el tamano del modelo base (0,8B).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible.
- Capacidades de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- **Extraccion de datos de etiquetas de componentes en linea de produccion**: el modelo procesa texto OCR ruidoso de etiquetas (referencias, valores, tolerancias, codigos de lote) y devuelve JSON estructurado con una tasa de validez del 100 % en pruebas, lo que permite alimentar bases de datos de inventario sin intervencion manual.
- **Arbitraje de seleccion de componentes en diseno de hardware**: dado un conjunto de candidatos y reglas de exclusion, el modelo selecciona el componente adecuado con una precision del 96,7 %, util en flujos de diseno asistido o validacion de listas de materiales.
- **Integracion en pipelines de gestion de repuestos (PartShelf)**: el repositorio asociado PartShelf demuestra el uso del modelo como modulo de extraccion y arbitraje dentro de un sistema de catalogacion de piezas, con despliegue local via llama.cpp.
- **Clasificacion y normalizacion de inventario en almacenes**: el modelo puede normalizar descripciones heterogeneas de componentes a un esquema comun, reduciendo duplicados y errores de catalogacion en entornos con recursos de computo limitados.
- **Despliegue en entornos de borde (edge)**: con cuantizacion Q4_K_M y un modelo base de 0,8B, la inferencia cabe en equipos sin GPU dedicada, lo que permite ejecutar la extraccion directamente en terminales de almacen o lineas de inspeccion.
- **Validacion automatizada de documentos tecnicos**: el modelo puede verificar que las etiquetas extraidas cumplen reglas de exclusion definidas por el usuario, actuando como filtro previo antes de la revision humana.
- **Generacion de conjuntos de datos sinteticos de etiquetas**: el modelo afinado puede servir como generador de ejemplos JSON validos para aumentar datasets de entrenamiento de otros sistemas OCR.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado |
|---|---|---|
| Stage 1: extraccion | Validez JSON | 100,0 % |
| Stage 1: extraccion | Tasa de coincidencia de consulta | 93,3 % |
| Stage 2: arbitraje | Validez JSON | 96,7 % |
| Stage 2: arbitraje | Precision de decision | 96,7 % |

Los resultados corresponden a conjuntos de prueba independientes de 30 muestras cada uno. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 0,8B en BF16 (1,45 GB para el GGUF unificado) y cuantizacion Q4_K_M, el peso en memoria se reduce considerablemente.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, es compatible con GPU de consumo (RTX 3060, RTX 4090) y con inferencia en CPU.
- Cabe en GPU de consumo: si, dado el tamano del modelo base (0,8B) y la disponibilidad de cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (se incluyen archivos GGUF y Modelfile), Ollama (Modelfile.unified, Modelfile.extractor, Modelfile.reranker), Safetensors para frameworks compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ElectronicQwen (v1-0.8b) | ~0,8B (base) + LoRA | No disponible | Apache 2.0 | Safetensors, GGUF | Afinado para OCR de componentes y arbitraje |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Apache 2.0 | Safetensors | Modelo generalista sin afinado de dominio |
| Alternativas de 0,8B para extraccion JSON | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio muy concreto (etiquetas OCR de componentes electronicos y arbitraje de exclusion); su rendimiento fuera de ese dominio no esta documentado.
- El tamano del modelo base (0,8B) limita la capacidad de razonamiento complejo y de generalizacion a tareas no vistas durante el afinado.
- Los conjuntos de prueba independientes son pequenos (30 muestras por tarea), por lo que las metricas reportadas tienen un margen de incertidumbre amplio.
- El modelo solo soporta chino e ingles; no hay soporte documentado para otros idiomas.
- La longitud de contexto no esta especificada, lo que impide garantizar el manejo de documentos largos.
- Riesgo de alucinacion en la generacion de campos JSON no presentes en el texto OCR de entrada; se recomienda validacion posterior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe cumplir tambien su propia licencia (Apache 2.0 segun la informacion disponible).
- El recuento de parametros del adaptador no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se han publicado datos sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baiyunquan/ElectronicQwen
- Dataset asociado: https://huggingface.co/datasets/baiyunquan/ElectronicQwen-Dataset
- Repositorio de codigo PartShelf: https://github.com/baiyunquan/PartShelf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
