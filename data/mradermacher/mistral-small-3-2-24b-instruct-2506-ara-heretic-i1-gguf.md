# mradermacher/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-i1-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic. Este modelo base es a su vez una variante "heretic" (tambien etiquetada como uncensored, decensored o abliterated) de Mistral-Small-3.2-24B-Instruct-2506, en la que se ha eliminado o reducido el comportamiento de rechazo (refusal) caracteristico de los modelos alineados. El resultado es un modelo conversacional de aproximadamente 23.570 millones de parametros orientado a investigacion en seguridad de IA y red-teaming.

La relevancia de esta ficha radica en que combina tres elementos: un modelo base de tamano medio (24B) con capacidades multilingues amplias y vision, una modificacion que elimina las negativas a responder, y una distribucion en cuantizaciones GGUF con ficheros imatrix que permiten ejecutarlo en hardware de consumo. El autor original libera el modelo bajo acceso condicionado (gated) con un formulario de solicitud, mientras que la licencia declarada es Apache 2.0.

El repositorio de cuantizaciones ocupa 253,6 GB en total e incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S (5,4 GB) hasta Q6_K, lo que facilita su despliegue en escenarios muy distintos de memoria disponible. Es importante senalar que el modelo esta pensado explicitamente para investigacion en seguridad y evaluacion, no como un asistente de produccion sin salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Small-3.2-24B-Instruct-2506); no se detalla mas en la informacion disponible |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_0, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ4_NL (small), mas fichero imatrix |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 (el modelo base declara ademas openrail++ en sus tags) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que deriva de Mistral-Small-3.2-24B-Instruct-2506, un transformer de 23,57B parametros. El modelo base original es un modelo instructivo de Mistral AI; sobre el se ha aplicado una tecnica de "abliteration" o eliminacion de rechazos (heretic), que modifica los pesos para suprimir la tendencia a negarse a responder ante ciertas peticiones. No se especifican en la informacion proporcionada los detalles del proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La contribucion de este repositorio concreto es la cuantizacion. mradermacher genera cuantizaciones de tipo i1 (imatrix) utilizando un fichero imatrix (0,1 GB) que permite crear cuantizaciones propias. Las cuantizaciones i1 con imatrix suelen ofrecer mejor calidad que las estaticas equivalentes en tamano, segun las notas del propio autor. El modelo base es multimodal (vision): el autor indica que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas, no en este de i1.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversacional).
- Capacidades multilingues amplias: 24 idiomas declarados, incluidos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.
- Capacidades de vision (el modelo base es multimodal; los ficheros mmproj estan en el repositorio estatico).
- Comportamiento sin rechazos (uncensored/abliterated): responde a peticiones que un modelo alineado rechazaria.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Investigacion en seguridad de IA: el modelo esta disenado explicitamente para estudiar comportamientos sin salvaguardas, analizar como responde ante prompts adversarios y comparar con la version alineada. Su naturaleza abliterated lo hace idoneo para laboratorios que estudian refusal y jailbreaks.
- Red-teaming y evaluacion: util para generar respuestas que un modelo alineado bloquearia, permitiendo a equipos de seguridad construir conjuntos de datos de ataques y medir la robustez de filtros y clasificadores.
- Experimentacion personal en hardware de consumo: las cuantizaciones IQ2/IQ3 (6-11 GB) permiten ejecutar un modelo de 24B en GPUs consumer, algo inviable con los pesos completos en fp16.
- Docencia y cursos: sirve para ilustrar tecnicas de cuantizacion (imatrix vs estatica) y de modificacion de comportamiento (abliteration) en asignaturas de IA.
- Procesamiento multilingue sin restricciones: con 24 idiomas declarados, puede usarse para tareas de traduccion o generacion en idiomas menos cubiertos por modelos pequenos, siempre en contextos de investigacion.
- Evaluacion comparativa de cuantizaciones: el amplio abanico de niveles (de IQ1_S a Q6_K) permite medir la degradacion de calidad segun el nivel de cuantizacion en un mismo modelo.
- Analisis de vision en entornos controlados: si se descargan los ficheros mmproj del repositorio estatico, puede emplearse para tareas de descripcion de imagenes en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamanos de fichero del repositorio): IQ1_S ~5,4 GB; IQ2_M ~8,2 GB; IQ3_M ~10,8 GB; Q4_K_M (tamano no listado en el fragmento, estimado en el rango de 14-15 GB por el patron de la serie); Q6_K (tamano no listado, superior a Q5_K_M).
- GPU recomendadas: para cuantizaciones IQ2-IQ3, GPUs consumer con 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB); para Q4-Q5, GPUs con 16-24 GB (RTX 4090, RTX 3090); para Q6_K o fp16, A100/H100 o multiples GPUs.
- Cabe en GPU consumer: si, en las cuantizaciones bajas y medias (IQ1 a IQ3) en GPUs de 8-16 GB; las cuantizaciones altas requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints. vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-i1-GGUF (este) | 23,57B | no disponible | apache-2.0 | GGUF (i1) | Variante abliterated, 24 idiomas, vision |
| Mistral-Small-3.2-24B-Instruct-2506 (original) | 23,57B | no disponible | no disponible en esta ficha | safetensors | Version alineada con rechazos; referencia de comparacion |
| richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic | 23,57B | no disponible | apache-2.0 / openrail++ | safetensors | Modelo base de esta cuantizacion, gated |
| mradermacher/...-heretic-GGUF (estatico) | 23,57B | no disponible | apache-2.0 | GGUF (estatico) | Misma base, cuantizaciones estaticas y mmproj |

## Limitaciones y advertencias

- Modelo sin salvaguardas: la eliminacion de rechazos implica que puede generar contenido danino, ilegal o inseguro; el autor lo restringe a investigacion en seguridad y evaluacion.
- Acceso condicionado en el modelo base: richardyoung exige un formulario gated con declaracion de uso licito; el uso comercial sin cumplir esas condiciones es cuestionable aunque la licencia declarada sea Apache 2.0.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos abliterated pueden degradar la coherencia y el seguimiento de instrucciones respecto al original.
- Idiomas: aunque se declaran 24 idiomas, no hay datos de calidad por idioma; el rendimiento en idiomas de bajos recursos (ne, bn, sr) es incierto.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide garantizar conversaciones largas o documentos extensos.
- Cuantizaciones extremas: los niveles IQ1 e IQ2 degradan notablemente la calidad (el autor califica IQ1_S como "for the desperate"); no son aptos para produccion.
- Vision: los ficheros mmproj no estan en este repositorio i1 sino en el estatico; sin ellos no hay capacidades multimodales.
- Sesgos: no hay informacion sobre sesgos evaluados; al eliminar el alineamiento, los sesgos del corpus original pueden aflorar con mayor intensidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-i1-GGUF
- Modelo base (richardyoung): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Cuantizaciones estaticas (mradermacher): https://huggingface.co/mradermacher/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-i1-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil de Hugging Face del autor del modelo base: https://huggingface.co/richardyoung
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
