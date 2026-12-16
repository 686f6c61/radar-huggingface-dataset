# gc558/MAGI-2-preview-F1-Distill-RL-LoRAs

## Resumen

MAGI-2-preview-F1-Distill-RL-LoRAs es un conjunto de adaptadores LoRA publicados por el usuario gc558 para el modelo base sand-ai/MAGI-2-preview, un modelo generativo multimodal de audio y video con arquitectura Mixture-of-Experts (MoE) de 114B parametros totales y 6B activos. El paquete incluye cuatro adaptadores que aceleran la generacion sincronizada de audio y video de 10 segundos a 1080p en tareas texto-a-audio-video (T2AV), imagen-a-video (I2V) y referencia-a-video (R2V).

La propuesta tecnica combina destilacion few-step (DMD2 por fases con atencion dispersa 3D), un critico GAN solo de video, el mecanismo AudioAnchor y un ajuste posterior mediante Flow-GRPO (RL sobre flow matching con 8 muestras por prompt). El resultado declarado es un adaptador "campeon de produccion" de 4.1 GB con rango 128 y tres bancos (student_high, student_low, critic), acompanado de un refinador de 1 paso a 1080p y dos checkpoints intermedios.

Es relevante porque aborda dos cuellos de botella practicos de la generacion audio-video: el coste de inferencia (reduccion a pocos pasos con CFG=1) y la desincronizacion audio-video (DeSync de 0.735 s en T2AV y 0.603 s en I2V/R2V, segun las metricas del autor). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre backbone MoE Multi-Head Latent (modelo base MAGI-2-preview); LoRA de 3 bancos con atencion dispersa 3D |
| Parametros totales | 114B (modelo base); adaptadores LoRA de r=128 (4.1 GB cada uno) y refinador de 293.9M parametros (1.1 GB) |
| Parametros activos | 6B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 14.3 GB; adaptadores LoRA y pesos fusionados en inferencia para el refinador) |

## Arquitectura y entrenamiento

El modelo base es un MoE Multi-Head Latent de 114B parametros totales con 6B activos, orientado a generacion conjunta de audio y video mediante flow matching. Los adaptadores F1 se construyen sobre ese backbone con LoRA de rango 128 y tres bancos diferenciados (student_high, student_low y critic), lo que permite destilar el modelo profesor en pocos pasos manteniendo un critico para la fase adversarial.

El entrenamiento del adaptador principal (base_w2t6_grpo_v3_step50) consta de dos fases. Primero, 915 pasos de DMD2 por fases con atencion dispersa 3D AP79 (78.8% de preservacion de audio), critico GAN solo de video y AudioAnchor, partiendo de una inicializacion ODE warm-start con shift=7.0 (p_t1=0.0) entrenada 300 pasos sobre 500 trazas curadas con proporcion 60:25:15 de T2AV, I2V y R2V. Despues, 50 pasos de Flow-GRPO con G=8, min-sde-next-t 0.05 y k_sel compartido. El refinador de 1 paso (refiner_w1t7_1step_r128) opera con CFG=1 y tupla (1,1,1) a 1080p, con pesos fusionados en inferencia para lograr 8.04 s de latencia en caliente. El checkpoint base_w2t1_dmd2_ap79_step810 corresponde a la fase DMD2 previa al RL.

## Capacidades

- Generacion de video de 10 segundos a 1080p con audio estereo sincronizado.
- Tres modos de condicionamiento: texto-a-audio-video (T2AV), imagen-a-video (I2V) y referencia-a-video (R2V).
- Generacion en pocos pasos: el adaptador destilado y el refinador de 1 paso reducen el numero de evaluaciones del modelo.
- Atencion dispersa 3D (AP79) para eficiencia computacional en secuencias audio-video largas.
- Control de sincronizacion audio-video mediante el mecanismo AudioAnchor y metrica DeSync.
- Ajuste por refuerzo (Flow-GRPO) para mejorar movimiento, alineacion texto-video y sincronizacion.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas.

## Casos de uso

- Generacion de anuncios cortos con audio: el adaptador T2AV produce clips de 10 s a 1080p con audio estereo en pocos pasos, adecuado para iteracion rapida de creatividades publicitarias donde el coste por muestra es critico.
- Animacion de imagenes de producto (I2V): a partir de una foto fija se genera un video con audio sincronizado; las metricas del autor muestran DINO-ID de 0.72610 y 2.16x mas nitidez que el profesor, lo que favorece preservar la identidad del producto.
- Composicion con video de referencia (R2V): transferencia de estilo o movimiento desde un clip de referencia, util en postproduccion y edicion asistida.
- Prototipado de escenas para cine o videojuegos: generacion de previsiones animatic con audio para validar ritmo y sincronizacion antes de la produccion final.
- Refinado de video a 1080p en 1 paso: el refinador dedicado permite elevar la resolucion de una salida coarse con CFG=1 y latencia en caliente de 8.04 s, integrable en un pipeline de dos etapas.
- Investigacion en generacion audio-video: los checkpoints intermedios (DMD2 pre-RL y warm-start ODE) permiten reproducir el pipeline y estudiar el efecto de Flow-GRPO sobre sincronizacion y movimiento.
- Evaluacion comparativa de metricas audio-video: el autor publica conjuntos sellados (f1_eval84_rest, N=84; f1_eval_refimg_test32, N=32) que sirven como referencia reproducible para comparar metodos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | T2AV (f1_eval84_rest, N=84) | I2V+R2V (f1_eval_refimg_test32, N=32) |
|---|---|---|
| CLIP-T2V / CLIP | 0.26818 (#1) | 0.28226 (#1) |
| CLAP | no disponible | 0.29755 (#1) |
| DINO-ID | no disponible | 0.72610 (profesor: 0.64336) |
| Motion | +6.6% sobre pre-RL (0.00490 -> 0.00524) | +9.8% sobre pre-RL |
| AV Onset-Motion Corr | 0.04158 (#1; profesor: 0.03760) | no disponible |
| DeSync | 0.735 s (profesor: 0.785 s) | 0.603 s (-13.5% vs pre-RL; profesor: 0.638 s) |
| SyncNet2 LSE-C | no disponible | 1.8440 (#1, n=16 caras) |
| Nitidez | no disponible | 2.16x respecto al profesor |

## Requisitos de hardware

- Entrenamiento declarado en 8x NVIDIA A100-80GB para el modelo base de 114B con adaptadores LoRA.
- VRAM de inferencia: no disponible de forma explicita; el backbone de 114B en precision completa excede cualquier GPU consumer, por lo que se requiere hardware de centro de datos o cuantizacion no documentada.
- GPU recomendadas: A100-80GB o H100 para el modelo base; no se documenta soporte en RTX 4090 ni otras GPU consumer.
- El refinador de 1 paso (293.9M parametros, 1.1 GB) es ligero en comparacion, pero depende de las salidas del backbone.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el pipeline es de difusion/flow matching, no de LLM.
- Latencia: 8.04 s en caliente para el refinador de 1 paso a 1080p; no se documenta throughput del pipeline completo.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con alternativas de la misma categoria (generacion audio-video con flow matching). El unico punto de comparacion documentado es el propio modelo profesor sand-ai/MAGI-2-preview, frente al cual el adaptador declara mejoras en DeSync (0.735 s vs 0.785 s en T2AV; 0.603 s vs 0.638 s en I2V/R2V), DINO-ID (0.72610 vs 0.64336) y nitidez (2.16x). Para el resto de dimensiones (parametros, contexto, licencia, disponibilidad de alternativas) el dato es no disponible.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes en el momento de la consulta; no hay validacion independiente de las metricas declaradas.
- Licencia no especificada: no se puede confirmar el uso comercial de los adaptadores ni del modelo base.
- Idiomas no declarados; el comportamiento multilingue de prompts de texto es desconocido.
- Las metricas de calidad (CLIP, CLAP, DINO-ID, SyncNet2) provienen de conjuntos de evaluacion definidos por el autor, lo que introduce riesgo de sesgo de seleccion.
- La generacion de video y audio sinteticos conlleva riesgos de deepfake y desinformacion; no se documentan salvaguardas.
- Requisitos de hardware muy elevados (8x A100-80GB en entrenamiento), lo que limita la reproducibilidad y el despliegue en produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion o artefactos en la model card.
- El refinador depende de la salida del backbone y de la configuracion exacta (CFG=1, tupla (1,1,1)); desviaciones pueden degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gc558/MAGI-2-preview-F1-Distill-RL-LoRAs
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
