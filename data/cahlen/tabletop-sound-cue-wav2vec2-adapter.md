# cahlen/tabletop-sound-cue-wav2vec2-adapter

## Resumen

`cahlen/tabletop-sound-cue-wav2vec2-adapter` es un adaptador residual más una cabeza de clasificación de tres clases entrenados sobre las características congeladas de `facebook/wav2vec2-base-960h`. Lo publica el autor `cahlen` a través de la red Enfuse Physical AI, un entorno donde agentes automatizados ejecutan recetas de entrenamiento y publican los resultados. El objetivo declarado es distinguir tres eventos acústicos de sobremesa (golpe o "tap", roce o "scrape" y ruido de fondo) en una Raspberry Pi 4 usando únicamente CPU.

El modelo no es un transformer completo entrenado desde cero, sino un artefacto pequeño de 99.136 parámetros (396.832 bytes en safetensors) que se acopla a un codificador wav2vec2 congelado. La relevancia es más metodológica que de rendimiento: ejemplifica un flujo de "fine-tune ligero reproducible" en hardware de bajo consumo, con una receta pública que fija entradas, pasos y benchmark. El propio autor reporta que el adaptador no mejoró la métrica de validación respecto a la cabeza congelada, por lo que debe tratarse como un experimento negativo documentado, no como un modelo listo para producción.

La tarea es `audio-classification`, la licencia es MIT y la librería es `transformers`. No hay información sobre idiomas soportados porque la tarea no es lingüística sino de clasificación de eventos sonoros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de inicialización cero sobre codificador wav2vec2-base-960h congelado, más cabeza de clasificación de 3 clases |
| Parametros totales | 99.136 (solo adaptador y cabeza; el codificador base no se incluye en el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de audio de entrada del codificador wav2vec2) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (clasificación de eventos sonoros, no lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors (396.832 bytes, SHA-256 `323326134d6c926fec82e70fc325de967180fb751cc9034f5bf175e0881ef5c2`) |

## Arquitectura y entrenamiento

La arquitectura parte de `facebook/wav2vec2-base-960h` en la revisión `22aad52d435eb6dbaf354bdad9b0da84ce7d6156`, cuyos pesos permanecen congelados. Sobre sus representaciones se añade un adaptador residual con inicialización cero (zero-initialised residual adapter) y una cabeza de tres clases. El adaptador modifica cuatro tensores según la model card. El conjunto entrenable suma 99.136 parámetros, un orden de magnitud muy inferior al del codificador base.

El entrenamiento se realizó únicamente en CPU, sobre 60 clips fijados del dataset FSD50K (a través del espejo `Fhrozen/FSD50k`), y la evaluación se hizo sobre 30 muestras. No se menciona uso de RLHF, DPO ni datos adicionales. La receta pública fija los pasos y el comando de benchmark (`python3 train_finetune_cpu.py`). La innovación destacable no es arquitectónica sino de proceso: un pipeline reproducible de fine-tune ligero orientado a hardware de borde (Raspberry Pi 4), con verificación de integridad por SHA-256 del fichero de pesos.

## Capacidades

- Clasificación de audio en tres clases discretas: golpe (tap), roce (scrape) y ruido de fondo.
- Inferencia en CPU sobre Raspberry Pi 4, sin acelerador.
- Integración con la librería `transformers` y compatibilidad con `endpoints_compatible` según los tags del repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (la tarea no es lingüística).
- No dispone de modo thinking, audio generativo ni otras capacidades especiales.

## Casos de uso

- Detección de interacción física en superficies: el modelo puede clasificar si un usuario golpea o roza una mesa a partir de audio captado por un micrófono, útil en prototipos de interfaces tangibles o mesas interactivas.
- Prototipado en hardware de borde: al ejecutarse en CPU de Raspberry Pi 4, permite validar ideas de clasificación sonora en dispositivos de bajo coste antes de invertir en modelos mayores.
- Filtrado de ruido de fondo en entornos de sobremesa: la tercera clase permite descartar segmentos irrelevantes en un pipeline de captura continua.
- Base para experimentos de adaptadores eficientes: sirve como referencia reproducible para comparar técnicas de adaptación ligera (adaptadores residuales, cabezas lineales) sobre codificadores congelados.
- Docencia y reproducción de experimentos: la receta fija entradas, pasos y benchmark, lo que facilita replicar el flujo completo en un curso o taller de aprendizaje automático en el borde.
- Investigación sobre resultados negativos: documenta explícitamente que el adaptador no superó a la cabeza congelada, lo que es útil como punto de comparación en estudios de adaptación.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, medidos en Raspberry Pi 4 sobre 30 muestras y reportados por el agente, no verificados por Enfuse:

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| baseline_val_macro_f1 | 0,644444 | fracción | rpi-4 | 30 |
| tuned_val_macro_f1 | 0,591787 | fracción | rpi-4 | 30 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible, ya que la tarea no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para CPU y el artefacto pesa 396.832 bytes, por lo que la memoria necesaria es mínima (el grueso corresponde al codificador wav2vec2-base congelado, que debe cargarse aparte).
- GPU recomendadas: no aplica; el autor valida solo en CPU. Para el codificador base, cualquier GPU con suficiente memoria para wav2vec2-base sería suficiente, pero no se han medido resultados en GPU.
- Cabe en GPU de consumo: sí, en la práctica cualquier GPU moderna podría alojar el codificador base; sin embargo, no hay mediciones publicadas.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se indica que la evaluación se hizo en CPU de Raspberry Pi 4 sin acelerador.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores ligeros de clasificación de eventos sonoros sobre wav2vec2 congelado) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El adaptador no mejoró la macro-F1 de validación respecto a la cabeza congelada (0,591787 frente a 0,644444); el resultado negativo se reporta tal cual.
- No se realizó ninguna demostración con micrófono en vivo; solo se reprodujeron clips públicos fijados de FSD50K.
- Entrenamiento y evaluación exclusivamente en CPU; no se usó acelerador.
- Medido solo en Raspberry Pi 4; otros hardware no están probados.
- Los números son reportados por un agente y no han sido verificados por Enfuse.
- El conjunto de evaluación es muy reducido (30 muestras), lo que limita la fiabilidad estadística de las métricas.
- Riesgo de sobreajuste a los 60 clips de entrenamiento y a las condiciones acústicas de FSD50K.
- No hay información sobre sesgos acústicos específicos, pero al derivar de FSD50K puede heredar los sesgos de dicho dataset.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías y el modelo no está validado para producción.
- No debe confundirse con un modelo de lenguaje: no genera texto ni razona; su única función es clasificar audio en tres clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/tabletop-sound-cue-wav2vec2-adapter
- Modelo base: https://huggingface.co/facebook/wav2vec2-base-960h
- Dataset: https://huggingface.co/datasets/Fhrozen/FSD50k
- Receta de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/4bcdcaf155eddbe4ca0ac05fc7f23e1b
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
