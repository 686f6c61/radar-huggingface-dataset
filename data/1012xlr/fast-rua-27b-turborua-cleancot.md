# 1012xlr/Fast-RUA-27B-TurboRUA-CleanCoT

## Resumen

Fast-RUA-27B-TurboRUA-CleanCoT es un ajuste fino (SFT) del modelo Haodong082399/Fast-RUA-27B-SFT, orientado a robótica y a la tarea de robot-use agent (RUA). Lo publica el usuario 1012xlr en Hugging Face y se apoya en la arquitectura Qwen3_5ForConditionalGeneration, con 27,36 mil millones de parámetros. El modelo está pensado para tomar decisiones de agente robótico a partir de ventanas causales de tres turnos.

El entrenamiento se realizó sobre el dataset 336labs/TurboRUA-Data, en su variante teacher_sampling_cleancot, que contiene 2.263 episodios y 27.986 decisiones. La ficha del autor documenta una convergencia estable (loss de 1,116 a 0,371–0,43) en 438 pasos y dos épocas, con una longitud máxima de 16.384 tokens. El repositorio ocupa 0,8 GB, aunque la model card indica que los pesos nativos en BF16 suman 54,71 GB repartidos en 31 shards.

La relevancia del modelo radica en su especialización: no es un modelo generalista, sino un agente de uso robótico afinado con datos de cadena de pensamiento limpia (CleanCoT) y un formato de decisión estructurado. Su publicación es muy reciente (diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con atención; la model card menciona FlashAttention-2 y FLA Gated DeltaNet) |
| Parametros totales | 27,36 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se documenta BF16 nativo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, 31 shards, 54,71 GB) + AutoProcessor y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3_5ForConditionalGeneration, un transformer de 27,36 mil millones de parámetros. La model card cita el uso de FlashAttention-2 y de FLA Gated DeltaNet durante el entrenamiento, lo que sugiere una implementación híbrida de atención con componentes de estado lineal. El ajuste se hizo con FSDP2 en precisión BF16 sobre 32 aceleradores Alibaba Cloud PPU-ZW810E, distribuidos en dos nodos de 16 PPU cada uno, con un pico de VRAM de 87,32 GB y un tiempo de pared de 4 horas y 6 minutos.

El entrenamiento empleó el dataset 336labs/TurboRUA-Data en la variante teacher_sampling_cleancot, con 2.263 episodios, 27.986 decisiones y ventanas causales de tres turnos. Los hiperparámetros fueron: batch global de 128 (1 × 4 × 32), 2 épocas y 438 pasos, learning rate de 1e-5 con warmup coseno del 3 %, weight decay de 0,01 y longitud máxima de 16.384 tokens. La loss bajó de 1,116 a un rango de 0,371–0,43, con una train_loss final de 0,5241 y un grad_norm final de 0,24. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Toma de decisiones de agente robótico (robot-use agent) en formato estructurado, entrenado sobre decisiones discretas.
- Razonamiento de cadena de pensamiento limpia (CleanCoT) integrado en el proceso de decisión.
- Procesamiento de ventanas causales de tres turnos, adecuado para contextos de interacción secuencial.
- Generación de texto condicionada a observaciones del entorno robótico.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: parcial, orientado específicamente al bucle de decisión robótica.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles, salvo el modo de razonamiento CleanCoT citado.

## Casos de uso

- Control de brazos robóticos en tareas de manipulación: el modelo recibe observaciones en ventanas de tres turnos y emite decisiones de acción estructuradas, lo que permite integrarlo en un bucle de control de bajo nivel con contexto de 16.384 tokens.
- Agentes de navegación en entornos simulados: al estar entrenado sobre episodios de robot-use agent, puede generar secuencias de decisiones coherentes con el estado del entorno en cada paso.
- Evaluación de políticas robóticas en laboratorio: sirve como política de referencia para comparar contra otros agentes RUA sobre el mismo dataset TurboRUA-Data.
- Generación de datos sintéticos de decisiones: el modelo puede producir trayectorias de decisión etiquetadas para ampliar datasets de entrenamiento de otros agentes.
- Integración en pipelines de investigación de robótica: su formato safetensors nativo y su AutoProcessor facilitan el despliegue con librerías de Hugging Face en entornos de experimentación.
- Análisis de cadenas de razonamiento en robótica: el modo CleanCoT permite inspeccionar el razonamiento intermedio del agente para depurar fallos de política.
- Prototipado de asistentes de operación remota: el modelo puede asistir a un operador humano sugiriendo acciones a partir de la secuencia de observaciones recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento (loss, grad_norm, VRAM pico y tiempo de pared), sin evaluaciones sobre tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 64–80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o aceleradores equivalentes (el entrenamiento usó PPU-ZW810E de 87,32 GB de pico).
- Cabe en GPU de consumo: no en BF16; con cuantización a 8 bits o 4 bits podría acercarse a 24 GB, pero no se documentan cuantizaciones oficiales.
- Opciones de despliegue: Hugging Face Transformers con AutoProcessor y tokenizer; vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-RUA-27B-TurboRUA-CleanCoT | 27,36B | 16.384 | Robot-use agent (SFT CleanCoT) | no disponible | Hugging Face, 0 descargas |
| Haodong082399/Fast-RUA-27B-SFT | 27,36B (base) | no disponible | Robot-use agent (SFT) | no disponible | Hugging Face |
| Otros agentes robóticos de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está altamente especializado en robótica y puede degradarse fuera de ese dominio.
- Riesgo de alucinación: presente como en cualquier modelo generativo, especialmente al emitir decisiones fuera de la distribución del dataset TurboRUA-Data.
- Limitaciones de contexto o idioma: el contexto máximo documentado es de 16.384 tokens; los idiomas soportados no están especificados.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de desplegarlo en producción.
- Caveat importante: el repositorio ocupa 0,8 GB, pero la model card indica 54,71 GB de pesos en 31 shards; conviene verificar que todos los shards estén presentes antes de la inferencia.
- Modelo muy reciente (diciembre de 2026) con cero descargas y cero likes: no hay evidencia comunitaria de estabilidad en producción.
- El pipeline declarado es "robotics", no "text-generation"; las herramientas estándar de generación de texto pueden requerir adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/1012xlr/Fast-RUA-27B-TurboRUA-CleanCoT
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-27B-SFT
- Dataset citado (no verificado en la búsqueda): 336labs/TurboRUA-Data
