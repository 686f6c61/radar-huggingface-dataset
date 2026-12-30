# litert-community/Zamba2-1.2B-instruct

## Resumen

Zamba2-1.2B-instruct en formato LiteRT-LM es la conversion del modelo instruct de Zyphra (1.200 millones de parametros) al runtime de inferencia on-device de Google, LiteRT-LM. Se distribuye como un unico archivo `.litertlm` de 1,43 GB cuantizado a int8, pensado para ejecutar generacion de texto en moviles, Raspberry Pi y otros dispositivos edge sin GPU dedicada.

El modelo base es un hibrido poco comun: un backbone Mamba2 de scan selectivo con 32 capas y un unico bloque transformer compartido que se aplica en 6 posiciones intercaladas, especializado por adaptadores LoRA por posicion. Segun el autor de la conversion, es la primera conversion de Zamba2 a un runtime movil.

Su relevancia practica esta en las mediciones reales reportadas: 11,7 tokens/s de decodificacion en un Galaxy S26 con GPU, 12,2 tokens/s en CPU, y 1,8 tokens/s en una Raspberry Pi 5 con 4 hilos. El repo pesa 7,2 GB por el historial de revisiones y archivos previos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 (32 capas de scan selectivo) + bloque transformer compartido aplicado en 6 posiciones con LoRA por posicion |
| Parametros totales | 1.2B (modelo base Zyphra/Zamba2-1.2B-instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico en capas lineales y embedding; convoluciones y scan en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo unico `Zamba2-1.2B-instruct_int8.litertlm` de 1,43 GB |

## Arquitectura y entrenamiento

Zamba2 emplea un diseno hibrido de Zyphra: la mayor parte de la red es un backbone Mamba2 de scan selectivo con 32 capas, y sobre el se intercala un unico bloque transformer compartido en 6 posiciones. Ese bloque reutiliza el mismo conjunto de pesos de atencion y MLP en cada posicion, diferenciandose mediante adaptadores LoRA por posicion, y atiende sobre la concatenacion del estado oculto corriente y los embeddings originales. Esta combinacion reduce el coste de atencion frente a un transformer puro y mantiene capacidad de recuperacion de informacion lejana.

La model card de la conversion no detalla el entrenamiento del modelo base: no hay informacion sobre numero de tokens, composicion del dataset, ni sobre si se aplico RLHF o DPO. El proceso de conversion publicado si reporta validacion tecnica: el export en float coincide con el modelo de Hugging Face en modo teacher-forced durante 48 posiciones de decodificacion, con top-1 y top-5 identicos en todas las posiciones, correlacion media de logits de 1,0000 y KL medio ≈ 0. El archivo int8 se valida con una prueba de 8 preguntas que acierta 7/8 en las cuatro ejecuciones (GPU y CPU, con litert-lm 0.15.0 y 0.16.0), con el mismo fallo consistente en una comparacion de decimales (0,9 frente a 0,11).

## Capacidades

- Generacion de texto en modo conversacional (instruct) con plantilla de chat propia; desde el 21 de septiembre de 2026 acepta la forma de content-parts de LiteRT-LM 0.18.
- Razonamiento basico y aritmetica elemental: la prueba de sanidad incluye operaciones como 17 x 23, aunque el modelo falla en comparaciones de numeros decimales.
- Carga y ejecucion on-device en Android (GPU y CPU), iOS (Metal) y Linux (CPU), deleghando la totalidad de operaciones al backend disponible: 4.990 operaciones delegadas en la ruta GPU del Galaxy S26.
- Inferencia con estado recurrente propio de Mamba2, con prefill troceado (chunked prefill) validado en barridos de longitudes 12-51 en CPU y 12-31 en GPU.
- Soporte de ejecucion desde la libreria `litert-lm` (CLI `litert-lm run` y API de Engine/Conversation).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio, modo thinking ni capacidades multilingues declaradas.

## Casos de uso

- Asistente de texto en movil sin conexion: el modelo corre a 11,7 tokens/s en GPU y 12,2 tokens/s en CPU sobre un Galaxy S26, con un TTFT de 1,94 s y 2,51 s respectivamente, lo que permite respuestas conversacionales interactivas sin depender de la nube.
- Enrutado y clasificacion de texto en el dispositivo: con un archivo de 1,43 GB y prefill a 116 tokens/s en GPU, es viable procesar solicitudes cortas y decidir si requieren un modelo mayor en servidor.
- Automatizacion en Raspberry Pi 5: a 1,8 tokens/s de decodificacion y 24 tokens/s de prefill con 4 hilos, sirve para tareas por lotes que no requieren baja latencia, como resumir registros o generar respuestas a formularios.
- Prototipado de aplicaciones edge con LiteRT-LM: la coincidencia de logits con la referencia PyTorch (correlacion 1,0000 en 48 posiciones) convierte el archivo en una base fiable para desarrollar apps Android e iOS antes de escalar a modelos mayores.
- Generacion de texto en entornos aislados o con requisitos de privacidad: al ejecutarse integramente on-device, los datos del usuario no salen del dispositivo, lo que encaja en escenarios de salud, legal o industrial con datos sensibles.
- Educacion y asistencia en dispositivos de bajo coste: tareas de explicacion y respuesta a preguntas cortas, con la cautela de que el modelo puede equivocarse en comparaciones numericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento medidos son los siguientes:

| Plataforma | Runtime | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT | Fecha |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 11,7 | 116 | 1,94 s | 2026-08-24 |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 12,2 | 88 | 2,51 s | 2026-09-05 |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 1,8 | 24 | 11,10 s | 2026-09-02 |

Resultados de correccion reportados:

| Prueba | Resultado |
|---|---|
| Coincidencia de logits con PyTorch (48 posiciones) | Top-1 y top-5 identicos, correlacion 1,0000, KL ≈ 0 |
| Prueba de 8 preguntas (GPU y CPU, 0.15.0 y 0.16.0) | 7/8 en las cuatro ejecuciones; fallo consistente en "0,9 frente a 0,11" |
| Test compuesto de 8 items en iPhone 17 Pro | 8/8 en CPU; 6/8 en GPU (los dos fallos coinciden con errores de la propia referencia fp32 de HF) |
| Barrido de prefill troceado | CPU longitudes 12-51 y GPU 12-31, sin degeneracion |

## Requisitos de hardware

- VRAM/RAM: el archivo int8 ocupa 1,43 GB en disco; se necesita memoria suficiente para pesos mas activaciones, por encima de 2 GB en la practica.
- GPU recomendadas: no hay recomendaciones de GPU de escritorio en la informacion disponible; las rutas validadas son GPU integrada de movil (Galaxy S26, todos los 4.990 ops delegados) y Metal en iPhone 17 Pro y Mac.
- Cabe en hardware de consumo y en dispositivos muy limitados: moviles de gama alta y Raspberry Pi 5 estan medidos.
- Opciones de despliegue: exclusivamente LiteRT-LM (`litert-lm run`, API de Engine) en versiones 0.15 o superiores; no hay pesos GGUF ni safetensors publicados para llama.cpp, Ollama, vLLM o TGI en esta pagina.
- Latencia y throughput medidos: decodificacion de 11,7 a 12,2 tok/s y prefill de 88 a 116 tok/s en Galaxy S26; en Raspberry Pi 5, 1,8 tok/s de decodificacion y TTFT de 11,10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento edge | Licencia | formato |
|---|---|---|---|---|---|
| Zamba2-1.2B-instruct (LiteRT-LM) | 1,2B | no disponible | 11,7-12,2 tok/s (movil), 1,8 tok/s (RPi 5) | Apache 2.0 | `.litertlm` int8 |
| Zyphra/Zamba2-1.2B-instruct (original) | 1,2B | no disponible | referencia PyTorch, sin runtime movil | Apache 2.0 | pesos Hugging Face |
| Otros modelos de 1-2B con conversion LiteRT-LM | no disponible | no disponible | no disponible | no disponible | `.litertlm` |

No hay datos en la informacion proporcionada para comparar con alternativas concretas de la misma categoria en cuanto a benchmarks.

## Limitaciones y advertencias

- El fallo sistematico en la comparacion "0,9 frente a 0,11" y la mencion de que las preguntas de un test compuesto (8x7 y una rima) tambien fallan en la referencia fp32 indican debilidades concretas en razonamiento numerico.

- Riesgo de alucinacion no cuantificado: no hay evaluaciones de fidelidad ni de factibilidad en la informacion disponible.

- Restricciones operativas del runtime: litert-lm 0.18.0 reutiliza el estado recurrente de conversaciones previas en el mismo Engine (issue 3165, corregido en main el 2026-11-03 y en la release 0.20.0). La recomendacion del autor es crear un Engine nuevo por conversacion; este modelo no fue probado con el fix.

- El archivo distribuido cambio el 2026-12-29 (mismo nombre, tokenizer modificado): la version anterior (SHA-256 `95b32956…`) puede terminar una respuesta con el error `Stable text shrunk compared to released.` si aparece un emoji tras una linea en blanco. Si el archivo se descargo antes de esa fecha hay que redescargarlo; `litert-lm run --from-huggingface-repo` puede reutilizar una copia obsoleta o truncada en `~/.litert-lm/cache/huggingface/`, que debe borrarse a mano.

- Con el archivo nuevo sigue apareciendo, en uno de cinco intentos, una respuesta rematada por una fila larga de caracteres `�`.

- Las mediciones de rendimiento de la pagina corresponden a archivos anteriores del modelo, no al publicado el 2026-12-29.

- No hay declaracion de idiomas soportados; la plantilla de chat es la unica informacion sobre el formato de prompt.

- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base y del runtime LiteRT-LM, cuyos terminos no se detallan aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Zamba2-1.2B-instruct
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Release LiteRT-LM 0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Issue reportado sobre reutilizacion de estado entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit de correccion del issue: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/zamba2-1.2b-instruct-int8/CARD.md
- Revision con el archivo anterior: https://huggingface.co/litert-community/Zamba2-1.2B-instruct/tree/84edec40f56d3dca37539e9f70d4b61ba7854b65
