# hejinqiu/uni-hamgnn-pyatb-runtime

## Resumen

`hejinqiu/uni-hamgnn-pyatb-runtime` no es un modelo de lenguaje, sino un entorno de ejecución empaquetado para Linux x86-64 que da soporte al flujo de inferencia de Uni-HamGNN combinado con PYATB, una herramienta de cálculo de estructura electrónica. El paquete incluye el intérprete de Python y las bibliotecas de espacio de usuario necesarias para cargar el predictor neuronal, calcular integrales orbitales y procesar hamiltonianos orientados a propiedades de bandas y ópticas en ciencia de materiales.

Lo publica el usuario `hejinqiu` en Hugging Face con etiquetas de `materials-science`, `electronic-structure`, `uni-hamgnn` y `pyatb`, y debe emplearse junto a la aplicación correspondiente y a los pesos SOC publicados en `hejinqiu/uni-hamgnn-soc`. El repositorio ocupa 2,6 GB y contiene un único archivo `linux-x86_64.tar.gz` de 2.580.310.573 bytes con SHA-256 `b91a59a11d7fdb342ece6f8a67746d5341eaf8b4b020fbf33de495612b288799`.

Su relevancia es operativa: fija versiones concretas (Python 3.9.7, PyTorch 1.12.1, PyG 2.6.1, CUDA 11.3 en espacio de usuario, NumPy 1.21.2 y SciPy 1.7.3) para reproducir el entorno de inferencia sin depender de la configuración del host. No es un modelo generativo ni tiene parámetros, contexto o capacidades lingüísticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: entorno de ejecución (runtime) para el flujo Uni-HamGNN + PYATB; no es una red neuronal en sí |
| Parametros totales | No disponible (los pesos residen en el repositorio `hejinqiu/uni-hamgnn-soc`) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (herramienta de cálculo científico) |
| Licencia | `other` (compuesta: cada componente incluido mantiene su propia licencia) |
| Formato de pesos | No aplica; el artefacto es un archivo tar.gz (`linux-x86_64.tar.gz`) con intérprete y bibliotecas |
| Plataforma | Linux x86-64 |
| Tamano del artefacto | 2.580.310.573 bytes (2,6 GB) |
| SHA-256 | `b91a59a11d7fdb342ece6f8a67746d5341eaf8b4b020fbf33de495612b288799` |
| Versiones incluidas | Python 3.9.7, PyTorch 1.12.1, PyG 2.6.1, CUDA 11.3 (user-space), NumPy 1.21.2, SciPy 1.7.3 |
| Aceleración GPU | Requiere driver NVIDIA compatible en el host |

## Arquitectura y entrenamiento

El artefacto no contiene una arquitectura de red neuronal ni un proceso de entrenamiento propio. Se trata de un runtime relocalizable: el paquete incluye el intérprete de Python y las bibliotecas de usuario con las que la aplicación Uni-HamGNN + PYATB carga el predictor neuronal, calcula integrales orbitales y procesa hamiltonianos para obtener propiedades de bandas y ópticas.

El autor indica que el entorno se ha preparado para reubicación: la biblioteca CPU de PyTorch lleva la marca de pila no ejecutable por compatibilidad y se han normalizado los prefijos de compilación específicos de la máquina en nueve bibliotecas. La aplicación debe colocarse en el directorio `runtime/` y verificarse con `bash run.sh check`, que comprueba los archivos y desempaqueta el entorno. Los cálculos en GPU necesitan un driver NVIDIA compatible en el host.

## Capacidades

- Proporcionar el intérprete Python 3.9.7 y las dependencias exactas (PyTorch 1.12.1, PyG 2.6.1, NumPy 1.21.2, SciPy 1.7.3) para ejecutar el flujo de inferencia Uni-HamGNN + PYATB.
- Cargar el predictor neuronal de Uni-HamGNN y ejecutar el cálculo de integrales orbitales.
- Procesar hamiltonianos para el cálculo de propiedades de bandas y propiedades ópticas.
- Ejecución en Linux x86-64 con soporte de CUDA 11.3 en espacio de usuario (requiere driver NVIDIA en el host).
- Verificación de integridad del entorno mediante `bash run.sh check`.
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducibilidad de cálculos de estructura electrónica: fijar las versiones de Python, PyTorch, PyG, NumPy y SciPy permite repetir exactamente los resultados de bandas y propiedades ópticas obtenidos con Uni-HamGNN + PYATB en distintas máquinas.
- Despliegue en clústeres de cálculo: al ser un entorno relocalizable con prefijos normalizados, se puede instalar en nodos con rutas distintas sin recompilar dependencias.
- Flujos de cribado de materiales: el runtime alimenta el predictor neuronal que calcula hamiltonianos, lo que permite integrarlo en pipelines que evalúan propiedades electrónicas de candidatos.
- Cálculo de propiedades ópticas: la aplicación procesa hamiltonianos para derivar respuestas ópticas, con el runtime garantizando las versiones de las bibliotecas numéricas.
- Validación de instalaciones: `bash run.sh check` sirve como comprobación previa en entornos de CI o en nodos nuevos antes de lanzar cálculos largos.
- Entornos aislados y auditoría de licencias: el paquete conserva `licenses.zip` y los avisos de cada biblioteca, lo que facilita la revisión de términos de terceros (CUDA, cuDNN, Intel oneMKL) antes de su uso institucional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión del predictor neuronal ni de latencia del runtime; para evaluar el modelo Uni-HamGNN asociado habría que consultar el repositorio de pesos `hejinqiu/uni-hamgnn-soc` y la documentación de la aplicación.

## Requisitos de hardware

- Almacenamiento: al menos 2,6 GB para el archivo `linux-x86_64.tar.gz` más el espacio desempaquetado del entorno.
- CPU: Linux x86-64.
- GPU: opcional para el cálculo, pero los cálculos en GPU requieren un driver NVIDIA compatible con el runtime CUDA 11.3 incluido en espacio de usuario.
- VRAM estimada: no disponible en la información proporcionada; depende del predictor Uni-HamGNN y de los pesos SOC cargados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el propio runtime empaquetado (desempaquetado en `runtime/` y verificado con `bash run.sh check`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada artefactos comparables de runtime empaquetado para flujos Uni-HamGNN + PYATB, ni modelos de lenguaje con los que comparar parámetros, contexto o licencia. El único componente relacionado identificado es el repositorio de pesos `hejinqiu/uni-hamgnn-soc`, que es complementario y no una alternativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval, GSM8K ni similares.
- Licencia `other` compuesta: cada biblioteca incluida mantiene su propia licencia; es obligatorio conservar los avisos de `licenses.zip` y los archivos de licencia de las bibliotecas.
- Los componentes de runtime de NVIDIA están restringidos al uso dentro de la aplicación, según los términos de distribución de CUDA y cuDNN citados por el autor.
- Dependencia de versión: el entorno fija versiones antiguas (Python 3.9.7, PyTorch 1.12.1, CUDA 11.3), lo que puede entrar en conflicto con drivers NVIDIA modernos o con otras aplicaciones del mismo host.
- Solo Linux x86-64; no se documentan builds para ARM, macOS ni Windows.
- Requiere el paquete de aplicación correspondiente y los pesos SOC de `hejinqiu/uni-hamgnn-soc`; el runtime por sí solo no ejecuta cálculos.
- Los nombres de archivo no deben modificarse y el archivo debe colocarse en `runtime/`; cualquier cambio de rutas puede romper la relocalización.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no aplican a este artefacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hejinqiu/uni-hamgnn-pyatb-runtime
- Pesos SOC asociados: https://huggingface.co/hejinqiu/uni-hamgnn-soc
- Términos de distribución de CUDA 11.3.1: https://docs.nvidia.com/cuda/archive/11.3.1/eula/index.html
- Términos de cuDNN: https://docs.nvidia.com/cudnn/latest/reference/eula/
- Información sobre redistribución de Intel oneMKL: https://www.intel.com/content/www/us/en/developer/articles/technical/which-intel-math-kernel-library-intel-mkl-libraries-are-redistributables.html
