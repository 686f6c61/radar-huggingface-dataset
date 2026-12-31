# fengraoyaoshi/HMH-Vision-Base-EDU

## Resumen

HMH Vision Base EDU es un clasificador de imágenes de dos clases desarrollado por el usuario fengraoyaoshi, concebido como material didáctico y de demostración para el runtime nativo HMH Vision 0.1.1. El modelo distingue entre patrones de rayas horizontales y verticales generados de forma sintética, y siempre elige entre las etiquetas `horizontal` (0) y `vertical` (1), incluso ante imágenes no relacionadas con la tarea.

Se trata de un vision transformer con 55.324.672 parámetros, entrada de 224 × 224 RGB y parches de 16 × 16, con pesos compartidos entre 4 bloques distintos ejecutados en 2 pasadas (8 llamadas en total). La relevancia de este modelo no radica en su utilidad práctica directa, sino en su papel como referencia educativa reproducible: incluye el generador de datos sintéticos, la receta de entrenamiento, el digest SHA-256 y los scripts de evaluación en el propio repositorio.

La licencia Apache 2.0 permite uso comercial, modificación y redistribución bajo sus términos, aunque los resultados publicados (100 % en validación y test) corresponden únicamente a una tarea sintética muy estrecha y no deben extrapolarse a imágenes naturales ni a aplicaciones de asistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer con atención por ventanas de 7 × 7 más enlaces globales; 16 cabezas, 9.997 aristas por cabeza |
| Parametros totales | 55.324.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de 197 tokens (224 × 224 con parches de 16 × 16 más token global aprendido) |
| Tipos de cuantizacion | FP32 (export de inferencia); no se documentan cuantizaciones alternativas |
| Idiomas soportados | en, zh (etiquetas de la metadata; la tarea es clasificación visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | HMHVIS01 binario (`model.hmv`), 221.298.786 bytes; configuración en `config.json` |

## Arquitectura y entrenamiento

El modelo es un vision transformer con anchura de 1.024 y feed-forward con gating de 3.072. La atención emplea ventanas de 7 × 7 combinadas con enlaces globales (9.997 aristas por cabeza, 16 cabezas). Los pesos se comparten entre 4 bloques distintos que se ejecutan 2 veces, sumando 8 llamadas en total. La secuencia de entrada consta de 197 tokens, incluido el token global aprendido.

El entrenamiento se realizó durante 48 pasos con batch 8, semilla 42 y tasa de aprendizaje 0,00006, usando una GTX 1080 Ti con los kernels públicos CUDA FP32 y AdamW en host. Los datos son 100 % sintéticos: el generador produce patrones en escala de grises de 64 × 64 con anchura de raya, espaciado, fase, polaridad, deriva y ruido de píxel variables; ambas orientaciones de cada par comparten los parámetros de escena y todos los pares permanecen dentro de una misma partición. El runtime replica la escala de grises en los tres canales RGB, redimensiona bilinealmente y mapea los píxeles a [−1, 1]. El pool de entrenamiento contiene 512 imágenes; validación y test contienen 64 semillas de escena independientes renderizadas en dos orientaciones cada una.

## Capacidades

- Clasificación de imágenes en dos clases: rayas horizontales (etiqueta 0) y verticales (etiqueta 1).
- Inferencia sobre imágenes de entrada de 224 × 224 RGB con preprocesado definido (escala de grises replicada a RGB, redimensionado bilineal, normalización a [−1, 1]).
- Ejecución mediante runtime C++17 nativo con backend CPU y CUDA FP32.
- Inspección del modelo y de su cabecera HMV mediante la herramienta de línea de comandos `hmh-vision inspect`.
- Reproducción completa del entrenamiento a partir del generador incluido en `stripe_benchmark.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües más allá de las etiquetas de la metadata.

## Casos de uso

- Docencia de visión por computador: el modelo sirve como ejemplo reproducible de vision transformer con pesos compartidos y atención por ventanas; el alumno puede regenerar los datos y entrenar desde cero con `stripe_benchmark.py`.
- Validación de pipelines de inferencia CUDA/CPU: al incluir digest SHA-256 del archivo `model.hmv` y comandos de inspección, es útil para comprobar que un entorno de despliegue produce resultados idénticos a los publicados.
- Pruebas de integración de runtimes propios: el modelo actúa como caso de prueba mínimo (dos clases, entrada fija) para verificar la carga de cabeceras HMV y el preprocesado en un runtime C++.
- Benchmark de generadores sintéticos: el script de generación de escenas con parámetros controlados (anchura, espaciado, fase, deriva, ruido) permite evaluar la sensibilidad de un clasificador a perturbaciones concretas.
- Referencia de receta de entrenamiento: los hiperparámetros documentados (48 pasos, batch 8, lr 0,00006, semilla 42) sirven como línea base para comparar técnicas de entrenamiento en tareas sintéticas de baja complejidad.
- Demostración de licenciamiento y trazabilidad: el repositorio incluye licencia Apache 2.0, configuración con receta y digest, lo que lo convierte en un ejemplo de publicación reproducible para talleres o cursos.

## Benchmarks y rendimiento

| Split | Correctos | Precisión | Entropía cruzada media |
|---|---:|---:|---:|
| Validación | 128/128 | 100,00 % | 5,38804e-10 |
| Test reservado | 128/128 | 100,00 % | 3,05418e-12 |

La evaluación se realizó con el archivo exportado real sobre CUDA FP32. Todas las particiones provienen del mismo generador sintético. El autor advierte explícitamente de que estas cifras miden una tarea sintética estrecha y no aportan evidencia sobre precisión en imágenes naturales, calidad de reconocimiento Braille ni seguridad en uso asistivo. No hay benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: el archivo de pesos ocupa 221.298.786 bytes (aproximadamente 0,21 GB); el pico de memoria durante la inferencia no está documentado.
- GPU de entrenamiento documentada: GTX 1080 Ti con kernels CUDA FP32.
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU para inferencia más allá de mencionar backend CUDA y CPU.
- Cabe en GPU de consumo: sí, el tamaño del export (0,2 GB) es compatible con GPUs de consumo, aunque no se documentan pruebas concretas en modelos como RTX 4090.
- Opciones de despliegue: runtime nativo HMH Vision 0.1.1 con ejecutables C++17 (`out/cpu` u `out/gpu`) y backend `--backend cpu` o `--backend cuda`. No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH Vision Base EDU | 55.324.672 | 224 × 224, 197 tokens | 100 % en tarea sintética de rayas (128/128 val, 128/128 test) | Apache 2.0 | Hugging Face, formato HMV con runtime nativo |
| HMH Vision Large (del mismo autor) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de visión general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada; la única referencia es el resto de la familia HMH Vision, cuyos detalles no se incluyen en esta ficha.

## Limitaciones y advertencias

- El modelo siempre devuelve una de las dos etiquetas, incluso ante imágenes que no contienen rayas; no existe clase de rechazo.
- Los resultados del 100 % proceden de datos generados por el mismo generador sintético que los de entrenamiento; no hay evidencia de generalización a imágenes naturales.
- El autor advierte de que los resultados no deben extrapolarse a imágenes naturales, reconocimiento Braille ni uso asistivo seguro.
- Los pesos usan el formato binario propietario HMHVIS01 y requieren el runtime HMH; no se pueden cargar directamente con pipelines de Transformers.
- El export contiene únicamente parámetros de inferencia; para reanudar el entrenamiento es necesario regenerar un checkpoint completo con AdamW.
- Hardware, compiladores y orden de operaciones en coma flotante pueden alterar los resultados de evaluación.
- La metadata declara idiomas en y zh, pero la tarea no implica procesamiento de lenguaje natural; no hay capacidades multilingües reales.
- Licencia Apache 2.0: uso comercial, modificación y redistribución permitidos bajo sus términos, con obligación de incluir la licencia, conservar avisos y marcar archivos modificados; las dependencias de terceros y los datos de origen independiente conservan sus propios términos.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un clasificador de dos clases, el riesgo principal es la falsa confianza en entradas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-Vision-Base-EDU
- Repositorio principal HMH Vision: https://huggingface.co/fengraoyaoshi/HMH-Vision
- Pesos directos (`model.hmv`): https://huggingface.co/fengraoyaoshi/HMH-Vision-Base-EDU/resolve/main/model.hmv?download=true
- Configuración: https://huggingface.co/fengraoyaoshi/HMH-Vision-Base-EDU/blob/main/config.json
- Script de generación y entrenamiento: https://huggingface.co/fengraoyaoshi/HMH-Vision-Base-EDU/blob/main/stripe_benchmark.py
- Licencia: https://huggingface.co/fengraoyaoshi/HMH-Vision-Base-EDU/blob/main/LICENSE
- Diagrama de arquitectura: https://huggingface.co/fengraoyaoshi/HMH-Vision/resolve/main/docs/architecture-en.png
