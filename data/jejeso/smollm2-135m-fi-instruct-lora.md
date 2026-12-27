# jejeso/SmolLM2-135M-FI-Instruct-LoRA

## Resumen

`jejeso/SmolLM2-135M-FI-Instruct-LoRA` es un adaptador LoRA en finés para el modelo base `HuggingFaceTB/SmolLM2-135M`, publicado por el usuario jejeso. El adaptador se ha entrenado sobre el conjunto de datos `jejeso/suomi-instruct-2747`, formado por 2.747 ejemplos (2.591 de entrenamiento y 156 de evaluación), y convierte al modelo base en un asistente conversacional siguiendo el formato ChatML de SmolLM2.

El detalle diferencial es que el entrenamiento se ha realizado con una implementación propia sobre NumPy, sin PyTorch, algo poco habitual que convierte a este adaptador en una pieza interesante para quien quiera comprobar que el ajuste fino de modelos transformer pequeños es viable con herramientas mínimas. El adaptador ocupa un espacio despreciable en disco (el repositorio figura con 0,0 GB) y añade 4.884.480 parámetros entrenables, un 3,63 % del total del modelo base.

Su relevancia práctica es limitada: se trata de un modelo de 135 millones de parámetros con un dataset de entrenamiento muy pequeño que, según la propia model card, puede repetirse, responder erróneamente o rechazar preguntas con facilidad. Resulta útil como demostración técnica y para prototipado lingüístico en finés, pero no como fuente fiable de información ni para producción crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M) + adaptador LoRA |
| Parametros totales | 135M en el modelo base; 4.884.480 parámetros entrenables en el adaptador (3,63 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens usados durante el entrenamiento |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en float32; el base admite cuantizaciones estándar, no documentadas aquí) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | Safetensors (`adapter_model.safetensors`), configuración PEFT en `adapter_config.json` |
| Librería | PEFT (transformers/base_model) |
| Rank LoRA (r) | 16 |
| LoRA alpha | 32 |
| Módulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Dataset de entrenamiento | `jejeso/suomi-instruct-2747` (2.747 ejemplos: 2.591 train / 156 eval) |
| Épocas | 1 |
| Pasos de optimización | 1.296 |
| Learning rate máximo | 1,5e-3 (warmup + cosine decay) |
| Pérdida de evaluación | 1,8523 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base `HuggingFaceTB/SmolLM2-135M`, un transformer decoder-only pequeño, al que se aplica un adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones de atención y de las capas feed-forward (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El adaptador añade 4.884.480 parámetros entrenables, con los pesos congelados del base intactos.

El entrenamiento se realizó íntegramente con una implementación en NumPy, sin PyTorch, sobre el dataset `jejeso/suomi-instruct-2747` con 2.591 ejemplos de entrenamiento y 156 de evaluación. Se usó un learning rate máximo de 1,5e-3 con warmup y decaimiento coseno, 1 época y 1.296 pasos de optimización. La pérdida se aplicó únicamente sobre los tokens de respuesta del asistente, incluyendo la etiqueta `<|im_end|>`. La pérdida de evaluación final fue de 1,8523. No se documenta una fase de RLHF ni DPO. El formato de chat utilizado es ChatML, heredado de SmolLM2.

## Capacidades

- Generación de texto en finés con formato de asistente conversacional (ChatML).
- Conversación de múltiples turnos siguiendo el capacidades de chat template de SmolLM2.
- Respuestas a preguntas simples y operaciones aritméticas muy básicas dentro del alcance del dataset (por ejemplo, sumas sencillas).
- Instrucciones generales en finés acotadas a la distribución del dataset de entrenamiento.
- No soporta tool calling ni function calling (no documentado).
- No soporta capacidades de agente ni razonamiento en varios pasos de forma fiable.
- No tiene visión, audio ni modalidades adicionales (modelo base puramente textual).
- No dispone de modo de razonamiento explícito (thinking mode).

## Casos de uso

- **Investigación sobre el ajuste fino con NumPy**: permite reproducir y estudiar un proceso completo de LoRA sin PyTorch, útil como ejemplo didáctico de entrenamiento ligero de modelos transformer desde una librería mínima.
- **Prototipado rápido de chatbots en finés**: con solo 135M de parámetros cabe en cualquier máquina y permite validar la tubería de chat (tokenizador + template ChatML + PEFT) en un entorno de desarrollo de bajo coste.
- **Evaluación de la calidad lingüística en finés**: sirve para medir cobertura y calidad de generación en finés a very baja escala y comparar con otras semillas o datasets antes de escalar.
- **Pruebas de integración con PEFT y Transformers**: el repositorio incluye tokenizador y chat template, así que funciona como conector de pruebas para validar la carga y el `merge_and_unload()` sin depender de otros modelos.
- **Entrenamiento educativo y demostraciones**: puede usarse en clases o talleres para explicar LoRA, cuantización en la práctica y diferencias entre modelos base e instruct.
- **Generación de borradores de baja responsabilidad en finés**: únicamente en tareas creativas internas y no críticas donde el contenido se revise antes de publicarse (resúmenes informales, lluvia de ideas en finés).
- **Benchmark diminuto de motores de inferencia**: sus 135M de parámetros hacen que sea un modelo adecuado para comparar el rendimiento de runners ligeros (llama.cpp, vLLM en modo mínimo) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica numérica documentada es la pérdida de evaluación del adaptador (1,8523). La model card incluye ejemplos cualitativos que muestran fallos notables: ante "Mikä on Suomen pääkaupunki?" mantiene los errores de repetición y no responde correctamente.

## Requisitos de hardware

- **VRAM para inferencia del adaptador**: el adaptador ocupa menos de 20 MB en float32; el modelo base en float32 (135M parámetros) requiere aproximadamente 0,6 GB, por debajo de 0,5 GB en float16.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona incluso en CPU.
- **Cabida en GPU de consumo**: sí, con holgura en cualquier RTX/GTX moderna, e incluso en equipos integrados.
- **Opciones de despliegue**: carga directa con Transformers + PEFT; el autor ofrece además una versión fusionada `jejeso/SmolLM2-135M-FI-Instruct` para usar sin PEFT. No se documentan instrucciones específicas para vLLM, llama.cpp, Ollama o TGI, aunque el modelo base SmolLM2 es compatible con esos runners al estar soportado en la práctica.
- **Latencia y throughput**: no disponibles en la información proporcionada; por tamaño del modelo conviene asumir latencias muy bajas en CPU, pero no hay cifras oficiales.
- **Entrenamiento**: 1.296 pasos y una sola época sobre 2.591 ejemplos, entrenado con NumPy; no se especifican requisitos de memoria GPU concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `jejeso/SmolLM2-135M-FI-Instruct-LoRA` | 135M base + 4,88M adaptador (3,63 %) | 256 tokens en entrenamiento | Finés | Apache 2.0 | LoRA NumPy, dataset muy pequeño (2.591 ejemplos) |
| `HuggingFaceTB/SmolLM2-135M` | 135M | 8K (según documentación habitual de SmolLM2) | Multilingüe (inglés principal) | Apache 2.0 | Modelo base sin instrucciones |
| `jejeso/SmolLM2-135M-FI-Instruct` | 135M totales | 256 tokens en entrenamiento | Finés | Apache 2.0 | Versión fusionada del adaptador, sin necesidad de PEFT |
| `SmolLM2-135M-Instruct` (referencia de HuggingFaceTB) | 135M | No indicado en esta fuente | Multilingüe (inglés) | Apache 2.0 | Referencia de la familia SmolLM2 instruct |

No se han documentado benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Dataset de entrenamiento extremadamente pequeño: solo 2.591 ejemplos. El modelo memoriza y puede repetir contenido de entrenamiento.
- Tal como admite la model card, puede repetirse, responder de forma incorrecta o negarse a responder con demasiada facilidad. Los ejemplos incluidos muestran errores gramaticales y de conocimiento.
- No es una fuente fiable de información: no conoce eventos actuales ni resuelve de forma fiable lógica, matemáticas o programación más allá de lo visto en el dataset.
- Riesgo alto de alucinación y de repetición en cadenas largas.
- Ventana de contexto muy reducida (256 tokens en entrenamiento), lo que limita conversaciones largas o entradas extensas.
- Solo documenta finés (`fi`); no hay garantía de comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0 en adaptador y modelo base: permite uso comercial, pero el modelo no es idóneo para decisiones importantes.
- Riesgo de sesgos derivados del dataset propio y del modelo base, no evaluados formalmente.
- Repositorio recién creado sin descargas ni "likes", sin procesos de revisión externos; tratar como material experimental.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct-LoRA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Versión fusionada: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct
- Demo: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
