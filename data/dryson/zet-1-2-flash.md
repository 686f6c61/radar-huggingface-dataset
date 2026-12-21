# dryson/zet-1.2-flash

## Resumen

zet-1.2-flash es un adaptador LoRA publicado por el usuario dryson en Hugging Face, orientado a la generación de código en un nicho muy concreto: escribir escenas 3D autocontenidas en HTML usando el módulo ES principal de Three.js como única dependencia. El modelo se presenta como un asistente de programación compacto con enfoque "library-first", es decir, entrenado para reutilizar bibliotecas consolidadas en lugar de reinventar funcionalidades.

El adaptador se entrenó con QLoRA de 4 bits sobre un corpus de instrucciones de 60 GB denominado `dryson/zet-1-data-v5`, con respuestas cortas y centradas en código. El autor no publica el modelo base sobre el que se aplica el adaptador, lo que dificulta su reproducibilidad y su evaluación independiente. El repositorio ocupa 0,4 GB y se distribuye con licencia no comercial (webAI Non-Commercial License ver. 1.0).

Su relevancia es limitada pero específica: cubre un caso de uso acotado (prototipado rápido de escenas 3D en un solo archivo HTML) con un entrenamiento muy reducido (150 pasos de optimización en una única T4) y una diversidad semántica declarada como baja por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre modelo base no publicado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en QLoRA 4 bits; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | inglés únicamente |
| Licencia | webAI Non-Commercial License ver. 1.0 (uso no comercial) |
| Formato de pesos | safetensors (adaptador LoRA, librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32, alpha 64 y dropout 0,05, entrenado en precisión de 4 bits (QLoRA) sobre un checkpoint base cuyo nombre el autor decide no publicar. El entrenamiento consistió en 150 pasos de optimizador con batch 1, acumulación de gradiente 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, y longitud de secuencia de 1024 tokens, todo ello en una única GPU NVIDIA T4. No se documenta el número total de tokens vistos ni la composición detallada del dataset más allá de su tamaño (60 GB).

El corpus de entrenamiento, `dryson/zet-1-data-v5`, es de estilo instrucción y, según el autor, se generó expandiendo nueve plantillas semánticas. El propio autor reconoce que la diversidad semántica resultante es limitada. No se menciona RLHF, DPO ni ninguna técnica de alineación adicional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código orientada a un único dominio: escenas 3D autocontenidas en HTML con el módulo ES principal de Three.js.
- Instrucciones para implementar controles de órbita inline con eventos de puntero, sin importar addons.
- Respuestas cortas y centradas en código (estilo "code-first").
- Formato de conversación mediante `apply_chat_template` con roles system/user.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe (el autor indica inglés únicamente).
- No se documenta modo de razonamiento, visión ni audio.

## Casos de uso

- Prototipado de escenas 3D en un solo archivo HTML: el modelo recibe una descripción (por ejemplo, un coche 3D) y devuelve un `index.html` autocontenido que importa Three.js como módulo ES y define los controles de cámara inline. Es adecuado porque el entrenamiento está específicamente orientado a ese flujo.
- Generación de demos educativas de WebGL/Three.js: útil para material docente donde se necesita un ejemplo mínimo y ejecutable sin dependencias adicionales más allá de Three.js.
- Asistente de código en editores para proyectos Three.js: puede integrarse como autocompletado o generador de snippets cuando el contexto es corto (hasta 1024 tokens) y el dominio está restringido a Three.js.
- Generación de visualizadores 3D simples para documentación técnica: escenas de baja complejidad (geometrías básicas, luces, cámara) que el modelo puede producir en una sola pasada.
- Experimentación académica sobre adaptadores LoRA en dominios acotados: el repositorio documenta hiperparámetros y dataset, lo que permite reproducir el pipeline de QLoRA en una T4.
- Evaluación comparativa de modelos pequeños en tareas de código 3D: los benchmarks publicados por el autor (aunque referidos a otros modelos de su familia) sirven como referencia contextual para investigar el efecto del ajuste fino en dominios estrechos.

## Benchmarks y rendimiento

El autor advierte explícitamente que este repositorio es un adaptador LoRA, no un modelo independiente, y que no fue evaluado directamente porque requiere un checkpoint base. Las tablas que aparecen en la model card corresponden a otros modelos de la familia (zet-1, zet-1.1-flash, zet-1.3-flash, redmask-*) y se ofrecen solo como contexto. Se reproducen a continuación tal como aparecen en la información disponible.

Tareas core (n=100 por tarea, `acc_norm`):

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0.61 | 0.50 | 0.68 |
| zet-1-granite-v4 | 0.77 | 0.58 | 0.73 |
| zet-1.1-flash | 0.78 | 0.65 | 0.73 |
| zet-1.3-flash | 0.47 | 0.57 | 0.73 |
| redmask-1-flash | 0.80 | 0.68 | 0.84 |

Tareas expandidas (n=50 por tarea):

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|
| zet-1.1-flash | 0.72 | 0.50 | 0.56 | 0.44 | 11.66 |
| zet-1.3-flash | 0.66 | 0.32 | 0.38 | 0.34 | 25.43 |
| redmask-1-flash | 0.72 | 0.38 | 0.60 | 0.62 | 4.87 |

No se ejecutaron TerminalBench, DeepSWE, GSM8K ni HumanEval. El autor señala que el tamaño de muestra produce errores estándar de 0,04-0,07, por lo que diferencias inferiores a 0,05 no son significativas. Para zet-1.2-flash en concreto no hay resultados de benchmarks propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque depende del modelo base no publicado. El adaptador en sí ocupa 0,4 GB en disco.
- GPU recomendadas: el autor entrenó en una NVIDIA T4, lo que sugiere que la inferencia del adaptador sobre el base cabe en GPUs de gama media con 16 GB de VRAM o similar, siempre que el base sea de tamaño reducido.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del adaptador y el uso de una T4 para entrenamiento, pero no se confirma sin conocer el base.
- Opciones de despliegue: transformers (documentado en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables directos publicados con la misma especialización (Three.js / HTML 3D library-first). Como referencia de la misma familia del autor:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zet-1.2-flash | Adaptador LoRA | 1024 tokens (entrenamiento) | No comercial (webAI NC 1.0) | Hugging Face |
| zet-1.1-flash | Modelo independiente (según benchmarks) | no disponible | no disponible | Hugging Face |
| zet-1.3-flash | Modelo independiente (según benchmarks) | no disponible | no disponible | Hugging Face |
| redmask-1-flash | Modelo independiente (según benchmarks) | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento específicos de zet-1.2-flash para una comparativa rigurosa.

## Limitaciones y advertencias

- Diversidad semántica limitada: el corpus se generó expandiendo nueve plantillas semánticas sobre 60 GB, según el propio autor.
- Entrenamiento muy corto: solo 150 pasos de optimizador en una T4, lo que limita la calidad del ajuste.
- El modelo base no se publica, lo que impide reproducir el entrenamiento y auditar el modelo completo.
- Inglés únicamente.
- Las escenas 3D generadas requieren verificación manual en navegador; no se ejecutó ninguna comprobación de WebGL durante el entrenamiento.
- No se ejecutaron benchmarks de código (HumanEval) ni de razonamiento matemático (GSM8K).
- Licencia no comercial (webAI Non-Commercial License ver. 1.0): restringe el uso a investigación y educación no comercial. No apto para producción comercial sin autorización.
- Riesgo de alucinación en APIs de Three.js no cubiertas por el corpus, dado el dominio estrecho y la baja diversidad de plantillas.
- Ventana de contexto efectiva de 1024 tokens en entrenamiento, insuficiente para proyectos de código extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1.2-flash
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v5
- Resultados brutos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
