# mradermacher/BgGPT-4-G4-31B-i1-GGUF

## Resumen

BgGPT-4-G4-31B-i1-GGUF es la version cuantizada en formato GGUF del modelo BgGPT-4-G4-31B, desarrollado por INSAIT-Institute y distribuida por el usuario mradermacher. Se trata de un modelo de lenguaje de aproximadamente 30.700 millones de parametros orientado a búlgaro e inglés, con capacidades de razonamiento y soporte para decodificacion especulativa. La nomenclatura "G4" y las etiquetas de la model card lo vinculan con la familia Gemma 4 de Google, y la licencia declarada es Apache 2.0 con enlace a la licencia de Gemma 4.

El modelo base esta disenado para tareas conversacionales y de razonamiento en búlgaro, un idioma con relativamente poca cobertura en la oferta de modelos abiertos de gran tamano. Esta version GGUF es relevante para quienes necesitan ejecutar el modelo en hardware local o en entornos de inferencia optimizados (llama.cpp, Ollama, entre otros) sin depender de infraestructura de GPU de datacenter. El repositorio incluye un amplio abanico de cuantizaciones con imatrix, desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas del modelo) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | búlgaro (bg), inglés (en) |
| Licencia | Apache 2.0 (enlace a licencia Gemma 4) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repositorio estatico adicional en GGUF |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como perteneciente a la familia Gemma 4 (etiqueta "gemma4") y con capacidades de razonamiento y decodificacion especulativa. El modelo base es INSAIT-Institute/BgGPT-4-G4-31B, con 30.697.345.596 parametros. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si la arquitectura emplea mecanismos de atencion lineal, mezcla de expertos u otras innovaciones.

La model card de esta version cuantizada indica que se trata de un modelo de vision ("This is a vision model"), y que los archivos mmproj, si existen, se encuentran en el repositorio estatico (mradermacher/BgGPT-4-G4-31B-GGUF). Las cuantizaciones se han generado con imatrix (i1), lo que segun el autor produce una calidad superior frente a cuantizaciones estaticas de tamano equivalente. La decodificacion especulativa aparece como etiqueta del modelo, lo que sugiere soporte para tecnicas de aceleracion de inferencia, aunque no se detallan los mecanismos concretos.

## Capacidades

- Generacion de texto conversacional en búlgaro e inglés.
- Razonamiento (etiqueta "reasoning" en la model card).
- Capacidades de vision segun la model card de la version GGUF (archivos mmproj en el repositorio estatico).
- Soporte de decodificacion especulativa (etiqueta "speculative-decoding").
- Capacidades multilingues limitadas a búlgaro e inglés.
- No se especifica soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en búlgaro: el modelo puede gestionar conversaciones multi-turno en búlgaro, un idioma con escasa cobertura en modelos abiertos de gran tamano, lo que lo hace adecuado para empresas que operan en ese mercado y necesitan despliegue local.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_S (13,9 GB) o Q4_K_M (18,8 GB) permiten ejecutar el modelo en GPU de consumo con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin necesidad de infraestructura de datacenter.
- Procesamiento de documentos con imagenes: si se confirma la capacidad de vision, el modelo podria usarse para extraer informacion de documentos escaneados o capturas en búlgaro e inglés, combinando lectura de imagen y generacion de texto.
- Generacion de contenido en búlgaro: redaccion de textos, resumenes y traduccion bidireccional búlgaro-inglés en aplicaciones editoriales o de comunicacion corporativa.
- Prototipado de asistentes conversacionales: el modelo base conversacional y su amplia gama de cuantizaciones permiten iterar rapidamente en entornos de desarrollo con recursos limitados.
- Investigacion en modelos para lenguas de baja representacion: util como referencia para estudiar el rendimiento de modelos de 30B en búlgaro y comparar con alternativas multilingues.
- Inferencia acelerada con decodificacion especulativa: en entornos donde la latencia es critica, la etiqueta de decodificacion especulativa sugiere que el modelo puede beneficiarse de tecnicas de generacion asistida por modelo borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~7,3 GB; IQ2_M ~11,0 GB; IQ3_S ~13,9 GB; Q4_K_M ~18,8 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB (tamanos de archivo, a los que hay que anadir overhead de contexto y KV cache).
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se recomienda una GPU con 24 GB de VRAM o mas (RTX 4090, RTX 3090, A10G); para cuantizaciones IQ3_S o inferiores puede caber en GPU de 16 GB (RTX 4080, RTX 4060 Ti 16GB).
- Cabe en GPU de consumo: si, en cuantizaciones IQ3_S o inferiores en GPU de 16 GB; en Q4_K_M en GPU de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el autor menciona compatibilidad con endpoints (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitamente listados en la informacion proporcionada. Como referencia estructural, el modelo comparte familia (Gemma 4) y tamano (~30B) con otros modelos de la misma clase, pero no se han facilitado cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BgGPT-4-G4-31B-i1-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en búlgaro e inglés, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 30B, existe riesgo de alucinacion, especialmente en cuantizaciones de baja precision (IQ1, IQ2, Q2).
- Limitaciones de contexto o idioma: solo se declaran búlgaro e inglés; la longitud de contexto no esta especificada.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4, lo que introduce ambiguedad sobre los terminos exactos de uso comercial; conviene revisar la licencia del modelo base antes de desplegar en produccion.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 estan marcadas por el autor como de baja calidad ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. La model card advierte de que se trata de un modelo de vision y que los archivos mmproj estan en el repositorio estatico, no en este.
- El repositorio tiene un tamano de 334,8 GB, lo que refleja la suma de todas las cuantizaciones; la descarga individual debe hacerse archivo por archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BgGPT-4-G4-31B-i1-GGUF
- Repositorio estatico GGUF: https://huggingface.co/mradermacher/BgGPT-4-G4-31B-GGUF
- Modelo base: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Pagina de resumen del modelo: https://hf.tst.eu/model#BgGPT-4-G4-31B-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
