# geonmin-kim/GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100

## Resumen

GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100 es un paquete de artefactos compilados MXQ derivado del modelo fundacional de robótica GR00T N1.7, desarrollado originalmente por NVIDIA y ajustado por geonmin-kim para una tarea concreta de accionamiento de interruptores de asiento en un entorno de tipo automoción. El modelo base sobre el que se apoya es un fine-tuning completo (26.000 pasos partiendo de A0) del checkpoint `nvidia/GR00T-N1.7-3B`, y este repositorio contiene exclusivamente los ficheros MXQ resultantes de compilar ese fine-tuning con el compilador qbcompiler 1.4.1 para el acelerador NPU Mobilint MLA100 (Aries).

Se trata, por tanto, de un modelo de tipo VLA (vision-language-action) orientado a robótica, no de un LLM conversacional. La arquitectura subyacente es la de GR00T N1.7, un transformer multimodal que combina un codificador visual, un modelo de lenguaje y un módulo de denoising de acciones por difusión, con un total de aproximadamente 3.000 millones de parámetros. El repositorio descompone el modelo en cuatro bloques independientes (vision, language, encode y denoise_step) que suman unos 2,8 GB y que se ejecutan secuencialmente sobre el NPU.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de despliegue de un VLA en hardware NPU de borde (no GPU), con todas las decisiones de cuantización y particionado que ello implica; por otro, advierte de que el proceso de verificación en el dispositivo final no se ha completado, por lo que las cifras de precisión publicadas corresponden al modelo bf16 original en GPU y no al MXQ cuantizado. Es un artefacto de investigación y no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (transformer multimodal: vision encoder + language model + action denoising por difusión) |
| Parámetros totales | ~3.000 millones (heredados de `nvidia/GR00T-N1.7-3B`) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor único; el bloque language procesa secuencias dinámicas de 140-153 tokens para imagen + instrucción en coreano |
| Tipos de cuantización | MXQ (formato propietario de Mobilint); incluye `*.bits.json`, `*.bit-overrides.json` y matriz de rotación para el bloque language; activaciones a 16 bits verificadas |
| Idiomas soportados | no disponible (la model card menciona instrucciones en coreano en el dataset de calibración) |
| Licencia | nvidia-open-model-license (derivada de `nvidia/GR00T-N1.7-3B`) |
| Formato de pesos | MXQ (4 ficheros: vision 398 MB, language 781 MB, encode 196 MB, denoise_step 1.164 MB) |

## Arquitectura y entrenamiento

El modelo base GR00T N1.7 es un VLA que integra tres componentes: un codificador visual que procesa dos cámaras (imagen de color de muñeca y mapa de profundidad, cada una con una rejilla de 1×16×16, es decir, 256 tokens por cámara), un modelo de lenguaje que recibe la instrucción en lenguaje natural junto con los tokens visuales, y un módulo de denoising de acciones que genera un chunk de 40 pasos mediante integración de Euler (4 pasos de difusión). El fine-tuning se realizó sobre un dataset propio denominado `geonmin-kim/chiron-seat-switch-duco-gcr7`, con un embodiment nuevo (`new_embodiment`, id 10), estado de 6 articulaciones rellenado a 132 dimensiones y acciones de 15 dimensiones también rellenadas a 132.

El proceso de compilación a MXQ divide el modelo en cuatro bloques con shapes de entrada fijos y dinámicos, y aplica calibración con 320 observaciones extraídas de los episodios de entrenamiento (32 frames por tarea, distribuidas como 119, 93 y 108 entre las tres etapas). La calibración sigue el reparto del guide LIBERO: vision 640 muestras, language 320, encode 320 y denoise 1.280 (320 × 4 pasos de Euler). La conversión del checkpoint LeRobot `GrootPolicy` al formato Isaac `Gr00tN1d7` se validó con un test de paridad sobre 320 observaciones: coseno mínimo de 0,9998 en embeddings VL, coseno mínimo de 0,99991 en acciones y error absoluto máximo de 0,045 en acciones. No se especifica en la información disponible si hubo RLHF o DPO durante el entrenamiento del modelo base.

## Capacidades

- Generación de acciones robóticas de 15 dimensiones en chunks de 40 pasos, con integración de Euler de 4 pasos.
- Percepción visual multimodal: procesa simultáneamente imagen de color y mapa de profundidad de dos cámaras.
- Comprensión de instrucciones en lenguaje natural (la model card documenta instrucciones en coreano de 140-153 tokens).
- Razonamiento visomotor para tareas de manipulación precisa (accionamiento de interruptores de asiento).
- Ejecución sobre NPU Mobilint MLA100 (Aries) mediante los cuatro bloques MXQ compilados.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.
- No se documentan capacidades de audio, vídeo ni thinking mode.

## Casos de uso

- Automatización de pruebas de interruptores en línea de montaje: el modelo recibe las imágenes de las cámaras y la instrucción de accionar un interruptor concreto, y genera la trayectoria de 40 pasos para el brazo robótico; es adecuado porque el fine-tuning está específicamente entrenado sobre el dataset `chiron-seat-switch-duco-gcr7` y alcanza un 100 % de acierto en el interruptor objetivo en la validación en GPU.
- Despliegue en hardware de borde sin GPU: al estar compilado para NPU MLA100, permite ejecutar el VLA en un controlador embebido de bajo consumo, lo que encaja en celdas robotizadas donde no se puede instalar una GPU.
- Control de calidad con verificación de dirección de accionamiento: el modelo distingue la dirección del interruptor (99 % de acierto en bf16), por lo que puede usarse para validar que la acción se ejecuta en el sentido correcto.
- Investigación en cuantización de VLA: el repositorio incluye informes de error de cuantización (`*_quant_error_report.pdf`) y ficheros de overrides de bits, útiles para estudiar el impacto de la cuantización MXQ en modelos multimodales.
- Reproducción de pipelines de compilación NPU: los scripts `chiron_compile.py`, `run_mxq.sh`, `qb.sh` y `lr.sh` permiten replicar el flujo de compilación con qbcompiler 1.4.1 sobre otros fine-tunings de GR00T.
- Benchmarking de paridad LeRobot-Isaac: el script `convert_ckpt.py` y el fichero `verify/parity.json` sirven como referencia para validar conversiones de checkpoints entre ecosistemas.
- Docencia y prototipado en robótica VLA: al estar dividido en bloques con shapes documentados, es útil para entender la estructura interna de un VLA y experimentar con entradas sintéticas.

## Benchmarks y rendimiento

Los únicos datos de precisión publicados corresponden al modelo bf16 original ejecutado en GPU B300, no al MXQ cuantizado. Se presentan a continuación:

| Métrica (bf16 en GPU, hold-out 102 episodios × 20 frames, 3 etapas) | Valor |
|---|---|
| Error de posición mediano / medio | 3,24 / 4,16 mm |
| Acierto dentro de 5 mm / 10 mm | 80,3 % / 98,3 % |
| Tasa de acierto en interruptor objetivo | 100,0 % |
| Tasa de acierto en dirección | 99,0 % |

Tiempos de compilación por bloque en GPU B300: vision 12m21s, language 10m12s, encode 3m8s, denoise_step 41m7s. No se han publicado resultados de benchmarks del modelo MXQ en el dispositivo MLA100, ni latencia ni throughput en NPU.

## Requisitos de hardware

- El modelo está compilado exclusivamente para NPU Mobilint MLA100 (Aries, single core, target `aries-rb`); no se distribuyen pesos en safetensors ni GGUF para GPU.
- VRAM estimada para inferencia: no aplica en su formato actual (MXQ para NPU); el modelo bf16 original de ~3B requeriría del orden de 6-8 GB en GPU, pero esa cifra no se documenta en la información disponible.
- GPU recomendadas: solo se menciona una B300 para el proceso de compilación y para la validación bf16; no se documenta inferencia en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo en su formato MXQ, ya que requiere el NPU MLA100.
- Opciones de despliegue: exclusivamente el runtime de Mobilint para MLA100 con los cuatro ficheros MXQ y el manifiesto `GR00T-N1.7-chiron-seatswitch-A3.manifest.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el estado `verified` del manifiesto es `false` y la model card indica explícitamente que deben medirse en MLA100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100 (este) | ~3B | dinámico (140-153 tokens en language) | MXQ para NPU MLA100 | nvidia-open-model-license | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (base) | ~3B | no disponible | safetensors (bf16) | nvidia-open-model-license | Hugging Face (oficial NVIDIA) |
| `geonmin-kim/GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000` (padre) | ~3B | no disponible | LeRobot / Isaac | nvidia-open-model-license | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos tres modelos en la información proporcionada, más allá de la paridad de conversión entre el checkpoint LeRobot y el Isaac (coseno ≥ 0,9998).

## Limitaciones y advertencias

- El manifiesto marca `verified: false`: la verificación en NPU MLA100 (ejecución real, comprobación de coseno por bloque, latencia) no se ha realizado porque el servidor de compilación (B300) no dispone de dispositivo Aries.
- Las cifras de precisión publicadas (3,24 mm de error mediano, 100 % de acierto) son del modelo bf16 en GPU, no del MXQ cuantizado; el impacto de la cuantización en la precisión final es desconocido.
- El modelo está especializado en una única tarea (accionamiento de interruptores de asiento) y un único embodiment (`new_embodiment`, id 10); no es un modelo generalista.
- El estado y las acciones se rellenan con ceros hasta 132 dimensiones, lo que puede introducir sesgos si se reutiliza con otras morfologías.
- Las instrucciones de calibración están en coreano; no se documenta el comportamiento multilingüe.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial que deben revisarse antes de cualquier despliegue en producción.
- Riesgo de alucinación de acciones: al ser un modelo generativo de trayectorias, puede producir movimientos plausibles pero incorrectos fuera de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100
- Modelo base del fine-tuning: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000
- Modelo fundacional NVIDIA: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Guía de compilación para MLA100: https://github.com/nota-github/xpu-vla-for-mla100
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/chiron-seat-switch-duco-gcr7
