# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una derivacion del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario hletrd en Hugging Face. Se distribuye como cuantizaciones en formato GGUF con el etiquetado "strata", orientadas a ejecucion local en entornos con memoria limitada, y ha sido modificada para eliminar mecanismos de rechazo de contenido ("uncensored" / "abliterated"). El pipeline declarado es image-text-to-text, por lo que hereda capacidades multimodales de entrada de imagen y texto del modelo base.

El modelo tiene aproximadamente 20.480 millones de parametros segun los metadatos del Hub y un repositorio de 96,7 GB que agrupa multiples niveles de cuantizacion. La nomenclatura A3B del modelo base sugiere una arquitectura de mezcla de expertos con unos 3.000 millones de parametros activos, aunque la informacion proporcionada no detalla la arquitectura de forma explicita. Su relevancia actual radica en que ofrece una alternativa ejecutable en GPU de consumo con capacidades de razonamiento y vision, ademas de permitir usos sin filtros de contenido para investigacion.

La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El modelo fue creado el 6 de diciembre de 2026 y actualizado el 30 de diciembre de 2026, con 30.072 descargas y 8 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (denominacion A3B compatible con mezcla de expertos; sin detalle oficial en la informacion) |
| Parametros totales | 20.480.395.008 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado, variantes "Strata" (niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); repo de 96,7 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo en la informacion proporcionada. El identificador del modelo base, Qwen/Qwen4-35B-A3B, y los parametros totales (20.480 millones) sugieren una arquitectura de mezcla de expertos con activacion dispersa, pero no hay datos confirmados sobre numero de expertos, dimensiones o mecanismos de atencion. El pipeline declarado image-text-to-text indica la presencia de un codificador visual y proyeccion hacia el modelo de lenguaje.

Respecto al ajuste posterior, las etiquetas "uncensored" y "abliterated" indican que se han aplicado tecnicas de abliteracion o desactivacion de direcciones de rechazo sobre el modelo base, un procedimiento que suele implicar la identificacion y sustraccion de componentes direccionales en los pesos asociados a respuestas negativas. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento a partir de instrucciones en lenguaje natural.
- Entrada multimodal imagen-texto (pipeline image-text-to-text): descripcion de imagenes, preguntas sobre contenido visual y razonamiento visual.
- Codigo y matematicas, presumiblemente heredadas del modelo base Qwen4-35B-A3B, aunque sin evaluacion verificada en la informacion disponible.
- Sin filtros de rechazo de contenido por la modificacion "uncensored" / "abliterated".
- No se confirma soporte de tool calling, function calling, agentes ni modo de razonamiento explicito ("thinking"), ya que no aparece en los datos proporcionados.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentacion tecnica con imagenes: diagramas de arquitectura, capturas de pantalla de errores o esquemas electricos acompanados de preguntas textuales, aprovechando el pipeline image-text-to-text.
- Investigacion sobre alineacion y seguridad: evaluacion de la degradacion de mecanismos de rechazo tras abliteracion, comparando respuestas frente al modelo base sin modificar.
- Generacion de codigo asistida en entornos locales: despliegue con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo, sin dependencia de API externa.
- Redaccion creativa sin restricciones de contenido: generacion de ficcion, guiones o narrativa adulta en un entorno controlado, donde los filtros estandar resultan limitativos.
- Prototipado de asistentes multimodales offline: prueba de conceptos que requieren describir imagenes o extraer informacion de capturas, ejecutadas en hardware propio.
- Analisis de imagenes medicas o tecnicas en investigacion preclinica: interpretacion asistida de fotografias o diagramas en entornos sin conexion, con la debida revision humana.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio incluye multiples variantes "Strata", lo que permite medir el intercambio entre tamano, latencia y calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 20.480 millones de parametros, una cuantizacion de 4 bits ocupa aproximadamente 10-12 GB de pesos; una de 8 bits, unos 20-22 GB. La suma de la KV cache y el codificador visual depende del contexto y de la resolucion de imagen, no disponibles.
- GPU recomendadas: para cuantizaciones de 4 bits, tarjetas con 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5090); para 8 bits, H100, A100, L40S o RTX 4090 con 24 GB ajustada.
- Cabe en GPU de consumo: si, con las cuantizaciones de 4 bits o inferiores en tarjetas de 12 GB o mas; las variantes de mayor precision quedan fuera de la mayoria de GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF (koboldcpp). vLLM y TGI requieren formatos safetensors y no son compatibles directamente con este repositorio.
- Latencia y throughput: no disponibles; dependen del nivel de cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Strata | 20,48 B (pesos Hub) | No disponible | GGUF | Apache 2.0 | Gated, cuantizado, abliterado |
| Qwen/Qwen4-35B-A3B (modelo base) | No disponible en la informacion | No disponible | Safetensors (presumible) | No disponible | Sin modificacion de seguridad; referencia de calidad |
| Otros modelos abliterados de la familia Qwen | No disponible | No disponible | GGUF y safetensors | Apache 2.0 o similares | Ecosistema frecuente de variantes sin filtros, sin datos concretos en esta ficha |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina o reduce mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, legalmente problematico o sesgado; no es adecuado para aplicaciones de cara al usuario sin filtros adicionales.
- Riesgo de alucinacion propio de los modelos de lenguaje de este tamano, no cuantificado por falta de benchmarks.
- Las cuantizaciones GGUF degradan la calidad respecto a los pesos originales; la magnitud de la perdida no esta documentada.
- La combinacion de multimodalidad y abliteracion amplia especialmente la superficie de abuso (por ejemplo, generacion de contenido inapropiado sobre imagenes).
- Acceso restringido en Hugging Face: es necesario aceptar las condiciones del repositorio y cumplir la licencia Apache 2.0, que incluye obligaciones de conservacion de avisos y atribucion, aunque no restringe el uso comercial por si misma.
- Sin informacion verificada sobre idiomas soportados; no se garantiza su rendimiento en castellano.
- No se confirma soporte de tool calling ni de agentes; integrarlo en pipelines de automatizacion requiere validacion previa.
- La fecha de actualizacion (30 de diciembre de 2026) indica un modelo reciente, con posible inestabilidad en el ecosistema de herramientas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
