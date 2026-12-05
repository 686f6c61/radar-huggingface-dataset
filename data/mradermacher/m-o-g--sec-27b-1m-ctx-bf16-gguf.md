# mradermacher/M.O.G.-SEC-27B-1M-CTX-BF16-GGUF

## Resumen

M.O.G.-SEC-27B-1M-CTX-BF16 es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por Blackfrost-Research bajo el nombre interno "Minds of Gods" (M.O.G.), especializado en ciberseguridad ofensiva y defensiva y publicado sin mecanismos de censura ("uncensored"). El repositorio que nos ocupa es una conversión a formato GGUF realizada por mradermacher a partir de los pesos originales en BF16, lo que permite su ejecución en llama.cpp y entornos compatibles con GGUF, además de ofrecer múltiples niveles de cuantización para ajustar el consumo de memoria.

El modelo se presenta con una ventana de contexto declarada de hasta 1 millón de tokens, implementada mediante RoPE escalado con YaRN, y con soporte de decodificación especulativa a través de MTP (multi-token prediction) y de un componente denominado "dflash2" en sus etiquetas. Incorpora además un proyector multimodal (mmproj) que habilita el procesamiento de imágenes junto con texto, y está orientado a investigación en seguridad, análisis de conversaciones y tareas de razonamiento de varios pasos.

La relevancia actual del modelo radica en su combinación poco habitual de contexto extremadamente largo, capacidades multimodales y ausencia de alineamiento restrictivo, lo que lo hace atractivo para investigadores que necesitan analizar grandes volúmenes de código, registros o documentos técnicos en una sola pasada. La licencia Apache 2.0 facilita su uso comercial, aunque el contenido de seguridad ofensiva exige controles de uso responsables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetas qwen3.8 / qwen), con MTP para decodificacion especulativa y RoPE escalado mediante YaRN |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.000.000 de tokens (1M-CTX, via YaRN) |
| Tipos de cuantizacion | BF16 (original), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); BF16 en safetensors en el modelo base |
| Tamano del repositorio | 190,8 GB |
| Libreria declarada | Transformers |
| Modelo base | Blackfrost-Research/M.O.G.-SEC-27B-1M-CTX-BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados. Las etiquetas del modelo indican una base de arquitectura tipo Qwen (qwen3.8), transformer denso de 27,3 mil millones de parametros, con innovaciones orientadas a la eficiencia de inferencia: MTP (multi-token prediction) para decodificacion especulativa, soporte declarado para SGLang y un mecanismo adicional etiquetado como "dflash2". El contexto de 1 millon de tokens se consigue mediante YaRN, una tecnica de escalado de las frecuencias posicionales de RoPE que permite extrapolar la ventana de atencion mas alla de la longitud nativa.

El modelo base se publica en BF16 y este repositorio de mradermacher ofrece cuantizaciones estaticas generadas con el conversor de llama.cpp (convert_type hf), incluyendo un proyector multimodal independiente (mmproj) que sugiere una torre de vision acoplada. No se especifica en la informacion proporcionada si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias, ni la composicion del corpus de seguridad ofensiva y defensiva empleado.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto de hasta 1 millon de tokens.
- Razonamiento de varios pasos y tareas de analisis prolongado sobre documentos extensos.
- Capacidades de ciberseguridad ofensiva y defensiva: analisis de vulnerabilidades, interpretacion de trazas, generacion de scripts de seguridad y revisión de configuraciones.
- Procesamiento multimodal de imagenes mediante el proyector mmproj (Q8_0 o f16), combinable con texto.
- Decodificacion especulativa mediante MTP, orientada a reducir la latencia en generacion.
- Soporte multilingue segun la model card, con ingles como idioma principal.
- Salida sin censura ("uncensored"), sin rechazos por contenido sensible de seguridad.
- Compatibilidad declarada con SGLang y con el ecosistema GGUF (llama.cpp y derivados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de codigo y auditoria de seguridad: el modelo puede ingerir repositorios completos o grandes fragmentos de codigo dentro de su ventana de 1M de tokens y detectar patrones de vulnerabilidad, dependencias inseguras o malas practicas en una sola pasada, algo inviable con modelos de contexto corto.
- Revision de registros y trazas de incidentes: con contexto largo puede procesar logs extensos de servidores, firewalls o SIEM y correlacionar eventos dispersos para reconstruir cadenas de ataque, aprovechando su entrenamiento especifico en seguridad defensiva.
- Generacion de herramientas y scripts ofensivos en entornos controlados: laboratorios de pentesting y formacion en seguridad pueden emplear el modelo para redactar exploits de prueba, payloads de laboratorio o scripts de enumeracion, dado su caracter no censurado y su especializacion.
- Analisis de documentacion tecnica multimodal: gracias al proyector mmproj, puede interpretar diagramas de red, capturas de paneles de administracion o esquemas de arquitectura junto con texto explicativo, util en informes de auditoria.
- Asistente de investigacion en ciberseguridad: investigadores pueden mantener conversaciones largas con el modelo sobre papers, RFCs y documentacion normativa, manteniendo el hilo gracias al contexto de 1M de tokens.
- Despliegue en infraestructura local con llama.cpp: al estar disponible en GGUF con cuantizaciones desde Q2_K (11 GB) hasta Q8_0 (29,1 GB), puede ejecutarse en estaciones de trabajo sin GPU de datacenter, lo que facilita su uso en entornos air-gapped donde no se permite enviar datos a la nube.
- Evaluacion de robustez y red teaming de otros modelos: su ausencia de alineamiento restrictivo lo convierte en candidato para generar casos adversarios y prompts de prueba en ejercicios de seguridad de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos, sin contar cache KV):
  - Q2_K: aproximadamente 11,0 GB.
  - Q3_K_S: aproximadamente 12,4 GB.
  - Q3_K_M: aproximadamente 13,6 GB.
  - Q3_K_L: aproximadamente 14,7 GB.
  - IQ4_XS: aproximadamente 15,5 GB.
  - Q4_K_S: aproximadamente 15,9 GB.
  - Q4_K_M: aproximadamente 16,9 GB.
  - Q5_K_S: aproximadamente 19,1 GB.
  - Q5_K_M: aproximadamente 19,6 GB.
  - Q6_K: aproximadamente 22,5 GB.
  - Q8_0: aproximadamente 29,1 GB.
  - Proyector multimodal: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales.
- Cache KV: con contexto de 1M de tokens el consumo de cache KV es muy elevado; en la practica conviene limitar la ventana efectiva o usar cuantizacion de cache KV en llama.cpp.
- GPU recomendadas: para Q4_K_M en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda una A100 40 GB, H100 80 GB o dos GPU consumer de 24 GB en paralelo. Para contexto completo de 1M se requiere memoria muy superior a la de una sola GPU consumer.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M o inferiores con una GPU de 24 GB; las cuantizaciones Q2_K a Q3_K_L pueden caber en GPU de 12-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF; el modelo base admite Transformers, y las etiquetas mencionan SGLang para el modelo original. vLLM y TGI no estan confirmados para este GGUF en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| M.O.G.-SEC-27B-1M-CTX (este) | 27,3 B | 1M (YaRN) | Ciberseguridad, sin censura, multimodal | Apache 2.0 | GGUF, BF16 |
| Qwen2.5-32B-Instruct | 32,5 B | 128K | Proposito general, alineado | Apache 2.0 | safetensors, GGUF |
| Gemma 2 27B | 27 B | 8K | Proposito general, alineado | Gemma license | safetensors, GGUF |
| Mistral Small 3 (24B) | 24 B | 32K | Proposito general, eficiente | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a parametros, contexto y licencia, ya que no se han publicado benchmarks de este modelo que permitan contrastar rendimiento. Frente a las alternativas, destaca por su contexto de 1M de tokens, su especializacion en seguridad y la ausencia de alineamiento, a costa de un tamano de repositorio muy superior (190,8 GB) y de una menor documentacion tecnica.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora rechazos ante contenido sensible, lo que puede facilitar la generacion de material de seguridad ofensiva; su uso debe enmarcarse en entornos autorizados y con supervision.
- Riesgo de alucinacion: como cualquier LLM, puede inventar referencias, CVE, comandos o APIs; en contextos de seguridad esto es especialmente peligroso y exige verificacion manual.
- Sesgos: no se documentan los sesgos del entrenamiento; el corpus orientado a seguridad puede sobrerrepresentar perspectivas ofensivas y terminologia tecnica en ingles.
- Limitaciones de idioma: el modelo esta principalmente entrenado en ingles; el rendimiento en castellano y otros idiomas no esta documentado y puede degradarse.
- Contexto de 1M: aunque se declara, el rendimiento real en ventanas muy largas no esta validado con benchmarks publicos, y el coste de memoria de la cache KV puede hacerlo impracticable en hardware consumer.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado en ambito de seguridad ofensiva puede vulnerar normativas locales; la responsabilidad recae en el usuario.
- Etiqueta "not-for-all-audiences": el modelo puede producir contenido inapropiado o peligroso sin filtros.
- Calidad de cuantizaciones: las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad; para uso en produccion se recomienda Q4_K_M o superior.
- Documentacion escasa: no hay datos publicados sobre dataset, proceso de entrenamiento, benchmarks ni evaluaciones de seguridad, lo que dificulta la evaluacion rigurosa antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/M.O.G.-SEC-27B-1M-CTX-BF16-GGUF
- Modelo base BF16: https://huggingface.co/Blackfrost-Research/M.O.G.-SEC-27B-1M-CTX-BF16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/M.O.G.-SEC-27B-1M-CTX-BF16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#M.O.G.-SEC-27B-1M-CTX-BF16-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
