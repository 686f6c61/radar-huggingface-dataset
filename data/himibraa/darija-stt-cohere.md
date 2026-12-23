# himibraa/darija-stt-cohere

## Resumen

`himibraa/darija-stt-cohere` es un adaptador LoRA de reconocimiento automático del habla (ASR) para darija argelina, publicado por el usuario himibraa sobre el modelo base `CohereLabs/cohere-transcribe-2.0`. El adaptador está entrenado para transcribir audio en árabe argelino dialectal, incluyendo fenómenos de alternancia de código (code-switching) con francés, un escenario habitual en Argelia donde las conversaciones mezclan darija y francés de forma natural.

El repositorio es de tipo PEFT (adaptador LoRA en safetensors), con un tamaño aproximado de 0,1 GB, lo que indica que solo contiene los pesos del adaptador y no el modelo base completo. Está etiquetado con los idiomas `ar`, `arq` y `fr`, y se distribuye bajo licencia CC-BY-4.0, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. Se trata de un modelo de nicho, con 2 descargas y 0 likes en el momento de la consulta, orientado a investigación y aplicaciones lingüísticas específicas del árabe magrebí.

La relevancia de este adaptador radica en que la mayoría de los sistemas ASR comerciales tienen un rendimiento pobre en dialectos árabes no estándar y en habla con code-switching. Un adaptador ligero sobre un modelo base multilingüe permite ajustar el reconocimiento a un dialecto concreto sin necesidad de entrenar un modelo completo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0` |
| Parametros totales | No disponible (el adaptador pesa aproximadamente 0,1 GB; los parámetros del modelo base no se indican) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización del modelo base no se especifica) |
| Idiomas soportados | Árabe (`ar`), árabe argelino / darija (`arq`), francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante la librería PEFT sobre el modelo base `CohereLabs/cohere-transcribe-2.0`, que es un sistema de reconocimiento automático del habla. No se dispone de información detallada sobre la arquitectura interna del modelo base (tipo de encoder/decoder, número de capas, dimensión de atención) en la información proporcionada.

El adaptador está entrenado con el dataset `FatimahEmadEldin/cafe-algerian-codeswitch-speech`, que, por su nombre, contiene audio de conversaciones de cafetería con alternancia de código entre darija argelina y francés. El repositorio referencia el artículo arXiv 2411.13424, aunque no se dispone del contenido del paper en la información proporcionada. No se han publicado detalles sobre el número de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Transcripción de voz a texto (ASR) para árabe argelino dialectal (darija).
- Manejo de alternancia de código (code-switching) entre darija y francés, un fenómeno frecuente en el habla argelina.
- Reconocimiento de habla en francés estándar, dado que el modelo base y el adaptador cubren el idioma `fr`.
- Capacidad multilingüe limitada a los tres idiomas etiquetados (`ar`, `arq`, `fr`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada adicional u otras capacidades especiales.

## Casos de uso

- Transcripción de conversaciones informales en darija: el adaptador está específicamente ajustado para audio de cafetería con alternancia de código, por lo que puede transcribir diálogos coloquiales donde los hablantes mezclan darija y francés, un escenario que los modelos ASR genéricos suelen fallar.
- Subtitulado de contenido audiovisual argelino: para series, vídeos de YouTube o podcasts en darija, el adaptador permite generar transcripciones más fieles al dialecto que un modelo multilingüe estándar.
- Atención al cliente en call centers argelinos: permite transcribir llamadas donde el cliente alterna entre darija y francés, facilitando el análisis posterior de conversaciones y la generación de informes de calidad.
- Investigación lingüística sobre code-switching: el adaptador proporciona transcripciones etiquetadas por idioma que pueden usarse para estudiar patrones de alternancia de código en corpus de habla argelina.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones de audio en darija para contenido educativo o informativo dirigido a hablantes argelinos.
- Análisis de audio en entornos sanitarios o administrativos: transcripción de consultas o trámites donde el paciente o ciudadano habla en darija con préstamos del francés.
- Integración en pipelines de ASR con modelo base: al ser un adaptador LoRA, puede cargarse sobre `CohereLabs/cohere-transcribe-2.0` en un pipeline de Hugging Face o en un servidor de inferencia para añadir soporte de darija sin duplicar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un adaptador LoRA, la VRAM depende fundamentalmente del modelo base `CohereLabs/cohere-transcribe-2.0`, cuyas dimensiones no se especifican en la información proporcionada. El adaptador en sí ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no disponible. Depende del modelo base; no se indica si el modelo base requiere GPU de datacenter (A100, H100) o puede ejecutarse en GPU de consumo (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: no disponible, al no conocerse el tamaño del modelo base.
- Opciones de despliegue: el adaptador es compatible con la librería PEFT y puede cargarse sobre el modelo base en frameworks de Hugging Face (Transformers, pipelines de ASR). No se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de ASR para darija argelina en la información proporcionada. Como referencia estructural, este adaptador se compara con el propio modelo base `CohereLabs/cohere-transcribe-2.0`:

| Modelo | Tipo | Idiomas | Licencia | Acceso |
|---|---|---|---|---|
| `himibraa/darija-stt-cohere` | Adaptador LoRA sobre Cohere Transcribe 2.0 | ar, arq, fr | CC-BY-4.0 | Gated |
| `CohereLabs/cohere-transcribe-2.0` | Modelo base ASR | No disponible en la información | No disponible en la información | No disponible en la información |

No se han identificado en la información proporcionada otros adaptadores o modelos ASR específicos para darija argelina con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar el adaptador.
- El modelo es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `CohereLabs/cohere-transcribe-2.0` para funcionar, lo que implica dependencias adicionales y requisitos de hardware del modelo base.
- El alcance lingüístico está limitado a árabe argelino (darija), árabe estándar y francés; no se garantiza un buen rendimiento en otros dialectos árabes (egipcio, marroquí, levantino) ni en otros idiomas.
- El dataset de entrenamiento es de dominio específico (audio de cafetería con code-switching), por lo que el rendimiento puede degradarse en otros dominios (habla formal, noticias, lectura de textos).
- No se dispone de benchmarks publicados que permitan estimar la tasa de error (WER) ni comparar con alternativas; el riesgo de alucinación o de transcripciones incorrectas no está cuantificado.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero debe verificarse la licencia del modelo base `CohereLabs/cohere-transcribe-2.0`, que puede imponer condiciones adicionales.
- El número de descargas (2) y likes (0) indica que el modelo es muy reciente y no ha sido validado por la comunidad; no se recomienda su uso en producción sin una evaluación propia.
- No se dispone de información sobre sesgos conocidos, comportamiento con audio ruidoso, ni limitaciones de longitud de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/himibraa/darija-stt-cohere
- Modelo base: `CohereLabs/cohere-transcribe-2.0` (referenciado en los metadatos del repositorio)
- Dataset de entrenamiento: `FatimahEmadEldin/cafe-algerian-codeswitch-speech` (referenciado en los metadatos del repositorio)
- Artículo arXiv: 2411.13424 (referenciado en los metadatos del repositorio)
