# Dineshraj-Dhanapathy/threadmind-qwen35-4b-lora

## Resumen

ThreadMind Qwen3.5-4B LoRA es un adaptador LoRA de investigación desarrollado por Dineshraj-Dhanapathy sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo autónomo: el repositorio contiene únicamente los pesos del adaptador (0,2 GB) y requiere cargar el modelo base en la revisión concreta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` sobre la que fue evaluado. Su propósito es la reconstrucción de conocimiento científico a partir de registros de investigación fragmentados: dado un conjunto de 3 a 6 registros, devuelve un JSON estructurado con afirmaciones, estado de la evidencia, relaciones entre registros, contradicciones, limitaciones y preguntas abiertas.

El adaptador se entrenó mediante ajuste supervisado con LoRA gestionado por Adaption AutoScientist, con un recetario de r 32, alpha 64, dropout 0,05 y adaptadores en todas las proyecciones de atención y MLP. La relevancia actual del proyecto es metodológica: demuestra un flujo de trabajo de generación de datos sintéticos, entrenamiento y evaluación de un adaptador especializado en extracción de evidencia y vinculación de relaciones, con métricas internas publicadas de forma transparente.

Se trata explícitamente de un prototipo de investigación entrenado y evaluado únicamente con datos sintéticos generados por plantillas. El propio autor advierte que no está listo para producción y que no se ha medido su rendimiento sobre documentos de investigación reales. El pipeline declarado es image-text-to-text y el único idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (atención completa en 8 capas, MLP en las 32 capas) |
| Parametros totales | No disponible para el adaptador (256 tensores F32: 128 lora_A + 128 lora_B); modelo base de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors F32; cuantización aplicable al modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere transformers 5.27.0 y peft 0.22.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer del que la model card no detalla la arquitectura interna más allá de indicar que tiene 32 capas y que 8 de ellas usan atención completa. El LoRA se inserta en todas las proyecciones de atención y MLP (`q, k, v, o, gate, up, down_proj`) de esas capas, con rango 32, alpha 64 y dropout 0,05. El entrenamiento fue un ajuste supervisado de instrucciones gestionado por Adaption AutoScientist (run `dc3d7dda-b817-4464-b462-9a21514cf09d`), con búsqueda de recetario en 3 de 3 iteraciones, 4 épocas, learning rate 1e-4, schedule coseno y warmup 0,05, totalizando 84 pasos. La pérdida de evaluación registrada por el entrenador pasó de 0,0547 a 0,0044, aunque el split de evaluación usado por AutoScientist no está documentado y no coincide con el benchmark ThreadMind.

El conjunto de entrenamiento, `threadmind_train_v1`, consta de 1.020 registros sintéticos (100 del generador v1 y 920 del generador v2), repartidos en 5 categorías de 204 registros cada una (vinculación de relaciones, extracción de afirmaciones y evidencia, hallazgos conflictivos, limitaciones y seguimiento, evidencia ausente e incertidumbre) y 7 dominios (física, machine learning, ciencias ambientales, biología, inteligencia artificial, informática e interdisciplinar). Ningún registro corresponde a publicaciones, autores, datasets o DOI reales. No se usaron para entrenamiento las salidas de Adaption Invent, Adapt o Expand, que fallaron las comprobaciones de esquema y grounding de ThreadMind.

## Capacidades

- Reconstrucción de conocimiento a partir de 3 a 6 registros de investigación fragmentados, devolviendo un único JSON estructurado.
- Extracción de afirmaciones y clasificación de su estado de evidencia.
- Etiquetado de relaciones entre registros: `supports`, `contradicts`, `extends`, `replicates`, `critiques`, `uses_same_method`, `follow_up`, `unrelated`, `insufficient_evidence`.
- Detección de contradicciones, limitaciones, progresión de la investigación y preguntas sin resolver.
- Citación obligatoria de los identificadores de registro suministrados en cada elemento de la salida.
- Distinción entre evidencia y especulación, con marcado explícito de evidencia insuficiente.
- Generación de JSON estrictamente válido (1.000 de validez estricta en el benchmark sintético).
- Capacidad multimodal declarada por el pipeline image-text-to-text del modelo base, aunque el adaptador se entrenó y evaluó solo con texto.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Revisión sistemática asistida: dado un conjunto de 3 a 6 resúmenes de estudios, el adaptador devuelve un JSON con afirmaciones, evidencia y relaciones, útil como primer borrador de una tabla de síntesis que un revisor humano valida después.
- Detección de contradicciones en literatura: el etiquetado `contradicts` y el campo de contradicciones permiten señalar pares de estudios con hallazgos opuestos dentro de un lote acotado de registros.
- Extracción de evidencia para pipelines de curación: la alta validez de esquema (0,990) y la atribución de evidencia (0,968) lo hacen adecuado como extractor estructurado en un flujo que exija JSON parseable, siempre con verificación humana.
- Mapeo de progresión de investigación: las etiquetas `extends`, `follow_up` y `replicates` permiten reconstruir cadenas de trabajos derivados dentro de un conjunto de registros.
- Señalización de incertidumbre: el estado `insufficient_evidence` y el campo de preguntas abiertas sirven para marcar afirmaciones que no pueden sostenerse con los registros aportados.
- Generación de datos sintéticos de evaluación: el propio flujo del proyecto (generadores v1 y v2 con validación de esquema) puede reutilizarse para crear benchmarks sintéticos de extracción de evidencia en nuevos dominios.
- Prototipado de asistentes de lectura científica: integrado en una interfaz que reciba lotes de registros y muestre relaciones y contradicciones, con la advertencia de que el rendimiento sobre documentos reales no está medido.

## Benchmarks y rendimiento

Evaluación sobre 200 ejemplos sintéticos retenidos (`threadmind-bench-v1`, 40 por categoría), en 1× Tesla T4, float16, decodificación greedy, `enable_thinking=False`, máximo 2.048 tokens nuevos, transformers 5.27.0 y peft 0.22.0. Baseline y adaptador bajo ajustes idénticos.

| Metrica | Baseline | ThreadMind LoRA |
|---|---:|---:|
| Validez de esquema | 0,380 | 0,990 |
| Validez JSON estricta | 0,595 | 1,000 |
| Macro-F1 de relaciones | 0,396 | 0,971 |
| F1 de extracción de afirmaciones | 0,399 | 0,896 |
| Precisión de atribución de evidencia | 0,648 | 0,968 |
| Precisión de estado de evidencia | 0,638 | 0,928 |
| F1 de contradicción (ejemplo / par) | 0,680 / 0,538 | 0,942 / 0,925 |
| Tasa de afirmaciones no soportadas (menor es mejor) | 0,0065 | 0,0017 |
| Tasa de identificadores de fuente inválidos | 0 | 0 |
| Precisión de confianza | 0,615 | 0,935 |
| Segundos medios por ejemplo (T4) | 61,4 | 53,4 |

Advertencias del autor sobre estas cifras: los datos son sintéticos y generados por plantillas; el 37,1% de los esqueletos de frase dorados del benchmark también aparecen en entrenamiento; cada modelo tuvo una única ejecución greedy; el benchmark se usó después para análisis de errores y ya no es un test intacto; y los resultados no demuestran rendimiento sobre documentos de investigación reales. En una validación independiente, privada y también sintética, el macro-F1 de relaciones fue 0,866 (frente a 0,971 en el benchmark). El win rate interno de AutoScientist fue 0,6684 frente al modelo base (objetivo 0,70, no alcanzado), medida que el autor subraya que no es una accuracy ni una puntuación de benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el adaptador ocupa 0,2 GB y se suma al modelo base de 4B. En float16, el modelo base requiere aproximadamente 8 GB de VRAM solo para pesos, más memoria de activaciones y contexto.
- GPU recomendadas: el autor evaluó en 1× Tesla T4 con float16; el modelo base de 4B es desplegable en GPUs de consumo con VRAM suficiente.
- GPU de consumo: viable en tarjetas con al menos 12-16 GB de VRAM en float16; en cuantizaciones de 4 bits del modelo base podría caber en GPUs de 8 GB, aunque no se documentan pruebas.
- Opciones de despliegue: transformers 5.27.0 con peft 0.22.0 (configuración usada en la evaluación); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,4 segundos medios por ejemplo en T4 con la configuración de evaluación (greedy, hasta 2.048 tokens nuevos); el baseline tardó 61,4 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThreadMind Qwen3.5-4B LoRA | Adaptador sobre base de 4B | No disponible | Extracción de evidencia y relaciones científicas | Apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-4B (baseline) | 4B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Adaptadores LoRA especializados en literatura científica | No disponible | No disponible | Extracción y síntesis | Variable | No disponible |

No se dispone de datos publicados de otros adaptadores comparables en la información proporcionada; la comparación más directa disponible es la del propio baseline Qwen3.5-4B, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Prototipo de investigación: el autor declara explícitamente que no está listo para producción y que no se ha medido su rendimiento sobre documentos de investigación reales.
- Entrenamiento y evaluación solo con datos sintéticos generados por plantillas; el 37,1% de los esqueletos de frase del benchmark aparecen también en entrenamiento, lo que infla las métricas.
- El benchmark se reutilizó para análisis de errores y ya no es un test intacto; cada modelo se evaluó con una única ejecución greedy.
- Errores residuales documentados: 12 de 18 replicaciones fallidas presentan errores de estado de evidencia (6 intercambios completos); una advertencia explícita degrada el estudio a `uncertain` en 14 de 17 casos; 5 pares `follow_up` se etiquetan como `contradicts`.
- Riesgo de alucinación: aunque la tasa de afirmaciones no soportadas es baja en el benchmark (0,0017), no hay garantía de que el modelo no infiera causalidad a partir de correlación ni de que distinga evidencia de especulación fuera del dominio sintético.
- Solo inglés; no se documenta soporte multilingüe.
- El adaptador depende de una revisión concreta del modelo base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`); usar otra revisión puede alterar el comportamiento.
- El conjunto de entrenamiento no está incluido en el repositorio y su licencia está pendiente.
- El split de evaluación usado por AutoScientist no está documentado y no coincide con el benchmark público.
- La licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base y los datos sintéticos deben verificarse por separado; el autor no ofrece garantías de idoneidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Dineshraj-Dhanapathy/threadmind-qwen35-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código fuente del proyecto: https://github.com/dineshrajdhanapathyDD/ThreadMind
- Demo: https://main.dlo4jqk5zjy0t.amplifyapp.com
- Documentación de Adaption AutoScientist: https://docs.adaptionlabs.ai/autoscientist/overview/
