# michaelw9999/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantizacion comunitaria del modelo Qwen4-35B-A3B, publicado por el usuario michaelw9999 en Hugging Face. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token, disenado para ofrecer un equilibrio entre calidad de razonamiento y coste de inferencia. Esta version concreta no es un modelo nuevo, sino una conversion de los pesos originales a formatos de cuantizacion de baja precision (NVFP4 y MXFP8) empaquetados en GGUF para su uso con llama.cpp.

La relevancia de esta ficha radica en que el autor la marca explicitamente como experimental y no finalizada, con tres variantes de fichero que difieren en el compromiso entre tamano y calidad. La cuantizacion NVFP4 (formato de 4 bits con escalas de bloque) permite reducir el peso del modelo a unos 31-35 GiB, lo que lo hace desplegable en GPUs de consumo de gama alta con suficiente VRAM, algo inviable con los pesos originales en BF16.

Conviene subrayar que la informacion disponible es escasa: el autor no publica licencia, idiomas soportados, pipeline ni datos de entrenamiento, y la model card se limita a listar los ficheros y advertir de su caracter preliminar. Esta ficha refleja unicamente lo que consta en la informacion proporcionada, indicando "no disponible" donde no hay datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer (segun el nombre del modelo base; detalles no disponibles) |
| Parametros totales | 56.376.731.520 (dato real de safetensors del modelo base); nominal 35B en la denominacion |
| Parametros activos | Aproximadamente 3B por token (indicado por el sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 estandar, NVFP4 de alta calidad (HQ) con capas sensibles en Q8_0/Q6_K, y mixta NVFP4+MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (tres ficheros: 31,32 GiB, 35,36 GiB y 31,40 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, segun se deduce de su denominacion. Los detalles concretos de la arquitectura (numero de expertos, capas, atencion, etc.) no estan disponibles en la informacion proporcionada. Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto a esta version cuantizada, el autor aplica cuantizacion NVFP4 (formato de 4 bits con escalas de bloque, orientado a hardware Blackwell de NVIDIA) y una variante mixta con MXFP8. La version HQ promueve capas consideradas sensibles a Q8_0 y Q6_K para preservar calidad. El autor menciona el uso de imatrix (matriz de importancia) en las etiquetas, lo que sugiere calibracion basada en importancia para mejorar la cuantizacion. No se detallan mas innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" indica uso previsto para dialogos multi-turno.
- Razonamiento y conocimiento general: heredado del modelo base Qwen4-35B-A3B, aunque no se detallan capacidades especificas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integracion con servicios de inferencia tipo API.
- Despliegue en llama.cpp: los ficheros GGUF estan pensados para este runtime.
- Capacidades multilingues: no disponibles.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con ficheros de 31-35 GiB, el modelo puede ejecutarse en GPUs con 48 GB de VRAM o en configuraciones con offload parcial, permitiendo pruebas de un MoE de 35B en estaciones de trabajo.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y el formato GGUF facilitan experimentar con dialogos multi-turno en llama.cpp antes de pasar a produccion.
- Evaluacion de cuantizacion NVFP4: util para investigadores que quieran medir la perdida de calidad de NVFP4 frente a BF16 en un MoE, comparando las variantes estandar, HQ y MXFP8.
- Despliegue en entornos con llama.cpp: integracion en pipelines que ya usan este runtime para servir modelos cuantizados con requisitos de memoria moderados.
- Pruebas de integracion con endpoints compatibles: la etiqueta "endpoints_compatible" permite validar su uso tras una API de inferencia.
- Experimentacion academica con MoE eficientes: el bajo numero de parametros activos (~3B) reduce el coste por token, adecuado para laboratorios con recursos limitados que quieran estudiar modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 31-35 GiB para cargar los ficheros completos en memoria; se necesita margen adicional para el contexto KV.
- GPU recomendadas: A100 80GB, H100, o GPUs de consumo con 48 GB (RTX 6000 Ada, RTX 5090 si dispone de suficiente VRAM). En GPUs de 24 GB seria necesario offload parcial a CPU, con penalizacion de latencia.
- Cabe en GPU de consumo: solo en modelos con 48 GB o mas de VRAM; en 24 GB requiere offload.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otros runtimes no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | ~56,4B totales, ~3B activos | no disponible | no disponible | GGUF NVFP4/MXFP8 | Version experimental |
| Qwen4-35B-A3B (base) | ~56,4B totales, ~3B activos | no disponible | no disponible | safetensors | Pesos originales |
| Otras cuantizaciones GGUF del mismo base | ~56,4B totales | no disponible | no disponible | GGUF (Q4, Q8, etc.) | No disponibles en la informacion |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Version experimental: el autor advierte explicitamente de que el modelo "sigue siendo experimental y no esta finalizado", y que los ficheros cambiaran.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse en el modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Idiomas no especificados: se desconoce el soporte multilingue real.
- Perdida de calidad por cuantizacion: NVFP4 de 4 bits puede degradar el rendimiento frente a BF16, especialmente en tareas de razonamiento; la variante HQ mitiga parcialmente este efecto.
- Requisitos de hardware especificos: NVFP4 esta optimizado para GPUs Blackwell de NVIDIA; en otro hardware puede no aprovecharse el formato.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a los modelos de lenguaje.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/michaelw9999/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
