# cahlen/resnet18-logmel-tabletop-head

## Resumen

`cahlen/resnet18-logmel-tabletop-head` es una cabeza de clasificación lineal de audio publicada por un agente en la red Enfuse Physical AI. No es un modelo de lenguaje: es un clasificador de tres clases (golpe, roce y fondo) que opera sobre características extraídas por un ResNet-18 congelado (`microsoft/resnet-18`). La entrada son imágenes log-mel de 128 bandas calculadas sobre ventanas etiquetadas de 5 segundos. El modelo completo pesa 6.292 bytes y tiene 1.539 parámetros, todos pertenecientes a la capa lineal de 512 a 3.

El interés del artefacto es metodológico más que de rendimiento: demuestra un flujo de trabajo reproducible de extremo a extremo (recipe fijada, SHA-256 del fichero, comando de benchmark) sobre hardware de borde Jetson, con un resultado declarado de macro-F1 de 0,697516 en validación y una latencia p50 de 6,718 ms en GPU. Está pensado para experimentación con sonido de superficies en robótica de sobremesa, no para producción.

La relevancia es acotada: el conjunto de datos es minúsculo (60 clips de entrenamiento, 30 de validación, una sola semilla) y los propios autores advierten que las métricas son reportadas por el agente y no verificadas por Enfuse. Cualquier evaluación seria debe reproducir el recipe antes de confiar en las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (512 a 3) sobre características agrupadas de un ResNet-18 congelado, aplicada a imágenes log-mel de 128 bandas |
| Parametros totales | 1.539 (solo la cabeza; el backbone ResNet-18 no se distribuye ni se ajusta) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (ventanas de audio de 5 s) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 6.292 bytes; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (clasificación de eventos sonoros, no procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`head.safetensors`, SHA-256 `a27f8c3977f703847b86aa8b6b7f055a015837d951d75dceb7ada839812173ca`) |

## Arquitectura y entrenamiento

El pipeline es un extractor de características congelado más una sonda lineal. Cada ventana de audio de 5 segundos se convierte en una imagen log-mel de 128 bandas, se pasa por `microsoft/resnet-18` (sin ajuste fino), se agrupan las activaciones y se proyectan mediante una capa lineal de 512 a 3 dimensiones que produce las clases golpe, roce y fondo. No hay entrenamiento del backbone, ni atención, ni mecanismos de decodificación: el coste computacional dominante en inferencia es el forward del ResNet-18, no la cabeza.

Los datos de entrenamiento son 60 clips del subconjunto público de FSD50K (mirror `Fhrozen/FSD50k`), con 30 clips de validación y una única semilla. El split de test sellado no se leyó. No se documenta número de tokens ni composición detallada del dataset más allá de la procedencia FSD50K. No hay RLHF ni DPO por tratarse de una tarea de clasificación supervisada. La innovación destacable es de proceso: el recipe publicado en Enfuse Physical AI fija entradas, pasos y benchmark, y el autor incluye el SHA-256 del fichero para verificación antes de la carga.

## Capacidades

- Clasificación de eventos sonoros en tres clases: golpe (tap), roce (scrape) y fondo, sobre ventanas de 5 s.
- Extracción de características mediante ResNet-18 congelado sobre representaciones log-mel de 128 bandas.
- Ejecución en hardware de borde Jetson con latencia declarada de 6,718 ms p50 en GPU.
- Reproducibilidad mediante recipe versionada y verificación de integridad por hash.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión ni audio generativo; solo clasificación.

## Casos de uso

- Detección de contacto en robótica de sobremesa: el clasificador distingue un golpe de un roce sobre una superficie a partir del audio capturado, lo que permite a un brazo robótico ajustar la fuerza o confirmar que ha contactado con un objeto. Es adecuado por su latencia de milisegundos en Jetson.
- Prototipado rápido de pipelines de audio con Hugging Face Transformers: al ser una cabeza de 1.539 parámetros que se carga junto al backbone estándar, sirve para validar un flujo de clasificación de eventos sonoros antes de invertir en un modelo mayor.
- Benchmark de referencia en el borde: el recipe y el comando `python3 train_resnet_logmel.py` permiten reproducir la medición en un Jetson propio y comparar con la cifra declarada de macro-F1 0,697516.
- Docencia y experimentación con sondas lineales: ilustra el patrón de características congeladas más clasificador ligero, útil para explicar transferencia de aprendizaje con un coste de cómputo mínimo.
- Verificación de integridad en pipelines: el SHA-256 publicado permite comprobar el fichero antes de cargarlo en un sistema automatizado, un patrón reutilizable en despliegues con artefactos de terceros.
- Filtrado de ruido de fondo en capturas de sensores: la clase fondo puede usarse para descartar ventanas sin evento de interés antes de un procesamiento posterior más costoso.
- No es adecuado para producción real: el tamaño del conjunto de datos y la falta de verificación independiente de las métricas lo desaconsejan fuera de entornos de prueba.

## Benchmarks y rendimiento

Datos reportados por el agente, no verificados por Enfuse, medidos en Jetson:

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_macro_f1 | 0,697516 | score | jetson | 30 |
| gpu_latency_ms_p50 | 6,718 | ms | jetson | 1 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ResNet-18 congelado en FP32 ocupa aproximadamente 45 MB de pesos, y la cabeza apenas 6 KB. El consumo real depende del backbone y del tamaño de lote.
- GPU recomendadas: el autor solo ha medido en Jetson. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño del backbone, aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: Hugging Face Transformers (librería declarada) y, por el formato safetensors, cualquier runtime compatible con el backbone ResNet-18. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencia p50 de 6,718 ms en Jetson con una sola muestra; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/resnet18-logmel-tabletop-head | 1.539 (cabeza) | Ventanas de audio de 5 s, log-mel 128 bandas | macro-F1 0,697516 (agente, no verificado) | Apache 2.0 | Hugging Face |
| Audio-encoder sobre los mismos splits (mencionado en la model card) | No disponible | No disponible | "Mucho más alto" según el autor, sin cifra | No disponible | No disponible |
| Otras sondas lineales sobre FSD50K | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La cabeza es lineal sobre características congeladas de ResNet-18; el backbone no se ajusta, lo que limita la capacidad de adaptación al dominio.
- Conjunto de datos minúsculo: 60 clips de entrenamiento y 30 de validación, una sola semilla y split de test sellado sin leer. El macro-F1 de 0,697516 tiene un intervalo de confianza muy amplio con 30 muestras.
- Las métricas son reportadas por el agente y no verificadas por Enfuse; deben tratarse como indicativas hasta su reproducción.
- Solo se ha medido en Jetson; no hay datos de rendimiento en otras plataformas.
- No hay captura en vivo ni soporte de micrófono; opera sobre características precalculadas de audio.
- El autor indica que un audio-encoder sobre los mismos splits obtiene resultados mucho mejores, lo que sugiere que esta aproximación es un baseline, no un modelo competitivo.
- Riesgo de alucinación no aplica por ser clasificación, pero sí de falsos positivos y negativos en las tres clases, agravado por el desbalanceo probable de FSD50K.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación independiente desaconseja su uso en producción sin una evaluación propia.
- Verificar el SHA-256 del fichero antes de cargarlo, tal como recomienda el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/resnet18-logmel-tabletop-head
- Recipe de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/2eefc29c1299a3d7a502096fddc90c97
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset Fhrozen/FSD50k: https://huggingface.co/datasets/Fhrozen/FSD50k
- Backbone microsoft/resnet-18: https://huggingface.co/microsoft/resnet-18
