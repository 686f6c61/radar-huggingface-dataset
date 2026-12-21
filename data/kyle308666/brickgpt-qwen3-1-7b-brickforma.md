# Kyle308666/BrickGPT-Qwen3-1.7B-BrickForma

## Resumen

BrickForma es un modelo de lenguaje causal derivado de Qwen3-1.7B mediante la fusión de un adaptador LoRA, desarrollado por investigadores de Maynooth University (Ruizhe Lu, HuiKai Lin, Zichen Xu, Enze Wu, Shijun Wang y Qian Xiao). Su propósito es convertir descripciones textuales en inglés o chino en secuencias de colocación de ladrillos sobre una rejilla de 48 × 48 × 48, orientadas a la generación de ensamblajes tipo LEGO/LDraw.

El modelo no genera mallas 3D directamente: produce una lista de posiciones y dimensiones de ladrillo (11 tamaños y 20 huellas orientadas), que un solucionador separado puede reorganizar para garantizar conectividad y exportar a LDraw. La propuesta es "cristalizar" conocimiento geométrico de LLM grandes en un modelo pequeño de 1.7B parámetros, entrenado con el dataset bilingüe BrickForma-DataSet (21 categorías de objetos, cinco niveles de detalle).

Es relevante porque demuestra que un modelo de 1.7B puede abordar una tarea de razonamiento geométrico estructurado con una receta de entrenamiento relativamente asequible (8 GPU RTX 4090D, ~25,3 horas), y porque publica el código, el dataset y el adaptador LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-1.7B) con pesos LoRA fusionados |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (checkpoint fusionado, tokenizer, adaptador LoRA separado y estado de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer causal, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento usa AdamW con tasa de aprendizaje 1e-4, decaimiento coseno, 100 pasos de warm-up, 3 épocas, tamaño de lote efectivo 8 y 8.192 tokens por secuencia, en precisión BF16 con gradient checkpointing y secuencias desempaquetadas. Se ejecutó en 8 NVIDIA RTX 4090D durante aproximadamente 25,3 horas.

Los datos provienen de BrickForma-DataSet, con descripciones bilingües en cinco niveles de detalle para 21 categorías de objetos. Cada registro enlaza un par de captions con un modelo voxel de origen; el pipeline convierte formas voxel en disposiciones de ladrillo mediante colocación greedy y búsqueda de cobertura exacta, verificando después la conectividad y auditando los registros exportados. El split reportado es 90/10 a nivel de modelo con semilla 42, y el checkpoint seleccionado alcanzó una pérdida de validación de 0,0308 en el paso 79.000. La model card advierte de que el manifiesto original del split no está disponible, por lo que una nueva ejecución puede producir resultados distintos.

La entrada se formatea con la instrucción del proyecto y la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think deshabilitadas). La salida es una colocación por línea, por ejemplo `1x2 (0,0,0)`, donde la primera dimensión abarca Y, la segunda X y cada ladrillo mide una unidad en Z; todas las celdas ocupadas deben quedar entre 0 y 47 en cada eje.

## Capacidades

- Generación de texto estructurado: produce secuencias de colocación de ladrillos a partir de descripciones en inglés o chino.
- Generación de geometría de ensamblaje: 11 tamaños de ladrillo y 20 huellas orientadas sobre rejilla 48 × 48 × 48.
- Razonamiento geométrico: el modelo predice dimensiones y posiciones; un solucionador externo puede refinar la conectividad del ensamblaje.
- Soporte bilingüe (inglés y chino) en las instrucciones de entrada.
- Integración con el ecosistema Transformers y con text-generation-inference / endpoints compatibles.
- Modo de razonamiento desactivado en la plantilla de chat de Qwen3 (etiquetas think deshabilitadas).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas generales.

## Casos de uso

- Generación de modelos de ladrillo para aficionados: a partir de una descripción como "una pajarera con tejado inclinado y entrada redonda", el modelo produce la secuencia de colocaciones que el solucionador convierte en un archivo LDraw inspeccionable en un visor 3D.
- Prototipado rápido de ensamblajes en investigación: permite estudiar cómo un LLM pequeño representa conocimiento geométrico y de planificación de ensamblaje, con código y dataset abiertos para reproducir experimentos.
- Educación y divulgación: generar instrucciones de construcción paso a paso a partir de descripciones textuales para talleres o materiales didácticos de robótica y diseño.
- Integración en pipelines de diseño asistido: el modelo puede actuar como primer generador de propuestas de ensamblaje que un solucionador de cobertura exacta refina y audita antes de exportar.
- Evaluación comparativa de text-to-3D: sirve como referencia pequeña frente a BrickGPT o BrickNet para medir cuánto rendimiento geométrico se conserva al reducir el tamaño del modelo.
- Generación bilingüe de contenido: producir descripciones y ensamblajes coherentes en inglés y chino para catálogos o demos multilingües.
- Investigación sobre ajuste LoRA eficiente: el repositorio incluye el adaptador y el script de entrenamiento, útil como caso de estudio de ajuste de un modelo de 1.7B para una tarea estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparación cualitativa con BrickGPT y BrickNet (imagen de comparación con mesa, sillón y pajarera en cinco niveles de prompt), pero no se proporcionan métricas numéricas en la información disponible. El único dato cuantitativo reportado es la pérdida de validación de 0,0308 en el paso 79.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,5 GB e incluye checkpoint fusionado, tokenizer, adaptador LoRA y estado de entrenamiento. El ejemplo oficial usa `device_map="auto"` con bfloat16 si la GPU lo soporta y float32 en caso contrario.
- GPU recomendadas: el entrenamiento se realizó en 8 NVIDIA RTX 4090D; para inferencia, una GPU consumer con soporte bfloat16 es suficiente según el ejemplo oficial.
- Cabe en GPU consumer: sí, el ejemplo de la model card está pensado para ejecutarse con `device_map="auto"` en una única GPU.
- Opciones de despliegue: Transformers (ejemplo oficial), text-generation-inference y endpoints compatibles según los tags del repositorio. No se documentan recetas para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo oficial fija `max_new_tokens=8192` con decodificación greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrickForma (Qwen3-1.7B) | 1.7B | No disponible | Text-to-brick (LDraw) | No disponible | Hugging Face + GitHub |
| BrickGPT | No disponible | No disponible | Text-to-brick | No disponible | Hugging Face (AvaLovelace/BrickGPT) |
| BrickNet | No disponible | No disponible | Text-to-brick | No disponible | No disponible en la informacion proporcionada |

La model card incluye una comparación visual entre BrickForma, BrickGPT y BrickNet con los mismos prompts en cinco niveles de detalle, pero no se aportan cifras de parámetros, contexto ni licencia de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- La salida del modelo es una secuencia de colocaciones sin garantía de conectividad; requiere un solucionador externo para reorganizar los ladrillos y un paso de auditoría (`audit.json`) para detectar errores geométricos.
- Todas las celdas ocupadas deben quedar entre 0 y 47 en cada eje; las predicciones fuera de ese rango son inválidas.
- El manifiesto original del split de entrenamiento no está disponible, por lo que la reproducibilidad exacta de los resultados no está garantizada.
- La licencia no está indicada en la información disponible; debe verificarse antes de cualquier uso comercial.
- El recuento de parámetros está sin verificar y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El modelo está orientado a investigación en generación text-to-brick y planificación de ensamblaje; no se documentan garantías para otros dominios.
- Riesgo de alucinación geométrica: el modelo puede generar colocaciones solapadas, flotantes o fuera de rejilla, motivo por el que existe el paso de auditoría y refinamiento.
- Soporte lingüístico limitado a inglés y chino según la model card; no se documentan otros idiomas.
- El modo de razonamiento de Qwen3 debe desactivarse (etiquetas think deshabilitadas) para el formato de entrada esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kyle308666/BrickGPT-Qwen3-1.7B-BrickForma
- Adaptador LoRA: https://huggingface.co/Kyle308666/BrickGPT-Qwen3-1.7B-BrickForma/tree/main/lora_adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/VergilLLLL/BrickForma-DataSet
- Código: https://github.com/VergiLu/BrickForma
- Script de entrenamiento: https://github.com/VergiLu/BrickForma/blob/main/train.py
- BrickGPT: https://huggingface.co/AvaLovelace/BrickGPT
