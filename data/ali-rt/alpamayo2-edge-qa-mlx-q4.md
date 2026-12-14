# ali-rt/Alpamayo2-Edge-QA-MLX-q4

## Resumen

Alpamayo2-Edge-QA-MLX-q4 es una conversión reducida y cuantizada del modelo visión-lenguaje nvidia/Alpamayo2-Edge, orientada a ejecución íntegra en un iPhone. El autor, ali-rt, ha eliminado el experto de acción de difusión y los pesos de generación de trayectorias del modelo original, de modo que el resultado conserva únicamente la columna vertebral visión-lenguaje para responder preguntas sobre escenas de conducción. Se distribuye en formato MLX con el modelo de lenguaje en 4 bits (tamaño de grupo 64) y la torre de visión SigLIP2 junto con el proyector en BF16.

El paquete está pensado para el ecosistema Apple: incluye una torre de visión compilada para Core ML que puede ejecutarse en la Neural Engine con un número fijo de 720 parches (2 fotogramas de 320x576), y un adaptador LoRA opcional (rango 8 sobre q/k/v/o de las 28 capas) entrenado por autodestilación para generar avisos breves sobre usuarios de la vía. El repositorio ocupa 3,1 GB y se acompaña de una app y un conversor en Swift publicados en GitHub.

La relevancia de esta ficha es doble: por un lado, muestra una ruta práctica para llevar un VLM de conducción autónoma a hardware móvil de 8 GB; por otro, delimita con claridad qué se ha sacrificado (la capacidad de predecir trayectorias) y con qué licencia se redistribuye (OpenMDW 1.1). No es un modelo de propósito general ni un asistente de conducción: es una demostración de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (torre SigLIP2 + proyector + modelo de lenguaje transformer); sin experto de acción de difusión |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con tamaño de grupo 64 en el modelo de lenguaje; BF16 en torre de visión y proyector; torre de visión también compilada para Core ML |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (MLX), más vision.mlmodelc y adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado del VLM de conducción nvidia/Alpamayo2-Edge. La conversión mantiene la torre de visión SigLIP2 y el proyector en BF16, y cuantiza el modelo de lenguaje a 4 bits con grupo de 64. La entrada visual está fijada a 720 parches, equivalentes a 2 fotogramas de 320x576, lo que simplifica el grafo y permite compilar la torre de visión para Core ML y ejecutarla en la Neural Engine. El autor ha eliminado explícitamente el experto de acción de difusión y los pesos de generación de trayectorias, por lo que el modelo no puede predecir trayectorias.

El adaptador LoRA opcional (rango 8, aplicado a q/k/v/o de las 28 capas) se obtuvo por autodestilación a partir de la propia comprobación sí/no del modelo sobre grabaciones de conducción, y está orientado a emitir avisos breves sobre usuarios de la vía. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Respuesta a preguntas sobre escenas de conducción a partir de imágenes (pipeline image-text-to-text).
- Conversación multi-turno en formato conversacional.
- Procesamiento de dos fotogramas de cámara de 320x576 por inferencia (720 parches fijos).
- Generación de avisos breves sobre usuarios de la vía mediante el adaptador LoRA opcional.
- Ejecución completamente en dispositivo, con la torre de visión en la Neural Engine.
- Autocomprobación en la app que compara la salida del teléfono con la referencia en Python token a token.
- No soporta predicción de trayectorias ni control del vehículo.
- Soporte de tool calling, agentes, matemáticas o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Demostración de VLM de conducción en móvil: cargar la carpeta en `Documents/Model` de la app o usar el paquete Swift `AlpamayoQAEngine.load(.folder(...))` para validar la inferencia en un iPhone 16 Pro Max de 8 GB.
- Investigación sobre cuantización extrema en el borde: comparar la salida del modelo en 4 bits con la referencia en Python token a token mediante la autocomprobación integrada.
- Estudio de compilación para Neural Engine: reutilizar el `vision.mlmodelc` con 720 parches fijos para medir latencia de la torre de visión en Core ML.
- Evaluación de adaptadores LoRA para avisos de conducción: reproducir el adaptador de rango 8 y medir precisión y recall sobre eventos etiquetados manualmente.
- Prototipado de interfaces de aviso al conductor: integrar las respuestas breves del adaptador en una app de demostración sin conexión a la nube.
- Docencia y divulgación: ilustrar el pipeline completo de un VLM de conducción (visión, proyector, lenguaje) en hardware de consumo, con las limitaciones explicitadas.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son medidas en iPhone 16 Pro Max:

| Metrica | Valor |
|---|---|
| Latencia de aviso tras el fotograma más reciente (banco de escritorio, visión en Neural Engine) | 1,0 s |
| Precisión del aviso, modelo original con comprobación sí/no (2 conducciones, 18 eventos) | 0,89 |
| Recall del aviso, modelo original con comprobación sí/no | 0,39 |
| Precisión del aviso, con adaptador LoRA | 0,75 |
| Recall del aviso, con adaptador LoRA | 0,50 |

El propio autor advierte que 18 eventos son una dirección, no un benchmark. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 3,1 GB y el modelo de lenguaje va en 4 bits, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos a partir de él.
- Hardware probado: iPhone 16 Pro Max con 8 GB de memoria.
- GPU recomendadas: no aplica en el destino previsto; en escritorio, cualquier GPU Apple Silicon compatible con MLX.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier Apple Silicon con memoria unificada suficiente, aunque no se especifica el mínimo.
- Opciones de despliegue: MLX en Apple Silicon, Core ML para la torre de visión, y el paquete Swift del repositorio github.com/Ali-RT/ondevice-driving-vlm.
- Latencia y throughput: 1,0 s por aviso en el escenario de banco de escritorio descrito; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo2-Edge-QA-MLX-q4 | no disponible | no disponible | iPhone / MLX | OpenMDW 1.1 | Hugging Face |
| nvidia/Alpamayo2-Edge (base) | no disponible | no disponible | Servidor / GPU | no disponible en esta ficha | Hugging Face |
| Alternativas de VLM de conducción en el borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables ni de otras alternativas verificadas en la información proporcionada.

## Limitaciones y advertencias

- Demostración de investigación: no es una ayuda a la conducción ni sirve para controlar un vehículo.
- Las respuestas pueden ser erróneas; el adaptador se entrenó con un puñado de conducciones de una sola región y estación.
- No puede predecir trayectorias: el experto de acción de difusión y los pesos de generación de trayectorias fueron eliminados.
- Entrada visual fija de 720 parches (2 fotogramas de 320x576); no admite otras resoluciones sin recompilar.
- Muestra de evaluación muy pequeña (18 eventos en 2 conducciones), insuficiente para conclusiones de rendimiento.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Licencia OpenMDW 1.1: es una licencia "other"; debe revisarse el archivo LICENSE antes de cualquier uso comercial. El autor no está afiliado ni respaldado por NVIDIA, y "NVIDIA", "Alpamayo" y "Cosmos" son marcas de NVIDIA Corporation.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ali-rt/Alpamayo2-Edge-QA-MLX-q4
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
- Código, app y conversor: https://github.com/Ali-RT/ondevice-driving-vlm
- Licencia OpenMDW 1.1: incluida en el repositorio como `LICENSE`
