# Nanthasit/sakthai-context-1.5b-tools-sft-v7

## Resumen
SakThai Context 1.5B Tools SFT v7 es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4, rango 16) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit (House of Sak). Su objetivo es especializar un modelo de 1,5B parámetros en la tarea de tool calling (llamada a funciones) en inglés, con énfasis en la selección correcta de herramientas, la generación de argumentos exactos y las llamadas paralelas de dos a tres funciones.

El adaptador se entrenó mediante SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.7.0, que incorpora 500 filas de "parallel_args_exact" (llamadas paralelas con valores de argumento copiados literalmente y distractores). El autor lo presenta como el mejor modelo de 1,5B de su familia, con 65,6 % de AST no-live en BFCL v3 y 90,6 % de selección en su propio banco SakThai Bench v2.

Es relevante porque demuestra que un adaptador de bajo rango sobre un modelo de 1,5B puede alcanzar métricas competitivas en selección de herramientas (88,44 % en BFCL v3 Non-Live Selection) con un coste de entrenamiento muy reducido (una única GPU T4, 729 pasos, 4 h 03 min), lo que lo hace atractivo para despliegues en el borde y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA de bajo rango (r=16) |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA añade un número reducido de parámetros entrenables no especificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (pesos LoRA); no se indica GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repositorio 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantización 4-bit NF4) sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros. El entrenamiento se realizó con TRL/SFT en una única GPU Kaggle T4, precisión fp16, batch size 1×16, longitud de secuencia 1024, 2 épocas y tasa de aprendizaje 2e-4, con llamadas paralelas ×2.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.7.0, que añade 500 filas de "parallel_args_exact" (llamadas paralelas de 2 a 3 funciones con valores de argumento copiados exactamente y distractores). El entrenamiento constó de 729 pasos en 4 h 03 min, con train_loss final de 0,774, precisión de token en evaluación de 0,881, 0 valores NaN y 0 fugas (zero-leak). La innovación destacable es precisamente ese conjunto de datos de argumentos paralelos exactos, que el autor señala como responsable de la mejora de +7,8 puntos porcentuales en BFCL AST respecto a la versión anterior (1.5b-v6).

## Capacidades
- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de herramientas y generación de argumentos estructurados.
- Llamadas paralelas de 2 a 3 funciones con valores de argumento exactos.
- Manejo de herramientas no vistas durante el entrenamiento (held-out tools): 90,2 % en el conjunto de 41 herramientas reservadas.
- Modo de razonamiento multi-paso orientado a agentes (implícito en el formato de tool calling; la model card no detalla etiquetas think).
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Visión y audio: no disponibles.

## Casos de uso
- Asistentes de atención al cliente con integración de API: el modelo selecciona la función adecuada entre un catálogo y genera los argumentos en JSON, con 88,44 % de selección en BFCL v3 Non-Live, adecuado para enrutar consultas a servicios internos.
- Agentes de automatización de tareas con llamadas paralelas: gracias al entrenamiento en "parallel_args_exact", puede emitir 2-3 llamadas simultáneas (por ejemplo, consultar clima y calendario a la vez) con argumentos copiados literalmente del contexto.
- Pipelines de CI/CD con function calling: integrado como paso de decisión que invoca herramientas de compilación, despliegue o consulta de estado mediante esquemas de funciones.
- Enrutamiento de consultas en sistemas RAG: el modelo decide qué herramienta de búsqueda o recuperación invocar y con qué parámetros, aprovechando su alta tasa de selección (90,6 % en bench-v2).
- Despliegue en el borde o en dispositivos con poca VRAM: al ser un adaptador sobre 1,5B, puede ejecutarse en GPUs de consumo y entornos con menos de 4 GB de memoria en cuantización.
- Evaluación y benchmarking de tool calling: útil como referencia ligera para comparar técnicas de SFT/QLoRA en tareas de llamada a funciones antes de escalar a modelos mayores.
- Prototipado rápido de agentes: permite iterar sobre esquemas de herramientas y prompts con un coste de inferencia bajo y latencia reducida.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 90,6 |
| SakThai Bench v2 (500) | Overall Strict | 32,3 |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 90,2 |
| SakThai Bench v2 (500) | Partial | 48,0 |
| SakThai Bench v2 (500) | Degeneraciones | 0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 88,44 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 65,62 |
| BFCL v3 (n=1240) | Overall AST (micro) | 69,03 |
| BFCL v3 | Irrelevance | 72,5 (el autor advierte que probablemente está inflado por contaminación) |

Comparación con la versión anterior (1.5b-v6) según el autor: bench selection 90,6 frente a 88,8; held-out 90,2 % frente a 82,9 %; BFCL AST 65,6 frente a 57,8 (+7,8 pp); overall AST 69,0 frente a 62,0.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3-4 GB; en cuantización 4-bit, alrededor de 1-2 GB. El adaptador LoRA añade una sobrecarga mínima (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; Kaggle T4 (16 GB) fue la usada en entrenamiento e inferencia de evaluación. Para cuantización 4-bit, GPUs de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en fp16 y con 2 GB o más en 4-bit.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que debe cargarse sobre Qwen2.5-1.5B-Instruct con la librería `peft` (o fusionarse con los pesos base). No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible; al no haber GGUF publicado, el despliegue con llama.cpp/Ollama requeriría fusionar y convertir manualmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v7 (este) | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos (+GGUF) | 77,3 % | 89,4 % | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | Pesos completos | No disponible en la información | No disponible en la información | Apache 2.0 |

El modelo se posiciona como la mejor opción de 1,5B de la familia SakThai: supera al 3B en selección de bench-v2 (90,6 % frente a 89,4 %) pero queda por detrás en AST de BFCL (65,6 % frente a 77,3 %). Frente al 0,5B, mejora tanto en AST (+18 pp) como en selección (+6,2 pp). No se aportan datos comparativos con modelos externos de tool calling.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo en inglés, su comportamiento en otros idiomas no está evaluado y puede degradarse.
- Riesgo de alucinación: el "Overall Strict" de bench-v2 es solo del 32,3 %, lo que indica que, aunque la selección de herramienta es alta (90,6 %), la exactitud estricta de los argumentos generados es baja; en producción conviene validar los argumentos contra el esquema.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la ficha y depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un adaptador sobre Qwen2.5-1.5B-Instruct conviene verificar que se cumplen las condiciones de la licencia del modelo base.
- Caveat importante: el autor advierte explícitamente que la puntuación de irrelevance de BFCL (72,5 %) está probablemente inflada por contaminación del dataset de entrenamiento (nombres de herramientas y preguntas que coinciden con el conjunto de irrelevance de BFCL v3); debe leerse como cota superior hasta reevaluarse con un conjunto descontaminado. Las métricas de AST, bench-v2 y held-out tools no se ven afectadas según el autor.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Al ser un adaptador LoRA, no es un modelo autónomo: requiere cargar el modelo base y aplicar el adaptador, o fusionarlos previamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
