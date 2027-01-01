# Dcode-AI/SAMBA-2s

## Resumen

SAMBA-2s es un modelo de extracción de características para señales EEG desarrollado por Dcode-AI, diseñado como base para tareas de interfaz cerebro-computadora (BCI). Se entrenó de forma auto-supervisada sobre ventanas de EEG de 2 segundos procedentes de múltiples conjuntos de datos (Emotiv Alpha, Attention, Crowdsource, DriverDistraction y STEW, HBN resting state, Muse sleep onset y DICE eyes closed), cubriendo configuraciones de 4, 14, 19 y 129 canales a 128 Hz. El modelo produce representaciones de 128 dimensiones por ventana temporal, con un encoder capaz de generalizar a otras longitudes de ventana y montajes de electrodos.

La arquitectura combina capas Mamba con un módulo de embedding espacial guiado por coordenadas de electrodos, lo que permite al modelo aprender pesos espaciales a partir de la posición física de los canales en lugar de depender únicamente del orden de los mismos. El modelo cuenta con aproximadamente 1,07 millones de parámetros totales, lo que lo sitúa en la categoría de modelos ligeros para investigación en neurociencia computacional. Su relevancia radica en ofrecer una alternativa open source y de bajo coste computacional a los modelos fundacionales de EEG de mayor tamaño, facilitando su uso en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba (state space model) con embedding espacial guiado por coordenadas de electrodos |
| Parámetros totales | 1.065.172 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventanas de entrada de 2 segundos a 128 Hz (256 muestras), con soporte para otras longitudes |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de señales, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMBA-2s emplea una arquitectura basada en Mamba (modelo de espacio de estados selectivo) combinada con un mecanismo de embedding espacial que utiliza las coordenadas 3D de los electrodos para aprender cómo combinar los canales EEG. A diferencia de los transformadores con atención cuadrática, Mamba ofrece complejidad lineal respecto a la longitud de la secuencia, lo cual es adecuado para señales de EEG de alta frecuencia de muestreo y múltiples canales.

El preentrenamiento fue auto-supervisado sobre ventanas de 2 segundos a 128 Hz con 256 muestras por ventana, utilizando configuraciones de 4, 14, 19 y 129 canales. Los datos provienen de los conjuntos Emotiv (Alpha, Attention, Crowdsource, DriverDistraction y STEW), HBN resting state, Muse sleep onset y DICE eyes closed. El modelo produce características de forma `[batch, floor(samples/8), 128]`, lo que indica un factor de reducción temporal de 8. No se ha especificado en la información disponible si se emplearon técnicas de RLHF, DPO u otras estrategias de ajuste fino.

## Capacidades

- Extracción de características de señales EEG mediante el método `encode(signals, positions)`.
- Generación de representaciones pooled (media sobre la dimensión temporal) para linear probing.
- Soporte para diferentes longitudes de ventana y configuraciones de electrodos (4, 14, 19 y 129 canales).
- Integración de coordenadas espaciales de electrodos (`positions` en 3D) para aprendizaje de pesos espaciales.
- Reconstrucción de EEG en las coordenadas de electrodos de entrada (según la model card).
- Aplicable a tareas como detección de estado de ojos abiertos/cerrados, distracción al volante y motor imagery.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- **Clasificación de estados mentales (eyes open vs. eyes closed)**: el modelo extrae características de ventanas EEG de 2 segundos que pueden alimentar un clasificador lineal para distinguir estados de atención, útil en estudios de neurociencia cognitiva.
- **Detección de distracción al conductor**: mediante el preentrenamiento sobre el conjunto DriverDistraction, las características extraídas pueden emplearse en sistemas de monitorización de fatiga o distracción en vehículos.
- **Interfaces cerebro-computadora para motor imagery**: las representaciones aprendidas sirven como base para decodificar intenciones motoras en sistemas BCI de rehabilitación.
- **Análisis de sueño**: las características derivadas de datos Muse sleep onset pueden integrarse en pipelines de detección de fases de sueño o eventos de inicio de sueño.
- **Investigación con datasets de bajo número de canales**: su soporte para 4 canales lo hace adecuado para dispositivos portátiles Emotiv o Muse en estudios con poblaciones grandes.
- **Aprendizaje por transferencia (linear probing)**: investigadores pueden congelar el encoder y entrenar clasificadores ligeros sobre características pooled para nuevas tareas con pocos datos etiquetados.
- **Generación de embeddings para búsqueda o clustering de segmentos EEG**: los vectores de 128 dimensiones permiten agrupar ensayos o segmentos por similitud en pipelines de análisis exploratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo tiene aproximadamente 1,07 millones de parámetros (unos 4,3 MB en fp32 y unos 2,1 MB en fp16); la VRAM necesaria está dominada por las activaciones de las ventanas de entrada. Con lotes pequeños cabe holgadamente en cualquier GPU.
- **GPU recomendadas**: cualquier GPU con soporte CUDA es suficiente; el modelo está pensado para ejecutarse en CUDA (`pip install -e '.[mamba,hub]'`). GPU de gama alta como A100 o H100 no son necesarias.
- **Cabe en GPU de consumo**: sí, en cualquier RTX (incluso modelos con 4 GB o menos), así como en GPUs integradas compatibles con CUDA.
- **Opciones de despliegue**: el paquete `samba_eeg` (librería `SambaModel`) sobre PyTorch con el extra `mamba` de Mamba. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible en la información de la model card, por lo que no puede confirmarse si se permite el uso comercial.
- No se especifican sesgos conocidos ni riesgos de alucinación; el modelo no genera texto, por lo que los riesgos de alucinación en sentido estricto no aplican, pero sí pueden existir sesgos derivados de los datasets de preentrenamiento.
- El modelo está diseñado para EEG a 128 Hz; el uso con otras frecuencias de muestreo requeriría remuestreo.
- La entrada debe respetar el orden de canales y el sistema de coordenadas de los electrodos del montaje; un desajuste puede degradar las representaciones.
- El modelo no es un modelo de lenguaje ni soporta tareas de texto, traducción o razonamiento simbólico.
- Al tratarse de un modelo auto-supervisado para extracción de características, su rendimiento en tareas concretas depende de la calidad de la sonda (linear probing) o del clasificador aguas abajo.
- La ventana de preentrenamiento es de 2 segundos; aunque el encoder admite otras longitudes, el comportamiento fuera de ese rango puede no estar validado.

## Enlaces

- Hugging Face: https://huggingface.co/Dcode-AI/SAMBA-2s
- Página del proyecto: https://samba.dcode.ai/
- Código: https://github.com/Jiazhen-Hong/SAMBA
- Paper: https://arxiv.org/abs/2511.18571
- SAMBA-100s: https://huggingface.co/Dcode-AI/SAMBA-100s
- Descarga de configuración: https://huggingface.co/Dcode-AI/SAMBA-2s/resolve/main/config.json?download=true
- Descarga de pesos: https://huggingface.co/Dcode-AI/SAMBA-2s/resolve/main/model.safetensors?download=true
