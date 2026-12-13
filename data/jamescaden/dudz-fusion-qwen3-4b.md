# jamescaden/DudZ-Fusion-Qwen3-4B

## Resumen

DudZ-Fusion-Qwen3-4B es una distribución del modelo Qwen3-4B del equipo Qwen, empaquetada por el desarrollador independiente jamescaden bajo el formato propietario DudZ Fusion v3. No se trata de un modelo nuevo ni de un ajuste fino: los pesos BF16 originales de Qwen3-4B se conservan bit a bit, y lo que cambia es el método de almacenamiento y el runtime de inferencia. El objetivo declarado es reducir el tamaño en disco del checkpoint (de 8,061 GB a 5,310 GB, un 34,1% menos) sin aplicar cuantización de menor precisión ni entrenamiento adicional.

La relevancia de esta ficha es acotada y conviene subrayarla: el artefacto está pensado exclusivamente para ejecución local en Windows x64 con CPython 3.13, CUDA 13 y GPU de compute capability 12.0 (probado en una RTX 5090 de 32 GB). No hay soporte para Linux, macOS, AMD ni CPU, y el formato de pesos no es legible por Transformers genérico, llama.cpp ni cargadores GGUF. La licencia declarada es Apache 2.0, heredada del modelo base.

El modelo subyacente, Qwen3-4B, es un transformer denso de aproximadamente 4.000 millones de parámetros con una ventana de contexto utilizable de 8.192 tokens en esta distribución (que incluye historial de chat, formato de prompt y salida). La model card reporta métricas de precisión y velocidad obtenidas por el autor, no evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); empaquetado en formato propietario DudZ Fusion v3 |
| Parametros totales | Aproximadamente 4.000 millones (heredados de Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (ventana total: historial + prompt + salida) |
| Tipos de cuantizacion | Ninguna; se preservan los pesos BF16 originales sin pérdida |
| Idiomas soportados | No disponible (la model card no los detalla; se heredan del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Imagen DudZ Fusion v3 (no safetensors, no GGUF); requiere el runtime incluido |

## Arquitectura y entrenamiento

La arquitectura del modelo es la de Qwen3-4B: un transformer denso decoder-only con atención estándar, sin mezcla de expertos. Esta distribución no introduce cambios en la arquitectura ni en los pesos; el trabajo del autor se limita al formato de almacenamiento y al runtime de ejecución. Según la model card, no se aplicó entrenamiento, merging ni cuantización de menor precisión, y la verificación realizada comparó 398 tensores y 150 preguntas contra el checkpoint original, con coincidencia declarada en valores BF16.

El componente técnico diferencial es el contenedor DudZ Fusion v3, que incluye el tokenizador dentro de la imagen (permitiendo uso offline tras la instalación) y binarios nativos de Windows con kernels de GPU. El runtime usa decodificación greedy con el modo de razonamiento desactivado por defecto y un límite de respuesta configurable (768 tokens por defecto, ajustable a 384). No se documentan datos de entrenamiento propios, composición del dataset ni etapas de RLHF o DPO, ya que no hay entrenamiento en esta release.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen3-4B.
- Razonamiento y respuesta a preguntas de opción múltiple, cortas y de prompt largo (según las pruebas del autor).
- Aritmética básica y tareas de conocimiento general dentro del contexto de 8.192 tokens.
- Ejecución completamente offline tras la instalación inicial, con tokenizador embebido.
- Interfaz de chat por línea de comandos con comandos `/limit`, `/new` y `/quit`.
- Benchmark integrado (`Benchmark.cmd`) con verificación de tokens y puntuaciones BF16 contra el checkpoint original.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking activo en esta distribución (el chat funciona con thinking desactivado).

## Casos de uso

- Evaluación local de Qwen3-4B en Windows: un desarrollador con una RTX 5090 puede desplegar el modelo en su estación de trabajo sin depender de servicios en la nube, usando el runtime incluido y el modo offline.
- Pruebas de regresión de pesos: el benchmark integrado compara tokens y puntuaciones BF16 contra el checkpoint original, lo que sirve para verificar la integridad de una descarga o de un pipeline de distribución.
- Prototipado de asistentes conversacionales de contexto medio: la ventana de 8.192 tokens permite conversaciones multi-turno con historial, adecuada para demos y pruebas de concepto en local.
- Comparación de estrategias de compresión: útil para quien quiera medir el compromiso entre tamaño en disco (5,310 GB frente a 8,061 GB) y velocidad de decodificación frente a alternativas GGUF de 4 bits.
- Docencia y experimentación con modelos de 4B: el tamaño y los requisitos (Windows, CPython 3.13, CUDA 13, GPU CC 12.0) acotan el entorno, lo que facilita reproducir resultados en un laboratorio con hardware homogéneo.
- Referencia de precisión en tareas de conocimiento: las pruebas del autor (91/120 en opción múltiple, 7/10 en preguntas cortas, 12/20 en prompts largos estrictos) pueden servir como línea base para comparar variantes cuantizadas del mismo modelo.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no de una evaluación independiente. Corresponden a una RTX 5090 de 32 GB, Windows x64, driver 621.14, PyTorch con CUDA 13.0 y Transformers 5.13.1.

| Metrica | Resultado |
|---|---|
| Tamaño del checkpoint | 5,310 GB (frente a 8,061 GB del original; -34,1%) |
| Verificación de tensores | 398 tensores coincidentes con el original |
| Comparaciones de preguntas | 150 |
| Comprobaciones de generación | 7 |
| Opción múltiple | 91/120 correctas |
| Preguntas cortas | 7/10 correctas |
| Prompts largos estrictos | 12/20 correctas |
| Decodificación a 8.000 tokens de entrada (65 tokens de salida) | 224,75 tokens/s (mediana) |
| Decodificación a 8.000 tokens de entrada (192 tokens de salida) | 221,64 tokens/s (mediana) |
| Chat rápido con 8.000 tokens de entrada (110 tokens visibles) | 223,0 tokens/s |
| Estudio pre-release, respuestas cortas fijas | 222,28 tokens/s |
| Chat rápido en vivo, entrada larga | 191,4 tokens/s |
| Estudio de contexto completo (22 ejecuciones) | 193,37 tokens/s |

Las cifras son tasas de decodificación batch-one y excluyen el tiempo de procesamiento del prompt. El autor advierte que 200 tokens/s no está garantizado y que la actividad de otras GPU, el driver, la longitud de respuesta y el streaming afectan a los resultados.

## Requisitos de hardware

- VRAM: se recomienda al menos 14 GB libres en la GPU como margen inicial; el mínimo no fue medido.
- Disco: al menos 20 GB libres, incluyendo el modelo y PyTorch con archivos temporales.
- GPU probada: NVIDIA RTX 5090 de 32 GB (compute capability 12.0). Otras tarjetas no han sido probadas.
- GPU no soportadas: no hay runtime para Linux, macOS, DGX Spark, AMD ni CPU.
- Entorno de software: Windows x64, CPython 3.13 de 64 bits, driver NVIDIA compatible con CUDA 13 y PyTorch con CUDA 13.0.
- Despliegue: exclusivamente mediante el runtime DudZ Fusion incluido (`Setup.cmd`, `Chat.cmd`, `Benchmark.cmd`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni AutoModel de Transformers.
- Latencia y throughput: aproximadamente 190-225 tokens/s de decodificación en RTX 5090 según la longitud de entrada y salida; el tiempo hasta el primer token se detalla en el archivo BENCHMARKS.md del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ-Fusion-Qwen3-4B | ~4B | 8.192 tokens | Imagen DudZ Fusion v3 | Apache 2.0 | Solo Windows x64, GPU CC 12.0 |
| Qwen/Qwen3-4B (original) | ~4B | 32.768 tokens en la versión original | Safetensors BF16 | Apache 2.0 | Multiplataforma, ecosistema estándar |
| GGUF de 4 bits derivado de Qwen3-4B | ~4B | Según configuración | GGUF | Apache 2.0 | llama.cpp, Ollama, multiplataforma |

La comparación cualitativa que aporta el propio autor es que la alternativa GGUF de 4 bits ocupa menos espacio y decodifica más rápido, mientras que la ventaja de DudZ Fusion es conservar los valores BF16 originales reduciendo el tamaño del checkpoint. No se dispone de datos de benchmarks independientes que permitan una comparación de calidad entre estas opciones.

## Limitaciones y advertencias

- El formato de pesos es propietario: no se puede cargar con Transformers genérico, llama.cpp, GGUF ni el reproductor Kestrel. Es necesario descargar el repositorio completo con el runtime incluido.
- Restricción de plataforma severa: solo Windows x64, CPython 3.13 y GPU con compute capability 12.0. No hay soporte para Linux, macOS, AMD ni CPU.
- La ventana de contexto efectiva es de 8.192 tokens e incluye historial, formato de prompt y salida; con 8.000 tokens de entrada solo quedan 192 para la respuesta.
- El modo de razonamiento está desactivado por defecto en el chat incluido.
- Los binarios nativos de Windows y los kernels de GPU deben revisarse antes de ejecutarse; el autor excluye el codificador privado y las herramientas de compilación.
- Riesgo de alucinación y sesgos: se heredan íntegramente los del modelo base Qwen3-4B; esta distribución no los mitiga.
- Los resultados de precisión (91/120, 7/10, 12/20) provienen de pruebas pequeñas del autor y no establecen una clasificación general de calidad.
- Licencia Apache 2.0 heredada, lo que permite uso comercial, pero conviene revisar el archivo NOTICE y PROVENANCE por las condiciones de los binarios incluidos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-12, lo que conviene verificar antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Benchmarks y datos en bruto: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/BENCHMARKS.md
- Procedencia, licencia y verificación de archivos: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/PROVENANCE.md
- Licencia Apache 2.0: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/LICENSE
- Atribución: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/NOTICE
- Python 3.13 para Windows: https://www.python.org/downloads/windows/
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
