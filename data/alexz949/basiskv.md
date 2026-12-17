# alexz949/BasisKV

## Resumen

BasisKV es un repositorio de artefactos de investigación publicado por el usuario alexz949 en Hugging Face, asociado al artículo arXiv:2611.02583 y al repositorio de código github.com/alexz949/BasisKV. No se trata de un modelo de lenguaje independiente, sino de un conjunto de factores de baja dimensión (rank R64 y R96) y artefactos auxiliares de enrutamiento y calibración diseñados para comprimir o gestionar la caché KV (KV-cache) en modelos transformer mediante descomposición en bases de bajo rango.

El repositorio cubre dos familias de modelos base: Llama 3.1 8B Instruct (bajo licencia Llama 3.1 Community License) y varios modelos Qwen (Qwen3-8B-Base, Qwen3-8B, Qwen3-32B y Qwen3.5-9B, bajo Apache 2.0). Los factores no son modelos Transformers autónomos: el usuario debe aportar los pesos base correspondientes por separado. El interés actual reside en que propone una técnica de reducción de memoria de la caché KV compatible con tensor parallelism, relevante para despliegues de contexto largo.

El tamaño del repositorio es de 28,2 GB, con 0 descargas y 1 like en el momento de la consulta. No se especifican parámetros totales, longitud de contexto ni idiomas soportados, ya que dependen del modelo base al que se aplican los factores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de factores de bajo rango para KV-cache sobre modelos transformer (Llama 3.1, Qwen3); no es un modelo autónomo |
| Parametros totales | No disponible (depende del modelo base: 8B, 9B, 32B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (hay artefactos etiquetados "128k" para Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License para artefactos Llama; Apache 2.0 para artefactos Qwen |
| Formato de pesos | Archivos PyTorch (checkpoints y factor-banks); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

BasisKV no describe una arquitectura de red neuronal propia, sino un mecanismo de factorización de la caché KV. Según la model card, el repositorio contiene factores de valor C1 con rangos asignados R64 y R96, controles PaLU M y G4, y bancos de factores con seis rangos candidatos uniformes (de 32 a 112) destinados a la asignación de rango capa por capa. También incluye artefactos de valor y enrutamiento para contexto largo (checkpoints/attention_c1 y checkpoints/qwen35-9b-128k), con anchura de router, tamaño de página y revisión de modelo específicos por directorio.

Los datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La model card menciona experimentos de transferencia del Apéndice C con variantes de calibración mixta y de razonamiento (ICLR-results/*/calibration-domain), lo que sugiere que los factores se ajustan sobre conjuntos de calibración, pero no se detallan sus características. La innovación técnica destacable es la reducción de la huella de memoria de la caché KV mediante bases de bajo rango, con soporte declarado para tensor parallelism.

## Capacidades

- No es un modelo generativo: no genera texto, código ni razonamiento por sí mismo.
- Actúa como complemento de modelos base Llama 3.1 8B Instruct y Qwen3-8B-Base, Qwen3-8B, Qwen3-32B y Qwen3.5-9B para reducir o gestionar la caché KV.
- Soporte de tensor parallelism según las etiquetas del repositorio.
- Incluye bancos de factores con rangos candidatos (32 a 112) para asignación de rango por capa.
- Incluye artefactos de enrutamiento y de contexto largo (etiqueta 128k para Qwen3.5-9B).
- Incluye variantes de calibración mixta y de razonamiento para experimentos de transferencia.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo propias.

## Casos de uso

- Investigación en compresión de caché KV: usar los factores R64 y R96 para reproducir los resultados de la Tabla 1 del artículo y comparar el impacto en perplejidad o precisión frente a la caché KV completa.
- Despliegue de Llama 3.1 8B Instruct con memoria reducida: aplicar los factores C1 sobre los pesos base de Meta para disminuir la huella de la caché KV en inferencia de contexto largo, siempre que el entorno respete la Llama 3.1 Community License.
- Servicio de Qwen3-32B en contexto extendido: emplear los artefactos de valor y enrutamiento para gestionar la caché KV en despliegues con tensor parallelism, donde la memoria de la caché suele ser el cuello de botella.
- Evaluación de asignación de rango por capa: partir de los seis rangos candidatos (32 a 112) de qwen3-8b/c1/factor-banks para ejecutar experimentos de selección de rango y validar el schedule asignado.
- Experimentos de transferencia de dominio: utilizar las variantes de calibración mixta y de razonamiento para medir cómo generalizan los factores ajustados en un dominio a otro.
- Reproducibilidad de investigación: reconstruir ejecuciones a partir de los manifiestos por checkpoint, SHA256SUMS y las revisiones de modelo indicadas, verificando la integridad de los archivos PyTorch antes de cargarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base (8B, 9B o 32B) y de la cuantización elegida. El repositorio en sí ocupa 28,2 GB en disco.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los modelos base, un Qwen3-32B en precisión completa requiere del orden de 64 GB de VRAM solo para pesos, lo que apunta a A100 80GB o H100; un 8B cabe en GPUs consumer de 24 GB (RTX 4090) en cuantización de 8 o 4 bits.
- Cabe en GPU consumer: previsiblemente sí para los modelos base de 8B y 9B con cuantización; no para el de 32B en precisión completa.
- Opciones de despliegue: no se especifican motores compatibles (vLLM, llama.cpp, Ollama, TGI). La model card advierte de usar solo cargadores de confianza para archivos PyTorch y de reconstruir cada ejecución con los manifiestos y la revisión de modelo correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | BasisKV (artefactos KV) | Modelo base Llama 3.1 8B Instruct | Modelo base Qwen3-32B |
|---|---|---|---|
| Naturaleza | Factores de bajo rango para KV-cache | Modelo generativo completo | Modelo generativo completo |
| Parametros | No aplica (auxiliar) | 8B | 32B |
| Contexto | No disponible (hay artefacto 128k) | No disponible en esta ficha | No disponible en esta ficha |
| Licencia | Llama 3.1 Community / Apache 2.0 | Llama 3.1 Community License | Apache 2.0 |
| Disponibilidad | Repositorio de investigación, 0 descargas | Ampliamente disponible | Ampliamente disponible |

No se dispone de información sobre otras técnicas comparables de compresión de KV-cache en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere los pesos base correspondientes (Llama 3.1 8B Instruct o los Qwen indicados) y no funciona sin ellos.
- Los archivos son checkpoints PyTorch; la model card recomienda explícitamente usar solo cargadores de confianza por el riesgo de ejecución de código arbitrario al cargar archivos pickle.
- Los hashes de procedencia históricos pueden referirse a entradas fuera de esta release; la verificación debe hacerse con SHA256SUMS y los manifiestos por checkpoint.
- Algunas rutas específicas de máquina han sido reemplazadas por marcadores de posición, lo que puede complicar la reproducción exacta.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una política de uso aceptable; los artefactos Qwen quedan bajo Apache 2.0.
- No se declaran sesgos, tasas de alucinación ni idiomas soportados porque el repositorio no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 1 like, y fue creado en diciembre de 2026; se trata de material de investigación sin validación comunitaria aparente.
- No se especifican requisitos de hardware ni motores de despliegue compatibles, lo que exige trabajo adicional de integración para llevarlo a producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexz949/BasisKV
- Artículo arXiv: https://arxiv.org/abs/2611.02583
- Código y evaluación: https://github.com/alexz949/BasisKV
- Licencia Llama 3.1 Community: LLAMA-3.1-LICENSE.txt (incluido en el repositorio)
- Política de uso aceptable de Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Licencia Apache 2.0: APACHE-2.0.txt (incluido en el repositorio)
- Atribución: NOTICE.txt (incluido en el repositorio)
