# maxJasper/sglang-qwen4-cu130-amd64

## Resumen

`maxJasper/sglang-qwen4-cu130-amd64` no es un modelo de lenguaje, sino un archivo de imagen Docker publicado en Hugging Face como mecanismo de transporte. Contiene una imagen de runtime de SGLang (distribución `qwen4 preview`, versión `0.5.24.dev1+gcd1dc28`) compilada para CUDA 13.0 y arquitectura `amd64`, empaquetada en un tar de 38,5 GB (`sglang-qwen4-cu130-amd64.tar`).

El repositorio lo mantiene el usuario `maxJasper` y está destinado a importarse en el registro interno `registry.adeoaiengine.ecouncil.ae/openinnovationai/platform/mlops/mlops-serving/sglang:qwen4-cu130-amd64` (Al Ain Harbor). El autor indica explícitamente que se trata de un artefacto público de relay controlado y que la procedencia de la imagen es una compilación local de runtime, no un artefacto firmado por el proyecto SGLang upstream.

Su relevancia es operativa: sirve para distribuir una build concreta de SGLang con soporte para CUDA 13.0 en entornos MLOps. No aporta pesos, tokenizador ni configuración de modelo; cualquier evaluación de capacidades de un "Qwen4" debe hacerse contra el repositorio de pesos correspondiente, que no se referencia aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es una imagen Docker de runtime SGLang) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el artefacto es un tar de imagen OCI, `sglang-qwen4-cu130-amd64.tar`) |
| Distribucion de runtime | SGLang qwen4 preview `0.5.24.dev1+gcd1dc28` |
| Plataforma | `amd64`, CUDA 13.0 |
| Tamano del artefacto | 38.505.088.000 bytes (~38,5 GB) |
| OCI image config digest | `sha256:6a1cd173d9b503d0e653d8b6975a401322f6b8cdf8b5435749af36f6f73e884a` |
| SHA-256 del archivo | `050e607bd938bfaeea20ccd0ee6738c1c8238c5a3b3a6106a90bdc1adeeb704f` |
| Tag objetivo | `registry.adeoaiengine.ecouncil.ae/openinnovationai/platform/mlops/mlops-serving/sglang:qwen4-cu130-amd64` |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. El contenido es una imagen de contenedor OCI que empaqueta el servidor de inferencia SGLang en su rama de desarrollo `qwen4 preview`, compilada contra CUDA 13.0 para `amd64`. La versión declarada es `0.5.24.dev1+gcd1dc28`, lo que indica una build de desarrollo posterior a 0.5.24 con commit `cd1dc28`.

No hay información sobre datos de entrenamiento, proceso de alineamiento (RLHF/DPO), tokenizador ni innovaciones de arquitectura del supuesto modelo Qwen4. El autor advierte que la procedencia de la imagen es una compilación local de runtime y que no existe garantía de firma por parte del proyecto SGLang upstream. El archivo incrusta el tag de destino previsto, que debe conservarse al importar, y el digest de configuración OCI debe coincidir con el registro Harbor antes de su uso.

## Capacidades

- Distribución de una imagen de runtime SGLang para servir modelos (presumiblemente de la familia Qwen4) sobre CUDA 13.0 en hosts `amd64`.
- Importación en registros OCI compatibles mediante `docker load` o herramientas equivalentes, conservando el tag embebido.
- Verificación de integridad mediante SHA-256 del tar y digest de configuración OCI.
- No incluye pesos, tokenizador ni configuración de modelo: no es ejecutable como modelo por sí mismo.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, porque el artefacto no es un modelo.

## Casos de uso

- Transporte de imágenes a entornos air-gapped: descargar el tar de 38,5 GB desde Hugging Face y cargarlo en un registro interno sin acceso a internet, verificando el SHA-256 `050e607b...` antes de la importación.
- Despliegue de un servidor SGLang con CUDA 13.0 en clústeres MLOps: importar la imagen con el tag `.../sglang:qwen4-cu130-amd64` y lanzar el servidor apuntando a los pesos descargados por separado.
- Reproducibilidad de builds: fijar la versión `0.5.24.dev1+gcd1dc28` y el digest OCI para garantizar que todos los nodos ejecutan exactamente la misma imagen de runtime.
- Auditoría de cadena de suministro: comparar el digest de configuración OCI con el registro Harbor antes de autorizar el despliegue, tal como exige el autor.
- Relay controlado entre redes: usar Hugging Face como punto intermedio público para mover la imagen desde el entorno de compilación local hasta el registro objetivo.
- Pruebas de integración de SGLang con CUDA 13.0: validar compatibilidad de drivers, kernels y versiones de PyTorch/CUDA en un entorno de staging antes de promover a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo y no contiene métricas de evaluación.

## Requisitos de hardware

- Almacenamiento: al menos 38,5 GB libres para el tar, más espacio adicional para las capas desempaquetadas en el registro o en el host (el tamaño final depende del motor de contenedores; prever del orden de 80-100 GB en disco).
- GPU: no se especifica. La imagen está compilada para CUDA 13.0, lo que implica drivers NVIDIA recientes compatibles con esa versión; no se detallan GPUs soportadas (A100, H100, RTX 4090, etc.).
- VRAM: no disponible; depende del modelo que se sirva con el runtime, no de la imagen.
- CPU/arquitectura: `amd64` exclusivamente.
- Despliegue: importación en un registro OCI (Harbor, Docker Registry) y ejecución con Docker, containerd o Kubernetes. No aplica llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la información proporcionada, ya que el artefacto es una imagen de runtime y no un modelo. Como referencia de categoría, otras imágenes de runtime de SGLang se publican en registros como `lmsysorg/sglang` en Docker Hub, pero no se dispone de datos verificados en esta ficha para comparar versiones, tamaños ni digests.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni configuración de inferencia; no puede evaluarse en términos de calidad, contexto o idiomas.
- Licencia no disponible: no se declara licencia para el artefacto, lo que impide asumir permisos de uso comercial o redistribución.
- Procedencia no firmada: el autor indica que la imagen proviene de una compilación local de runtime y no de un artefacto firmado por SGLang upstream; debe tratarse con cautela en producción.
- Build de desarrollo: la versión `0.5.24.dev1+gcd1dc28` es una build `dev`, no una release estable, con el riesgo de regresiones que ello implica.
- Dependencia de CUDA 13.0: requiere drivers NVIDIA compatibles con CUDA 13.0; no funcionará en hosts con versiones anteriores.
- Solo `amd64`: no hay build para `arm64` ni otras arquitecturas.
- Riesgo de credenciales: el autor advierte explícitamente de no incluir credenciales, claves, modelos ni datos de clientes en el repositorio; cualquier uso debe respetar esa restricción.
- Verificación obligatoria: el digest OCI debe coincidir con el registro Harbor antes de usar la imagen; no hacerlo invalida la garantía de integridad.
- Sin métricas de rendimiento ni soporte documentado: no hay información sobre latencia, throughput ni GPUs validadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxJasper/sglang-qwen4-cu130-amd64
- Proyecto SGLang (referencia del runtime): no se proporciona enlace en la información disponible.
- Registro objetivo declarado por el autor: `registry.adeoaiengine.ecouncil.ae/openinnovationai/platform/mlops/mlops-serving/sglang:qwen4-cu130-amd64` (no es una URL pública verificada).
