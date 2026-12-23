# moltherm4/zoo

## Resumen

El repositorio `moltherm4/zoo` de Hugging Face se presenta como la supuesta ficha de una familia de modelos de lenguaje open source denominada "Zoo AI Model Family", atribuida a la organizacion Zoo Labs Foundation. La model card describe un catalogo de doce modelos con tamanos que van desde 0,6B hasta 480B parametros, cubriendo tareas como generacion de texto, codigo, vision, audio, generacion de imagen, video, 3D y musica. La arquitectura de la que se derivan la mayoria de variantes es Qwen3 y Qwen3-Next, con variantes MoE en los modelos de mayor tamano.

Sin embargo, la informacion disponible es escasa y presenta senales de inconsistencia: el autor del repositorio (`moltherm4`) no coincide con la organizacion citada en la model card (`zooai`), el repositorio no tiene descargas ni likes, no declara licencia, idiomas ni pipeline, y las fechas de creacion y actualizacion (diciembre de 2026) son posteriores a la fecha actual. No hay pesos, configuracion ni resultados de evaluacion publicados en la informacion proporcionada.

Por todo ello, esta ficha debe leerse como una descripcion de lo que el autor declara en la model card, no como una verificacion tecnica de las capacidades reales del modelo. No se recomienda su uso en produccion sin una validacion independiente del repositorio, los pesos y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogenea: Qwen3, Qwen3-Next, Qwen3-VL MoE, Qwen3-ASR, Qwen3-Image, Wan2.2/2.5 y modelos 3D/audio especializados (segun la model card) |
| Parametros totales | Desde 0,6B (zoo-nano) hasta 480B (zoo-coder); zoo-designer 235B/22B; zoo-next 80B; zoo-omni 30B; zoo-3d 12B; zoo-artist 8B; zoo-musician 6B; zoo-director 5B; zoo-agent y zoo-eco 4B; zoo-scribe 2B |
| Parametros activos | 22B en zoo-designer (MoE 235B/22B); no disponible para el resto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card solo muestra un ejemplo con `transformers` y `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

La model card describe una familia de doce modelos derivados en su mayoria de la arquitectura Qwen3 y Qwen3-Next, con variantes especializadas: `zoo-designer` sobre Qwen3-VL MoE (235B totales, 22B activos), `zoo-scribe` sobre Qwen3-ASR para reconocimiento de voz, `zoo-artist` sobre Qwen3-Image para generacion y edicion de imagen, `zoo-director` sobre Wan2.2/2.5 para generacion de video, y modelos especializados en 3D (`zoo-3d`, 12B) y musica (`zoo-musician`, 6B). `zoo-agent` se presenta como un fine-tuning de `zoo-eco` orientado a tool use y function calling.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se detalla si los modelos son entrenamientos desde cero o fine-tunings de modelos base de terceros, aunque la nomenclatura (Qwen3, Qwen3-Next, Wan2.2) sugiere que se trata de derivados de modelos preexistentes.

## Capacidades

- Generacion de texto y razonamiento avanzado en `zoo-next` (80B, Qwen3-Next).
- Tool use y function calling en `zoo-agent` (4B, fine-tuned sobre `zoo-eco`).
- Inferencia eficiente en `zoo-eco` (4B) y despliegue en edge/movil/IoT en `zoo-nano` (0,6B).
- Capacidades multimodales de vision, audio, texto y 3D en `zoo-omni` (30B).
- Diseno visual y UI/UX en `zoo-designer` (235B/22B, Qwen3-VL MoE).
- Generacion de codigo en `zoo-coder` (480B, MoE).
- Reconocimiento de voz en `zoo-scribe` (2B, Qwen3-ASR).
- Generacion y edicion de imagen en `zoo-artist` (8B, Qwen3-Image).
- Generacion de video en `zoo-director` (5B, Wan2.2/2.5).
- Generacion de modelos 3D en `zoo-3d` (12B).
- Composicion musical en `zoo-musician` (6B).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Atencion al cliente automatizada: `zoo-nano` (0,6B) o `zoo-eco` (4B) podrian desplegarse en entornos con recursos limitados para gestionar conversaciones multi-turno, aunque la longitud de contexto no esta declarada y habria que validarla antes de asumir ventanas largas.
- Automatizacion de agentes y function calling: `zoo-agent` (4B) esta disenado especificamente para tool use, por lo que encajaria en pipelines de agentes que invocan APIs externas, siempre que se verifique su soporte real de esquemas de herramientas.
- Generacion de codigo en produccion: `zoo-coder` (480B MoE) apunta a tareas de generacion y completado de codigo en pipelines de CI/CD, con la ventaja de que un MoE de ese tamano puede ofrecer un coste de inferencia menor que un denso equivalente, aunque no hay datos de rendimiento publicados.
- Asistentes de diseno de interfaces: `zoo-designer` (235B/22B, Qwen3-VL MoE) podria usarse para generar y revisar mockups y componentes UI a partir de capturas o descripciones, aprovechando su naturaleza multimodal.
- Transcripcion de audio y subtitulado: `zoo-scribe` (2B, Qwen3-ASR) encaja en tareas de speech-to-text en tiempo casi real por su tamano reducido, si bien no hay datos de WER ni de idiomas soportados.
- Generacion de contenido audiovisual: `zoo-artist` (8B) y `zoo-director` (5B) podrian integrarse en flujos de creacion de imagen y video, y `zoo-musician` (6B) en composicion musical asistida.
- Prototipado 3D: `zoo-3d` (12B) podria emplearse para generar activos 3D basicos a partir de texto o imagen, aunque no se documenta el formato de salida ni la calidad esperada.
- Despliegue en dispositivos edge: `zoo-nano` (0,6B) es el candidato natural para movil, IoT o entornos con poca memoria, siempre que se confirme la disponibilidad de pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa basada en el numero de parametros declarado, un modelo denso de 0,6B en FP16 requeriria del orden de 1,2 GB solo de pesos, y un MoE de 480B con 22B activos (caso de `zoo-designer` es 235B/22B) requeriria cargar todos los parametros en memoria, lo que situa el requisito muy por encima de cualquier GPU consumer. Estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, `zoo-nano` (0,6B) y `zoo-scribe` (2B) podrian caber en GPUs consumer; `zoo-agent`, `zoo-eco` (4B) y `zoo-director` (5B) en GPUs consumer de gama alta; `zoo-omni` (30B), `zoo-next` (80B) y superiores requeririan A100/H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: no confirmado; previsiblemente si para los modelos de 0,6B a 8B en cuantizacion, pero no hay pesos ni formatos publicados.
- Opciones de despliegue: la model card solo muestra un ejemplo con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zoo-nano (segun model card) | 0,6B | no disponible | no disponible | Repositorio sin descargas ni likes |
| Qwen3-0.6B (modelo base citado) | 0,6B | no disponible en esta ficha | no disponible en esta ficha | Publicado por Alibaba/Qwen |
| zoo-eco (segun model card) | 4B | no disponible | no disponible | Repositorio sin descargas ni likes |
| Qwen3-4B (modelo base citado) | 4B | no disponible en esta ficha | no disponible en esta ficha | Publicado por Alibaba/Qwen |
| zoo-coder (segun model card) | 480B MoE | no disponible | no disponible | Repositorio sin descargas ni likes |

La comparativa se limita a los modelos base que la propia model card cita (Qwen3, Qwen3-Next, Qwen3-VL, Qwen3-ASR, Qwen3-Image, Wan2.2). No se dispone de datos de rendimiento, contexto ni licencia de ninguna de las variantes Zoo, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido.
- El autor del repositorio (`moltherm4`) no coincide con la organizacion citada en la model card (`zooai`), lo que genera dudas sobre la autenticidad y la titularidad del proyecto.
- El repositorio no tiene descargas ni likes, y las fechas de creacion y actualizacion son posteriores a la fecha actual, lo que sugiere que el contenido puede no ser verificable o estar incompleto.
- No se publican pesos, configuracion, tokenizer ni formatos de cuantizacion; el ejemplo de codigo apunta a `zooai/zoo-nano-0.6b`, un identificador distinto del repositorio `moltherm4/zoo`.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- No hay resultados de benchmarks que respalden las capacidades declaradas.
- No se especifican requisitos de hardware ni opciones de despliegue en produccion.
- Cualquier uso en produccion deberia ir precedido de una auditoria independiente del repositorio, los pesos y la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/zoo
- Organizacion citada en la model card: https://huggingface.co/zooai
- GitHub citado: https://github.com/zooai
- Web de Zoo Labs: https://zoo.dev
- Hanzo AI (partner citado): https://hanzo.ai
- Lux Industries (partner citado): https://lux.industries
