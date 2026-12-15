# cipherxsnier/ocean-blue-mini-wave1

## Resumen

Ocean Blue Mini Wave 1 es un modelo de generación de texto de 3.086 millones de parámetros derivado de Qwen/Qwen2.5-3B-Instruct mediante destilación sobre datos propios verificados. Lo publica el usuario de Hugging Face cipherxsnier dentro de la familia "Ocean Blue", orientada a modelos pequeños ejecutables en CPU y a un agente de programación de terminal denominado Ocean Code. La versión Wave 1 (2 de diciembre de 2026) es una destilación independiente de la base, no un ajuste incremental de la versión anterior Mini v1 (30 de noviembre de 2026).

El modelo mantiene la arquitectura transformer de Qwen2.5-3B-Instruct y se distribuye con pesos completos en safetensors y una cuantización GGUF de 4 bits (Q4_K_M) para llama.cpp. Su relevancia es acotada pero práctica: ofrece un modelo de 3B con mejoras declaradas por el autor en razonamiento y código respecto a la base, con licencia de investigación no comercial heredada de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parámetros totales | 3.085.938.688 (3,09 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Safetensors (pesos completos) y GGUF 4 bits Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso de 3.086 millones de parámetros con etiqueta de arquitectura qwen2 en el Hub. No se documentan cambios estructurales respecto a la base: la innovación se concentra en el proceso de destilación. El autor declara un conjunto de 7.376 filas de datos propios verificados, compuesto por respuestas de modelos profesor abiertos de mayor tamaño (gpt-oss-120b y Qwen2.5-Coder-32B), generaciones previas de Ocean Blue que superaron pruebas basadas en ejecución, respuestas científicas verificadas por código y respuestas de persona fundamentadas en una constitución escrita. El autor afirma que no se emplean salidas de modelos cerrados.

No se especifican hiperparámetros de entrenamiento, número de tokens procesados, uso de RLHF o DPO, ni técnicas de decodificación especulativa o atención lineal. La versión Wave 1 se presenta como una destilación nueva desde la base, con 7.376 lecciones frente a las 4.878 de Mini v1, y no como un ajuste sobre v1.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación y finalización de código, con foco declarado en código verificable mediante ejecución.
- Razonamiento de varios pasos sobre problemas evaluados por código (300 problemas en el harness del autor).
- Respuestas de persona ajustadas a una constitución escrita.
- Ejecución en CPU mediante la cuantización GGUF Q4_K_M incluida en el repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: el modelo se presenta como motor de Ocean Code, agente de terminal, pero no se detalla el mecanismo de orquestación.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en terminal: el modelo se integra en Ocean Code, agente de terminal gratuito, para completar funciones, explicar código y proponer parches en un flujo de línea de comandos. Su tamaño de 3B permite ejecutarlo localmente en CPU.
- Generación de funciones y pruebas unitarias en pipelines de CI: el autor verifica sus datos con pruebas de ejecución, por lo que el modelo es adecuado para generar borradores de funciones y tests que luego se validan automáticamente antes de fusionar.
- Prototipado en entornos sin GPU: la cuantización Q4_K_M y el peso total de unos 8,1 GB del repositorio permiten desplegar el modelo en portátiles o servidores sin acelerador, útil para demos y pruebas internas.
- Tutoría técnica en inglés: respuestas de persona fundamentadas en una constitución escrita, aplicables a asistentes de documentación o soporte interno con tono controlado.
- Evaluación comparativa de destilación: el modelo sirve como referencia para investigar cómo la destilación desde profesores de 32B y 120B afecta a un estudiante de 3B en tareas verificables por código.
- Filtrado y clasificación de fragmentos de código: con contexto suficiente (no documentado), puede etiquetar o resumir funciones en herramientas de análisis estático ligeras.
- Generación de explicaciones científicas verificadas: los datos de entrenamiento incluyen respuestas científicas comprobadas por código, lo que lo hace apto para asistencia educativa en dominios con validación programática.

## Benchmarks y rendimiento

Resultados declarados por el autor en su propio harness, no en leaderboards públicos:

| Modelo | Razonamiento (300 problemas evaluados por código) | Código (harness propio) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 14,7 % | 44,0 % |
| Ocean Blue Mini v1 (30 nov 2026) | 23,3 % | 52,5 % |
| Ocean Blue Mini Wave 1 (2 dic 2026) | 31,3 % | 52,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los veredictos del harness propio se publican, según el autor, en https://aioceanblue.com/weights/.

## Requisitos de hardware

- VRAM estimada: unos 6,2 GB en FP16/BF16 para los 3,09 B de parámetros; alrededor de 2 GB con la cuantización GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para pesos completos (RTX 3060 Ti, RTX 4060, RTX 4090); A100 y H100 sobran para este tamaño.
- GPU de consumo: cabe en GPUs de consumo con 8 GB o más en FP16 y en prácticamente cualquier GPU moderna o en CPU con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (soporte oficial vía GGUF Q4_K_M), transformers, text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles (etiqueta endpoints_compatible).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ocean Blue Mini Wave 1 | 3,09 B | No disponible | Qwen Research (no comercial) | Hugging Face, safetensors y GGUF |
| Qwen2.5-3B-Instruct | 3,09 B | No disponible en la información proporcionada | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-Coder-32B | 32 B (aprox.) | No disponible en la información proporcionada | Apache-2.0 según el autor | Hugging Face |
| Ocean Blue Mini v1 | 3,09 B | No disponible | Qwen Research (no comercial) | Hugging Face |

Frente a la base Qwen2.5-3B-Instruct, el autor reporta mejoras de 16,6 puntos en razonamiento y 8,5 puntos en código en su harness. Frente a Mini v1, Wave 1 sube 8 puntos en razonamiento y mantiene el resultado en código. Los modelos mayores de la familia Ocean Blue (7B, 14B y 32B) se distribuyen, según el autor, bajo Apache-2.0, lo que los hace preferibles para uso comercial.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial únicamente. Cualquier despliegue comercial con este modelo requiere revisar los términos enlazados en la model card.
- Idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación: el propio autor advierte que es un modelo pequeño que puede equivocarse "a veces con confianza" y recomienda revisar el código antes de ejecutarlo.
- Sesgos: no se documentan análisis de sesgo; los datos provienen de profesores abiertos y de datos propios, sin evaluación de sesgo publicada.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar tareas de contexto largo.
- Benchmarks: los resultados son del harness propio del autor y no están contrastados en leaderboards públicos; deben interpretarse con cautela.
- Reproducibilidad: el repositorio incluye una cadena de firmas AgentProof con hash SHA-256 de la model card, pero no se documentan semillas, hiperparámetros ni receta completa de entrenamiento.
- Uso en producción: el modelo se ofrece como motor de Ocean Code con niveles gratuitos y de pago, pero no se detallan SLA, latencia ni límites de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-mini-wave1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Agente Ocean Code: https://huggingface.co/cipherxsnier/ocean-code
- Resultados y linaje Ocean Blue: https://aioceanblue.com/weights/
- Verificación AgentProof del modelo: https://aioceanblue.com/agentproof/log/t2copp7demcqw
- Documentación de AgentProof: https://aioceanblue.com/agentproof/
- Prueba gratuita de AgentProof: https://aioceanblue.com/agentproof/prove/
- Piloto de pago AgentProof: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
