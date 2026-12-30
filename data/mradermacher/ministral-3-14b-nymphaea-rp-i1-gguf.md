# mradermacher/Ministral-3-14B-Nymphaea-RP-i1-GGUF

## Resumen

Ministral-3-14B-Nymphaea-RP-i1-GGUF es la distribucion en cuantizaciones GGUF (formato i1, con ficheros imatrix) del modelo Ministral-3-14B-Nymphaea-RP, un ajuste fino de la familia Ministral-3 de 14.000 millones de parametros orientado a roleplay, escritura creativa y conversacion sin censura. La cuantizacion corre a cargo de mradermacher, que publica el modelo base de 0xA50C1A1 ya convertido a GGUF y comprimido en mas de veinte variantes de calidad y tamano.

El interes de esta ficha reside en que permite ejecutar un modelo de 13.506.073.600 parametros en hardware de consumo gracias a las cuantizaciones de 3,4 GB (i1-IQ1_S) hasta 11,2 GB (i1-Q6_K), manteniendo la licencia Apache 2.0 del modelo base. Ademas, los ficheros i1 usan calibracion imatrix, lo que mejora la perplejidad respecto a cuantizaciones estaticas de igual tamano segun los criterios habituales de la herramienta llama.cpp.

El modelo esta etiquetado como unicamente en ingles y especializado en conversacion y roleplay, no en tareas de codigo, matematicas o agentes, por lo que su evaluacion debe orientarse a generacion de texto creativo y dialogos multi-turno. En el momento de redactar la ficha no hay datos de benchmark ni de contexto publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base deriva de la familia Ministral-3; no se detalla en la informacion disponible) |
| Parametros totales | 13.506.073.600 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix) en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M y Q6_K; version estatica adicional en repo GGUF aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix .gguf para calibracion) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada: no consta el tipo exacto de transformer ni el uso de atencion lineal o decodificacion especulativa. Los metadatos indican que el modelo base es 0xA50C1A1/Ministral-3-14B-Nymphaea-RP, un ajuste fino de la familia Ministral-3 con 13.506.073.600 parametros, y que en su entrenamiento se ha empleado TRL (la etiqueta `trl` aparece en los tags del modelo). El modelo esta marcado como `uncensored` y afinado para roleplay y escritura creativa, lo que sugiere una fase de ajuste supervisado o preferencial sobre datos conversacionales, aunque no se documenta el numero de tokens, la composicion del dataset ni si hubo DPO o RLHF.

La contribucion tecnica de esta ficha concreta es la cuantizacion: mradermacher ha generado las variantes a partir del modelo base en formato Hugging Face (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`) usando una matriz de importancia (imatrix) adjunta al repositorio, de 0,1 GB. Esta matriz guia la asignacion de bits por tensor y es la razon de las etiquetas `i1` presentes en todos los ficheros. Los ficheros estaticos equivalentes a los generados mediante este procedimiento se ofrecen en un repositorio independiente de cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles orientada a roleplay y escritura creativa.
- Conversaciones multi-turno con prompts de personaje, gracias a la etiqueta `conversational`.
- Generacion libre de texto creativo sin filtros de contenido por defecto (`uncensored`), aunque con las limitaciones legales y eticas que se indican mas abajo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con la libreria transformers.
- Ejecucion local en CPU y GPU mediante ficheros GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de razonamiento extendido.
- No se documenta un modo multilingue: el repositorio solo declara ingles.

## Casos de uso

- Simulacion de personajes en videojuegos y entornos interactivos: el modelo puede mantener conversaciones consistentes con un personaje gracias a su ajuste especifico en roleplay y a la ausencia de filtros de contenido por defecto, lo que evita rechazos de turno durante la partida.
- Escritura creativa asistida (ficcion, guiones, relatos serializados): la cuantizacion Q4_K_M de 8,3 GB permite generar capitulos o dialogos en una estacion de trabajo domestica con una GPU de 12-24 GB de VRAM.
- Prototipado de chatbots de ficcion y entretenimiento: la licencia Apache 2.0 permite desplegar el modelo con fines comerciales en productos de entretenimiento, siempre que se respeten las obligaciones legales ajenas a la licencia (contenido generado).
- Investigacion sobre comportamiento de modelos sin censura: los ficheros cuantizados permiten reproducir evaluaciones de seguridad y de sesgo en entornos aislados con un consumo de VRAM de entre 3,4 GB y 11,2 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir mas de veinte variantes i1 y el fichero imatrix, es util para medir el impacto de la cuantizacion en tareas de generacion creativa.
- Integracion en pipelines de generacion de texto offline en portatiles con GPU de 8-12 GB: la variante Q3_K_M (6,8 GB) o IQ4_XS (7,5 GB) permite ejecutar inferencia local sin servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye unicamente un grafico externo de perplejidad por tipo de cuantizacion (enlace a nethype.de) y una nota sobre comparativa de cuantizaciones (gist de Artefact2), pero sin cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: aproximadamente el tamano del fichero GGUF mas el contexto y los buffers de llama.cpp. Rango orientativo del propio repo: desde ~3,4 GB (i1-IQ1_S) hasta ~11,2 GB (i1-Q6_K), con la opcion recomendada Q4_K_M en ~8,3 GB y Q4_K_S en ~7,9 GB.
- GPU recomendadas: una RTX 4090 (24 GB) puede ejecutar Q6_K con contexto amplio; una RTX 3060 Ti / 4070 (8-12 GB) puede con Q4_K_M y contextos moderados; las variantes IQ2 e IQ3 permiten ejecutar en GPU de 4-6 GB.
- Cabe en GPU de consumo: si, en toda la gama desde 4 GB (con cuantizaciones bajas IQ1/IQ2) hasta 12 GB (con Q6_K). El modelo completo pesa 13.506 millones de parametros, por lo que la version sin cuantizar en bf16 requeriria ~27 GB de VRAM y no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y con endpoints compatibles, pero los ficheros GGUF concretos estan pensados para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Nymphaea-RP-i1-GGUF (esta ficha) | 13.506.073.600 | no disponible | Roleplay / creativo, ingles, sin censura | apache-2.0 | GGUF en HF |
| Ministral-3-14B-Nymphaea-RP (modelo base) | 13.506.073.600 | no disponible | Roleplay / creativo, ingles, sin censura | apache-2.0 | Peso base HF |
| Ministral-3-14B-Nymphaea-RP-GGUF (estatico) | 13.506.073.600 | no disponible | Roleplay / creativo, ingles, sin censura | apache-2.0 | GGUF en HF |
| Ministral-3 base (familia Ministral) | 14.000 millones (aprox., no disponible en detalle) | no disponible | Modelo generalista de la familia Ministral | no disponible en esta ficha | HF |

No se dispone de resultados de benchmark para una comparativa numerica; la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El modelo esta etiquetado como `uncensored` y afinado para roleplay: es esperable que no rechace peticiones de contenido sensible, lo que traslada al operador la responsabilidad legal y etica del uso.
- Riesgo de alucinacion: como modelo de lenguaje generativo, puede inventar hechos, nombres y detalles en conversaciones largas. No se han publicado tasas de alucinacion en la informacion disponible.
- Cobertura idiomatica: solo se declara ingles; no hay evidencia de soporte de calidad en castellano u otros idiomas.
- El modelo es un ajuste fino de un modelo base con licencia Apache 2.0; conviene revisar las condiciones del modelo base por si existiesen restricciones adicionales de uso.
- Las cuantizaciones de 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS) tienen calidad muy degradada segun las notas del propio repo; no son recomendables en produccion.
- No se documenta longitud de contexto; contextos muy largos podrian degradar la coherencia del personaje.
- No se documenta soporte de tool calling ni de agentes; no es un modelo adecuado para tareas de codigo o razonamiento estructurado.
- El repo pesa 155,8 GB en total (suma de todas las cuantizaciones); el despliegue solo descarga el fichero GGUF del tamano elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ministral-3-14B-Nymphaea-RP-i1-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ministral-3-14B-Nymphaea-RP
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#Ministral-3-14B-Nymphaea-RP-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ministral-3-14B-Nymphaea-RP-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.gi (enlace truncado en la informacion disponible)
