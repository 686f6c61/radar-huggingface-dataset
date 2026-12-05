# FoldedMoon/web-attack-detection-distilroberta

## Resumen

`FoldedMoon/web-attack-detection-distilroberta` es un modelo de clasificación de texto basado en la arquitectura RoBERTa (variante DistilRoBERTa) y ajustado, a tenor de su nombre, para la detección de ataques web. Lo publica el usuario FoldedMoon en Hugging Face bajo licencia Apache 2.0. El repositorio tiene un tamaño de 0,3 GB y contiene pesos en formato safetensors con 82.119.938 parámetros totales, lo que lo sitúa en la gama de modelos encoder compactos aptos para inferencia en CPU.

La relevancia de este tipo de modelos reside en su uso como clasificadores ligeros dentro de pipelines de seguridad (WAF, detección de payloads maliciosos, filtrado de peticiones HTTP), donde la latencia y el coste de despliegue importan más que la capacidad generativa. Al ser un encoder de ~82 M de parámetros, puede ejecutarse en entornos con recursos limitados y procesar grandes volúmenes de peticiones.

No obstante, la información pública disponible es mínima: la model card no incluye descripción, datos de entrenamiento, etiquetas de salida ni métricas. Todo lo que sigue se basa exclusivamente en los metadatos del repositorio y en la arquitectura conocida de DistilRoBERTa; cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, variante DistilRoBERTa) |
| Parametros totales | 82.119.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilRoBERTa base: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilRoBERTa, una versión destilada de RoBERTa-base que reduce el número de capas del encoder original (de 12 a 6) manteniendo el tamaño de las representaciones. Con 82,1 M de parámetros, es un encoder bidireccional orientado a tareas de comprensión y clasificación, no a generación autoregresiva. La cabeza de clasificación concreta (número de etiquetas, tarea exacta) no está documentada en la model card.

No hay información pública sobre el dataset de entrenamiento, el número de tokens utilizados, el proceso de ajuste (fine-tuning supervisado, destilación adicional) ni posibles técnicas de aumento de datos. Tampoco se documentan hiperparámetros, época de entrenamiento ni procedimiento de evaluación. La única información fiable es la derivada de los metadatos del repositorio y del nombre del modelo, que sugiere una tarea de detección de ataques web (posiblemente clasificación binaria o multiclase de payloads HTTP).

## Capacidades

- Clasificación de texto: el modelo está diseñado para tareas de clasificación, presumiblemente detección de ataques web, según indica su nombre.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Inferencia eficiente: al ser un encoder de ~82 M de parámetros, es adecuado para clasificación de alto volumen con baja latencia en CPU o GPU modesta.

## Casos de uso

- Detección de payloads maliciosos en peticiones HTTP: el modelo puede clasificar parámetros, cabeceras o cuerpos de petición como benignos o maliciosos, integrándose en un WAF o en un proxy inverso para bloquear intentos de inyección SQL, XSS o command injection.
- Filtrado previo en pipelines de seguridad: al ser un encoder ligero, puede actuar como primera capa de cribado antes de análisis más costosos (reglas, sandbox, modelos mayores), reduciendo el volumen que llega a etapas posteriores.
- Clasificación de logs de servidor web: procesar líneas de log o campos de URL para etiquetar tráfico sospechoso y alimentar sistemas de alerta o SIEM.
- Moderación de contenido en formularios públicos: detectar entradas maliciosas en campos de usuario (comentarios, búsquedas) antes de almacenarlas o mostrarlas.
- Análisis de tráfico en entornos con recursos limitados: desplegar en CPU en dispositivos perimetrales o contenedores pequeños donde no cabe un modelo generativo.
- Investigación en seguridad: servir como baseline para comparar enfoques de detección de ataques web basados en transformers frente a reglas heurísticas o modelos clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para los ~82 M de parámetros; en fp16 o int8, por debajo de 0,5 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, T4, etc.).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en sistemas embebidos con suficiente RAM.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), ONNX Runtime, así como exportación a llama.cpp no aplicable (no es un modelo generativo). También puede servirse con Text Embeddings Inference o un endpoint simple de FastAPI.
- Latencia y throughput estimados: no disponible; al ser un encoder de 6 capas, se espera latencia de milisegundos por muestra en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoldedMoon/web-attack-detection-distilroberta | 82,1 M | no disponible | Clasificación de ataques web | Apache 2.0 | Hugging Face |
| distilroberta-base | ~82 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| roberta-base | ~125 M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face |
| Modelos de detección de ataques web basados en reglas (ModSecurity CRS) | no aplica | no aplica | Detección por reglas | Apache 2.0 | GitHub |

La comparación con alternativas específicas de detección de ataques web no está disponible, ya que no se han publicado métricas ni detalles del ajuste que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe la tarea, las etiquetas, el dataset ni el proceso de entrenamiento, lo que impide validar su comportamiento.
- Riesgo de falsos positivos y falsos negativos: sin métricas publicadas, no se puede estimar su precisión en producción.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no se pueden evaluar sesgos ni cobertura de distintos tipos de ataque.
- Idiomas: no se especifican idiomas soportados; podría estar limitado al inglés o a un conjunto reducido.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el modelo.
- No apto para decisiones de seguridad críticas sin validación previa: debe evaluarse con un conjunto de datos propio antes de desplegarlo en producción.
- Fecha de creación futura en los metadatos (2026-12-05): dato anómalo que sugiere que el repositorio puede ser de prueba o que los metadatos no son fiables.

## Enlaces

- Hugging Face: https://huggingface.co/FoldedMoon/web-attack-detection-distilroberta
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
