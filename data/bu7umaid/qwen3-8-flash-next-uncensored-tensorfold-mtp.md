# bu7umaid/Qwen3.8-Flash-Next-Uncensored-TensorFold-MTP

## Resumen

Qwen3.8-Flash-Next-Uncensored-TensorFold-MTP es una cuantización de 4 bits en formato MLX del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, publicada por el usuario bu7umaid. Se trata de una variante "abliterated" o "uncensored" de la familia Qwen, es decir, un modelo cuyos mecanismos de rechazo han sido suprimidos para permitir generación sin filtros de seguridad. El sufijo TensorFold-MTP sugiere una técnica propietaria de compresión tensorial combinada con multi-token prediction, aunque el autor no documenta el procedimiento en la información disponible.

El modelo es multimodal (pipeline image-text-to-text), con 179.999.981.459 parámetros totales según los pesos en safetensors, y está empaquetado en un repositorio de 116,7 GB. La arquitectura se etiqueta como qwen4_exp, lo que apunta a una variante experimental de la cuarta generación de Qwen, pero no se dispone de documentación técnica que confirme la arquitectura interna (transformer denso, MoE o híbrido).

Su relevancia es limitada y muy específica: se distribuye como pesos MLX de 4 bits para ejecución en Apple Silicon, con acceso restringido (gated) y licencia qwen-community-1.0. Con solo 68 descargas y 2 likes en el momento de la consulta, es un artefacto de nicho orientado a usuarios de Mac que quieran ejecutar localmente una variante sin censura de un modelo Qwen de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (detalle interno no disponible) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (acceso restringido/gated) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo en la informacion proporcionada. La etiqueta qwen4_exp sugiere una variante experimental de la familia Qwen 4, y el sufijo MTP indica multi-token prediction, una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la inferencia. El sufijo TensorFold apunta a un esquema de compresion tensorial propio del autor de la cuantizacion, sin documentacion tecnica accesible.

El modelo base es orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante abliterated (sin mecanismos de rechazo) de un modelo Qwen. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta el proceso de cuantizacion a 4 bits ni las perdidas de calidad asociadas. Cualquier afirmacion sobre el entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que implica capacidad de vision.
- Generacion sin filtros de rechazo (abliterated/uncensored), orientada a contenido que los modelos alineados rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino segun los tags del repositorio.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo frente a uno alineado, comparando respuestas ante las mismas entradas en entornos controlados.
- Ejecucion local en Apple Silicon: al estar en formato MLX de 4 bits, se puede cargar en Macs con memoria unificada suficiente para prototipado offline sin depender de la nube.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera contenido adulto o temas sensibles, donde los filtros de los modelos alineados resultan limitativos.
- Analisis de imagenes con descripcion textual: gracias al pipeline image-text-to-text, se puede usar para captioning o interrogacion visual en ingles y chino.
- Experimentacion con decodificacion especulativa: el sufijo MTP permite evaluar el impacto del multi-token prediction en latencia y throughput dentro del ecosistema MLX.
- Prototipado de asistentes conversacionales bilingues (en/zh) en local, para validar flujos antes de migrar a infraestructura de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con 180.000 millones de parametros en 4 bits, el peso ronda los 90 GB, y el repositorio ocupa 116,7 GB; se necesita memoria unificada de al menos 128 GB para cargarlo con margen.
- GPU recomendadas: no aplica directamente, ya que el formato es MLX (Apple Silicon). Para una version equivalente en CUDA harian falta multiples A100 80 GB o H100 80 GB.
- Consumer GPU: no cabe en ninguna GPU de consumo convencional (RTX 4090 con 24 GB queda muy lejos). En Apple Silicon, requiere un Mac Studio o Mac Pro con 128 GB o 192 GB de memoria unificada.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para inferencia; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-TensorFold-MTP | 180.000 M | no disponible | qwen-community-1.0 (gated) | MLX 4 bits |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (base) | no disponible | no disponible | no disponible | Hugging Face |
| Modelos Qwen oficiales de la familia Flash | no disponible | no disponible | qwen-community-1.0 | Multiples formatos |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de mecanismos de rechazo elimina barreras de seguridad, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una cuantizacion de 4 bits de un modelo ya modificado, la degradacion acumulada puede ser significativa.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Licencia qwen-community-1.0 con acceso restringido: es necesario aceptar condiciones en Hugging Face, y las restricciones para uso comercial deben verificarse en el texto completo de la licencia, no disponible aqui.
- Arquitectura y contexto no documentados: la ausencia de model card detallada impide garantizar el comportamiento en contextos largos o en tareas de razonamiento complejo.
- Procedencia del autor de la cuantizacion no verificada: TensorFold y MTP son etiquetas sin documentacion tecnica publica, por lo que la integridad y calidad de la conversion no estan auditadas.
- Ecosistema limitado: al ser MLX, no se integra con los stacks de despliegue habituales (vLLM, TGI), lo que restringe su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bu7umaid/Qwen3.8-Flash-Next-Uncensored-TensorFold-MTP
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
