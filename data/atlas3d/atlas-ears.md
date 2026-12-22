# Atlas3D/atlas-ears

## Resumen

Atlas3D Atlas Ears es un modelo de reconocimiento automático del habla (ASR) de 45 millones de parámetros desarrollado por Atlas3D, construido sobre una arquitectura RoPE Conformer y publicado bajo licencia Apache-2.0. El paquete incluye tres componentes: el tronco ASR en BF16 (`atlas_ears_v0_mixed_bf16.safetensors`), una cabeza de abstención en FP32, un detector de actividad de voz (VAD) sin machine learning basado en análisis espectral y de modulación en la banda 300-3400 Hz, y un alineador forzado Viterbi DP de cuatro átomos basado en física vocal.

La propuesta diferencial no es solo la transcripción, sino la abstención fiable ante audio no vocal: el VAD reporta 160/160 aciertos (100%) de abstención en no-habla, y el alineador logra un MAE de 8,11 ms frente a 16,22 ms RMS y 52,0 ms de un alineamiento uniforme. El modelo se distribuye orientado a ComfyUI (clave de carpeta `whisper`) y garantiza ausencia de pickle en todos los binarios de pesos.

Se trata de una etapa experimental (Stage 3, Exp 12 Alpha, `t == 0`, con `certifies_zero_unknowns: false`), con 5 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto de investigación temprana más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoPE Conformer (ASR) + VAD espectral sin ML + alineador forzado Viterbi DP de 4 átomos |
| Parametros totales | 45 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (tronco) y FP32 (cabeza de abstención); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), con soporte declarado de .kkvz y .bullion; sin pickle (`allow_pickle=False`) |

## Arquitectura y entrenamiento

El tronco es un Conformer con codificación posicional rotatoria (RoPE) de 45 M de parámetros, entrenado sobre lo que la model card denomina la "PanPhon-24 articulatory seam", es decir, una representación articulatoria de 24 rasgos fonéticos. El paquete separa el tronco ASR en BF16 (90.063.244 bytes) de una cabeza de abstención en FP32, lo que permite que la decisión de rechazar audio no vocal se calcule con mayor precisión numérica que la transcripción.

El sistema se completa con dos módulos deterministas: un VAD sin machine learning que analiza espectro y modulación en la banda 300-3400 Hz, y un alineador forzado que resuelve la correspondencia temporal mediante programación dinámica de Viterbi sobre cuatro átomos de física vocal. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción) con un tronco Conformer de 45 M de parámetros.
- Abstención ante audio no vocal mediante VAD espectral sin ML (160/160, 100% en la evaluación reportada).
- Alineamiento forzado temporal con MAE de 8,11 ms frente a 16,22 ms RMS y 52,0 ms de referencia uniforme.
- Representación articulatoria basada en PanPhon-24 (rasgos fonéticos).
- Integración con ComfyUI mediante la clave de carpeta `whisper`.
- Carga segura de pesos sin pickle (safetensors, .kkvz, .bullion).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio más allá del ASR: no disponible.

## Casos de uso

- Transcripción de audio en pipelines de ComfyUI: el modelo se instala en la carpeta `whisper` y puede encadenarse como nodo de ASR dentro de flujos de generación de vídeo o audio, aprovechando su tamaño reducido (90 MB de pesos) para no saturar la VRAM del flujo.
- Filtrado previo de audio no vocal: el VAD de 0 ML con 100% de abstención en la evaluación permite descartar silencios, ruido y música antes de invocar el tronco ASR, reduciendo cómputo y falsas transcripciones en grabaciones de campo.
- Subtitulado con marcas temporales: el alineador Viterbi de 4 átomos con MAE de 8,11 ms es adecuado para generar timestamps por fragmento en vídeos donde se necesita sincronía fina sin depender de un alineador externo.
- Análisis fonético y articulatorio: la proyección sobre PanPhon-24 permite estudios de pronunciación, evaluación de acento o investigación en fonética computacional con rasgos articulatorios explícitos.
- Prototipado de ASR en entornos con recursos limitados: con 45 M de parámetros y pesos BF16 de 90 MB, el modelo cabe en CPU y en GPU de gama baja, lo que lo hace útil para pruebas de concepto y despliegues en dispositivos.
- Verificación de calidad de datasets de voz: el par VAD + alineador permite segmentar y validar automáticamente corpus de audio antes de entrenar otros modelos, detectando tramos no vocales y desalineamientos temporales.
- Integración en cadenas de procesado de podcast o reuniones: la combinación de abstención y alineamiento facilita dividir grabaciones largas en segmentos con habla real y marcas temporales fiables.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Abstención en no-habla (VAD 0 ML) | 160/160 (100%) | no disponible |
| MAE del alineador forzado | 8,11 ms | 16,22 ms RMS |
| Error del alineamiento uniforme | no disponible | 52,0 ms |

No se han publicado resultados de benchmarks estándar de ASR (WER en LibriSpeech, Common Voice u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (pesos de 90 MB más activaciones del Conformer de 45 M); el VAD y el alineador no requieren GPU.
- GPU recomendadas: cualquier GPU con soporte BF16; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y también en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo modernas e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: integración nativa en ComfyUI (clave `whisper`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D Atlas Ears | 45 M | no disponible | ASR Conformer + VAD 0 ML + alineador Viterbi | Apache-2.0 | Hugging Face (5 descargas) |
| Whisper small (referencia de categoria) | 244 M | 30 s de audio | ASR encoder-decoder | MIT | Ampliamente disponible |
| Wav2Vec 2.0 base (referencia de categoria) | 95 M | no disponible | ASR self-supervised | MIT/Apache-2.0 | Ampliamente disponible |

La comparativa se ofrece como referencia de categoría; no se han publicado métricas de WER de Atlas Ears que permitan una comparación cuantitativa directa con Whisper o Wav2Vec 2.0. Su rasgo diferenciador frente a ambos es el paquete integrado de abstención sin ML y alineamiento forzado.

## Limitaciones y advertencias

- Modelo en etapa experimental (Stage 3, Exp 12 Alpha, `t == 0`) con `certifies_zero_unknowns: false`: no está validado para producción.
- Adopción mínima (5 descargas, 0 likes) y sin pipeline declarado en Hugging Face.
- No se han publicado métricas de WER ni evaluación en idiomas distintos del implícito en PanPhon-24; los idiomas soportados figuran como no disponibles.
- El VAD opera en la banda 300-3400 Hz, por lo que audio fuera de ese rango (subgraves, ultrasonidos) o con ruido en banda puede degradar la detección.
- La abstención del 100% se reporta sobre un conjunto de evaluación concreto (160/160); no hay garantía de generalización a dominios acústicos distintos.
- Riesgo de alucinación en transcripción: no se documentan mecanismos de mitigación más allá de la cabeza de abstención.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de aviso de licencia en redistribuciones.
- La garantía de ausencia de pickle depende de cargar los pesos con `allow_pickle=False`; no se debe habilitar pickle en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/atlas-ears
