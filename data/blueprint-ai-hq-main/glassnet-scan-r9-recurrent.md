# blueprint-ai-hq-main/glassnet-scan-r9-recurrent

## Resumen

Glassnet-scan-r9-recurrent es un modelo de lenguaje recurrente desarrollado desde cero por el usuario blueprint-ai-hq-main. Se trata de un experimento de investigación centrado en interpretabilidad, no de un modelo de propósito general: el propio autor lo etiqueta como experimental y advierte explícitamente de que no puede mantener una conversación. Está implementado en NumPy y distribuido en formato safetensors con pesos en float32.

Con 4.735.970 parámetros y un contexto efectivo medido de solo 2 tokens, el modelo se sitúa en un régimen muy alejado de los transformers actuales. Su interés no reside en el rendimiento, sino en la trazabilidad de sus mediciones: el autor publica métricas honestas de precisión con teacher forcing (16,27%) frente a precisión en modo libre (5,00%), así como una medida del movimiento del estado interno ante un token situado 16 pasos atrás (0,88%), que cuantifica su capacidad real de memoria.

Es relevante ahora como pieza de estudio para quienes investigan arquitecturas recurrentes, dinámica de estados ocultos y evaluación rigurosa de modelos pequeños entrenados desde cero, más que como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente, entrenada desde cero (detalles de capas no disponibles) |
| Parametros totales | 4.735.970 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2 tokens (contexto efectivo medido) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), config.json, MANIFEST.json |

## Arquitectura y entrenamiento

La model card describe el modelo como un modelo de lenguaje recurrente construido desde cero, con implementación en NumPy y pesos exportados a safetensors en float32. No se detallan el número de capas, la dimensión del estado oculto ni el mecanismo recurrente concreto (RNN, GRU, LSTM u otra variante), por lo que esos datos figuran como no disponibles. El repositorio incluye un MANIFEST.json y hashes SHA-256 tanto de los pesos canónicos como del contenedor, lo que facilita la verificación de integridad.

No hay información publicada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor sí documenta una evaluación centrada en la dinámica interna: la métrica de movimiento de estado desde un token 16 pasos atrás (0,88%) sugiere que la influencia de tokens lejanos sobre el estado es mínima, coherente con el contexto efectivo de 2 tokens medido.

## Capacidades

- Generación de texto a nivel de siguiente token, con precisión limitada (16,27% con teacher forcing, 5,00% en modo libre).
- No mantiene conversaciones: el autor lo declara explícitamente como no conversacional.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüismo: solo inglés.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- Orientado a interpretabilidad: permite inspeccionar la evolución del estado recurrente y su dependencia del historial.

## Casos de uso

- Investigación en arquitecturas recurrentes: sirve como banco de pruebas reproducible (hashes publicados) para estudiar cómo decae la información en el estado oculto a lo largo de los pasos.
- Estudio de interpretabilidad: la métrica de movimiento de estado permite analizar qué componentes del estado retienen información de tokens pasados y cuáles no.
- Reproducción de experimentos desde cero: al estar implementado en NumPy y con pesos en safetensors, es adecuado para validar pipelines de entrenamiento y evaluación en entornos docentes.
- Comparación de métricas de evaluación: su distinción entre precisión con teacher forcing y en modo libre es un ejemplo práctico para enseñar por qué la segunda es la métrica honesta.
- Docencia sobre limitaciones de contexto: el contexto efectivo de 2 tokens sirve para ilustrar empíricamente el problema del desvanecimiento de información en modelos recurrentes.
- Auditoría de integridad de artefactos: el esquema de hashes canónicos y de contenedor puede reutilizarse como plantilla para verificar la reproducibilidad de pesos en otros proyectos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de siguiente token en held-out (teacher-forced) | 16,27% |
| Precision en modo libre (alimentado con su propia salida) | 5,00% |
| Repeticion en modo libre | 0,915 |
| Movimiento de estado desde un token 16 pasos atras | 0,88% |
| Parametros | 4.735.970 |
| Contexto efectivo medido | 2 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (4,7 M de parámetros ocupan unos 19 MB de pesos); el cuello de botella es la implementación en NumPy, no la memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer sirve, aunque no aporta ventaja significativa al estar implementado en NumPy.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: al no ser compatible con runtimes estándar de transformers, requiere ejecución mediante NumPy o conversión manual a otro framework; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| glassnet-scan-r9-recurrent | 4,7 M | 2 tokens (medido) | MIT | Recurrente desde cero, interpretabilidad |
| Modelos recurrentes de referencia tipo RNN/LSTM pequeños | no disponible | no disponible | variable | Investigación y docencia |
| Transformers pequeños de código abierto (por ejemplo, variantes de menos de 10 M) | no disponible | no disponible | variable | Generación de texto básica |

No se dispone de comparaciones directas publicadas con alternativas de la misma categoría en la informacion proporcionada.

## Limitaciones y advertencias

- No es conversacional: el autor lo advierte explícitamente; no debe usarse como asistente.
- Precisión muy baja en modo libre (5,00%), lo que implica salidas de baja calidad y alto riesgo de texto incoherente.
- Repetición elevada en modo libre (0,915), con tendencia a bucles.
- Contexto efectivo de solo 2 tokens: no puede mantener coherencia más allá de un par de tokens.
- Solo inglés; sin capacidades multilingües.
- La influencia de tokens lejanos sobre el estado es mínima (0,88% a 16 pasos), lo que limita cualquier dependencia de historial.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para producción por sus métricas.
- No se documentan sesgos específicos; al ser un modelo experimental de dominio limitado, cualquier sesgo dependerá del dataset de entrenamiento, que no está publicado.

## Enlaces

- Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-scan-r9-recurrent
- Log de evaluación citado en la model card: `lens/runs/EVAL-R10.txt` (ruta interna del autor, sin URL pública disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles
