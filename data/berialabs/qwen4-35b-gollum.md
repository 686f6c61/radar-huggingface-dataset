# BeriaLabs/qwen4-35b-gollum

## Resumen

BeriaLabs/qwen4-35b-gollum es una cuantizacion en formato GGUF de Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado originalmente por Qwen. La version publicada por BeriaLabs aplica un proceso de "abliteration" (eliminacion de mecanismos de rechazo) orientado a casos de uso de ciberseguridad, red-team y generacion de texto sin restricciones de contenido. El modelo esta empaquetado para su uso con llama.cpp y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamano con un coste computacional mucho menor. La version GGUF de BeriaLabs ocupa 63,1 GB en el repositorio y los metadatos del Hub indican 20.480.458.752 parametros en los pesos completos. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

La relevancia de esta ficha radica en que combina un modelo MoE eficiente con una modificacion de seguridad (abliteration) que lo hace adecuado para tareas de seguridad ofensiva y evaluacion de robustez, pero tambien plantea caveats importantes sobre sesgos, alucinacion y responsabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); 20.480.458.752 en pesos GGUF segun metadatos del Hub |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (el repositorio contiene cuantizaciones GGUF; no se detallan los niveles exactos) |
| Idiomas soportados | Ingles y espanol (segun tags del Hub); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: de los 35.000 millones de parametros totales, solo aproximadamente 3.000 millones se activan por token, lo que reduce el coste de inferencia y memoria frente a un modelo denso equivalente. La version de BeriaLabs aplica abliteration, una tecnica que modifica los pesos para eliminar direcciones de representacion asociadas a mecanismos de rechazo, orientada a usos de ciberseguridad y red-team. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base o en la version modificada.

La cuantizacion GGUF permite ejecutar el modelo con llama.cpp en hardware de consumo y servidores, con distintos niveles de precision que no se detallan en la informacion proporcionada. El repositorio ocupa 63,1 GB, lo que sugiere la inclusion de multiples archivos de cuantizacion o una cuantizacion de alta precision.

## Capacidades

- Generacion de texto en ingles y espanol.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Soporte de tool calling y function calling (segun capacidades del modelo base; no confirmado explicitamente en la informacion).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base; no confirmado explicitamente).
- Modo "uncensored" / abliterated: el modelo ha sido modificado para reducir rechazos en contenido sensible, orientado a ciberseguridad y red-team.
- Capacidades de ciberseguridad y red-team: generacion de contenido para evaluacion de seguridad ofensiva.
- Capacidades multilingues limitadas a ingles y espanol segun los tags del Hub.

## Casos de uso

- Evaluacion de seguridad ofensiva (red-team): el modelo puede generar payloads, analisis de vulnerabilidades y escenarios de ataque controlados gracias a la abliteration, que reduce los rechazos en contenido de seguridad. Adecuado para equipos de pentesting que necesitan un modelo sin filtros excesivos en entornos autorizados.
- Generacion de codigo en pipelines de CI/CD: el modelo base Qwen4-35B-A3B soporta generacion de codigo y, con tool calling, puede integrarse en flujos automatizados de revision o generacion de parches. La cuantizacion GGUF permite desplegarlo en infraestructura con llama.cpp.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y espanol; sin embargo, la abliteration reduce los filtros de contenido, por lo que no se recomienda en entornos de cara al publico sin una capa de moderacion adicional.
- Analisis de documentos tecnicos y de seguridad: con una ventana de contexto no especificada, el modelo puede procesar documentacion tecnica, informes de vulnerabilidades y logs para resumen y extraccion de informacion.
- Investigacion en alineacion y robustez: el modelo abliterated sirve como objeto de estudio para comparar comportamientos antes y despues de la eliminacion de rechazos, util en investigacion academica sobre seguridad de LLM.
- Generacion de contenido en espanol: el soporte de espanol segun los tags permite usarlo en tareas de generacion y resumen en castellano, aunque la calidad no esta verificada en la informacion disponible.
- Despliegue en hardware de consumo: al estar en formato GGUF, puede ejecutarse con llama.cpp en GPUs de consumo, lo que facilita prototipado y pruebas locales de ciberseguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del nivel de cuantizacion GGUF elegido. El repositorio ocupa 63,1 GB, lo que sugiere que algunas cuantizaciones requieren mas de 20 GB de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base (35.000 millones de parametros totales, 3.000 millones activos), se espera que quepa en GPUs de consumo de gama alta (por ejemplo, RTX 4090) con cuantizaciones agresivas, y en GPUs de servidor (A100, H100) con cuantizaciones de mayor precision.
- Cabe en consumer GPU: probablemente si, con cuantizaciones GGUF de baja precision, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (formato GGUF), y potencialmente Ollama u otros runners compatibles con GGUF. vLLM y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeriaLabs/qwen4-35b-gollum | 35.000 M (base) / 20.480 M (GGUF) | ~3.000 M | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35.000 M | ~3.000 M | No disponible | Apache 2.0 | Publico en Hugging Face |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base Qwen/Qwen4-35B-A3B, del que deriva directamente. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la abliteration puede eliminar filtros de contenido, lo que aumenta el riesgo de generar contenido sesgado, ofensivo o peligroso sin advertencia.
- Riesgo de alucinacion: como todo LLM, puede generar informacion falsa o inventada, especialmente en tareas de ciberseguridad donde la precision es critica.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas soportados se limitan a ingles y espanol segun los tags.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La abliteration puede entrar en conflicto con las politicas de uso del modelo base; se recomienda revisar los terminos de Qwen.
- Caveat para produccion: el modelo esta orientado a ciberseguridad y red-team; su uso en entornos de cara al publico sin moderacion adicional es arriesgado. La cuantizacion GGUF puede degradar la calidad respecto al modelo base en precision completa.
- No se dispone de informacion sobre el proceso exacto de abliteration, el numero de tokens de entrenamiento ni los benchmarks, lo que limita la evaluacion rigurosa de su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BeriaLabs/qwen4-35b-gollum
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
