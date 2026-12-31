# ggufvault/VoxCPM2-i1-GGUF

## Resumen
VoxCPM2-i1-GGUF es la version cuantizada en formato GGUF del modelo openbmb/VoxCPM2, publicada por el usuario ggufvault. El modelo base es un sistema de sintesis de voz (text-to-speech) con soporte de clonacion de voz y voice design, construido sobre una arquitectura de difusion combinada con componentes de lenguaje, orientado a generar audio hablado multilingue. El repositorio ofrece tres cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp e iMatrix, pensadas para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan, Open WebUI o KoboldCpp.

La relevancia del artefacto radica en que reduce un modelo de aproximadamente 1.47 mil millones de parametros (2.29B segun la model card del repositorio de cuantizacion) a ficheros de entre 0.75 GB y 0.91 GB, con un minimo de 1.4-1.5 GB de RAM o VRAM, lo que permite su despliegue en GPU de consumo. Los idiomas declarados son chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances, y la licencia es Apache 2.0.

Es importante senalar una inconsistencia tecnica: el pipeline declarado en el Hub es text-generation y el prompt se formatea con plantilla ChatML, pero las etiquetas del modelo indican text-to-speech, audio, diffusion, voice-cloning y voice-design. Esta ficha documenta ambos datos tal y como aparecen publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el modelo base se etiqueta como diffusion y audio. La model card del cuantizador no describe la arquitectura interna |
| Parametros totales | 1.471.744.128 segun metadatos del Hub (la model card indica 2.29B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de ejecucion usan `-c 8192` y `num_ctx 8192` |
| Tipos de cuantizacion | IQ4_NL (~4.50 bpw), IQ4_XS (~4.25 bpw), IQ3_M (~3.66 bpw), con proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI, KoboldCpp) |

## Arquitectura y entrenamiento
No se ha publicado en la informacion disponible la arquitectura interna del modelo base openbmb/VoxCPM2 ni los detalles de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Las etiquetas del repositorio apuntan a un sistema de sintesis de voz con componentes de difusion, clonacion de voz y diseno de voz, y la plantilla de chat es ChatML heredada del modelo base.

Lo que si se documenta es el proceso de cuantizacion: las cuantizaciones se han construido con llama.cpp usando calibracion iMatrix sobre el corpus `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se usaron `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion. El perfil de proteccion de tensores es `sota_protect` y se protegen en Q8_0 los tensores de salida y de embedding.

## Capacidades
- Sintesis de voz (text-to-speech) con etiquetas de audio y modelo base de difusion.
- Clonacion de voz y diseno de voz segun las etiquetas del repositorio.
- Generacion de texto segun el pipeline declarado (`text-generation`), con plantilla ChatML.
- Soporte multilingue en ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.
- Compatibilidad con plantilla Jinja (`--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`.
- Ejecucion en entornos compatibles con endpoints y con formatos GGUF en llama.cpp, Ollama, LM Studio, Jan, Open WebUI y KoboldCpp.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio de entrada.

## Casos de uso
- Sintesis de voz local en aplicaciones de escritorio: el modelo cuantizado en IQ4_XS ocupa 0.87 GB y requiere unos 1.5 GB de memoria, por lo que puede ejecutarse en un portatil sin GPU dedicada mediante llama.cpp u Ollama para generar locuciones a partir de texto.
- Generacion de audiolibros y narraciones multilingues: el soporte de ocho idiomas permite producir contenido hablado en chino, ingles, arabe, danes, neerlandes, finlandes, frances o birmano desde un mismo artefacto.
- Prototipado de asistentes conversacionales con voz en entornos de desarrollo: la plantilla ChatML y la compatibilidad con `llama-server` (API compatible con OpenAI en el puerto 8080) facilitan integrar el modelo en prototipos existentes.
- Investigacion academica sobre cuantizacion: el repositorio documenta el perfil iMatrix, el corpus de calibracion y el numero de chunks, lo que permite reproducir o comparar el efecto de IQ4_NL, IQ4_XS e IQ3_M frente a K-Quants estandar.
- Despliegue en entornos con recursos limitados: la variante IQ3_M de 0.75 GB y ~1.4 GB de memoria es adecuada para demos en contenedores o dispositivos con poca VRAM, a costa de mayor perdida de calidad.
- Integracion en interfaces como Open WebUI, LM Studio o Jan: al estar disponible en formato GGUF y con nombre de repositorio indexable, se puede cargar directamente en clientes de escritorio que consumen modelos GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona tamanos de fichero (0.91 GB para IQ4_NL, 0.87 GB para IQ4_XS y 0.75 GB para IQ3_M) y requisitos minimos de memoria (~1.5 GB, ~1.5 GB y ~1.4 GB respectivamente), sin metricas de calidad objetivas.

## Requisitos de hardware
- VRAM/RAM minima estimada: ~1.5 GB para IQ4_NL (0.91 GB), ~1.5 GB para IQ4_XS (0.87 GB) y ~1.4 GB para IQ3_M (0.75 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano de los ficheros, cabe en GPUs de consumo (por ejemplo RTX 3060, RTX 4060 o superiores) y en equipos sin GPU dedicada mediante CPU.
- Caben en consumer GPU: si, cualquier GPU con al menos 2 GB de VRAM libre y soporte de llama.cpp con offload (`-ngl 99`).
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI, KoboldCpp y llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar el rendimiento con otros modelos de TTS en la informacion proporcionada. Se puede comparar el propio repositorio con su variante estandar de K-Quants, publicada en `ggufvault/VoxCPM2-GGUF`:

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/VoxCPM2-i1-GGUF | 1.471.744.128 (metadata Hub) / 2.29B (model card) | No disponible | IQ4_NL, IQ4_XS, IQ3_M (iMatrix) | Apache 2.0 | Hub de Hugging Face, 1448 descargas, 0 likes |
| ggufvault/VoxCPM2-GGUF | Mismo modelo base | No disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estandar) | Apache 2.0 | Hub de Hugging Face |
| openbmb/VoxCPM2 | Modelo original | No disponible | Pesos sin cuantizar | Apache 2.0 | Hub de Hugging Face |

## Limitaciones y advertencias
- Inconsistencia entre el pipeline declarado (`text-generation`) y las etiquetas de audio/TTS: conviene verificar el comportamiento real del GGUF antes de desplegarlo en produccion.
- La model card no describe la arquitectura ni el entrenamiento del modelo base, por lo que no se puede evaluar su calidad de sintesis con datos objetivos.
- Riesgo de alucinacion y de artefactos en la sintesis de voz: no hay metricas MOS ni evaluacion de inteligibilidad publicadas en la informacion disponible.
- La longitud de contexto no esta declarada; los ejemplos usan 8192 tokens por defecto, pero no hay confirmacion de que ese sea el contexto real del modelo.
- Existe una discrepancia en el numero de parametros (1.471.744.128 en metadatos del Hub frente a 2.29B en la model card), lo que afecta a las estimaciones de memoria.
- Las cuantizaciones de 3 y 4 bits implican perdida de calidad frente a los pesos originales; IQ3_M es especialmente degradante para tareas sensibles.
- La licencia Apache 2.0 permite uso comercial, pero no se aportan condiciones adicionales ni avisos legales del autor original en la informacion disponible.
- El repositorio tiene 0 likes y un autor de cuantizacion no afiliado al autor original; conviene revisar el origen de los ficheros antes de usarlos en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Variante K-Quants: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero IQ4_XS: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
