# Jotapemj/bs-roformer-strings

## Resumen
BS-RoFormer Strings (viperx) v1 es un modelo de separación de fuentes musicales de un solo stem, desarrollado por el usuario Jotapemj, que extrae instrumentos de cuerda frotada (violín, viola, violonchelo, contrabajo y secciones de cuerda) de una mezcla musical completa. La señal restante se obtiene restando la estimación de cuerdas a la mezcla original. El modelo se publica en Hugging Face bajo la librería `music-source-separation-training` y el pipeline `audio-to-audio`.

La arquitectura es BS-RoFormer (Band-Split RoPE Transformer) con dimensión 512, profundidad 12 y audio estéreo a 44,1 kHz. Se inicializó a partir del modelo vocal BS-RoFormer de viperx (epoch 317, SDR 12,97) y se ajustó finamente para cuerdas frotadas tras reinicializar la cabeza estimadora de máscaras. El repositorio ocupa 0,3 GB e incluye pesos en fp16 (305 MB) y la configuración en formato Music-Source-Separation-Training.

Su relevancia radica en cubrir un caso poco habitual en separación musical: la extracción de cuerdas frotadas reales frente a guitarras u otros instrumentos de cuerda pulsada, con una licencia MIT permisiva y un flujo de inferencia reproducible mediante código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoPE Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; frecuencia de muestreo 44,1 kHz estéreo) |
| Tipos de cuantizacion | fp16 (exportación oficial); fp32 como referencia |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (state dict fp16, 305 MB) + YAML de configuración |

## Arquitectura y entrenamiento
BS-RoFormer es un transformer con partición de bandas (band-split) y codificación posicional rotatoria (RoPE) diseñado específicamente para separación de fuentes musicales. El modelo tiene dimensión 512 y 12 capas, y procesa audio estéreo a 44,1 kHz. La cabeza estimadora de máscaras se reinicializó y toda la red se ajustó finamente para la tarea de cuerdas frotadas, partiendo de los pesos del modelo vocal BS-RoFormer de viperx (epoch 317, SDR 12,97).

El ajuste fino se realizó sobre aproximadamente 210 pistas: un conjunto curado de canciones con secciones de cuerda (bolero, ranchera, salsa, baladas pop, soul, clásica y otros géneros) más grabaciones multitrack de EnsembleSet y URMP. Los datos de entrenamiento no se distribuyen. La exportación a fp16 difiere de fp32 en más de 55 dB de SDR, por lo que la pérdida de precisión es despreciable. La configuración usa `num_overlap: 4`; para máxima calidad se recomienda subirlo a 8 y activar test-time augmentation cuando la velocidad no sea crítica.

## Capacidades
- Separación de un solo stem: extrae cuerdas frotadas (violín, viola, violonchelo, contrabajo y secciones de cuerda) de una mezcla musical completa.
- Obtención del residuo (`other`) por resta de la estimación de cuerdas a la mezcla original.
- Procesamiento de audio estéreo a 44,1 kHz.
- Inferencia mediante Music-Source-Separation-Training (`inference.py`) y carga como modelo personalizado en python-audio-separator (el nombre del archivo debe contener `roformer`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo puramente de audio.
- No es un modelo de visión, voz ni generación de texto.

## Casos de uso
- Remezcla y producción musical: aislar la sección de cuerdas de una grabación para reequilibrar niveles, aplicar procesado específico o crear versiones instrumentales con cuerdas reforzadas.
- Creación de karaokes y versiones alternativas: obtener el stem de cuerdas permite construir mezclas sin cuerdas o con cuerdas realzadas en baladas pop, boleros y rancheras.
- Archivado y restauración de grabaciones: separar cuerdas de grabaciones históricas con secciones de cuerda para su conservación o estudio musicológico.
- Análisis musicológico y educativos: estudiar la disposición de secciones de cuerda en arreglos de salsa, ranchera o clásica extrayendo el stem para su transcripción o análisis.
- Dataset de entrenamiento para otros modelos: generar pares (mezcla, cuerdas) que sirvan como datos etiquetados para entrenar o evaluar separadores adicionales.
- Integración en pipelines de postproducción: usar el modelo como paso previo en cadenas automatizadas de audio-to-audio con Music-Source-Separation-Training o python-audio-separator.
- Investigación en separación de fuentes: punto de partida para fine-tuning sobre otros instrumentos o géneros, dado que la configuración y el checkpoint son abiertos (MIT).

## Benchmarks y rendimiento
El autor reporta SDR de 9,21 dB sobre 10 pistas retenidas (8 canciones y 2 piezas multitrack). El propio autor advierte que la mayoría de las referencias no son multitracks de estudio, por lo que la cifra es solo indicativa.

| Metrica | Valor | Notas |
|---|---|---|
| SDR (10 pistas retenidas) | 9,21 dB | 8 canciones + 2 piezas multitrack; referencias no siempre de estudio |
| Diferencia fp16 vs fp32 | > 55 dB SDR | Pérdida despreciable por cuantización |
| Modelo base (vocal viperx) | SDR 12,97 (ep 317) | Punto de partida del fine-tuning |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas contra otros separadores de cuerdas) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint fp16 pesa 305 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, con margen amplio (checkpoint de 305 MB en fp16).
- Opciones de despliegue: Music-Source-Separation-Training (`inference.py` con `--model_type bs_roformer`), python-audio-separator como modelo personalizado (el nombre del archivo debe contener `roformer`).
- Latencia y throughput: no disponibles. La configuración usa `num_overlap: 4`; subirlo a 8 y activar test-time augmentation mejora la calidad a costa de velocidad.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la información proporcionada frente a otros separadores de cuerdas. Como referencia estructural, el modelo deriva del BS-RoFormer vocal de viperx (SDR 12,97 en voces), pero no se han publicado métricas comparables para la tarea de cuerdas frotadas.

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| BS-RoFormer Strings (viperx) v1 | Cuerdas frotadas | BS-RoFormer, dim 512, depth 12 | MIT | Hugging Face (Jotapemj) |
| BS-RoFormer vocal (viperx) | Voz | BS-RoFormer | MIT | Ultimate Vocal Remover |
| Otros separadores de cuerdas | Cuerdas | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo cuerdas frotadas: las cuerdas pulsadas (guitarra, arpa) permanecen en `other`; el pizzicato se extrae de forma inconsistente.
- Las cuerdas sintéticas y los pads de cuerda no son objetivo y pueden extraerse parcialmente.
- Las trompetas pueden filtrarse al stem de cuerdas en pasajes cortos, especialmente en arreglos de mariachi.
- Las cuerdas suaves bajo una mezcla densa tienden a extraerse de menos.
- Las notas sostenidas largas pueden mostrar una ligera fluctuación de volumen.
- El SDR reportado (9,21 dB) es indicativo: la mayoría de las referencias de evaluación no son multitracks de estudio.
- Los datos de entrenamiento no se distribuyen, lo que limita la reproducibilidad completa del fine-tuning.
- Riesgo de alucinación no aplica en el sentido habitual (es un modelo de audio), pero sí existe riesgo de artefactos o fugas de otros instrumentos en el stem extraído.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datos multitrack de origen (EnsembleSet, URMP) si se redistribuyen derivados.

## Enlaces
- Hugging Face: https://huggingface.co/Jotapemj/bs-roformer-strings
- Music-Source-Separation-Training (código de entrenamiento e inferencia): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Paper BS-RoFormer (Lu et al., 2023): "Music Source Separation with Band-Split RoPE Transformer"
- EnsembleSet (Sarkar et al., 2022): dataset multitrack citado por el autor
- URMP (Li et al., 2018): dataset multitrack citado por el autor
- Ultimate Vocal Remover (distribución de los pesos base viperx): no se proporciona URL en la información disponible
