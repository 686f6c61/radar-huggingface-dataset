# mradermacher/spoomplesmaxx-catbird-26B-A4B-i1-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo base `aimeri/spoomplesmaxx-catbird-26B-A4B`, publicada por el usuario mradermacher. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales (aproximadamente 26B) y, segun la nomenclatura "A4B", unos 4B parametros activos por token. Esta orientado a roleplay, escritura creativa y conversacion, y emplea el formato de plantilla ChatML.

La relevancia de esta publicacion reside en que ofrece versiones cuantizadas con imatrix (importancia matricial) en un rango muy amplio de precisiones, desde IQ1_S (8,4 GB) hasta Q6_K (22,7 GB), lo que permite ejecutar un modelo de ~26B en hardware de consumo. El modelo base incorpora las etiquetas "heretic" y "abliterated", lo que indica que ha sido modificado para eliminar rechazos y restricciones de contenido, y "gemma4" sugiere una base derivada de la familia Gemma.

La licencia declarada es Apache 2.0. El repositorio tiene un tamano de 301 GB e incluye, segun la model card, soporte de vision (se mencionan ficheros mmproj en el repositorio estatico). No se dispone de informacion detallada sobre el entrenamiento, el contexto maximo ni los idiomas soportados mas alla del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base derivada de Gemma (etiqueta "gemma4") |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (deducido de la nomenclatura "A4B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (segun la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, identificado por la etiqueta "moe" y la nomenclatura "A4B", que indica aproximadamente 4B parametros activos sobre un total de ~26B. La etiqueta "gemma4" apunta a que deriva de la familia Gemma de Google, aunque la model card no documenta la arquitectura exacta ni el esquema de enrutamiento de expertos. El modelo ha sido sometido a un proceso de "abliteration" (abliterated) y marcado como "heretic", tecnicas que eliminan o atenuan las capas de rechazo para reducir las negativas del modelo ante contenido sensible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion realizada por mradermacher emplea ficheros imatrix (importancia matricial) para ponderar la precision de los pesos, lo que en teoria mejora la calidad frente a cuantizaciones estaticas del mismo tamano. Se menciona que el modelo base tiene capacidades de vision, con ficheros mmproj alojados en el repositorio estatico paralelo.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura creativa segun las etiquetas del modelo.
- Soporte de plantilla ChatML para formateo de conversaciones multi-turno.
- Capacidades de vision (el autor indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico).
- Modelo "abliterated"/"heretic": menor tendencia a rechazar peticiones, orientado a contenido sin filtros.
- Idiomas: ingles declarado; no se documentan otras lenguas.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Roleplay conversacional: el modelo esta etiquetado especificamente para roleplay y usa ChatML, por lo que puede mantener personajes y contexto multi-turno en aplicaciones de entretenimiento o narrativa interactiva.
- Escritura creativa asistida: adecuado para generar ficcion, dialogos y borradores literarios gracias a su orientacion declarada a creative-writing.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (9-14 GB) permiten ejecutar un MoE de ~26B en GPUs de 12-16 GB de VRAM, algo inviable con el modelo en precision completa.
- Prototipado rapido con Ollama o llama.cpp: al estar en GGUF, se integra directamente en herramientas de inferencia local para pruebas de concepto.
- Experimentacion en investigacion sobre alineacion y abliteration: util para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.
- Generacion de contenido sin filtros para entornos de test: su naturaleza "heretic" lo hace apropiado para evaluar respuestas en escenarios donde se requiere ausencia de negativas, siempre con las cautelas legales correspondientes.
- Analisis de imagenes (si se descargan los ficheros mmproj): el modelo base declara capacidades de vision, lo que permitiria tareas de descripcion o interpretacion de imagenes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde ~8,4 GB (i1-IQ1_S) hasta ~22,7 GB (i1-Q6_K). La opcion recomendada por el autor es i1-Q4_K_M (~16,9 GB) por equilibrio velocidad/calidad.
- GPU recomendadas: para las cuantizaciones altas (Q5/Q6) se requiere una GPU de 24 GB o mas (RTX 3090/4090, A100, H100). Para IQ2/IQ3 basta con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, etc.).
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas usando cuantizaciones IQ2/IQ3, y en 16-24 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Tambien es posible usar vLLM o TGI con el modelo base en safetensors, no con los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B (esta ficha) | ~26B (MoE, ~4B activos) | no disponible | Apache 2.0 | GGUF / safetensors | Roleplay, creativo, abliterated, vision |
| mradermacher/spoomplesmaxx-catbird-26B-A4B-GGUF | ~26B (MoE) | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo, cuantizaciones estaticas |
| aimeri/spoomplesmaxx-catbird-26B-A4B (base) | ~26B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta marcado como "abliterated" y "heretic", lo que implica que se han eliminado o reducido sus mecanismos de rechazo; puede generar contenido inapropiado, ofensivo o danino sin filtros.
- Riesgo de alucinacion inherente a los modelos generativos; no se documenta ninguna mitigacion especifica.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El unico idioma declarado es el ingles; el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el contenido generado.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad; el propio autor advierte que IQ1 es "for the desperate".
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio ocupa 301 GB; conviene descargar unicamente la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/spoomplesmaxx-catbird-26B-A4B-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
