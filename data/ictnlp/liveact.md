# ICTNLP/LiveAct

## Resumen

LiveAct es un adaptador PEFT (LoRA más capa de proyección de audio) desarrollado por ICTNLP que convierte el modelo base multimodal `openbmb/MiniCPM-o-4_5` en un sistema de voz a voz (speech-to-speech) full-duplex con capacidades agénticas. El adaptador actualiza únicamente el 1,32 % de los parámetros del modelo base (113,3 M sobre 8,61 B) y se entrenó sobre 1.082 horas de audio mediante una adaptación en dos etapas y fusión WiSE-FT con `alpha = 0.85`.

Su relevancia radica en que habilita delegación asíncrona de herramientas independiente del esquema (schema-agnostic), inmunidad frente a distractores y aborto instantáneo por interrupción del usuario (barge-in), manteniendo al mismo tiempo la inteligencia hablada general del modelo base. En la evaluación agéntica end-to-end Full-Duplex-Bench (FDB) v3.0 alcanza un 62,0 % de Pass@1, un 97,7 % de Tool F1, un 100,0 % de Turn-Taking y solo un 3,0 % de interrupciones tempranas.

El repositorio publicado contiene exclusivamente los pesos del adaptador (unos 410 MB en total), no un modelo completo: requiere descargar el backbone `MiniCPM-o-4_5` y el repositorio de demostración `ictnlp/LiveAct` para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre MiniCPM-o-4_5 (modelo multimodal audio-texto con LLM backbone y capa de proyección de audio) |
| Parametros totales | 8,61 B en el modelo base; adaptador de 113,3 M (1,32 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (el modelo base se rige por su propia licencia) |
| Formato de pesos | Safetensors (LoRA, `adapter_model.safetensors`, ~369 MB) y PyTorch (`audio_projection_layer.pt`, ~41 MB) |

## Arquitectura y entrenamiento

LiveAct no es un modelo entrenado desde cero, sino un adaptador LoRA (`r=64`, `lora_alpha=128`) aplicado sobre las proyecciones `q/k/v/o_proj`, `gate/up/down_proj` y `lm_head` del LLM de `MiniCPM-o-4_5`, junto con una capa de proyección de audio adaptada. El entrenamiento se realizó en dos etapas sobre 1.082 horas de audio y se combinó con fusión WiSE-FT (`alpha = 0.85`) para equilibrar el rendimiento agéntico full-duplex con la preservación de las capacidades generales del modelo base.

La innovación técnica principal es la delegación asíncrona de herramientas independiente del esquema: el modelo emite llamadas a herramientas sin depender de un esquema fijo predefinido, gestiona distractores en el flujo de audio y permite abortar la generación de forma instantánea cuando el usuario interrumpe (barge-in). El adaptador se integra en un bucle full-duplex con reloj de 1 segundo en el repositorio de demostración, que además muestra trazas JSON por unidad y reproducción estéreo de la línea temporal Usuario/Agente.

## Capacidades

- Voz a voz full-duplex con reloj de 1 segundo y gestión de turnos (100,0 % de Turn-Taking en FDB v3.0).
- Delegación agéntica de herramientas asíncrona e independiente del esquema (schema-agnostic tool delegation).
- Inmunidad frente a distractores en el flujo de audio de entrada.
- Aborto instantáneo por interrupción del usuario (barge-in) con solo un 3,0 % de interrupciones tempranas.
- Integración con cualquier backend LLM compatible con la API de OpenAI para el modo agéntico.
- Capacidades de audio a audio (`pipeline_tag: audio-to-audio`) heredadas del backbone MiniCPM-o-4_5.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo gestiona conversaciones habladas full-duplex con turn-taking fiable y permite que el usuario interrumpa sin cortar la respuesta de forma errónea, gracias a su tasa de interrupción temprana del 3,0 %.
- Automatización de atención al cliente por teléfono: la delegación asíncrona de herramientas permite consultar sistemas externos (pedidos, reservas, CRM) mientras la conversación de voz continúa, con un Tool F1 del 97,7 %.
- Agentes de voz para domótica y control de dispositivos: el modelo interpreta órdenes habladas y emite llamadas a herramientas sin esquema fijo, lo que simplifica añadir nuevos comandos sin reentrenar.
- Evaluación e investigación en interacción full-duplex: el repositorio de demostración con reloj de 1 segundo y trazas JSON por unidad facilita reproducir experimentos y medir latencia, turn-taking e interrupciones.
- Sistemas de reserva o gestión de citas por voz: la combinación de voz a voz y tool calling permite completar flujos multi-paso (identificar usuario, comprobar disponibilidad, confirmar) en una sola llamada.
- Demostraciones interactivas con Gradio: el repositorio incluye una interfaz web con transcripción Whisper (`large-v3`) y backend LLM configurable, útil para validar prototipos con usuarios antes de integrar en producción.
- Integración en pipelines con backend LLM externo: al aceptar cualquier endpoint compatible con OpenAI, se puede desacoplar el razonamiento del modelo de voz y escalar el backend de forma independiente.

## Benchmarks y rendimiento

Resultados publicados en Full-Duplex-Bench (FDB) v3.0, evaluación agéntica end-to-end sobre 100 grabaciones con disfluencias:

| Metrica | Valor |
|---|---|
| Pass@1 | 62,0 % |
| Tool F1 | 97,7 % |
| Turn-Taking | 100,0 % |
| Early Interruption | 3,0 % |

La model card indica que estos resultados se comparan favorablemente con sistemas en tiempo real tanto open source como propietarios, pero no incluye la tabla numérica de comparación en la información disponible.

## Requisitos de hardware

- El adaptador ocupa unos 410 MB (369 MB de LoRA en BF16 más 41 MB de proyección de audio); el modelo base `MiniCPM-o-4_5` de 8,61 B parámetros domina el consumo de memoria.
- VRAM estimada para inferencia en BF16: no disponible de forma explícita en la información proporcionada; por el tamaño del backbone (8,61 B) se sitúa en el rango de decenas de GB, pero no se publica una cifra oficial.
- GPU recomendadas: no disponibles en la documentación; el código de carga usa `torch.bfloat16` y `.cuda()`, por lo que se requiere una GPU con soporte BF16.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga programática con `transformers` (`AutoModel` con `trust_remote_code=True`, `attn_implementation="sdpa"`, `init_audio=True`, `init_tts=True`) y `peft` (`PeftModel.from_pretrained`); demostración CLI (`demo/run_demo.py`) y Gradio (`demo/app_gradio.py`) con backend LLM compatible con OpenAI.
- Latencia y throughput: no disponibles; el bucle full-duplex opera con reloj de 1 segundo según el repositorio de demostración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiveAct (adaptador sobre MiniCPM-o-4_5) | 8,61 B base + 113,3 M adaptador | No disponible | Voz a voz full-duplex agéntico | Apache 2.0 (adaptador) | Hugging Face + GitHub |
| MiniCPM-o-4_5 (modelo base) | 8,61 B | No disponible | Multimodal audio-texto | No disponible en la información | Hugging Face |
| Alternativas full-duplex open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de cifras comparativas con sistemas propietarios ni de otros adaptadores equivalentes; la model card menciona la comparación con sistemas en tiempo real open source y propietarios en FDB v3.0, pero sin tabla numérica.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura de otros idiomas.
- No es un modelo autónomo: requiere el backbone `openbmb/MiniCPM-o-4_5` y la licencia de este último se aplica a su uso, además de la Apache 2.0 del adaptador.
- El modo agéntico depende de un backend LLM externo compatible con OpenAI; el rendimiento final depende de la calidad de ese backend.
- No se publican datos de sesgos, tasa de alucinación ni robustez fuera de FDB v3.0.
- La longitud de contexto no está documentada en la información disponible.
- El repositorio se creó en diciembre de 2026 y no registra descargas ni likes; el artículo arXiv aparece como "Coming Soon", por lo que la reproducibilidad de los resultados depende de la documentación del repositorio GitHub.
- Las métricas de FDB v3.0 se obtuvieron sobre 100 grabaciones con disfluencias; no hay evidencia publicada de generalización a otros dominios o acentos.
- Uso comercial permitido por la licencia Apache 2.0 del adaptador, sujeto a los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ICTNLP/LiveAct
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio GitHub: https://github.com/ictnlp/LiveAct
- Artículo arXiv: no disponible (marcado como "Coming Soon")
- Contacto: Shoutao Guo, guoshoutao@ict.ac.cn, https://scholar.google.com/citations?user=XwHtPyAAAAAJ&hl=zh-CN
