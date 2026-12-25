# CamThink/MiniCPM-V-4.7-1B-RKNN3

## Resumen

MiniCPM-V-4.7-1B-RKNN3 es un paquete multimodal de vision-lenguaje (VLM) pre-cuantizado por CamThink a partir del modelo base openbmb/MiniCPM-V-4.7-1B de OpenBMB. No es un modelo entrenado desde cero, sino una conversión del modelo original al formato propietario RKNN3 de Rockchip, reconstruido con la herramienta rknn3-toolkit 1.2.0 y cuantizado en w4a16 tanto para el codificador visual como para la torre de lenguaje.

Su proposito es ejecutar inferencia multimodal directamente sobre la NPU nativa /dev/rknpu3 del chip Rockchip RK3572, sin consumir memoria del coprocesador RK1828. Con un contexto de 512 tokens y una entrada de vision de 448x448 en formato NHWC UINT8 (64 tokens, dimension 1024), esta orientado a despliegues embebidos con recursos muy limitados, como el dispositivo Camthink AIBox NE3000.

Es relevante porque demuestra la viabilidad de ejecutar un VLM de aproximadamente 1.000 millones de parametros en una NPU de bajo consumo, con tiempos de carga de 5,24 s y una tasa de decodificacion de unos 20 tokens por segundo, lo que permite aplicaciones de vision y lenguaje en el borde sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (codificador visual + torre de lenguaje), formato RKNN3 |
| Parametros totales | ~1B (segun el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens (default_ctx: 512) |
| Tipos de cuantizacion | w4a16 (codificador visual y torre de lenguaje) |
| Idiomas soportados | no disponible en la model card; en las pruebas de hardware se mencionan zh y en |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (.rknn, .weight), tokenizer GGUF, embed .bin, RoPE en .safetensors |

## Arquitectura y entrenamiento

El paquete contiene dos submodelos cuantizados a w4a16: un codificador visual (vision-native-w4.rknn y vision-native-w4.weight) y una torre de lenguaje (llm-matrix8-w4.rknn y llm-matrix8-w4.weight), junto con el tokenizador en formato GGUF, los embeddings en un fichero binario y los pesos de RoPE en safetensors. La entrada visual es de 448x448x3 en NHWC UINT8, que se proyecta a 64 tokens de dimension 1024.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica innovacion destacable documentada es la propia conversion a RKNN3 con cuantizacion w4a16 para ejecucion nativa en la NPU RK3572 mediante el runtime neomind-rkllm-server (version >= v0.5.4-rknn3).

## Capacidades

- Generacion de texto y comprension de imagenes (vision-lenguaje) con entrada visual de 448x448.
- Conversacion multimodal (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte multilingue limitado: las pruebas documentadas cubren chino (zh) e ingles (en); no se especifica el conjunto completo de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento extendido.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Inspeccion visual en el borde: el modelo puede analizar imagenes de 448x448 capturadas por una camara conectada a un dispositivo RK3572 para tareas de clasificacion o descripcion, ejecutandose integramente en la NPU sin GPU.
- Asistencia en dispositivos embebidos: con un contexto de 512 tokens, es adecuado para interacciones cortas de pregunta-respuesta sobre una imagen, como lectura de etiquetas o identificacion de objetos.
- Automatizacion industrial de bajo consumo: al consumir 1029 MB de RAM de host y 0 MB de DDR del RK1828, puede integrarse en controladores de planta con memoria restringida para verificacion visual de piezas.
- Kioscos o terminales interactivos: la tasa de decodificacion de ~20 tok/s permite respuestas en tiempo real en pantallas tactiles con entrada de camara.
- Prototipado de VLM en hardware Rockchip: sirve como referencia para desarrolladores que quieran validar flujos multimodales con neomind-rkllm-server antes de escalar a modelos mayores.
- Procesamiento local con privacidad: al ejecutarse en el dispositivo, permite analizar imagenes sensibles sin enviarlas a la nube, con tiempos de TTFT de 0,368 s en texto y ~1,06 s en vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de hardware en el Camthink AIBox NE3000 (RK3572):

| Metrica | Texto (zh) | Vision (448x448, en/zh) |
|---|---|---|
| TTFT | 0,368 s | 1,061–1,063 s (tokenize_ms=780 ms) |
| Prefill | 78,8 tok/s | 363–364 tok/s |
| Decode | 20,16 tok/s | 20,14–20,25 tok/s |
| Tiempo de carga | 5,24 s | 5,24 s |
| RAM de host | 1029 MB | 1029 MB |
| DDR RK1828 | 0 MB | 0 MB |
| Temperatura | 45,3 → 51,8 °C | 45,3 → 51,8 °C |
| Errores PCIe | 0 | 0 |

## Requisitos de hardware

- VRAM/NPU: disenado para la NPU nativa /dev/rknpu3 del Rockchip RK3572 (driver RKNPU3 v1.1.3, API 1.2.0, core_mask=0x1). No requiere GPU.
- Memoria: 1029 MB de RAM de host, liberada al salir; 0 MB de DDR del coprocesador RK1828.
- GPU recomendadas: no aplica; el paquete RKNN3 no esta pensado para GPU NVIDIA/AMD.
- Consumer GPU: no es el objetivo de este formato. Para ejecutar el modelo base en GPU habria que usar la version original openbmb/MiniCPM-V-4.7-1B en otro formato.
- Opciones de despliegue: neomind-rkllm-server >= v0.5.4-rknn3 (repositorio NeoMind-Runtimes de camthink-ai). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete RKNN3.
- Latencia y throughput: TTFT de 0,368 s en texto y ~1,06 s en vision; decodificacion de ~20 tok/s; prefill de 78,8 tok/s en texto y ~364 tok/s en vision.
- Muestreo recomendado: temperature 0.1, top_p 0.95, top_k 40.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del paquete RKNN3 ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con alternativas de la misma categoria:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-RKNN3 (este) | ~1B | 512 | RKNN3 (w4a16) | no disponible | Hugging Face, 307 descargas |
| openbmb/MiniCPM-V-4.7-1B (base) | ~1B | no disponible | safetensors (segun modelo base) | no disponible | Hugging Face |
| Otros VLM ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- Contexto muy limitado: 512 tokens restringen conversaciones largas y documentos extensos; no es apto para tareas que requieran ventanas amplias.
- Entrada visual fija: 448x448x3 NHWC UINT8 con 64 tokens; imagenes de mayor resolucion deben redimensionarse, lo que puede degradar el detalle.
- Cuantizacion agresiva w4a16: reduce precision frente al modelo base y puede aumentar errores en tareas finas de OCR o razonamiento visual.
- Idiomas: solo se documentan pruebas en chino e ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia no disponible: no se especifica la licencia del paquete ni la del modelo base en la informacion proporcionada, por lo que el uso comercial debe verificarse antes de produccion.
- Dependencia de hardware: el formato RKNN3 solo funciona en NPU Rockchip RK3572 con el runtime neomind-rkllm-server; no es portable a GPU ni CPU sin reconversion.
- Riesgo de alucinacion: como cualquier VLM de ~1B cuantizado, puede generar descripciones incorrectas de imagenes; se recomienda validacion humana en aplicaciones criticas.
- Estabilidad termica: las pruebas muestran 45,3 → 51,8 °C; en cargas sostenidas conviene monitorizar la temperatura del dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/CamThink/MiniCPM-V-4.7-1B-RKNN3
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Runtime NeoMind: https://github.com/camthink-ai/NeoMind-Runtimes
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
