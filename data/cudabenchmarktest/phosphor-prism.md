# cudabenchmarktest/Phosphor-Prism

## Resumen

Phosphor Prism es un snapshot de pesos publicado por el usuario cudabenchmarktest que documenta la configuracion de un puesto de trabajo (workstation) del proyecto Phosphor, orientado a interaccion multimodal en tiempo real con audio, voz, vision y video. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de componentes: el backplane MoE nativo de Qwen4 (35B totales, 3B activos segun la nomenclatura del modelo base), el donante acustico Qwen3-Omni-30B-A3B-Instruct, un conector de audio entrenado especifico del proyecto y el Talker de streaming de Sophon-Realtime-32B-E2E con su voz asociada.

El paquete se presenta como una instantanea reproducible del entorno desplegado el 7 de diciembre de 2026, con vision nativa a 256 pixeles, razonamiento nativo bajo y dos capas de expertos en host. El autor indica explicitamente que los campanas de benchmark y de entrenamiento del Talker seguian en curso en el momento de la publicacion, por lo que no debe interpretarse como una version final ni validada.

Su relevancia es fundamentalmente de trazabilidad e ingenieria: permite reconstruir un stack multimodal completo (percepcion visual, procesamiento acustico, generacion de voz en streaming) sobre una base MoE eficiente en computo, con un runtime nativo propio y un arnes de integracion. El repositorio ocupa 122,4 GB y no registra descargas ni interacciones en el momento de la consulta, lo que sugiere un uso interno o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre backplane Qwen4, con conector de audio y Talker de streaming independiente |
| Parametros totales | 35B en el backplane (segun nomenclatura del modelo base Qwen4-35B-A3B); componentes adicionales no cuantificados en la informacion disponible |
| Parametros activos | 3B en el backplane (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other / component-specific (ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura combina cuatro piezas diferenciadas. El backplane es un transformer MoE derivado de Qwen4-35B-A3B-OBLITERATED, con 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia respecto a un denso equivalente. Sobre el se monta la vision nativa de Qwen4 configurada a 256 pixeles, un conector de audio entrenado especificamente para el proyecto Phosphor y el Talker de streaming heredado de Sophon-Realtime-32B-E2E, que aporta generacion de voz en tiempo real junto con una voz preentrenada incluida en el paquete.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el backplane. El autor menciona que el perfil registra "razonamiento nativo bajo" y "dos capas de expertos en host", lo que sugiere una configuracion deliberadamente recortada para priorizar latencia en el caso de uso conversacional. Las campanas de entrenamiento del Talker y de benchmark seguian en curso en el momento de la publicacion, de modo que el snapshot no representa un modelo final afinado.

## Capacidades

- Generacion de texto y razonamiento sobre un backplane MoE de 35B con 3B activos.
- Procesamiento de vision nativa a resolucion de 256 pixeles.
- Procesamiento de audio y habla mediante el conector acustico entrenado.
- Generacion de voz en streaming a traves del Talker de Sophon-Realtime con voz incluida.
- Procesamiento de video, segun los tags del repositorio (multimodal, video).
- Integracion con un runtime nativo (Prism) y un arnes de orquestacion (Phosphor Harness) con endpoints autenticados por loopback o SSH.
- Soporte de tool calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional por voz en tiempo real: el Talker de streaming permite sintetizar respuestas mientras el backplane procesa la entrada, adecuado para interfaces de atencion telefonica o kioscos donde la latencia perceptible es critica.
- Analisis de video con narracion hablada: la combinacion de vision nativa y Talker permite describir o resumir contenido audiovisual en voz alta, util en herramientas de accesibilidad.
- Transcripcion y respuesta sobre audio de reuniones: el conector acustico y el backplane MoE permiten ingerir habla y generar actas o resumenes con coste de inferencia reducido gracias a los 3B parametros activos.
- Prototipado de agentes multimodales en laboratorio: el snapshot reproducible y el perfil `profile.json` facilitan reconstruir un entorno experimental identico entre investigadores.
- Evaluacion comparativa de stacks multimodales: al documentar la procedencia exacta de cada componente (Qwen4, Qwen3-Omni, Sophon), sirve como referencia para medir el impacto de cada pieza en el rendimiento final.
- Despliegue interno de un puesto de trabajo aumentado: la configuracion con dos A100 80 GB y endpoints separados para backplane y Talker encaja en un workstation de investigacion con acceso SSH.
- Base para fine-tuning posterior: al ser un snapshot previo a los adaptadores de preferencia, puede usarse como punto de partida para campanas de ajuste documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las campanas de benchmark seguian en curso en el momento de la publicacion.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 122,4 GB, lo que da una cota inferior del almacenamiento necesario; la VRAM depende de la cuantizacion, no documentada.
- GPU recomendadas: el autor reporta el uso de dos A100 80 GB PCIe separadas, una para el backplane nativo y otra para el Talker.
- Compatibilidad con GPU de consumo: no confirmada. Un backplane MoE de 35B con 3B activos podria caber en GPUs de consumo con cuantizacion agresiva, pero el Talker adicional y la vision elevan los requisitos; no hay datos que lo verifiquen.
- Opciones de despliegue: runtime nativo Prism (obligatorio segun el autor), con procesos locales de Portal y Talker; requiere una implementacion compatible de Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phosphor Prism | 35B totales / 3B activos (backplane) | no disponible | texto, vision, audio, video, voz | component-specific | snapshot en HF, 0 descargas |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales / 3B activos | no disponible en esta ficha | texto, vision, audio | segun Qwen | publico en HF |
| Sophon-Realtime-32B-E2E | 32B | no disponible en esta ficha | audio, voz en streaming | segun autor original | publico en HF |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | no disponible en esta ficha | texto | segun autor original | publico en HF |

La comparativa se limita a los modelos base declarados, ya que no se dispone de datos de rendimiento del ensamblaje ni de alternativas equivalentes de codigo abierto con la misma combinacion de modalidades y Talker integrado.

## Limitaciones y advertencias

- Snapshot no validado: el autor declara que los benchmarks y el entrenamiento del Talker seguian en curso; no debe tratarse como una version estable.
- Procedencia mixta: al combinar cuatro modelos base con licencias potencialmente distintas, el uso comercial exige revisar THIRD_PARTY_NOTICES.md y manifest.json componente por componente.
- Dependencia de runtime propietario: requiere el runtime Prism y los procesos Portal y Talker; no es desplegable directamente con vLLM, llama.cpp u Ollama.
- Ausencia de datos de evaluacion: sin benchmarks publicados, no es posible estimar calidad, sesgos o tasa de alucinacion.
- Idiomas no documentados: no se especifica cobertura linguistica, lo que impide garantizar comportamiento multilingue.
- Configuracion recortada: vision a 256 pixeles y razonamiento nativo bajo limitan la precision en tareas visuales finas y en razonamiento complejo.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Requiere gestion de tokens: el autor advierte de que el token del Portal debe aportarse en un perfil privado, lo que implica responsabilidad operativa sobre credenciales.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor-Prism
- Avisos de terceros: https://huggingface.co/cudabenchmarktest/Phosphor-Prism/blob/main/THIRD_PARTY_NOTICES.md
- Runtime nativo Prism: https://github.com/robit-man/fine_tuning_suite/tree/phosphor-prism/experiments/phosphor-prism
- Phosphor Harness: https://github.com/robit-man/phosphor-harness
- Modelo base Qwen4-35B-A3B-OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base Sophon-Realtime-32B-E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
