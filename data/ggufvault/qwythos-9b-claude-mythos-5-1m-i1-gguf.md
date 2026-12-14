# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/Qwythos-9B-Claude-Mythos-5-1M, un fine-tune completo (SFT) de la familia Qwen 3.5. El repositorio lo publica ggufvault, un agregador especializado en cuantizaciones iMatrix para llama.cpp, y su funcion es facilitar el despliegue local del modelo en entornos con recursos limitados mediante un unico fichero IQ4_NL de 6,25 GB.

El modelo base conserva la arquitectura Qwen3_5ForConditionalGeneration con aproximadamente 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub) y esta orientado a generacion de texto con razonamiento, uso de herramientas, contexto largo de hasta 1M de tokens y contenido sin censura, con un enfasis declarado en ciberseguridad. La cuantizacion aplicada es de tipo no lineal IQ4_NL con proteccion Q8_0 en tensores de salida y embeddings, lo que busca preservar la precision del modelo original a un coste de memoria reducido.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B con capacidades de razonamiento y tool calling en hardware de consumo, usando llama.cpp, Ollama o LM Studio, sin necesidad de GPU de datacenter. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M de tokens (segun nombre y tags del modelo base) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) con proteccion Q8_0 en output/embeddings; unico fichero publicado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen 3.5, un transformer decoder-only con atencion por causalidad estandar y soporte nativo de tool calling mediante plantilla ChatML. Segun los tags del repositorio, el modelo fue sometido a un fine-tune completo (full-fine-tune) con SFT sobre el checkpoint Qwen3.5-9B, incorporando capacidades de razonamiento, contexto largo de 1M de tokens y un sesgo hacia contenido sin censura y ciberseguridad. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de este repositorio concreto es la cuantizacion iMatrix de tipo IQ4_NL, que emplea matrices de importancia para asignar mas bits a los tensores mas sensibles y proteger con Q8_0 las capas de salida y embeddings. El resultado es un fichero de 6,25 GB que, segun el autor, supera en calidad a Q4_K_S a tamano similar y mantiene la fidelidad del modelo original a ~4,50 bits por peso.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito y modo de pensamiento (etiquetas think) heredado de la familia Qwen 3.5.
- Tool calling y function calling nativo mediante bloques `<tool_call>` con JSON de argumentos.
- Soporte de agentes y razonamiento multi-paso a traves de la integracion con herramientas.
- Contexto largo de hasta 1M de tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades de ciberseguridad declaradas por el autor del modelo base.
- Modelo sin censura (uncensored), orientado a respuestas sin filtros editoriales.
- Multilingue limitado: solo ingles declarado en los metadatos.

## Casos de uso

- Asistente de ciberseguridad local: el modelo puede analizar logs, describir tecnicas de ataque y generar informes tecnicos en un entorno aislado sin enviar datos a la nube, gracias a su enfasis declarado en ciberseguridad y a la licencia Apache 2.0.
- Analisis de documentos largos: con 1M de tokens de contexto, permite procesar manuales, codigo fuente o expedientes completos en una sola pasada sin fragmentacion.
- Agente con tool calling en pipelines internos: la plantilla `<tool_call>` permite integrarlo en orquestadores que invocan APIs, bases de datos o scripts, usando llama-server con `--jinja` para tool calling nativo.
- Generacion de codigo y explicaciones tecnicas: util para autocompletado, revision de parches y generacion de tests en entornos de desarrollo con GPU de consumo.
- Chatbot de atencion al cliente autoalojado: desplegado con Ollama o LM Studio, mantiene conversaciones multi-turno con contexto amplio y sin coste por token.
- Investigacion sobre modelos sin censura: sirve como base para estudiar comportamientos de modelos no alineados y evaluar riesgos en entornos controlados.
- Prototipado rapido en portatiles: el fichero IQ4_NL de 6,25 GB cabe en GPUs consumer de 8 GB, lo que permite experimentar con un modelo de 9B sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~7,7 GB minimos para el fichero IQ4_NL de 6,25 GB, incluyendo margen para cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando offload completo (`-ngl 99`); en GPUs de 6 GB requeriria offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF | 9,41B | 1M | Apache 2.0 | GGUF IQ4_NL | Fine-tune sin censura con foco en ciberseguridad |
| Qwen3.5-9B (upstream) | 9B | no disponible | no disponible | safetensors | Modelo base original de la familia Qwen 3.5 |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | 9,41B | 1M | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este GGUF |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- Modelo sin censura: puede generar contenido sensible, ofensivo o inseguro; requiere supervision en produccion.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de razonamiento complejo o contextos muy largos.
- El contexto de 1M de tokens en la practica esta limitado por la VRAM disponible; la cache KV crece de forma lineal y puede exceder la memoria en configuraciones consumer.
- La cuantizacion IQ4_NL introduce perdida de precision frente al modelo original; no se han publicado evaluaciones cuantitativas de dicha perdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base upstream (Qwen) antes de uso comercial.
- El enfasis en ciberseguridad y contenido sin censura puede implicar riesgos de uso dual; se recomienda evaluacion de seguridad antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo upstream Qwen 3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
