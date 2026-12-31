# fengraoyaoshi/HMH-Training-Stack-V10

## Resumen

HMH-Training-Stack-V10 es un repositorio de código fuente, publicado por el usuario fengraoyaoshi, que implementa un motor de entrenamiento nativo para un Transformer recurrente a nivel de byte (*byte-level recurrent Transformer*). No se trata de un modelo con pesos preentrenados, sino de un stack de entrenamiento e inferencia escrito en C++20 con kernels CUDA opcionales, que no requiere PyTorch para ejecutarse (algunas comparaciones numéricas opcionales sí lo usan). El objetivo declarado es ofrecer una alternativa ligera y autocontenida para entrenar y evaluar modelos que operan directamente sobre bytes sin tokenizador.

La arquitectura combina un bloque Transformer causal compartido que se invoca repetidamente (recurrencia en profundidad), atención con información posicional rotatoria (RoPE), una ruta feed-forward con activación SiLU con compuerta y una proyección final sobre 256 posibles valores de byte. El número de "loops" o pasadas controla la profundidad computacional sin añadir parámetros nuevos, ya que el bloque reutiliza las mismas direcciones de parámetros en cada pasada.

El repositorio tiene 0 descargas y 1 "like" en Hugging Face, con un tamaño de 0,0 GB, lo que confirma que contiene únicamente código y configuración. El autor advierte explícitamente en la model card de que no hay pesos de lenguaje preentrenados y de que un modelo útil requiere datos, presupuesto de entrenamiento y evaluación en un conjunto apartado. Su relevancia es, por tanto, como base de ingeniería y experimentación en entrenamiento de bajo nivel, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente (bloque compartido invocado en bucle), a nivel de byte, con RoPE y FFN con SiLU con compuerta |
| Parámetros totales | No disponible (definidos por configuración: dim, heads, hidden, loops) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; configurable vía `--seq` (ejemplos con 32 y 256 bytes) |
| Tipos de cuantización | No disponible; el motor soporta fp32 (`--math fp32`) y `fp32-fast` en CUDA |
| Idiomas soportados | en, zh (según etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint propietario `.hmh` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El flujo de entrada es una secuencia de bytes: cada byte se mapea a una de 256 entradas de una tabla de embeddings aprendida, y el objetivo en cada posición es predecir el byte siguiente. El modelo puede leer un fichero crudo sin tokenizador separado; en corpus UTF-8 un carácter puede ocupar varios bytes, por lo que los recuentos de bytes y de caracteres difieren. Dentro de la red, un bloque Transformer causal compartido se ejecuta en bucle pasando los estados ocultos de una pasada a la siguiente. La atención emplea información posicional rotatoria y la ruta feed-forward usa activación SiLU con compuerta. Una normalización final y una proyección de salida producen logits sobre los 256 valores de byte. Las tablas de entrada y salida ocupan regiones separadas del layout de parámetros.

En entrenamiento, la pasada hacia atrás recorre las llamadas al bloque en orden inverso y acumula todas las contribuciones sobre los pesos compartidos, tras lo cual el optimizador aplica recorte de gradiente y actualizaciones AdamW. El ejemplo por defecto usa datos sintéticos para inspeccionar la ruta de entrenamiento sin compartir un corpus. La versión V10 se construye sobre la rama V9 4090M Pipeline y se centra en atención para secuencias cortas y cabezas estrechas en SM 61, productos de gradiente de pesos con dimensiones de reducción largas, reutilización de tablas rotatorias para ciertas formas y ejecución AVX2 en CPU; la ruta SM 89 añade candidatos de precisión mixta activables vía opciones de tuning de CUDA. No se documenta número de tokens de entrenamiento ni uso de RLHF o DPO, y la model card recuerda que no incluye pesos preentrenados.

## Capacidades

- Entrenamiento desde cero de modelos de lenguaje a nivel de byte (predicción del byte siguiente) sobre ficheros locales en bruto o datos sintéticos.
- Inferencia y evaluación sin dependencias de PyTorch mediante un binario C++20 (`hmh-ai-engine`), con backend CPU y backend GPU CUDA.
- Planificación de memoria: el comando `plan` estima espacio de tensores y de scratch para una configuración dada sin ejecutar pasos de entrenamiento.
- Entrenamiento en CPU con AVX2 y OpenMP opcional, y en GPU con CUDA 12.x, incluyendo ejecución con `--graph` y `--math fp32-fast`.
- Reanudación de entrenamiento y evaluación desde checkpoints `.hmh` (`--resume`), con evaluación que puntúa objetivos sin actualizar pesos.
- Manejo multilingüe con inglés y chino a nivel de byte (etiquetas en/zh), además del vocabulario completo de 256 bytes.
- Utilidades auxiliares: catálogo de recetas en `config.json` y script `tools/recipe.py` que imprime argumentos de entrenamiento para CPU o CUDA.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modos de razonamiento tipo "etiquetas think".

## Casos de uso

- Entrenamiento de modelos de lenguaje en bruto sobre corpus propios: el motor puede leer directamente ficheros de texto sin tokenizador, lo que resulta adecuado para equipos que quieren experimentar con modelado de lenguajes en dominios muy específicos (logs, código, textos técnicos) sin montar un pipeline de tokenización.
- Investigación en modelos recurrentes en profundidad: el parámetro `--loops` permite variar la profundidad computacional reutilizando los mismos parámetros, útil para estudiar el efecto de la recursión sobre los pesos compartidos sin inflar el número de parámetros.
- Enseñanza e ingeniería de sistemas de entrenamiento: el repositorio expone comandos explícitos (`plan`, `train`, `eval`, `probe`) y un backend CPU en C++20, lo que facilita entender el flujo completo de primer plano (forward, backward, clipping, AdamW) sin abstracciones de frameworks.
- Verificación y comparación numérica de kernels CUDA: la model card indica que algunas comparaciones opcionales usan una instalación separada de PyTorch, lo que permite contrastar la implementación propia con una referencia.
- Desarrollo y benchmark de kernels para GPUs consumer: la ruta AVX2 en CPU y las optimizaciones para SM 61 y SM 89 (tarjetas Pascal y Ada, incluida RTX 4090) están pensadas para ejecutar en estaciones de trabajo con GPU consumer.
- Base para entrenar modelos byte-level multilingües pequeños (en/zh): al operar sobre bytes, el vocabulario cubre cualquier idioma sin necesidad de ajustar la tabla de embeddings, lo que simplifica experimentos con corpus mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparable, y recuerda explícitamente que no hay pesos preentrenados con los que evaluar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La configuración de ejemplo en CUDA usa `--dim 512 --heads 8 --hidden 1536 --loops 3 --seq 256 --batch 8`, cuyos requisitos exactos de memoria no se documentan; el comando `plan` está diseñado precisamente para estimarlo en una configuración dada.
- GPU recomendadas: NVIDIA con CUDA 12.x. Los ejemplos compilan para SM 61 (Pascal) y SM 89 (Ada, incluida la RTX 4090); la ruta SM 89 soporta candidatos adicionales de precisión mixta. No se citan A100 ni H100 de forma explícita.
- GPU consumer: sí, la ruta SM 61 cubre tarjetas Pascal y la SM 89 cubre la familia RTX 40; la rama base es la V9 4090M Pipeline, orientada a la RTX 4090.
- CPU: requiere toolchain C++20 de 64 bits, CMake 3.22 o superior y Ninja; el AVX2 opcional exige CPU compatible. Funciona también sin GPU (`--backend cpu`).
- Opciones de despliegue: binario propio `hmh-ai-engine` (CPU o CUDA). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo ni tiempos de paso.

## Comparativa con modelos similares

No disponible en la información proporcionada. El repositorio no es un modelo preentrenado comparable a modelos de la misma categoría (por ejemplo, GPT-2 byte-level u otros Transformers de código abierto): se trata de un stack de entrenamiento. No se incluyen cifras de parámetros, contexto ni resultado que permitan una tabla comparativa fiable con alternativas.

## Limitaciones y advertencias

- No incluye pesos preentrenados: cualquier uso como modelo de lenguaje requiere entrenar primero con datos propios, presupuesto de cómputo y una evaluación en un conjunto apartado.
- Repositorio con 0 descargas y 1 "like": no hay evidencia pública de validación comunitaria, ni informes de terceros sobre su corrección numérica.
- Formato de checkpoint propietario (`.hmh`), sin exportación documentada a safetensors, GGUF u otros formatos estándar, lo que dificulta la integración con herramientas del ecosistema habitual.
- Idiomas declarados limitados a inglés y chino; aunque el vocabulario byte-level es universal en principio, no hay datos de calidad multilingüe más allá de las etiquetas.
- Riesgo de alucinación: no evaluable sin un modelo entrenado; en cualquier caso, los modelos byte-level pequeños entrenados sobre corpus limitados tienden a generalizar mal.
- La model card advierte de que las comparaciones que dependen de un "bridge" compilado antiguo requieren la compilación de referencia correspondiente, y que el lanzador heredado de V9 conserva solo salida local (se eliminó la opción original de retorno por LAN específica de máquina).
- Constructor de referencia en Windows x64: los ejemplos y la librería de runtime MSVC (`MultiThreaded`) están orientados a ese entorno; otros sistemas deben adaptar nombres de ejecutable y toolchain.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; revisar los términos de la licencia para distribución del binario y de posibles derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-Training-Stack-V10
- Notas de la versión V10: https://huggingface.co/fengraoyaoshi/HMH-Training-Stack-V10/blob/main/README-V10.md
- Catálogo de configuraciones: https://huggingface.co/fengraoyaoshi/HMH-Training-Stack-V10/blob/main/config.json
- Diagrama de arquitectura (inglés): https://huggingface.co/fengraoyaoshi/HMH-Training-Stack-V10/resolve/main/docs/architecture-en.png
