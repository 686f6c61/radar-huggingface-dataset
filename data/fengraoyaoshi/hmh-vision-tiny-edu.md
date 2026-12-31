# fengraoyaoshi/HMH-Vision-Tiny-EDU

## Resumen

HMH Vision Tiny EDU es un clasificador de imágenes educativo de dos clases que distingue entre patrones de rayas horizontales (`horizontal`, índice 0) y verticales (`vertical`, índice 1). Lo publica el usuario fengraoyaoshi como exportación FP32 de inferencia para el runtime nativo HMH Vision 0.1.1, desarrollado por el mismo autor. Con 56.704 parámetros, está concebido como un punto de partida mínimo para inspeccionar una build de CPU y seguir el funcionamiento de un bloque compartido que se ejecuta dos veces sobre un mismo conjunto de gradientes.

El modelo resuelve una tarea muy acotada: recibir una imagen RGB de 32 × 32 píxeles y ordenar dos etiquetas fijas. No es un clasificador general: siempre elige entre `horizontal` y `vertical`, incluso ante imágenes sin relación con rayas. Su interés actual es como ejemplo reproducible y didáctico de un transformer de visión con atención por ventanas y enlaces globales, entrenado sobre datos sintéticos generados por el propio autor.

La relevancia es limitada fuera del ámbito pedagógico: los pesos se distribuyen en formato binario HMHVIS01 y requieren el runtime HMH, por lo que no se pueden cargar directamente con un pipeline de Transformers. La documentación advierte de forma explícita de que las métricas obtenidas no son extrapolables a imágenes naturales, reconocimiento de Braille ni uso asistivo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer con atención por ventanas de 4 × 4 más enlaces globales; un bloque distinto compartido en dos pasadas |
| Parámetros totales | 56.704 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada es una secuencia de 65 tokens (64 parches de 4 × 4 más un token global aprendido) |
| Tipos de cuantización | no disponible; la exportación distribuida es FP32 (226.914 bytes) y solo de inferencia |
| Idiomas soportados | inglés (en) y chino (zh) en la documentación; la tarea es de clasificación de imagen, no lingüística |
| Licencia | Apache License 2.0 |
| Formato de pesos | `model.hmv` (formato binario HMHVIS01, exclusivo del runtime HMH) más `config.json`; no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de visión sobre entradas de 32 × 32 píxeles RGB con parches de 4 × 4, lo que produce una secuencia de 65 tokens contando el token global aprendido. La atención usa 4 cabezas con ventanas de 4 × 4 combinadas con enlaces globales, lo que da 1.153 aristas por cabeza. El ancho de las representaciones es de 64 y el de la red feed-forward con compuertas, de 192. El detalle ecológico clave es que hay un único bloque distinto que se invoca dos veces (2 pasadas), de modo que ambas llamadas contribuyen a un mismo conjunto de gradientes.

El entrenamiento se realizó durante 96 pasos con tamaño de lote 8, semilla 42 y tasa de aprendizaje 0,0007, en una GTX 1080 Ti con los kernels CUDA FP32 públicos y AdamW en host. Los datos son totalmente sintéticos: un generador produce patrones en escala de grises de 64 × 64 con anchura, espaciado, fase, polaridad, deriva y ruido de píxel variables, y cada par de orientaciones comparte los parámetros de escena. El pool de entrenamiento tiene 512 imágenes. En tiempo de ejecución, la imagen en gris se replica en los tres canales RGB, se redimensiona bilinealmente y se mapea a [−1, 1]. El generador y la receta están incluidos en `stripe_benchmark.py`.

## Capacidades

- Clasificación de imagen binaria entre rayas horizontales y verticales, con salida de dos etiquetas ordenadas mediante `--top 2`.
- Inferencia determinista sobre imágenes de 32 × 32 píxeles tras preprocesado de gris a RGB, redimensionado bilineal y normalización a [−1, 1].
- Ejecución en CPU y en CUDA FP32 mediante el runtime nativo HMH Vision (herramienta C++17 `hmh-vision`).
- Carga de la especificación, el orden de etiquetas y los ajustes de preprocesado directamente desde la cabecera HMV y el `config.json` acompañante.
- Verificación de integridad mediante digest SHA-256 del archivo de pesos (`d61d9d16eacb3a89d2ef2d080d82d9f973b8146bbb37d5d01014547166b01609`).
- Inspección de la estructura del modelo con el subcomando `inspect`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Docencia de transformers de visión: el modelo permite recorrer un transformer completo con 56.704 parámetros y 2 llamadas al mismo bloque, siguiendo cómo el paso compartido acumula gradientes en ambas invocaciones, algo difícil de observar en modelos grandes.
- Validación de una build de CPU del runtime HMH: se ejecuta `hmh-vision inspect` y `hmh-vision predict` sobre `scenes/test/vertical/0000.pgm` para comprobar que el binario, la cabecera HMV y el cargador de tensores funcionan antes de pasar a modelos de mayor tamaño.
- Prueba de integración de pipelines de datos sintéticos: el script `stripe_benchmark.py scenes` genera escenas reproducibles con semillas independientes por split, útil para verificar generadores de datos y protocolos de evaluación sin depender de datasets externos.
- Reproducción de experimentos de entrenamiento: el comando `--train runs/tiny` regenera un checkpoint completo con estado de AdamW, lo que sirve para ensayar recetas de ajuste hiperparamétrico y comprobar la reproducibilidad con semilla 42.
- Benchmark de portabilidad numérica: al emplear FP32 y kernels CUDA, el modelo es sensible al hardware, compilador y orden de las operaciones en coma flotante, y permite ilustrar cómo cambian los resultados entre backends `cpu` y `cuda`.
- Verificación de integridad en distribución de artefactos: la combinación de digest SHA-256 del `.hmv`, comprobación de tamaño y descarga con `hf download` sirve como ejemplo de cadena de suministro verificable para modelos pequeños.
- Ejercicio de evaluación crítica: las cifras de validación y test sobre datos del mismo generador permiten discutir por qué una precisión alta en una tarea estrecha no respalda generalización a imágenes naturales.

## Benchmarks y rendimiento

| Split | Aciertos | Precisión | Entropía cruzada media |
|---|---:|---:|---:|
| Validación | 125/128 | 97,66 % | 0,0589656 |
| Test reservado | 127/128 | 99,22 % | 0,0260641 |

La evaluación se hizo con el archivo exportado real sobre CUDA FP32. Cada split de validación y test contiene 64 semillas de escena independientes renderizadas en dos orientaciones. Todos los splits provienen del mismo generador sintético, por lo que las cifras miden una única tarea estrecha y no aportan evidencia sobre precisión en imágenes naturales, calidad de reconocimiento de Braille ni seguridad en uso asistivo. El conjunto de entrenamiento tiene 512 imágenes.

## Requisitos de hardware

- VRAM estimada: mínima. La exportación FP32 ocupa 226.914 bytes en disco (56.704 parámetros), por lo que cabe en cualquier GPU con memoria disponible y también en CPU.
- GPU recomendadas: no se requiere GPU; el autor entrenó en una GTX 1080 Ti y la evaluación se realizó en CUDA FP32. Cualquier GPU compatible con CUDA sirve.
- Cabe en GPU de consumo: sí, en cualquier modelo actual, incluida la propia GTX 1080 Ti y gamas muy inferiores; también funciona sin GPU con el backend `cpu`.
- Opciones de despliegue: exclusivamente el runtime nativo HMH Vision con la herramienta C++17 `hmh-vision` (subcomandos `inspect` y `predict`) y selección de backend `cpu` o `cuda`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, y un pipeline de Transformers no puede cargar los pesos.
- Latencia y throughput estimados: no disponibles; no se publican medidas de tiempo por inferencia ni de rendimiento agregado.
- Aviso de portabilidad: el hardware, los compiladores y el orden de las operaciones en coma flotante pueden alterar los resultados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| HMH Vision Tiny EDU | 56.704 | Secuencia de 65 tokens; imagen 32 × 32 RGB | Clasificación binaria rayas horizontales/verticales | Apache 2.0 | `model.hmv` + `config.json`; runtime HMH |
| Otros tamaños de la familia HMH Vision | no disponible | no disponible | Misma tarea de rayas, otros presets | Apache 2.0 (según el repositorio principal) | `model.hmv`; enlistados en el repositorio HMH Vision |
| Otros clasificadores pequeños de visión (p. ej. ViT-Tiny) | no disponible en la información proporcionada | no disponible en la información proporcionada | Clasificación general de imagen | no disponible | no disponible en la información proporcionada |

El único comparable directo documentado son los otros cuatro tamaños de la familia HMH Vision, accesibles desde el repositorio principal; sus cifras concretas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo siempre elige entre `horizontal` y `vertical`, incluso frente a imágenes sin relación con rayas: no detecta entradas fuera de dominio ni rechaza predicciones.
- Entrenado exclusivamente con datos sintéticos de rayas en escala de grises de 64 × 64; no hay evidencia de precisión en imágenes naturales.
- La documentación descarta explícitamente su uso para reconocimiento de Braille y para aplicaciones asistivas de seguridad crítica.
- Las métricas (97,66 % en validación y 99,22 % en test) provienen de datos generados por el mismo generador que el entrenamiento, por lo que no respaldan generalización.
- Sesgos conocidos: no disponibles; no se publica análisis de sesgos.
- Riesgo de alucinación: no aplicable en sentido generativo, pero sí existe el riesgo de una clasificación segura y errónea sobre entradas fuera de distribución.
- Idiomas: la tarea no es lingüística; en/zh solo describen la documentación. No se han publicado limitaciones de contexto o idioma adicionales.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, con la obligación de incluir la licencia, conservar los avisos aplicables y marcar los archivos modificados. Las dependencias de terceros y los datos de origen independiente mantienen sus propios términos.
- Los pesos solo incluyen los parámetros de inferencia; continuar el entrenamiento exige regenerar un checkpoint completo con el comando de entrenamiento.
- El formato binario HMHVIS01 y el tensor layout leídos desde la cabecera HMV impiden usar herramientas estándar de Hugging Face; la dependencia del runtime HMH es total.
- Tras el entrenamiento, la verificación de resultados puede variar por hardware, compiladores y orden de operaciones en coma flotante.
- El repositorio ocupa 0,0 GB según los metadatos, coherente con el tamaño reducido del artefacto; el número de descargas es 0 y los likes 1 en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-Vision-Tiny-EDU
- Repositorio y runtime principal HMH Vision: https://huggingface.co/fengraoyaoshi/HMH-Vision
- Descarga directa de los pesos: https://huggingface.co/fengraoyaoshi/HMH-Vision-Tiny-EDU/resolve/main/model.hmv?download=true
- Configuración: https://huggingface.co/fengraoyaoshi/HMH-Vision-Tiny-EDU/blob/main/config.json
- Diagrama de arquitectura: https://huggingface.co/fengraoyaoshi/HMH-Vision/resolve/main/docs/architecture-en.png
- Script de generación y receta de entrenamiento: https://huggingface.co/fengraoyaoshi/HMH-Vision-Tiny-EDU/blob/main/stripe_benchmark.py
- Licencia: https://huggingface.co/fengraoyaoshi/HMH-Vision-Tiny-EDU/blob/main/LICENSE
- Instrucciones de compilación del runtime C++17: https://huggingface.co/fengraoyaoshi/HMH-Vision#build-the-runtime
