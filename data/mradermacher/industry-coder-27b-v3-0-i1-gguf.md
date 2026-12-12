# mradermacher/Industry-Coder-27B-v3.0-i1-GGUF

## Resumen

Industry-Coder-27B-v3.0-i1-GGUF es la version cuantizada con imatrix del modelo kataguru/Industry-Coder-27B-v3.0, publicada por mradermacher. Se trata de un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) orientado a ingenieria de software industrial, con enfasis declarado en PLC, CNC, el estandar IEC 61131-3, TwinCAT y SCL de Siemens, ademas de ciberseguridad y codificacion agentica. La model card etiqueta el modelo base como perteneciente a la familia Qwen (tags qwen3.8 y qwen3_5) y menciona capacidades multimodales con vision, aunque no se detalla la arquitectura interna.

Esta publicacion concreta no es un modelo nuevo entrenado desde cero, sino un conjunto de cuantizaciones GGUF generadas a partir de los pesos del modelo base, con el objetivo de facilitar su ejecucion en hardware de consumo y en entornos con llama.cpp u otros runners compatibles con GGUF. El repositorio incluye cuantizaciones desde i1-Q2_K (11,0 GB) hasta i1-Q6_K (22,5 GB), ademas del fichero imatrix para generar cuantizaciones propias.

La relevancia actual del modelo radica en su especializacion vertical: frente a modelos generalistas, apunta a dominios industriales y de automatizacion donde el codigo estructurado (ladder, SCL, ST) y el conocimiento de protocolos y entornos de control son escasos en los corpus habituales. La licencia Apache 2.0 y la disponibilidad de cuantizaciones ligeras lo hacen atractivo para prototipado en planta o en estaciones de ingenieria con GPU modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la arquitectura interna; los tags apuntan a la familia Qwen) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en, fi, et, hu, tr (ingles, finlandes, estonio, hungaro, turco) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en bf16/bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo base (no se detalla si es un transformer denso, MoE o hibrido). Los tags de la model card incluyen referencias a qwen3.8 y qwen3_5, lo que sugiere que el modelo base deriva de la familia Qwen, pero no se confirma ni el numero de capas, ni la dimension oculta, ni el mecanismo de atencion. Tampoco se indica la longitud de contexto nativa ni si emplea atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la model card no aporta informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similares. Los tags mencionan "mtp" (probablemente multi-token prediction), "multimodal", "vision", "uncensored" y "anti-sycophancy", lo que indica que el modelo base incorpora capacidades de vision y un ajuste orientado a reducir la adulacion en las respuestas, pero sin detalle tecnico sobre como se implementan. Esta publicacion de mradermacher se limita a generar cuantizaciones ponderadas con imatrix a partir de los pesos del modelo base, sin reentrenamiento.

## Capacidades

- Generacion de texto y codigo en dominios de ingenieria de software, con especializacion declarada en PLC, CNC, IEC 61131-3, TwinCAT y SCL de Siemens.
- Capacidades multimodales con vision segun los tags de la model card (no se detalla el formato de entrada de imagen).
- Soporte de codificacion agentica (agentic-coding) segun los tags, orientado a flujos multi-paso.
- Capacidades multilingues en ingles, finlandes, estonio, hungaro y turco.
- Orientacion a ciberseguridad segun los tags del modelo.
- Modo "uncensored" y ajuste "anti-sycophancy" declarados en los tags, orientados a respuestas menos complacientes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en programacion de PLC: el modelo puede generar y revisar logica en lenguajes IEC 61131-3 (ladder, texto estructurado) a partir de descripciones funcionales, aprovechando su especializacion declarada en automatizacion industrial.
- Migracion de codigo SCL y TwinCAT: util para traducir o refactorizar bloques SCL de Siemens o proyectos TwinCAT entre versiones o estandares, reduciendo el trabajo manual en estaciones de ingenieria.
- Revision de ciberseguridad en entornos OT: dada su orientacion a ciberseguridad, puede apoyar en la identificacion de patrones inseguros en configuraciones de control industrial y en la revision de scripts de automatizacion.
- Generacion de documentacion tecnica multilingue: con soporte de finlandes, estonio, hungaro y turco ademas del ingles, resulta adecuado para documentar procedimientos de planta en idiomas locales de Europa del Este y Norte.
- Codificacion agentica en pipelines de desarrollo: los tags indican soporte de flujos agenticos, lo que permite integrarlo en asistentes que planifican y ejecutan tareas de codigo multi-paso en repositorios de software industrial.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (16,9 GB) o i1-IQ4_XS (15,4 GB) permiten ejecutar el modelo en GPUs de 24 GB, facilitando prototipos locales en entornos de planta sin conexion a la nube.
- Analisis de imagenes tecnicas: si se confirma la capacidad de vision, podria emplearse para interpretar esquemas o capturas de HMI, aunque la model card no detalla el soporte real de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-Q2_K ~11,0 GB; i1-IQ3_S ~12,7 GB; i1-Q3_K_M ~13,6 GB; i1-IQ4_XS ~15,4 GB; i1-Q4_K_M ~16,9 GB; i1-Q5_K_M ~19,6 GB; i1-Q6_K ~22,5 GB (los tamanos son de fichero; la VRAM necesaria es algo superior por el contexto y los buffers de inferencia).
- GPU recomendadas: para las cuantizaciones Q4 o superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K conviene una GPU de 24 GB con margen limitado o una A6000 (48 GB). Para bf16 completo (no incluido en este repo) harian falta aproximadamente 55 GB, lo que requiere A100 80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones bajas (Q2_K, IQ3), potencialmente en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el modelo base es compatible con transformers y vllm segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Industry-Coder-27B-v3.0 (este) | 27,3 B | no disponible | Apache 2.0 | GGUF, bf16 | Especializado en PLC/CNC/IEC 61131-3, multilingue (en, fi, et, hu, tr) |
| Qwen2.5-Coder-32B | 32 B | 128 K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista de codigo, sin especializacion industrial declarada |
| Codestral-22B | 22 B | 32 K (segun documentacion publica de Mistral) | MNPL (no comercial) | safetensors, GGUF | Codigo generalista, licencia restrictiva para uso comercial |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos, MoE) | 128 K (segun documentacion publica) | DeepSeek License | safetensors, GGUF | MoE eficiente, sin enfoque industrial |

Nota: los datos de los modelos comparativos provienen de su documentacion publica habitual; no se dispone de comparaciones de rendimiento directas con Industry-Coder en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas de codigo industrial no esta verificado de forma independiente.
- La arquitectura interna y la longitud de contexto no estan documentadas en la model card, lo que dificulta planificar el uso en produccion.
- El soporte de tool calling, agentes y vision se infiere de los tags, pero no se detalla su implementacion ni su fiabilidad.
- Riesgo de alucinacion en APIs y sintaxis especificas de PLC (TwinCAT, SCL de Siemens) si el modelo base no fue entrenado con corpus suficientemente representativos; conviene validar el codigo generado en simulador antes de desplegarlo en planta.
- El ajuste "uncensored" puede reducir los filtros de seguridad, lo que exige supervision humana en entornos regulados.
- La cobertura linguistica se limita a en, fi, et, hu y tr; no se declara soporte de castellano, por lo que su uso en espanol puede degradar la calidad.
- Aunque la licencia es Apache 2.0, el uso en entornos industriales criticos requiere validacion propia y no exime de responsabilidades de seguridad funcional.
- Las cuantizaciones de baja precision (Q2_K, IQ2) pueden degradar notablemente la calidad en tareas de codigo estructurado; se recomienda Q4_K_M o superior para uso serio.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Industry-Coder-27B-v3.0-i1-GGUF
- Modelo base: https://huggingface.co/kataguru/Industry-Coder-27B-v3.0
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Industry-Coder-27B-v3.0-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Industry-Coder-27B-v3.0-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
