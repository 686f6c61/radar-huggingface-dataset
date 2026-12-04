# mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF

## Resumen

Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored, publicada por mradermacher. El modelo subyacente es una variante "abliterated" (tambien etiquetada como "decensored" y "heretic") de una arquitectura MoE de tipo Gemma 4, con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token (la designacion A4B del nombre). El trabajo de mradermacher se limita a la conversion y cuantizacion; no entrena ni modifica el comportamiento del modelo.

El modelo esta orientado a generacion de texto conversacional, con enfasis explicito en roleplay (RP) y roleplay erotico (ERP), y ha sido sometido a un proceso de "abliteration" que elimina o atenua los rechazos aprendidos durante el alineamiento. La licencia declarada es Apache 2.0 y el unico idioma declarado es el ingles. El repositorio ocupa 184,9 GB e incluye 13 archivos GGUF que van desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), ademas de dos suplementos multimodales mmproj.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 26B con solo ~4B parametros activos en hardware de consumo mediante llama.cpp u Ollama, manteniendo la ventana de contexto y las capacidades del modelo original. No obstante, la ausencia de benchmarks publicados, de documentacion sobre el dataset de entrenamiento y de detalles sobre el proceso de abliteration limita seriamente su evaluacion rigurosa. Las etiquetas del repositorio incluyen "gemma4" y "moe", pero la model card no aporta especificaciones verificables de contexto ni de composicion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetado "gemma4" y "moe" en la model card) |
| Parametros totales | 25.233.142.046 (dato real de safetensors) |
| Parametros activos | Aproximadamente 4B (deducido de la designacion A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 25.233.142.046 parametros totales, del que se activan aproximadamente 4B por token segun la nomenclatura A4B. La model card etiqueta el modelo como "gemma4", lo que sugiere que deriva de la familia Gemma 4 de Google, aunque no se aporta confirmacion oficial ni detalles sobre el numero de expertos, la estrategia de enrutamiento ni el tamaño de cada experto. Tampoco se especifica la longitud de contexto nativa del modelo original.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Las etiquetas "abliterated", "decensored" y "heretic" indican que se aplico alguna tecnica de eliminacion de direcciones de rechazo en el espacio de activaciones o de pesos, pero la model card no documenta el metodo concreto, el conjunto de datos utilizado para calcular las direcciones ni las metricas de degradacion resultantes. Esta opacidad impide evaluar el coste en capacidades generales que suele acompanar a la abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Roleplay (RP) y roleplay erotico (ERP), objetivo explicito del modelo segun sus etiquetas.
- Respuestas sin rechazos aprendidos en temas que los modelos alineados suelen declinar, segun la etiqueta "uncensored".
- Procesamiento multimodal: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes en llama.cpp, aunque la model card no detalla las capacidades de vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo "thinking" ni etiquetas think.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Roleplay conversacional: el modelo esta ajustado especificamente para mantener personajes y narrativa multi-turno, y las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutarlo en una unica GPU de consumo con calidad suficiente para sesiones largas.
- Escritura creativa sin restricciones tematicas: util para autores que necesitan generar ficcion con violencia, contenido adulto o temas sensibles sin que el modelo interrumpa la generacion con rechazos.
- Investigacion sobre alineamiento y abliteration: permite estudiar empiricamente como la eliminacion de direcciones de rechazo afecta a la coherencia, la utilidad general y la tasa de respuestas daninas, comparando con el modelo base sin abliterar.
- Despliegue local en estaciones de trabajo: con Q4_K_S (15,6 GB) cabe en GPUs de 24 GB como la RTX 4090 y en Apple Silicon con 32 GB de memoria unificada, lo que facilita prototipado sin dependencia de la nube.
- Generacion de dialogos para videojuegos y narrativa interactiva: la naturaleza MoE con ~4B activos reduce el coste por token frente a un denso de 26B, lo que ayuda a mantener latencias bajas en inferencia por lotes pequenos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion del mismo modelo, lo que permite medir la degradacion de perplejidad y calidad conversacional entre Q2_K y Q8_0 en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se aportan curvas de perplejidad para las distintas cuantizaciones mas alla de la grafica generica de tipos de cuantizacion enlazada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en memoria, sin overhead de contexto): Q2_K 10,7 GB; Q3_K_S 12,3 GB; Q3_K_M 13,4 GB; Q3_K_L 13,9 GB; IQ4_XS 14,2 GB; Q4_K_S 15,6 GB; Q4_K_M 16,9 GB; Q5_K_S 18,1 GB; Q5_K_M 19,2 GB; Q6_K 22,7 GB; Q8_0 27,0 GB.
- Suplementos multimodales: mmproj-Q8_0 0,9 GB y mmproj-f16 1,3 GB adicionales si se usa entrada de imagen.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0 con contexto largo; GPUs de 16 GB solo admiten Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 4080 Super (16 GB) con cuantizaciones bajas; tambien en Apple Silicon con 32 GB o 64 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints. No se proporcionan pesos en formato vLLM o TGI para esta cuantizacion.
- Latencia y throughput: no disponibles. Al ser un MoE con ~4B parametros activos, el throughput por token deberia aproximarse al de un modelo denso de ~4B, pero no hay mediciones publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | Abliterated, orientado a RP/ERP, solo ingles |
| Modelo base rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | safetensors | Sin cuantizar, requiere ~50 GB en BF16 |
| mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Misma base con cuantizaciones ponderadas, calidad superior a igual tamano |
| Modelos densos de ~24-27B (familia Gemma, Qwen) | ~24-27B | variable | variable | safetensors, GGUF | No se dispone de datos de rendimiento comparativo para este modelo concreto |

No se dispone de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tareas estandar, lo que impide estimar el coste de la abliteration en capacidades generales.
- Riesgo de alucinacion no cuantificado: al no documentarse el entrenamiento ni evaluaciones de factualidad, la fiabilidad en tareas de conocimiento es desconocida.
- Sesgos no evaluados: no se aporta informacion sobre sesgos de genero, raza, religion ni sobre el impacto de la eliminacion de rechazos en la generacion de contenido danino.
- Contenido sin filtrar: el modelo esta disenado para no rechazar peticiones, lo que incluye potencialmente contenido adulto, violento o ilegal; su despliegue en produccion exige moderacion externa.
- Idioma limitado al ingles: no se declara soporte de castellano ni de otros idiomas, por lo que el rendimiento fuera del ingles es incierto.
- Contexto desconocido: no se especifica la ventana de contexto nativa, lo que complica el dimensionamiento de memoria para aplicaciones de contexto largo.
- Licencia Apache 2.0 declarada, pero la cadena de derivacion (Gemma 4, abliteration, cuantizacion) puede estar sujeta a terminos adicionales de los modelos intermedios que no se detallan en la model card.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- Fecha de creacion del repositorio posterior a la fecha actual del analisis, lo que sugiere metadatos inconsistentes o un error en la plataforma; conviene verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
