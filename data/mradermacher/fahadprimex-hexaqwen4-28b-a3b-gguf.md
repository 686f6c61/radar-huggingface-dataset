# mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-GGUF

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B-GGUF es la distribucion en formato GGUF del modelo FahadPrimeX-HexaQwen4-28B-A3B, un modelo de lenguaje de arquitectura MoE (mezcla de expertos) construido sobre la base de Qwen4 y sometido a un proceso de poda (pruning) con reajuste por ridge y destilacion KL. El autor original es FahadPrimeX y la cuantizacion corre a cargo de mradermacher, un conocido publicador de cuantizaciones GGUF. El modelo declara 28B de parametros nominales en su nombre y aproximadamente 3B activos por token (sufijo A3B), aunque los metadatos del Hub reportan 48.467.047.552 parametros totales en los pesos completos, lo que sugiere que el nombre comercial no refleja el conteo real de parametros.

El modelo esta orientado a tareas de codigo y conversacion, con soporte declarado para cinco idiomas (ingles, arabe, frances, espanol y chino) y licencia Apache 2.0, lo que lo hace atractivo para uso comercial. La relevancia actual radica en que combina una arquitectura MoE eficiente en inferencia con cuantizaciones GGUF listas para desplegar en hardware de consumo, algo poco habitual en modelos con capacidades declaradas de codigo y multilingues.

El repositorio incluye tanto pesos cuantizados de solo texto como suplementos multimodales (mmproj), lo que indica capacidades de vision en el modelo base. El tamano total del repositorio es de 359 GB, reflejando la presencia de multiples variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen4, con pruning y ridge-refit |
| Parametros totales | 48.467.047.552 (metadatos del Hub); nombre comercial indica 28B |
| Parametros activos | aproximadamente 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE), derivada de Qwen4. El proceso de construccion incluye poda de expertos (pruning) seguida de un reajuste por ridge (ridge-refit) para recuperar capacidad tras la eliminacion de parametros, y destilacion KL desde el modelo original. Los tags del repositorio mencionan tambien aprendizaje por refuerzo (reinforcement-learning) como parte del pipeline, aunque no se detalla la fase concreta ni el algoritmo empleado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF o DPO. La presencia de suplementos mmproj confirma que el modelo base incorpora un codificador visual, pero no se especifica su arquitectura ni el volumen de datos multimodales utilizados. La innovacion principal declarada es la combinacion de pruning con ridge-refit y destilacion KL para reducir el coste de inferencia manteniendo capacidades de codigo y multilingues.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y asistencia en codigo (tag explicito "coding").
- Razonamiento y aprendizaje por refuerzo declarado en el pipeline.
- Capacidades multimodales (vision) a traves de los suplementos mmproj incluidos en el repositorio.
- Soporte multilingue: ingles, arabe, frances, espanol y chino.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se ha confirmado soporte explicito de tool calling o function calling en la informacion disponible.
- No se ha confirmado modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar y explicar fragmentos de codigo en varios lenguajes, aprovechando su entrenamiento orientado a coding y su bajo numero de parametros activos para mantener latencia reducida en estaciones de trabajo.
- Atencion al cliente multilingue: con soporte para cinco idiomas, puede gestionar conversaciones en espanol, ingles, frances, arabe y chino desde un unico despliegue, simplificando la infraestructura de soporte.
- Generacion de documentacion tecnica: puede redactar y traducir documentacion entre los idiomas soportados, util en equipos distribuidos.
- Procesamiento de imagenes con texto (vision): gracias a los suplementos mmproj, puede describir capturas, diagramas o interfaces y responder preguntas sobre ellos en pipelines de accesibilidad o soporte.
- Prototipado rapido en hardware de consumo: las cuantizaciones Q4_K_M (31,8 GB) y Q3_K_M (25,8 GB) permiten ejecutar el modelo en GPUs de gama alta para consumo o en configuraciones multi-GPU modestas.
- Analisis de codigo en CI/CD: puede integrarse en pipelines para revisar diffs, sugerir correcciones o generar tests, aunque la ausencia confirmada de tool calling limita la automatizacion completa.
- Traduccion asistida: util para traduccion entre los cinco idiomas declarados en entornos con requisitos de soberania de datos, al poder ejecutarse en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 22,8 GB; Q3_K_S 24,5 GB; Q3_K_M 25,8 GB; Q3_K_L 26,9 GB; IQ4_XS 27,5 GB; Q4_K_S 30,8 GB; Q4_K_M 31,8 GB; Q5_K_S 35,3 GB; Q5_K_M 35,9 GB; Q6_K 45,3 GB; Q8_0 52,0 GB. Los suplementos mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para Q8_0 o Q6_K se requiere una A100 80 GB o H100; para Q4_K_M cabe en una RTX 4090 (24 GB) solo si se acepta offloading parcial a RAM, o en configuraciones multi-GPU como 2x RTX 4090.
- Cabe en GPU de consumo: Q2_K y Q3_K_S caben en GPUs de 24 GB con margen limitado; Q4_K_M requiere 32 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura MoE podada esta disponible.
- Latencia y throughput: no disponibles. El bajo numero de parametros activos (aproximadamente 3B) sugiere throughput alto en comparacion con modelos densos del mismo tamano total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B | 48,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | MoE podada con ridge-refit y destilacion KL |
| Qwen2.5-Coder-32B | 32B densos | 128K (tipico en la familia Qwen2.5) | Apache 2.0 | safetensors, GGUF | Referencia en codigo, denso, mas costoso por token |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE clasica, mas parametros activos |
| DeepSeek-Coder-V2-Lite | 15,7B totales / 2,4B activos | 128K | DeepSeek License | safetensors, GGUF | MoE de codigo con menos parametros totales |

La comparativa con Qwen2.5-Coder-32B y Mixtral 8x7B es orientativa: no se dispone de benchmarks del modelo evaluado que permitan una comparacion cuantitativa real.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alineacion en la informacion disponible.
- Riesgo de alucinacion no cuantificado; como modelo conversacional y de codigo, puede generar APIs o funciones inexistentes.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- El conteo real de parametros (48,5B) difiere del nombre comercial (28B), lo que puede llevar a estimaciones erroneas de VRAM.
- El proceso de pruning puede degradar capacidades respecto al modelo base original; no hay datos que cuantifiquen esa perdida.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4 del que deriva, por si impone restricciones adicionales.
- El soporte de tool calling y agentes no esta confirmado, lo que limita su uso en pipelines automatizados complejos.
- La cuantizacion Q3_K_M se marca explicitamente como "lower quality" en la model card; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 359 GB; la descarga selectiva de una sola variante es imprescindible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
