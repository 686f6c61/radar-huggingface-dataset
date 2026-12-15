# haotiansun014/flowar-i2sb-checkpoints

## Resumen

FlowAR + I2SB hybrid es una colección de checkpoints de entrenamiento publicada por el usuario haotiansun014 en Hugging Face, correspondiente a la rama `flowar-variant` del proyecto forward-free-duffiser. Se trata de un generador de imágenes condicional por clase entrenado sobre ImageNet-256 con latentes KL-16 de un VAE, que combina dos mecanismos: un backbone autorregresivo por escalas (FlowAR) que aplica flow matching en las escalas gruesas, y un refinador basado en puente de Schrödinger (I2SB) que desemborrona la escala previa rejillada para producir las escalas finas.

El modelo se organiza en cinco escalas (1/2/4/8/16) y emplea una arquitectura autorregresiva scale-wise, una variante poco común frente a los difusores latentes convencionales. El repositorio ocupa 23,4 GB e incluye únicamente el checkpoint `ff_s_hybrid/ema-ep188.pt` (213,7 M de parámetros, época 188 de 400); los dos checkpoints de mayor tamaño (`ff_l_hybrid` con 591,4 M y `ff_l_baseline` con 586,9 M) no se subieron por límites de almacenamiento.

Es relevante ahora porque documenta un enfoque híbrido flow matching + Schrödinger bridge aplicado a generación de imágenes por escalas, con receta de entrenamiento reproducible, aunque sus propios autores advierten de que son checkpoints intermedios y no resultados finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autorregresiva scale-wise (FlowAR) + refinador I2SB (puente de Schrödinger) en escalas finas; VAE KL-16 latente |
| Parametros totales | 213,7 M (`ff_s_hybrid`); 591,4 M (`ff_l_hybrid`, no subido); 586,9 M (`ff_l_baseline`, no subido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch fp32/bf16 de entrenamiento) |
| Idiomas soportados | no disponible (generación de imágenes condicional por clase) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` / `.pth` (`torch.save` dict con `model`, `model_ema`, `optimizer`, `scaler`, `epoch`, `args`) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone FlowAR autorregresivo por escalas con cabezas híbridas I2SB. Las escalas gruesas se generan mediante flow matching, mientras que las escalas finas se producen con un refinador de puente de Schrödinger que desemborrona la escala anterior tras rejillarla. El espacio latente procede de un VAE KL-16 y las escalas empleadas son 1/2/4/8/16, con condicionamiento por clase sobre ImageNet-256. Las variantes `ff_s_hybrid` y `ff_l_hybrid` usan cabezas híbridas con configuraciones d2/w1024 y d6/w1024 respectivamente; la línea base `ff_l_baseline` (d12/w1024) emplea únicamente flow matching.

La receta de entrenamiento es idéntica en las tres ejecuciones: batch efectivo de 2048 (batch por GPU × acumulación de gradiente × 4 GPU), learning rate base de 5e-5 escalado hasta un pico de 4e-4, warmup de 100 épocas seguido de decaimiento coseno sobre 400 épocas, autocast en bf16, weight decay de 0,02 con las cabezas del generador exentas y EMA de 0,9999. No se documenta el número total de tokens ni la composición del dataset más allá de ImageNet-256, ni si hubo etapas de RLHF o DPO (no aplicables a un generador de imágenes condicional por clase).

## Capacidades

- Generación de imágenes condicional por clase sobre ImageNet-256 (256×256) en espacio latente KL-16.
- Generación jerárquica por escalas (1/2/4/8/16) con flow matching en escalas gruesas y refinado I2SB en escalas finas.
- Muestreo con classifier-free guidance (cfg recomendado entre 2,4 y 3,0; nunca 1,0).
- Control del número de pasos de muestreo: el refinador I2SB mejora con más pasos (≥100 recomendado, `--num_step 100`), mientras que el flow matching satura en torno a 25 pasos.
- Evaluación mediante pesos EMA (los checkpoints `ema-epN.pt` contienen solo `model_ema`, `epoch` y `args`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modalidades de texto, audio o vídeo.

## Casos de uso

- Investigación en generación de imágenes por escalas: el checkpoint permite reproducir y analizar el comportamiento de un híbrido flow matching + Schrödinger bridge frente a una línea base puramente de flow matching, comparando calidad de muestreo a distintos números de pasos.
- Estudio de refinadores I2SB en espacio latente: útil para experimentos sobre desemborronado de escalas rejilladas y su efecto en la fidelidad de la imagen final, con control explícito del número de pasos (`--num_step`).
- Benchmarking de muestreo con classifier-free guidance: permite barrer valores de cfg (2,4–3,0) y medir su impacto en FID u otras métricas sobre ImageNet-256, dado que el autor advierte de que el cfg importa mucho.
- Reproducción de recetas de entrenamiento a escala media: la receta documentada (batch 2048, lr 5e-5→4e-4, warmup 100 épocas, EMA 0,9999) sirve como referencia para entrenar variantes propias en 4 GPU.
- Punto de partida para fine-tuning o continuación de entrenamiento: al incluir `optimizer`, `scaler`, `epoch` y `args` en los checkpoints completos, se puede reanudar el entrenamiento desde la época 188.
- Docencia y divulgación técnica: ejemplo concreto de arquitectura autorregresiva por escalas combinada con puentes de Schrödinger, con código y pesos disponibles para inspección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que son checkpoints intermedios de entrenamiento y no resultados finales, y no incluye métricas como FID, IS o precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para el checkpoint `ff_s_hybrid` (213,7 M de parámetros) en bf16, el peso ocupa aproximadamente 0,4 GB, por lo que la VRAM vendrá dominada por activaciones del VAE KL-16, el muestreo en 5 escalas y el número de pasos (≥100 recomendado). No se proporcionan cifras medidas.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4 GPU (modelo no especificado), batch efectivo 2048 y autocast bf16.
- Cabe en GPU de consumo: previsiblemente sí para el checkpoint pequeño de 213,7 M en bf16, aunque no hay confirmación del autor ni cifras de VRAM.
- Opciones de despliegue: carga mediante PyTorch (`torch.load(..., weights_only=False)`, necesario porque `args` es un `Namespace` serializado con pickle). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un generador de imágenes).
- Latencia y throughput estimados: no disponible. El coste de muestreo crece con `--num_step` (≥100 recomendado para el refinador I2SB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowAR + I2SB hybrid (`ff_s_hybrid`) | 213,7 M | ImageNet-256, escalas 1/2/4/8/16 | Autorregresivo scale-wise + Schrödinger bridge | no disponible | Checkpoint intermedio en HF |
| FlowAR-L baseline (`ff_l_baseline`) | 586,9 M | ImageNet-256 | Flow matching puro | no disponible | No subido (límite de almacenamiento) |
| FlowAR-L hybrid (`ff_l_hybrid`) | 591,4 M | ImageNet-256 | FlowAR + I2SB híbrido | no disponible | No subido (límite de almacenamiento) |

No se dispone de información sobre modelos externos comparables (por ejemplo, difusores latentes estándar sobre ImageNet-256) en la documentación proporcionada, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Son checkpoints intermedios de entrenamiento (época 188 de 400 en `ff_s_hybrid`), no modelos finales; la calidad de generación no está validada.
- Los dos checkpoints de mayor tamaño (`ff_l_hybrid` y `ff_l_baseline`) no están disponibles por límites de almacenamiento, lo que impide comparar las variantes grandes.
- Licencia no especificada: no hay autorización explícita para uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- El muestreo requiere configuración cuidadosa: cfg entre 2,4 y 3,0 (nunca 1,0) y ≥100 pasos para el refinador I2SB; usar valores menores degrada la calidad.
- Debe evaluarse siempre con los pesos EMA, no con los pesos del modelo en entrenamiento.
- La carga requiere `torch.load(..., weights_only=False)` por el `Namespace` serializado en `args`, lo que implica ejecutar código pickleado de confianza.
- Condicionamiento únicamente por clase sobre ImageNet-256; no hay soporte de prompts de texto, edición de imágenes ni otras modalidades.
- No hay información sobre sesgos del dataset, riesgo de alucinación visual ni evaluación de fidelidad más allá de lo indicado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/haotiansun014/flowar-i2sb-checkpoints
- Proyecto de referencia citado en la model card: rama `flowar-variant` de forward-free-duffiser (no se proporciona URL)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
