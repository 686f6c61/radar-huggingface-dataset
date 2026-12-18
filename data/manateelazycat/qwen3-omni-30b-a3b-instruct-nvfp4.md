# manateelazycat/Qwen3-Omni-30B-A3B-Instruct-NVFP4

## Resumen

Qwen3-Omni-30B-A3B-Instruct-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Qwen (Alibaba), publicado por el usuario manateelazycat. El modelo original es una arquitectura MoE (Mixture of Experts) con 30B de parametros totales y 3B activos, disenada para procesar texto, audio e imagen y generar respuestas de texto y voz. Esta version cuantizada reduce el peso del modelo a unos 24,5 GB en 6 shards safetensors, con aproximadamente 21,45 GiB de VRAM residente.

La cuantizacion se ha optimizado especificamente para NVIDIA Jetson AGX Thor (sm_110a, T5000 128 GB y T4000 64 GB) junto con el motor de inferencia C++20/CUDA pico-qwen3-omni. Los expertos MoE del Thinker (48 capas, 128 expertos, top-8) y del Talker (20 capas, 128 expertos, top-6) se almacenan en NVFP4 con escalas de bloque UE4M3 y escala tensorial F32, mientras que las capas densas, encoders y vocoder se mantienen en BF16/FP32. Es relevante porque permite ejecutar un modelo omni multimodal de 30B en hardware de borde con memoria limitada, manteniendo una similitud coseno media de 0,9962 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen3_omni_moe); Thinker 48L 128e top-8, Talker 20L 128e top-6 |
| Parametros totales | 19.254.354.481 (pesos en el Hub); el modelo base se denomina 30B-A3B |
| Parametros activos | ~3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas UE4M3 bloque-16 + escala F32) en expertos MoE; BF16/FP32 en capas densas, encoders y vocoder; FP8 E4M3 en tiempo de ejecucion para proyecciones densas del Thinker |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, ~24,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni-30B-A3B-Instruct emplea una arquitectura MoE multimodal con dos componentes principales: un Thinker (48 capas, 128 expertos, top-8) y un Talker (20 capas, 128 expertos, top-6). El checkpoint incluye ademas un DeepStack ViT para vision, un AuT Audio Tower para audio, un CodePredictor y un Code2Wav para la sintesis de voz. Esta version cuantizada aplica NVFP4 exclusivamente a los expertos MoE mediante una optimizacion MSE 4-over-6 exacta, con una similitud coseno minima de 0,9960 y media de 0,9962 respecto a BF16. Las capas densas, encoders y vocoder se preservan en BF16/FP32, con un suelo de precision estricto que impide cuantizar ningun tensor por debajo de NVFP4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este checkpoint es la cuantizacion NVFP4 con escalas de bloque UE4M3 y la integracion con el motor pico-qwen3-omni para Jetson AGX Thor.

## Capacidades

- Generacion de texto y razonamiento multimodal.
- Procesamiento de audio: reconocimiento de voz y comprension de audio via AuT Audio Tower.
- Procesamiento de imagen via DeepStack ViT.
- Generacion de voz mediante Talker, CodePredictor y Code2Wav.
- Capacidades de conversacion multi-turno (Instruct).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo puede recibir audio, transcribirlo y generar respuestas habladas en un unico pipeline, lo que lo hace adecuado para robots o terminales con Jetson AGX Thor donde no hay conectividad a la nube.
- Atencion al cliente multimodal: gestiona conversaciones que combinan texto, voz e imagenes, con la ventaja de ejecutarse localmente y no enviar datos sensibles a servidores externos.
- Analisis de documentos con imagen y audio: el DeepStack ViT y el AuT Audio Tower permiten procesar capturas de pantalla, fotos o grabaciones junto a texto en un mismo prompt.
- Sistemas de accesibilidad: generacion de descripciones habladas de imagenes o lectura de texto en voz alta mediante el Talker y Code2Wav.
- Prototipado de agentes conversacionales en investigacion: la licencia Apache 2.0 y el formato safetensors facilitan la experimentacion y el ajuste fino sobre el checkpoint cuantizado.
- Despliegue en vehiculos o sistemas embebidos: el consumo de ~21,45 GiB de VRAM cabe en las configuraciones de 64 GB y 128 GB de Jetson AGX Thor, permitiendo inferencia omni multimodal en el borde.
- Transcripcion y resumen de reuniones: el modelo puede procesar audio de entrada y generar resumenes en texto, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la fidelidad de la cuantizacion frente a BF16: similitud coseno minima de 0,9960 y media de 0,9962 en los expertos MoE.

## Requisitos de hardware

- VRAM estimada: ~21,45 GiB residentes (incluyendo Thinker, DeepStack ViT, AuT Audio Tower, Talker, CodePredictor y Code2Wav); tamano del repo 24,5 GB.
- GPU recomendadas: NVIDIA Jetson AGX Thor T5000 (128 GB) y T4000 (64 GB), objetivo declarado de la cuantizacion (sm_110a).
- Compatibilidad con GPU consumer: no disponible; el checkpoint esta optimizado para sm_110a y el motor pico-qwen3-omni, por lo que no se documenta soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: motor pico-qwen3-omni (C++20/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-Instruct-NVFP4 | 19,25B en pesos (30B-A3B nominal) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (BF16) | 30B-A3B nominal | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos omni multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base en BF16, del que este checkpoint es una version cuantizada para Jetson AGX Thor. No se dispone de datos de rendimiento comparativo ni de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad respecto a BF16 (coseno medio 0,9962), que puede degradar tareas sensibles a precision numerica.
- El checkpoint esta optimizado para NVIDIA Jetson AGX Thor (sm_110a) y el motor pico-qwen3-omni; su uso en otras GPU o frameworks no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-Omni-30B-A3B-Instruct.
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay validacion comunitaria del checkpoint.
- El repositorio se creo en diciembre de 2026; conviene comprobar la vigencia de las dependencias del motor pico-qwen3-omni.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/Qwen3-Omni-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
