# Jotapemj/bs-roformer-trombone

## Resumen

BS-RoFormer Trombone (viperx) v1 es un modelo de separación de fuentes musicales (music source separation) especializado en la extracción de una única pista: el trombón. Lo desarrolla el usuario Jotapemj y se publica bajo licencia MIT. El modelo toma una mezcla musical completa en estéreo a 44,1 kHz y devuelve la estimación del trombón; la pista restante (`other`) se obtiene por resta de la estimación sobre la mezcla original.

Técnicamente se apoya en la arquitectura BS-RoFormer (Band-Split RoPE Transformer, Lu et al., 2023), con dimensión 512 y profundidad 12. El modelo no se entrena desde cero: parte de los pesos del modelo vocal de viperx (BS-RoFormer, época 317, SDR 12,97) distribuido a través de Ultimate Vocal Remover, reinicializa la cabeza estimadora de máscaras y afina toda la red para la tarea del trombón.

Su relevancia es acotada pero clara: cubre un caso de nicho dentro de la separación de fuentes (instrumentos de viento-metal concretos) que las herramientas generalistas de separación por stems no suelen resolver. Está pensado para arreglos tipo salsa y fanfarria con secciones de trombón prominentes, y su evaluación reporta un SDR de 9,44 dB sobre 11 canciones reservadas, una cifra indicativa dado que las referencias no son multitracks de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoPE Transformer), dim 512, profundidad 12 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | export fp16 (state dict); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (state dict fp16, 305 MB) + `.yaml` de configuración en formato Music-Source-Separation-Training |
| Frecuencia de muestreo | 44,1 kHz, estéreo |
| Tarea | separación de fuente única (trombón) con resto por resta |
| Tamaño del repo | 0,3 GB |
| Pipeline declarado | audio-to-audio |

## Arquitectura y entrenamiento

El modelo emplea BS-RoFormer, un transformer con band-split y codificación posicional rotatoria (RoPE) diseñado específicamente para separación de fuentes musicales. La red opera sobre representaciones espectrales divididas en bandas de frecuencia y estima una máscara que, aplicada a la mezcla, aísla la fuente objetivo. En este caso la dimensión es 512 y la profundidad 12 capas, con entrada estéreo a 44,1 kHz.

El entrenamiento es un fine-tuning sobre los pesos del modelo vocal de viperx (época 317, SDR 12,97). La cabeza estimadora de máscaras se reinicializa y se ajusta toda la red para el trombón sobre un conjunto curado de aproximadamente 170 canciones con secciones de trombón. El dataset de entrenamiento no se distribuye. El export a fp16 presenta una diferencia respecto a fp32 superior a 60 dB de SDR, lo que en la práctica lo hace equivalente al modelo en precisión completa. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de separación de audio.

## Capacidades

- Separación de la pista de trombón a partir de una mezcla musical completa en estéreo.
- Obtención de la pista `other` por resta de la estimación de trombón sobre la mezcla.
- Procesamiento a 44,1 kHz, lo que preserva contenido de alta frecuencia relevante para metales.
- Export en fp16 con degradación despreciable (más de 60 dB de SDR respecto a fp32).
- Integración con la librería Music-Source-Separation-Training mediante script de inferencia y configuración YAML.
- Carga como modelo personalizado MDXC/RoFormer en python-audio-separator (el nombre de fichero debe contener `roformer`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente audio-a-audio.

## Casos de uso

- Remezcla y producción musical: aislar el trombón de una grabación de salsa o fanfarria para reequilibrar niveles, aplicar procesado independiente o sustituir la interpretación en una nueva mezcla.
- Creación de samples y librerías: extraer pasajes de trombón limpios de discos existentes para construir bancos de samples o bases para producción de hip-hop y música latina.
- Educación musical: generar pistas de acompañamiento sin trombón (usando `other`) para que estudiantes practiquen sobre la mezcla original, o aislar el trombón como referencia de estudio.
- Análisis musicológico: estudiar la línea de trombón de forma aislada en arreglos de metales, facilitando transcripción y análisis armónico o de articulación.
- Karaoke instrumental de repertorio latino: producir versiones sin trombón de temas de salsa y bolero, un nicho mal cubierto por separadores genéricos de 4 stems.
- Postproducción de directos y grabaciones de bandas: limpiar o reforzar la sección de trombón en grabaciones de street bands y bandas de música, aunque con las limitaciones de extracción en trombones enterrados que señala el autor.
- Dataset augmentation para investigación en separación de fuentes: usar el modelo como generador de pares mezcla/fuente para experimentos con instrumentos de viento-metal.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| SDR (trombón) | 9,44 dB | Sobre 11 canciones reservadas; referencias no son multitracks de estudio, cifra indicativa |
| SDR del modelo base (vocal viperx) | 12,97 dB | Época 317, punto de partida del fine-tuning |
| Diferencia fp16 vs fp32 | más de 60 dB SDR | Export fp16 prácticamente equivalente a fp32 |

No se han publicado resultados comparativos con otros modelos de separación de trombón en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del state dict fp16 (305 MB) y la arquitectura (dim 512, 12 capas), la inferencia cabe holgadamente en GPUs de consumo, previsiblemente por debajo de 4 GB en fp16, aunque el dato exacto no está documentado.
- GPU recomendadas: cualquier GPU con soporte CUDA de gama media o superior; una RTX 3060 o RTX 4090 son suficientes. Para procesamiento por lotes a gran escala, A100 o H100 aportan margen de throughput.
- Cabe en GPU de consumo: sí, con alta probabilidad en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: script `inference.py` de Music-Source-Separation-Training; python-audio-separator como modelo personalizado MDXC/RoFormer. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Fuente objetivo | Contexto / muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-RoFormer Trombone (viperx) v1 | BS-RoFormer, dim 512, depth 12 | Trombón (fuente única) | 44,1 kHz estéreo | MIT | Hugging Face (Jotapemj) |
| viperx BS-RoFormer vocal | BS-RoFormer | Voz | 44,1 kHz | MIT | Ultimate Vocal Remover |
| Separadores genéricos de 4 stems (p. ej. Demucs, BS-RoFormer multi-stem) | Varias | Batería, bajo, voz, otros | 44,1 kHz | MIT / otras | Amplia |

La comparación directa con separadores multi-stem no es equivalente: este modelo resuelve una fuente que los separadores de 4 stems agrupan en `other`. No se dispone de datos de benchmarks comparativos con otros modelos específicos de trombón.

## Limitaciones y advertencias

- Rendimiento óptimo solo en arreglos tipo salsa y fanfarria con secciones de trombón prominentes; en otros géneros la calidad cae.
- Fuga de saxofón y trompeta hacia la pista de trombón, especialmente en secciones densas de metales o en trompetas estilo mariachi.
- Subextracción de trombones enterrados o lejanos (bandas de calle): el modelo tiende a infrapredecir la fuente.
- El SDR reportado (9,44 dB) se calcula sobre referencias que no son multitracks de estudio, por lo que no es directamente comparable con cifras de benchmarks estándar.
- Dataset de entrenamiento pequeño (unas 170 canciones) y no distribuido, lo que limita la reproducibilidad y puede favorecer sobreajuste al dominio.
- No hay información sobre sesgos más allá de los sesgos de género musical derivados del dataset.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia de los pesos base de viperx distribuidos vía Ultimate Vocal Remover (MIT según la model card) y los derechos sobre las grabaciones procesadas.
- No es un modelo de texto: no soporta tool calling, agentes ni razonamiento; cualquier uso fuera de audio-a-audio no aplica.
- La carga en python-audio-separator requiere que el nombre de fichero contenga `roformer`; no está en la lista integrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jotapemj/bs-roformer-trombone
- Código de entrenamiento e inferencia (Music-Source-Separation-Training): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Paper de BS-RoFormer: Lu et al., "Music Source Separation with Band-Split RoPE Transformer", 2023
- Pesos base viperx BS-RoFormer (vía Ultimate Vocal Remover): no disponible como enlace directo en la información proporcionada
