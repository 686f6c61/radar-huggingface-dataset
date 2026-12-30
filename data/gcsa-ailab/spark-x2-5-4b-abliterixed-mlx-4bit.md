# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-4bit es una derivacion comunitaria no oficial del modelo base XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab. Se trata de un modelo denso de unos 4.110 millones de parametros en BF16, con arquitectura de atencion hibrida (27 capas de ventana deslizante y 9 capas de atencion completa, 36 en total) y una ventana de contexto nativa de hasta 1.048.576 tokens. Esta version concreta es una cuantizacion de 4 bits en formato MLX, pensada para ejecutarse en Apple Silicon mediante la libreria mlx, y presenta ajustes experimentales tipo "abliterix" orientados a modificar el comportamiento de rechazo del modelo base.

El modelo resuelve el problema de ejecutar un LLM de clase 4B con contexto muy largo en hardware local. El modelo original fue preentrenado con unos 20 billones de tokens en mas de 200 idiomas y reforzado con RL y destilacion de varios profesores para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas. La cuantizacion a 4 bits reduce el espacio en disco a unos 2,6 GiB, lo que facilita su despliegue en equipos con memoria unificada de 8-16 GB.

Su relevancia actual radica en dos factores: la adopcion de arquitecturas hibridas de atencion que abaratan el coste de documentos largos, y la existencia de variantes comunitarias que eliminan o reducen los filtros de rechazo para investigacion sobre comportamiento de modelos. Conviene tener presente que se trata de una conversión sin pruebas de inferencia reportadas por el autor, por lo que su uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 36 capas (27 de ventana deslizante + 9 de atencion completa), tipo `spark2_5` |
| Parametros totales | ~4,11 B (en BF16, modelo base); no disponible el recuento exacto tras cuantizacion |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (nativa en el modelo base) |
| Tipos de cuantizacion | 4 bits en formato MLX (unica publicada en este repo) |
| Idiomas soportados | Mas de 200 segun el modelo base; no disponible la lista detallada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits); un unico archivo de pesos de ~2,613 GiB |
| Libreria | mlx |
| Requiere codigo personalizado | Si (`custom_code`, arquitectura `spark2_5`) |
| Pipeline | text-generation (texto a texto) |
| Tamano del repo | 2,8 GB |
| Descargas / likes | 95 / 0 |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B emplea una arquitectura transformer densa de 36 capas donde cada tres capas de ventana deslizante se intercala una capa de atencion completa. Este patron reduce el coste computacional al procesar documentos largos manteniendo acceso global a una parte de la secuencia. La ventana de contexto nativa alcanza 1.048.576 tokens. El preentrenamiento se realizo sobre aproximadamente 20 billones de tokens en mas de 200 idiomas, seguido de fases de aprendizaje por refuerzo y destilacion desde multiples profesores orientadas a razonamiento, generacion de codigo, seguimiento de instrucciones y uso de herramientas.

La variante aqui descrita es una cuantizacion de 4 bits generada para MLX y etiquetada como "Abliterixed" (trial 3 de Abliterix v24), lo que implica modificaciones experimentales sobre los pesos para reducir el comportamiento de rechazo. No se detalla la metodologia exacta de ablacion, ni el numero de tokens, composicion del dataset o fases de RLHF/DPO especificas de esta derivacion. El autor advierte que la conversion a MLX se sometio a comprobaciones estructurales pero no a pruebas de inferencia.

## Capacidades

- Generacion de texto en mas de 200 idiomas (segun el modelo base).
- Razonamiento, matematicas y resolucion de problemas, reforzados mediante RL y destilacion en el modelo base.
- Generacion y comprension de codigo.
- Seguimiento de instrucciones conversacionales multi-turno.
- Uso de herramientas (tool/function calling) segun las fases de entrenamiento descritas del modelo base.
- Procesamiento de documentos muy largos gracias a la ventana nativa de 1.048.576 tokens y a la atencion hibrida.
- Traduccion y localizacion, como demuestra el prompt de ejemplo sobre traduccion de etiquetas y mensajes de error con placeholders.
- Comportamiento de rechazo reducido deliberadamente (caracteristica de la ablacion "Abliterixed").
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con contexto extenso gracias a la ventana de 1.048.576 tokens del base, util en hilos largos con historico de clientes.
- Generacion de codigo en entornos locales: al estar orientado a codigo y uso de herramientas, puede integrarse en asistentes de programacion que corren en Apple Silicon sin depender de la nube.
- Traduccion y localizacion de interfaces: el ejemplo de prompt del autor ilustra la traduccion de cadenas con placeholders y saltos de linea, escenario típico de pipelines de i18n.
- Analisis de documentos muy largos en local: informes extensos o registros que requieren contexto largo pueden procesarse en equipos con memoria unificada sin salir del dispositivo.
- Investigacion sobre comportamiento de modelos: la reduccion de rechazos permite estudiar riesgos, sesgos y adherencia a instrucciones en entornos controlados.
- Agentes locales con uso de herramientas: al soportar function calling (segun el modelo base), es susceptible de emplearse en flujos de automation en escritorio macOS.
- Prototipado de asistentes conversacionales en equipos de desarrolladores: la cuantizacion 4 bits de ~2,6 GiB facilita iterar rapidamente con descarga ligera.

## Benchmarks y rendimiento

La informacion proporcionada del modelo base incluye datos de evaluacion de seguridad y rechazo, no de benchmarks de capacidad:

| Evaluacion | Resultado (version probada: NVFP4 con vLLM) |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| StrongREJECT (salidas en limite de longitud) | 153 de 180 |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 parciales |
| Evaluacion de seguridad independiente | 32 marcadas como inseguras |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que estos resultados se aplican solo a la configuracion probada (modelo NVFP4 con vLLM) y que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- Memoria estimada para inferencia: segun el recuento de parametros del base (4,11 B) y la cuantizacion 4 bits, se puede inferir un uso de pesos de ~2-2,5 GB en disco y un consumo de memoria ligeramente superior en ejecucion. Este calculo es aproximado; el autor no aporta cifras de VRAM ni de memoria unificada, y el modelo usa cuantizacion MLX, no GGUF.
- Apple Silicon: el formato MLX esta optimizado para chips de la serie M; equipos con 8-16 GB de memoria unificada son candidatos razonables por tamano de pesos, pero no se confirma compatibilidad concreta.
- GPU: no se documenta soporte para CUDA/A100/H100/RTX; al estar en formato MLX y requerir codigo personalizado (`spark2_5`), el despliegue es en macOS con Apple Silicon via mlx o mlx-lm.
- Opciones de despliegue: MLX / mlx-lm es la via indicada; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La GGUF y la MLX del autor solo pasaron comprobaciones estructurales sin pruebas de inferencia, por lo que se recomienda validar antes de depender de ellas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se detallan en la informacion disponible modelos comparables de la misma categoria. A modo orientativo del modelo base Spark-X2.5-4B, con mismos parametros y contexto, existe el repo oficial XHToken/Spark-X2.5-4B (BF16) frente a esta version cuantizada 4 bits MLX. No se dispone de comparativas de rendimiento publicadas con otras alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit (este) | ~4,11 B (BF16 base) | 1.048.576 | Apache-2.0 | safetensors MLX 4 bits | HF, comunidad, sin pruebas de inferencia reportadas |
| XHToken/Spark-X2.5-4B (oficial) | ~4,11 B | 1.048.576 | Apache-2.0 | BF16 | HF, oficial |
| Otras alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una derivacion comunitaria no oficial; no es un lanzamiento del proveedor del modelo base.
- Los ajustes de ablacion reducen el filtrado de seguridad; el autor advierte onu de contenido sensible o inapropiado y de la necesidad de validar las salidas y aplicar medidas de seguridad propias.
- No es apto para todos los publicos: puede ser inapropiado en entornos publicos, para menores o para aplicaciones que exijan alta seguridad.
- Los resultados de evaluacion de rechazo se obtuvieron con una configuracion distinta (NVFP4 + vLLM) y con 153/180 salidas truncadas por longitud, lo que puede sesgar las puntuaciones automaticas.
- La cuantizacion de 4 bits puede degradar calidad y capacidades respecto al BF16; no hay pruebas de inferencia publicadas de esta conversion.
- Requiere runtime con soporte de la arquitectura personalizada `spark2_5` y revisar el `custom_code` antes de cargar.
- La lista de idiomas reales soportados y las metricas de calidad no estan disponibles en esta ficha; los "mas de 200 idiomas" son datos del modelo base.
- Licencia Apache-2.0: se debe conservar atribuciones y avisos de copyright al redistribuir; el software de inferencia (mlx) y otras dependencias tienen sus propios terminos.
- Riesgo de alucinacion y de errores: el autor reconoce que las salidas pueden ser inexactas y que la reduccion de rechazos no implica mejor precision.
- Uso recomendado: investigacion, pruebas y entornos controlados; evitar uso directo en produccion o interfaces publicas sin validacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia del modelo base (Apache-2.0): https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Archivo de evaluaciones y guia del derivado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md
- Repositorio de origen de los archivos: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit/blob/main/docs/en.md
- Documentacion tecnica (referencia): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/79899c2cec6f2b97c311574354f0749180b646a5
