# MrVempiree/Blanc-Ai

## Resumen
Blanc-Ai es un modelo de lenguaje de 10,04 millones de parámetros entrenado desde cero por Lavish Gangwar (usuario MrVempiree en Hugging Face). Se trata de un proyecto de carácter formativo, no de un modelo orientado a producción: el propio autor lo describe en la model card como "un modelo de aprendizaje, no un experto".

El modelo se entrenó durante 2.400 pasos, alcanzando una pérdida de entrenamiento de 4,02 y una pérdida de prueba de 4,08. Los pesos se distribuyen en un único fichero `blanc_nano.npz` junto con el vocabulario (`vocab.json`) y las métricas de entrenamiento (`metrics_xl.json`), lo que indica un formato propietario de NumPy en lugar de estándares como safetensors o GGUF.

Su relevancia es limitada para desarrolladores en busca de un modelo listo para uso práctico, ya que el propio autor advierte de que las muestras generadas son débiles. Resulta útil únicamente como referencia educativa sobre el proceso de entrenamiento de un transformer de escala nano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parámetros totales | 10,04 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.npz` (NumPy), vocab en `.json` |

## Arquitectura y entrenamiento
El modelo es un transformer de escala nanométrica entrenado desde cero. La información proporcionada no detalla el número de capas, dimensión del modelo, número de cabezas de atención ni tamaño del vocabulario. Tampoco se especifican la composición del dataset de entrenamiento, el número total de tokens procesados ni si hubo etapas de RLHF o DPO.

Los únicos datos de entrenamiento disponibles son el número de pasos (2.400), la pérdida de entrenamiento (4,02) y la pérdida de prueba (4,08). La proximidad entre ambas pérdidas sugiere ausencia de sobreajuste severo, aunque una pérdida de 4,0 en un modelo de 10 M de parámetros indica un modelado de lenguaje rudimentario. El fichero `metrics_xl.json` recoge las métricas del proceso, pero no se ha publicado su contenido.

## Capacidades
- Generación de texto básica, limitada a muestras de baja calidad según el propio autor.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte para agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; no se especifican los idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento.
- No se documenta seguimiento de instrucciones ni alineación.

## Casos de uso
- Aprendizaje del ciclo completo de entrenamiento: el repositorio incluye métricas y vocabulario, por lo que sirve para estudiar cómo se construye y evalúa un transformer desde cero.
- Docencia en cursos de NLP: un modelo de 10 M de parámetros con pérdida de 4,02 es un ejemplo claro de las limitaciones de escala y datos en modelos de lenguaje.
- Pruebas de infraestructura de inferencia: útil para validar pipelines de carga de pesos `.npz` en entornos de desarrollo antes de trabajar con modelos mayores.
- Experimentación con tokenizadores: el `vocab.json` permite analizar decisiones de vocabulario y su efecto en la pérdida.
- Reproducción de experimentos educativos: los hiperparámetros conocidos (2.400 pasos) permiten replicar el entrenamiento en hardware modesto.
- Análisis de curvas de aprendizaje: el fichero de métricas permite estudiar la evolución de la pérdida en un entrenamiento corto.

No se recomienda su uso en ninguna aplicación de producción, atención al cliente ni generación de código, dado que el autor advierte explícitamente de que las respuestas no son fiables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (10,04 M de parámetros en float32 ocupan aproximadamente 40 MB de pesos), por lo que cabe en cualquier GPU consumer, CPU o incluso Raspberry Pi.
- GPU recomendadas: ninguna en particular; cualquier GPU con más de 1 GB de VRAM es sobrada. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las actuales (RTX 3060, RTX 4090, GTX 1650, etc.) y en CPU.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `.npz` requiere un script de inferencia propio, no disponble en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Blanc-Ai | 10,04 M | no disponible | no disponible | Hugging Face (`.npz`) |
| karpathy/nanoGPT | ~10-124 M (configurable) | 256-1024 tokens | MIT | GitHub |
| EleutherAI/pythia-14m | 14 M | 2048 tokens | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Hugging Face |

Blanc-Ai se sitúa en la misma categoría que nanoGPT y pythia-14m por escala y propósito educativo. Frente a ellos carece de licencia declarada, de resultados de benchmarks y de formato estándar de pesos.

## Limitaciones y advertencias
- Calidad de generación muy baja: pérdida de prueba de 4,08 y advertencia explícita del autor de que las muestras son débiles.
- Riesgo de alucinación elevado por la escala reducida del modelo y la ausencia de alineación.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones con ventanas largas.
- Idiomas soportados no definidos; se desconoce si funciona en castellano.
- Formato `.npz` no estándar: requiere código de inferencia propio para cargar los pesos.
- Repositorio sin descargas ni likes y tamaño de 0,0 GB registrado, lo que sugiere una publicación muy reciente o incompleta.
- No apto para producción, ni para atención al cliente, ni para generación de código fiable.

## Enlaces
- Hugging Face: https://huggingface.co/MrVempiree/Blanc-Ai
