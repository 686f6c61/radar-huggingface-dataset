# eulogik/fugusashi-v1.3

## Resumen

Fugusashi v1.3 es un clasificador de prompts basado en ModernBERT, desarrollado por el usuario eulogik, que actúa como motor de enrutamiento inteligente entre distintos modelos de lenguaje. En lugar de generar texto, el modelo recibe un prompt de usuario y decide a qué LLM de un conjunto predefinido (etiquetado como clases gpt-oss, hermes y lfm) debe enviarse, devolviendo además una explicación en lenguaje natural y una puntuación de confianza. Con 149,6 millones de parámetros, está diseñado para ejecutarse en CPU y en dispositivos de borde, con una latencia declarada de 22 ms en MPS y 35 ms en CPU sobre un Apple M3 Pro.

El problema que aborda es el coste y la latencia de enviar todas las peticiones al modelo más grande disponible. Al clasificar la intención del prompt en una de tres categorías, permite despachar consultas sencillas a modelos pequeños y baratos y reservar los grandes para tareas complejas. El autor lo presenta como una alternativa libre y autoalojable a soluciones propietarias de orquestación multi-modelo, con licencia MIT y compatibilidad declarada con la API de chat completions de OpenAI.

La relevancia actual del modelo es limitada pero concreta: se trata de un componente de infraestructura para pasarelas LLM, no de un modelo generativo. Su interés reside en la combinación de clasificación ligera, decisiones explicables y un protocolo de aprendizaje federado con privacidad diferencial, aunque la evaluación publicada se basa en conjuntos de datos muy reducidos (224 ejemplos de entrenamiento y 30 prompts de validación), lo que exige cautela antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT base), clasificador de secuencias |
| Parametros totales | 149.607.171 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,2 GB |
| Libreria declarada | hermes |
| Clases de salida | 3 (gpt-oss, hermes, lfm) |
| Latencia declarada | 22 ms mediana en MPS; 35 ms en CPU (Apple M3 Pro) |

## Arquitectura y entrenamiento

El modelo se construye sobre ModernBERT base y se afina como clasificador de tres clases, una por cada familia de LLM de destino. El pipeline de decisión combina tres señales: el clasificador aprendido, un enrutador por similitud y un optimizador de coste, cuyas salidas se agregan mediante una puntuación de consenso y confianza. Si la confianza supera el umbral de 0,3, se devuelve la decisión de la capa 1; en caso contrario, se deriva a una capa 2 de orquestación multiagente con entrenamiento GRPO. El autor menciona además un bucle de retroalimentación continua y un mecanismo de respaldo (*fallback*) para los casos de baja confianza.

El entrenamiento se realizó con entropía cruzada y un programador de tasa de aprendizaje coseno, sobre 224 ejemplos divididos en 179 de entrenamiento y 45 de prueba (semilla 42), con un tiempo de entrenamiento de 163 segundos en CPU. El autor declara técnicas de evolución de estrategias (CMA-ES), aprendizaje federado con agregación federada y privacidad diferencial a nivel de cliente con épsilon analítico. Cabe señalar que la propia model card retira la precisión simulada del protocolo federado a la espera de una nueva ejecución, por lo que esa parte no está validada.

## Capacidades

- Clasificación de prompts en tres clases de modelo (gpt-oss, hermes, lfm) para enrutamiento.
- Generación de explicaciones en lenguaje natural sobre la decisión de enrutamiento (XAI).
- Puntuación de confianza por decisión y estrategia de respaldo cuando la confianza es baja.
- Enrutamiento por similitud y optimización de coste como señales complementarias al clasificador.
- Orquestación multiagente de segunda capa para casos ambiguos.
- Compatibilidad declarada con la API de chat completions de OpenAI (endpoint v1/chat/completions, streaming y function calling a nivel de pasarela).
- Ejecución en CPU y en dispositivos de borde, sin GPU.
- Soporte de aprendizaje federado con privacidad diferencial (protocolo declarado, resultados pendientes de revalidación).
- Capacidades multilingües: no disponibles; el modelo solo declara inglés.

## Casos de uso

- Pasarela LLM con enrutamiento por coste: el clasificador decide si un prompt va a un modelo pequeño o a uno grande, reduciendo el gasto en consultas simples sin intervención humana.
- Atención al cliente automatizada: las consultas de FAQ se enrutan a modelos ligeros y las incidencias complejas a modelos mayores, manteniendo la latencia baja gracias a los 22-35 ms de decisión.
- Asistentes de código en CI/CD: los prompts de generación de código se clasifican y despachan al modelo especializado, integrándose en un proxy compatible con la API de OpenAI.
- Enrutamiento en pipelines RAG: la consulta del usuario se clasifica antes de la recuperación para elegir el modelo con mejor relación coste-calidad según el tipo de pregunta (factual, matemática, creativa).
- Despliegue en borde y dispositivos móviles: al ejecutarse en CPU sin GPU, puede integrarse en aplicaciones locales que necesiten decidir qué modelo remoto invocar sin enviar el prompt completo a un servicio de clasificación.
- Observabilidad y gobernanza de IA: las explicaciones en lenguaje natural y las puntuaciones de confianza permiten auditar por qué se eligió cada modelo en un flujo de producción.
- Prototipado de arquitecturas multi-modelo: sirve como componente de decisión en sistemas de ensemble o de orquestación multiagente antes de invertir en infraestructura propia.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision de despacho inteligente | 80,0 % (24/30) | Prompts reservados, 3 modelos |
| Baseline solo coste | 36,7 % | Mejora de 2,2x, p = 1,4 x 10^-3 (test exacto de Fisher) |
| Baseline por palabras clave | 76,7 % | Diferencia no significativa (p = 1,00) |
| Baseline kNN | 83,3 % | Diferencia no significativa (p = 1,00) |
| Precision en test | 80,0 % (36/45), F1 macro 0,83 | Conjunto de prueba del autor |
| Latencia de inferencia | 22 ms mediana en MPS; 35 ms en CPU | Apple M3 Pro |
| Tiempo de entrenamiento | 163 s en CPU, 4 epocas | Apple M3 Pro |
| Sobrecarga por decision | <4 ms | Excluyendo la inferencia del LLM destino |

El propio autor advierte que la evaluacion preliminar se hizo sobre 20 prompts seleccionados a mano y que es demasiado pequena para publicarse como benchmark. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, un modelo de 149,6 M de parametros en fp32 ocupa aproximadamente 0,6 GB, por lo que cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU; el autor reporta 22 ms en MPS (Apple Silicon). Cualquier GPU con soporte para PyTorch o transformers es suficiente.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y Apple Silicon con MPS.
- Opciones de despliegue: al ser un modelo de transformers con pesos safetensors, puede servirse con transformers, vLLM o TGI; el autor distribuye ademas un paquete en PyPI (fugusashi) y un proxy compatible con la API de OpenAI. No se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 22 ms medianos en MPS y 35 ms en CPU por decision en un M3 Pro; sobrecarga adicional inferior a 4 ms por decision. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fugusashi v1.3 | 149,6 M | No disponible | Clasificador de enrutamiento entre 3 LLM | MIT | Hugging Face, PyPI |
| ModernBERT base (modelo base) | 149 M | 8.192 tokens (referencia del modelo base) | Encoder generico | Apache 2.0 | Hugging Face |
| RouteLLM (referencia de enrutamiento) | No disponible | No disponible | Enrutamiento coste-calidad entre modelos | No disponible en la informacion | Repositorio publico |

No se dispone de datos de benchmarks comparables publicados por el autor frente a otras soluciones de enrutamiento, por lo que la comparativa se limita a la naturaleza del componente y no a su rendimiento relativo.

## Limitaciones y advertencias

- Evaluacion muy reducida: 224 ejemplos de entrenamiento y 30 prompts de validacion; el autor reconoce que es insuficiente para publicarse como benchmark.
- Solo ingles: no se declaran capacidades multilingues, lo que limita su uso en castellano sin reentrenamiento.
- Solo tres clases de destino: la utilidad depende de que los modelos de destino (gpt-oss, hermes, lfm) encajen con la infraestructura del usuario.
- Riesgo de clasificacion erronea: con una precision del 80 % en un conjunto pequeno, un 20 % de prompts puede enrutarse al modelo inadecuado, con impacto en coste o calidad.
- Los resultados del aprendizaje federado con privacidad diferencial estan retirados a la espera de una nueva ejecucion; no deben citarse como validados.
- Las comparaciones con baselines por palabras clave y kNN no son estadisticamente significativas, por lo que la ventaja frente a heuristicas simples no esta demostrada.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las licencias de los modelos de destino y de los servicios de inferencia utilizados.
- Dependencia de OpenRouter y de la API compatible de OpenAI para el despacho real; el modelo solo decide, no ejecuta la inferencia del LLM final.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eulogik/fugusashi-v1.3
- Repositorio GitHub: https://github.com/eulogik/fugusashi
- Paquete PyPI: https://pypi.org/project/fugusashi/
- Paper (LaTeX): https://github.com/eulogik/fugusashi/blob/main/paper/main.tex
- Modelo base ModernBERT: https://huggingface.co/microsoft/modernbert-base
