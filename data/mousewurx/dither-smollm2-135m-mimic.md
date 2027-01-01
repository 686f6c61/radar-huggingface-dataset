# MouseWurX/Dither-SmolLM2-135M-Mimic

## Resumen

Dither es una demostración de investigación que oculta los pesos de un modelo de lenguaje dentro de una colección de fotografías JPEG ordinarias. Desarrollado por el usuario MouseWurX, el proyecto no entrena un modelo nuevo: toma SmolLM2-135M-Instruct en cuantización GGUF Q4_K_M (105 MB) y lo entreteje en los coeficientes DCT de las imágenes mediante esteganografía, de modo que cada foto se abre con normalidad y no existe ningún fichero `.gguf` visible en el repositorio.

El modelo reconstruido es byte a byte idéntico al original (verificado con SHA-256) y se ejecuta con `llama.cpp`. La carpeta de ejemplo contiene 107 fotografías de paisaje que suman 979 MB, una sobrecarga de 9,3× respecto al tamaño del modelo. La relevancia es fundamentalmente de investigación en privacidad y esteganografía: demuestra que un propietario puede mantener sus pesos camuflados como material cotidiano, sin cifrado por defecto.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio tiene 1,0 GB con 2 likes y 0 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct); contenedor esteganográfico sobre GGUF |
| Parámetros totales | 135 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `n_ctx=1024`) |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF oculto en coeficientes DCT de imágenes JPEG; reconstrucción en RAM (`/dev/shm` en Linux) o fichero temporal eliminado tras la carga (macOS y Windows) |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el proyecto reutiliza HuggingFaceTB/SmolLM2-135M-Instruct (y la variante GGUF de bartowski) y no modifica sus pesos, que se recuperan con hash SHA-256 coincidente. La innovación está en el contenedor: los bytes del GGUF se distribuyen en los coeficientes DCT de 107 fotos JPEG, y una de las imágenes aloja un índice autodescriptivo que mapea cada byte del modelo a su fichero portador. El cargador (`mimic_pack`, en la carpeta `code/`) lee ese índice, extrae los tensores en orden, reensambla el GGUF original y lo entrega a `llama.cpp`.

El despliegue emplea `llama-cpp-python` y `llama-cpp-python` requiere `numpy`, `pillow`, `jpeglib` y `numba` para el reensamblado. En Linux el fichero reconstruido vive en `tmpfs` (`/dev/shm`) y se borra en cuanto el motor lo mapea; en macOS y Windows se escribe en la carpeta temporal del sistema y se elimina tras la carga. No se dispone de datos sobre dataset de entrenamiento, tokens ni ajuste por RLHF o DPO, porque el modelo no se ha reentrenado.

## Capacidades

- Generación de texto conversacional en inglés, con chatbot por defecto (`create_chat_completion`).
- Reensamblado y verificación byte a byte del GGUF antes de la ejecución (SHA-256).
- Ejecución en CPU mediante `llama.cpp` y `llama-cpp-python`.
- Interfaz gráfica de escritorio (`Grayman.pyw`, requiere Python 3 con Tkinter) para cargar y conversar sin terminal.
- Modo "Run a Mimic": listado de modelos ocultos detectados en una carpeta y selección de cuál ejecutar (`reconstruct(folder, which="...")`).
- Convivencia de varios mimics en una misma carpeta gracias a espacios de nombres por colección; los ficheros sin índice se ignoran.
- Contraseña opcional para confidencialidad; sin ella, la ocultación es solo ofuscación.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni agentes más allá de las del propio SmolLM2-135M-Instruct, que no se detallan en la información proporcionada.

## Casos de uso

- Demostración de esteganografía para investigación: validar que los coeficientes DCT de JPEG pueden transportar un GGUF completo y que la reconstrucción es exacta, como se describe en el paper *The Grayman*.
- Evaluación de privacidad de pesos en propiedad: un investigador puede mantener su modelo propio camuflado en una colección de fotos en lugar de un fichero `.gguf` visible, sin cifrado adicional salvo que añada contraseña.
- Pruebas de detección esteganalítica: usar el álbum de 107 fotos (979 MB) como muestra control para medir si detectores clásicos (chi-cuadrado, HCF-COM) o aprendidos separan portadores a tasa completa.
- Docencia sobre esteganografía y DCT: el repositorio separa carga, extracción y verificación de hash, lo que permite recorrer el pipeline completo con `numpy` y `jpeglib`.
- Integración en flujos de trabajo con `llama.cpp`: tras reconstruir el GGUF, se puede lanzar un chatbot de pruebas en CPU usando `llama-cpp-python` y borrar el fichero al terminar.
- Experimentos de portabilidad: comparar el reensamblado en RAM (`/dev/shm`) frente al uso de fichero temporal en macOS y Windows y verificar que no quedan residuos en disco.
- Prototipos de colecciones multi-mimic: almacenar varios modelos ocultos en una misma carpeta y seleccionarlos en tiempo de ejecución con `which`, útil para entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido es la fidelidad del reensamblado (SHA-256 coincidente) y el tamaño del álbum portador: 107 fotos, 979 MB, 9,3× respecto a los 105 MB del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el ejemplo usa `llama-cpp-python` sobre CPU con `n_ctx=1024`, y un modelo Q4_K_M de 135M ocupa del orden de decenas de MB en memoria, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponibles; el cargador y el ejemplo son de CPU.
- GPU de consumo: no documentado; por tamaño (105 MB), cualquier GPU de consumo podría alojarlo, pero no hay mediciones en la información.
- Despliegue: `llama.cpp` y `llama-cpp-python`; interfaz gráfica opcional `code/Grayman.pyw` (Python 3 con Tkinter); dependencias de reensamblado `numpy`, `pillow`, `jpeglib`, `numba`.
- Almacenamiento: 1,0 GB de repositorio, 979 MB en fotos portadoras; en Linux la reconstrucción va a `/dev/shm`, en macOS y Windows a `/tmp` o equivalente y se borra al cargar.
- Latencia y throughput: no disponibles.
- Advertencia: algunos wheels precompilados de `llama-cpp-python` fallan en ciertas CPU; el README sugiere reinstalar compilando (`--no-binary llama-cpp-python`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato del contenedor | Licencia |
|---|---|---|---|---|
| Dither (este) | 135M | No disponible | GGUF Q4_K_M oculto en 107 JPEG (979 MB) | Apache 2.0 |
| SmolLM2-135M-Instruct | 135M | No disponible en la información | GGUF visible | Apache 2.0 |
| Mockingbird (Qwen2.5-0.5B-Mimic) | 500M | No disponible | Oculta el modelo en audio | No disponible |

## Limitaciones y advertencias

- La ocultación no es cifrado: sin contraseña, cualquiera con la carpeta y la herramienta open source recupera el modelo.
- No es invisible de forma cuantificada: pasa esteganalítica clásica (chi-cuadrado, HCF-COM) a todas las tasas probadas, pero un detector aprendido probablemente distinga portadores a tasa completa; así se recoge en el paper.
- El coste del portador es elevado: 9,3× en este álbum (979 MB de fotos para 105 MB de modelo).
- Modo "research" y declaración del autor: no es una herramienta para eludir controles de seguridad ajenos y no contiene ejecutables; el stub `launch.mimic` solo nombra la carpeta.
- Riesgo de alucinación y sesgos: no documentados en la información; proceden del modelo base SmolLM2-135M-Instruct, de 135 millones de parámetros, con idioma limitado al inglés.
- Contexto efectivo: no se publica la longitud máxima; el ejemplo fija `n_ctx=1024`, y el snapshot de la carpeta no debe confundirse con una capacidad mayor.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales (aviso de licencia, cambios declarados); el README no añade restricciones específicas.
- Caveats de producción: la reconstrucción depende de `numpy`, `pillow`, `jpeglib` y `numba`, y la ejecución de `llama-cpp-python` puede fallar según la CPU; en Windows el fichero mapeado no se elimina hasta la salida del proceso.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Dither-SmolLM2-135M-Mimic
- Paper *The Grayman* (Space): https://huggingface.co/spaces/MouseWurX/Grayman-paper
- Modelo hermano Mockingbird (Qwen2.5-0.5B, oculto en audio): https://huggingface.co/MouseWurX/Mockingbird-Qwen2.5-0.5B-Mimic
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- GGUF base de bartowski: https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF
