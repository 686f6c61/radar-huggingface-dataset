# mradermacher/PITA-Qwen3.8-27B-GGUF

## Resumen

PITA-Qwen3.8-27B-GGUF es la version cuantizada en formato GGUF del modelo PITA-Qwen3.8-27B, publicado por el usuario JohnWang10086 y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje afinado para tareas de salud mental, trabajo social, atencion en crisis y apoyo psicologico, con etiquetas que apuntan a triaje clinico y consejeria. El modelo base parte de la familia Qwen3, aunque la model card disponible no lo confirma explicitamente, y cuenta con 26.895.998.464 parametros totales (aproximadamente 27B).

El paquete GGUF incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0, ademas de IQ4_XS), lo que permite desplegar el modelo en un rango amplio de hardware, desde GPUs de consumo con memoria limitada hasta servidores con aceleradores profesionales. El repositorio ocupa 187,8 GB en total, sumando todos los ficheros de cuantizacion.

La relevancia actual del modelo radica en su especializacion vertical: frente a modelos generalistas, PITA se orienta a un dominio sensible como es la atencion psicologica y la intervencion en crisis, un area donde la calidad del lenguaje, la seguridad y la capacidad de triaje son criticas. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales, aunque las advertencias propias del dominio clinico siguen siendo aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Qwen3 segun el nombre; no confirmado en la model card) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en el repo i1 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El identificador PITA-Qwen3.8-27B sugiere que deriva de un modelo de la familia Qwen3 con aproximadamente 27B parametros, pero la model card del repositorio GGUF no confirma ni la arquitectura exacta (transformer denso frente a MoE), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se conoce es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y ofrece ademas un repositorio separado con cuantizaciones ponderadas con imatrix (PITA-Qwen3.8-27B-i1-GGUF), que suelen ofrecer mejor calidad por tamano que las estaticas equivalentes. El flag skip_mmproj 1 indica que no se incluye el proyector multimodal, por lo que el paquete GGUF es solo de texto.

## Capacidades

- Generacion de texto conversacional orientada a contextos de salud mental, consejeria y trabajo social.
- Triaje clinico y clasificacion de situaciones de crisis segun las etiquetas del modelo (crisis-hotline, triage, clinical-nlp).
- Apoyo psicologico conversacional multi-turno, segun la orientacion del modelo base.
- Capacidades generales heredadas del modelo base Qwen3 (razonamiento, codigo, matematicas): no confirmadas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, vision o audio: no disponible (el paquete GGUF excluye el proyector multimodal).

## Casos de uso

- Triaje de consultas en lineas de ayuda: el modelo puede clasificar la gravedad de un mensaje entrante y derivarlo al recurso adecuado, aprovechando su afinado especifico en triaje clinico.
- Primer contacto en servicios de salud mental digital: gestion de conversaciones iniciales con usuarios que buscan apoyo, con derivacion a profesionales cuando sea necesario.
- Formacion y simulacion de consejeros: generacion de escenarios conversacionales realistas para entrenar a estudiantes de trabajo social o psicologia.
- Investigacion en NLP clinico: generacion de datos sinteticos o anotacion asistida en estudios sobre lenguaje terapeutico, con la cautela propia de datos sensibles.
- Soporte a profesionales (copiloto documental): redaccion asistida de notas de sesion o resumenes de casos, siempre con supervision humana.
- Despliegue en local para entornos con requisitos de privacidad: al ofrecerse en GGUF, puede ejecutarse en infraestructura propia sin enviar datos de salud a terceros, algo critico en el dominio clinico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; Q3_K_M ~13,6 GB; Q3_K_L ~14,8 GB; IQ4_XS ~15,5 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,8 GB; Q5_K_S ~18,8 GB; Q5_K_M ~19,4 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 32 GB o mas (A100 40GB, H100, RTX 5090); para Q4_K_M, GPUs de 24 GB (RTX 4090, RTX 3090, A10G); para Q2_K o Q3, GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB).
- Cabe en GPU de consumo: si, en modelos como RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores, y en RTX 4060 Ti 16GB o RTX 4080 con Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo declara endpoints_compatible. Para mayor calidad por tamano, usar las cuantizaciones imatrix del repo i1.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (salud mental) ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el modelo base pertenece a la familia Qwen3 de ~27B parametros, pero no se dispone de cifras de benchmark para contrastar.

## Limitaciones y advertencias

- Dominio clinico sensible: el modelo no sustituye a un profesional sanitario. Cualquier despliegue en atencion real debe incluir supervision humana, protocolos de escalado y auditoria.
- Riesgo de alucinacion: especialmente peligroso en contextos de crisis, donde una respuesta incorrecta puede tener consecuencias graves.
- Sesgos conocidos: no documentados en la model card; al estar afinado solo en ingles, los sesgos culturales del dataset de entrenamiento (no disponible) son desconocidos.
- Limitacion de idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto maximo: no documentado, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero no exime del cumplimiento de normativas de proteccion de datos (RGPD, HIPAA) al tratar datos de salud.
- El paquete GGUF no incluye proyector multimodal (skip_mmproj 1): no hay capacidades de vision.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que desaconseja adopcion en produccion sin evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PITA-Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/JohnWang10086/PITA-Qwen3.8-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/PITA-Qwen3.8-27B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#PITA-Qwen3.8-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
