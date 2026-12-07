# Mahmoud20242024/Qwen2.5-Coder-1.5B-Java-Tutor-LoRA

## Resumen

Qwen2.5-Coder-1.5B-Java-Tutor-LoRA es un adaptador LoRA publicado por el usuario Mahmoud20242024 sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, en su variante cuantizada a 4 bits generada por Unsloth. El adaptador se ha entrenado mediante supervisión fina (SFT) con las librerías TRL y Unsloth, y su nombre sugiere una especialización como tutor de programación en Java. Se trata, por tanto, de un ajuste de bajo rango (PEFT) y no de un modelo completo: para utilizarlo es necesario cargar el modelo base y aplicar el adaptador encima.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con aproximadamente 1.500 millones de parámetros en el modelo base y una ventana de contexto de 32.768 tokens (característica de la serie Qwen2.5). El adaptador ocupa unos 0,3 GB en el repositorio y se distribuye en formato safetensors compatible con PEFT. La relevancia de esta ficha radica en que ejemplifica el patrón habitual de microajustes comunitarios sobre modelos pequeños de código: bajo coste de entrenamiento, despliegue en hardware de consumo y un alcance funcional muy acotado.

La model card del autor es prácticamente una plantilla sin rellenar: no documenta datos de entrenamiento, hiperparámetros, evaluación, licencia ni idiomas. Por tanto, cualquier afirmación sobre su calidad o comportamiento debe tomarse con cautela y verificarse empíricamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo base cuantizado a 4 bits |
| Parametros totales | ~1.500 millones en el modelo base; el adaptador LoRA añade un numero no disponible de parametros entrenables |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (bitsandbytes 4 bits); el adaptador se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit` |
| Libreria | PEFT 0.22.0, compatible con Transformers, TRL y Unsloth |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba Qwen con un corpus centrado en código y texto, e incluye una fase de instrucción (SFT y preferencias) que le confiere capacidades conversacionales y de seguimiento de instrucciones. La variante utilizada aquí es la versión `bnb-4bit` publicada por Unsloth, que cuantiza los pesos a 4 bits para reducir el uso de memoria durante el ajuste.

El adaptador se ha entrenado con SFT (supervised fine-tuning) usando TRL y Unsloth, según las etiquetas del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, la longitud de secuencia, la tasa de aprendizaje, el rango LoRA ni si hubo fases de RLHF o DPO. Tampoco se documenta el proceso de preprocesado ni la procedencia de los datos de Java. La única información técnica concreta es la versión de PEFT (0.22.0) y el uso de Unsloth, que típicamente implica entrenamiento en precisión mixta (bf16 o fp16) con optimizaciones de memoria.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Generación y explicación de código, presumiblemente orientada a Java por el nombre del adaptador, aunque no hay evidencia documentada de la especialización.
- Razonamiento sobre fragmentos de código, depuración y explicación de conceptos de programación (capacidad esperada del modelo base, no verificada en el adaptador).
- Soporte de conversaciones multi-turno gracias al formato de chat del modelo base.
- Capacidad multilingüe: no disponible (el modelo base soporta varios idiomas, pero el adaptador no documenta ninguno).
- Tool calling / function calling: no documentado para el adaptador; el modelo base Qwen2.5-Coder-Instruct lo soporta parcialmente.
- Modo thinking explícito: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente educativo de Java en local: el adaptador puede desplegarse en un portátil con GPU de consumo para responder dudas de sintaxis, estructuras de control y POO, aprovechando el bajo coste del modelo de 1,5B.
- Generación de ejercicios y ejemplos de código Java: útil en plataformas de aprendizaje que necesiten producir snippets comentados sin depender de APIs externas.
- Revisión de código en entornos de desarrollo integrado (IDE): integrable como plugin local que explique errores de compilación o sugiera correcciones en fragmentos Java.
- Chatbot de documentación técnica: con 32K tokens de contexto, puede ingerir documentación de una API Java y responder preguntas sobre ella en una conversación.
- Prototipado rápido de tutores especializados: sirve como plantilla para que otros equipos repliquen el flujo de SFT con Unsloth y TRL sobre otros lenguajes o dominios.
- Filtrado y anotación de código en pipelines de datos: puede clasificar o comentar fragmentos Java en tareas de curación de datasets, siempre con validación humana.
- Experimentación académica sobre PEFT: útil para estudiar el efecto de adaptadores LoRA de bajo rango en modelos pequeños de código, dado su reducido tamaño (0,3 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluación alguna (ni MMLU, ni HumanEval, ni GSM8K, ni métricas específicas de Java), y el autor no aporta comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con cuantización de 4 bits del modelo base, más el adaptador (0,3 GB). En fp16 el modelo base completo requiere aproximadamente 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la variante 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo también puede ejecutarse en CPU con llama.cpp si se convierte a GGUF.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de gama media (RTX 3050 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador sobre el base), vLLM (previa fusión del adaptador), llama.cpp/Ollama (requiere fusionar y convertir a GGUF), TGI (con soporte de adaptadores PEFT).
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Java-Tutor-LoRA | ~1,5B (base) + LoRA | 32.768 | Java (presunta) | No disponible | Hugging Face, 64 descargas |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 | Codigo general | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| DeepSeek-Coder-1.3B-Instruct | ~1,3B | 16.384 | Codigo general | DeepSeek License | Hugging Face |
| StarCoder2-3B | ~3B | 16.384 | Codigo general | BigCode OpenRAIL-M | Hugging Face |

El adaptador no aporta mejoras documentadas frente al modelo base; su interés es la especialización temática (Java) y su reducido tamaño. Frente a DeepSeek-Coder-1.3B o StarCoder2-3B, la comparación directa carece de datos de evaluación.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto, lo que impide validar la calidad del ajuste.
- Riesgo elevado de alucinación en código Java: al ser un ajuste LoRA sobre un modelo de 1,5B, es probable que genere APIs inexistentes o sintaxis incorrecta, especialmente en fragmentos largos.
- Licencia no disponible: no se puede garantizar el uso comercial. El modelo base Qwen2.5-Coder-1.5B-Instruct es Apache 2.0, pero el adaptador no declara licencia propia, lo que genera incertidumbre legal.
- Idiomas no documentados: se desconoce si el ajuste conserva el multilingüismo del modelo base o lo ha degradado hacia un único idioma.
- Especialización no verificada: el nombre sugiere Java, pero no hay evidencia de que el adaptador mejore al modelo base en esa tarea; podría incluso degradar capacidades generales por sobreajuste.
- Dependencia del modelo base cuantizado: requiere cargar `unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`, lo que limita la portabilidad a entornos sin bitsandbytes.
- Sin métricas de rendimiento ni pruebas de regresión: no apto para producción sin una evaluación previa propia.
- Repositorio con muy poca tracción (64 descargas, 0 likes): no hay comunidad que haya validado el modelo ni reportado problemas.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud20242024/Qwen2.5-Coder-1.5B-Java-Tutor-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Modelo original Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper de PEFT (referenciado en tags): https://arxiv.org/abs/1910.09700
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
