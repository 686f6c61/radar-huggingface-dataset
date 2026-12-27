# empero-ai/OpenFrontier-4B-Qwen3.5-DPO

## Resumen

OpenFrontier-4B-Qwen3.5-DPO es un ajuste fino del modelo Qwen3.5-4B (en su variante abliterated de huihui-ai) desarrollado por Empero, entrenado con supervisión de ajuste fino (SFT) seguido de optimización directa de preferencias (DPO) sobre el dataset de razonamiento OpenFrontier-10K. Resuelve la pregunta de si el recetario recomendado para un dataset viral de razonamiento mejora de forma medible a un modelo base de 4 000 millones de parámetros; la respuesta documentada por los autores es que la ganancia principal proviene del SFT con ejemplos filtrados, y que DPO no aporta mejoras medibles sobre ese punto de partida.

El modelo es un transformer causal (la ruta de texto de un modelo visión-lenguaje) con 4,54 mil millones de parámetros totales y una ventana de contexto nativa de 262 144 tokens, de los que los autores probaron respuestas de hasta 32 768 tokens. Es relevante ahora porque aísla, con datos reproducibles y comparaciones emparejadas, el efecto de técnicas de postentrenamiento (SFT frente a DPO y GRPO) sobre un modelo pequeño con razonamiento explícito, además de advertir de que el ajuste degrada notablemente el rendimiento matemático del modelo original.

La licencia no es estándar (empero-research-license-1.0) y el propio autor la clasifica como liberación de investigación sin entrenamiento de seguridad añadido, sobre una base a la que se le retiraron los rechazos (abliterated). No es un modelo para producción directa sin evaluaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (qwen3_5); ruta de texto de un modelo visión-lenguaje |
| Parametros totales | 4 539 265 536 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativamente; probado hasta 32 768 tokens |
| Tipos de cuantizacion | bf16 (safetensors); versiones GGUF publicadas aparte |
| Idiomas soportados | Inglés (en) |
| Licencia | empero-research-license-1.0 (otros) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Arquitectura Qwen3.5 en su ruta de texto (causal LM) integrada originalmente en un modelo multimodal; el tower de visión permaneció congelado durante todo el entrenamiento, por lo que la entrada de imagen debería comportarse como en el modelo fuente, aunque los autores solo evaluaron texto. El modelo parte de la revisión `5581467dfd52` de huihui-ai/Huihui-Qwen3.5-4B-abliterated, a su vez derivada de Qwen/Qwen3.5-4B.

Entrenamiento: fine-tune completo (sin adaptadores) con SFT seguido de DPO sobre aimar00/OpenFrontier-10K. Un hallazgo clave es que la mayor parte del razonamiento del dataset está incompleto, por lo que entrenaron solo con ejemplos que muestran su desarrollo; esto elevó el SFT de 49 a 81 aciertos de 128 problemas de MATH-500 (p < 0,001) frente a entrenar con el dataset completo. Un experimento de control con ejemplos aleatorios y el mismo número de pasos obtuvo 298 frente a 311 de 500 (p = 0,26), de modo que la selección no demostró por sí sola un efecto claro: lo que sí ayudó fue entrenar con muchos menos datos. DPO y GRPO no mostraron ganancias medibles en matemáticas (81 tras SFT, 79 tras DPO, 79 tras GRPO).

## Capacidades

- Generación de texto y razonamiento con esfuerzo variable; el modelo produce cadenas de pensamiento (etiquetas think) antes de la respuesta.
- Capacidad matemática, aunque degradada respecto al modelo fuente: 333/500 en MATH-500 frente a 449/500 del original con los ajustes recomendados por Qwen.
- Capacidad de entrada de imagen heredada del modelo base (tower congelado), sin evaluar por el autor.
- Conversación multiturno y generación en formato de chat.
- Capacidades multilingües limitadas al inglés según la metadata de idioma.
- Al ser una variante abliterated, carece de rechazos de seguridad de fábrica y el autor no ha añadido entrenamiento de seguridad.

## Casos de uso

- Evaluación de recetas de razonamiento: comparar sistemáticamente SFT, DPO y GRPO sobre un modelo de 4B usando MATH-500 y el protocolo documentado (temperatura 0,6, top_p 0,95, top_k 50), como material de referencia para decidir qué etapa de postentrenamiento aporta valor.
- Generación de cadenas de razonamiento de longitud moderada: con una mediana de 1 177 tokens (frente a 6 116 del modelo original en configuración recomendada), el modelo es adecuado para entornos con presupuesto de tokens reducido donde no se exija máxima precisión matemática.
- Investigación en seguridad y alineación: por ser una release de investigación con abliteration y sin entrenamiento de seguridad, sirve para estudiar comportamiento de modelos sin rechazos y diseñar salvaguardas externas de capa superior.
- Pruebas de contexto largo en GPU de gama media: la ventana de 262 144 tokens permite experimentos de recuperación y resumen de documentos extensos por debajo de 32 768 tokens de salida.
- Prototipado de asistentes conversacionales en inglés: pipeline text-generation conversacional, desplegable con transformers o vLLM en infraestructura propia.
- Comparativa de modelos con DPO en datasets pequeños: la batería de checkpoints publicados (SFT, DPO, GRPO y sus GGUF) permite aislar el efecto de cada etapa en ablaciones de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor (26/12/2026), 500 problemas de MATH-500, una muestra por problema, límite de 32 768 tokens, ejecutados en vLLM:

| Checkpoint | Ajustes | Aciertos | Terminados | Aciertos si termina | Mediana de tokens |
|---|---|---:|---:|---:|---:|
| Modelo fuente | Recomendados por Qwen | 449 | 478 | 94% | 6 116 |
| Modelo fuente | Propios | 287 | 295 | 97% | 12 004 |
| OpenFrontier-4B-Qwen3.5-SFT | Propios | 333 | 399 | 83% | 1 205 |
| OpenFrontier-4B-Qwen3.5-SFT | Recomendados por Qwen | 239 | 496 | 48% | 1 661 |

Comparativa entre checkpoints (128 problemas de MATH-500, límite de 8 192 tokens, temperatura 0,6, top_p 0,95, top_k 50):

| Checkpoint | Aciertos | Terminados | Aciertos si termina | Mediana de tokens |
|---|---:|---:|---:|---:|
| Modelo fuente | 56 | 56 | 100% | 8 192 |
| OpenFrontier-4B-Qwen3.5-SFT | 81 | 99 | 82% | 1 251 |
| OpenFrontier-4B-Qwen3.5-DPO (este) | 79 | 100 | 79% | 1 177 |
| OpenFrontier-4B-Qwen3.5-GRPO | 79 | 103 | 77% | 1 276 |
| Dataset completo tras SFT (no publicado) | 49 | 114 | 43% | 337 |
| Dataset completo tras DPO (no publicado) | 54 | 121 | 45% | 322 |

Ajustes recomendados por Qwen: `temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5`. Ajustes propios: `temperature=0.6, top_p=0.95, top_k=50`. No hay resultados publicados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,1 GB en bf16 para pesos (tamaño del repositorio), más la caché KV; con cuantización GGUF de 4 bits bajaría a unos 3-4 GB, aunque no se detalla en la información disponible qué cuantizaciones concretas publica el repositorio GGUF.
- GPU recomendadas: A100 40/80 GB o H100 para evaluar con 32 768 tokens de salida y lotes grandes; GPU de 24 GB (RTX 4090, L40S) suficiente para bf16 con prompts y salidas moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con bf16 y gestión de contexto; en GPUs de 8-12 GB solo con cuantización GGUF.
- Opciones de despliegue: vLLM (usado por los autores en los benchmarks), transformers (requiere soporte de la arquitectura qwen3_5), llama.cpp/Ollama mediante los GGUF del repositorio OpenFrontier-4B-Qwen3.5-DPO-GGUF; endpoint compatible incluido en los tags.
- Latencia y throughput: no disponibles de forma directa; como referencia, la mediana de 1 177 tokens por respuesta en MATH-500 da una idea del coste de generación por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (128, ajustes propios) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| OpenFrontier-4B-Qwen3.5-DPO | 4B | 262 144 | 79 aciertos | empero-research-license-1.0 | HF + GGUF |
| OpenFrontier-4B-Qwen3.5-SFT | 4B | 262 144 | 81 aciertos | empero-research-license-1.0 | HF + GGUF |
| Huihui-Qwen3.5-4B-abliterated (fuente) | 4B | 262 144 | 56 aciertos (ajustes propios); 449/500 con ajustes de Qwen | no disponible | HF |
| Qwen3.5-4B (original) | 4B | 262 144 | no evaluado por el autor | licencia de Qwen (no detallada) | HF |

## Limitaciones y advertencias

- Degradación matemática: el modelo obtine 333/500 en MATH-500 frente a 449/500 del modelo fuente con sus ajustes recomendados; el autor recomienda el modelo original para matemáticas.
- Abliteration sin entrenamiento de seguridad: los rechazos fueron eliminados en la base y no se añadió seguridad; no debe desplegarse sin evaluación y salvaguardas propias.
- DPO no supera a SFT en las pruebas publicadas (79 frente a 81); el punto de partida recomendado por el autor es el checkpoint SFT.
- Sesgos y alucinaciones: no hay auditoría publicada de sesgos; el riesgo de alucinación no está cuantificado y el modelo de razonamiento puede terminar respuestas incompletas en problemas difíciles (en DPO, 100 de 128 terminados a 8 192 tokens).
- Idioma: solo inglés según la metadata.
- Licencia restrictiva: empero-research-license-1.0 con enlace a LICENSE en el repositorio; conviene revisar los términos de uso comercial antes de integrarlo.
- Soporte: requiere soporte de la arquitectura qwen3_5 en transformers; en versiones antiguas no cargará.
- La capacidad de visión no fue evaluada por los autores aunque el tower esté presente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO
- GGUF de este modelo: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT
- GGUF del SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO
- GGUF del GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Sitio del autor: https://empero.org
