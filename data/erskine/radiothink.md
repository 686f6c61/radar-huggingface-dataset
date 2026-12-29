# erskine/RadioThink

## Resumen

RadioThink es un framework multimodal unificado para el procesamiento de señales de radiofrecuencia (RF) desarrollado por el usuario erskine, orientado a la extracción de señales guiada por instrucciones, la estimación de parámetros físicos y la recuperación de formas de onda subbanda con coherencia de fase mediante sondeo cerrado con presupuesto limitado. El paquete publicado en Hugging Face contiene checkpoints PyTorch entrenados (1,74 GiB en total, repositorio de 1,9 GB) que combinan un codificador RF enmascarado de 12 capas congelado (38,23 M de parámetros, preentrenado sobre 32,50 M de ventanas I/Q sin etiquetar de siete archivos públicos de RF) con un backbone generativo Qwen3 (4B, 1,7B y 0,6B) adaptado mediante LoRA de rango 24.

El sistema transforma ventanas I/Q complejas de 1.024 muestras en 81 tokens blandos (65 temporales, 8 espectrales y 8 cicloestacionarios) y emplea un único checkpoint unificado que razona sobre el emplazamiento de interferencias y los criterios físicos del objetivo antes de inspeccionar subbandas candidatas. La capa de control de sondeo se entrena con GRPO (Group Relative Policy Optimization) sobre prefijos key-value en caché, con un coste explícito de sondeo y K_max = 3.

Su relevancia actual reside en que aborda un problema poco cubierto por los LLM convencionales —la sincronización de portadora y la recuperación de forma de onda en escenarios de interferencia (SIR de 0 a -15 dB) y sobre hardware real (USRP B210)— con un modelo de 4B que iguala o supera a un baseline exhaustivo con 4,0 sondeos en el conjunto OTA de USRP B210.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal híbrida: codificador RF enmascarado de 12 capas congelado (38,23 M parámetros) + proyector de tres dominios + backbone LLM causal Qwen3 (4B, 1,7B, 0,6B) con LoRA de rango 24; variante Compact-MT autocontenida de 4 capas (d=256) |
| Parametros totales | 4B (Qwen3-4B, checkpoint principal, 423,54 MiB), 1,7B (294,66 MiB), 0,6B (191,47 MiB); codificador RF: 38,23 M; Compact-MT: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); checkpoints sin cuantizar |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas. Primero, un codificador RF enmascarado de 12 capas congelado codifica ventanas I/Q complejas de 1.024 muestras con RMS unitario; estas se proyectan junto con perfiles estacionarios de log-PSD de Welch y espectros cicloestacionarios de envolvente al cuadrado y cumulantes de cuarto orden en 81 tokens blandos. Segundo, un único checkpoint generativo (Qwen3-4B con LoRA de rango 24, evaluado sin conmutación de adaptadores específicos por tarea) deduce la ubicación de bandas laterales de interferencia y los criterios físicos del objetivo antes de inspeccionar subbandas candidatas; las subbandas sondeadas pasan por canalización Kaiser de 257 taps, cancelación condicional de imagen conjugada ampliamente lineal de tres taps, selección de línea espectral y portadora cíclica de Gardner entre 16 candidatos con refinamiento fino de CFO sub-bin, y recuperación de forma de onda en fase cero de 193 taps.

En tercer lugar, sobre prefijos key-value en caché del tronco multitarea congelado, un controlador de política ligero inspecciona subbandas candidatas, verifica las puntuaciones físicas tras el sondeo y se desvía de bloqueos iniciales erróneos bajo una penalización explícita de coste de sondeo (K_max = 3). El entrenamiento combina SFT (3 pasos, comportamiento clonado con presupuesto emparejado) y GRPO. El dataset de entrenamiento es el propio conjunto erskine/RadioThink, que incluye un subconjunto de validación y benchmark over-the-air con USRP B210. Los checkpoints 4B, 1,7B y 0,6B comparten el mismo codificador congelado y el mismo calendario de SFT + GRPO.

## Capacidades

- Extracción de señal RF guiada por instrucciones y estimación de parámetros físicos (frecuencia portadora, ancho de banda, parámetros de modulación) sobre ventanas I/Q complejas.
- Razonamiento intermedio explícito sobre localización de interferencias y criterios de objetivo antes del sondeo de subbandas.
- Sincronización de portadora subbanda con corrección de imagen conjugada, selección de línea espectral y refinamiento fino de CFO.
- Recuperación de forma de onda con coherencia de fase y cancelación de interferencias en escenarios de SIR entre 0 y -15 dB.
- Sondeo cerrado con presupuesto limitado (hasta 3 sondeos) mediante política entrenada con GRPO, con capacidad de revisar bloqueos iniciales erróneos.
- Procesamiento multimodal de tres dominios (temporal I/Q, espectral Welch y cicloestacionario) en un único modelo unificado sin conmutación de adaptadores.
- Capacidades multilingües: limitadas al inglés.
- No dispone de capacidades de visión, audio ni tool calling genérico; la salida es específica del dominio RF.

## Casos de uso

- **Sincronización y recuperación de señales en receptores SDR**: el checkpoint de 4B puede procesar ventanas I/Q de 1.024 muestras con 81 tokens de entrada y aplicar canalización Kaiser de 257 taps para extraer subbandas de interés en tiempo real, superando al baseline FiLM-MCLDNN en los conjuntos públicos de RF (83,42 % frente a 63,00 % de tasa de bloqueo).
- **Monitorización de espectro en entornos congestionados**: en escenarios de 0 a -15 dB de SIR, el modelo con GRPO alcanza un 56,92 % de bloqueo frente al 49,25 % del SFT y el 42,17 % del open-loop, lo que lo hace adecuado para vigilancia de bandas con interferencia co-canal.
- **Validación de hardware radiofrecuencia**: el subconjunto OTA USRP B210 del conjunto permite evaluar el modelo sobre capturas reales de doble transmisor (60 celdas activas); el modelo alcanza 55,67 % de bloqueo y 39,90 % de SER global, superando los baselines en escenarios simultáneos.
- **Pipeline de análisis forense o de conformidad espectral**: el modelo genera razonamiento intermedio sobre el emplazamiento de las bandas laterales del jammer, lo que puede registrarse como traza auditable para investigaciones de interferencia.
- **Despliegue en dispositivos con recursos limitados**: la variante Compact-MT de 4 capas (d=256) prescinde del LLM base y pesa 275,87 MiB, apta para despliegues en placas embebidas conectadas a un USRP B210.
- **Investigación sobre agentes de sondeo activo**: la política GRPO sobre prefijos KV en caché con K_max = 3 sirve como referencia para estudiar estrategias de sondeo activo con coste explícito en tareas de sensado.
- **Ablación de razonamiento**: el checkpoint RadioThink-4B No-Reasoning permite comparar el efecto de las etiquetas think intermedios de forma directa, útil en estudios sobre beneficio del razonamiento en tareas de procesamiento de señal.

## Benchmarks y rendimiento

Los datos provienen de la model card; las columnas corresponden al checkpoint unificado RadioThink-4B (GRPO) con 1,20 probes en el primer conjunto y 1,52 probes en el segundo.

| Suite (origen) | Open-Loop (0 probes) | FiLM-MCLDNN (0 probes) | SFT BC (matched) | RadioThink-4B (GRPO) | Exhaustive (4,0 probes) |
|---|---|---|---|---|---|
| Multi-Source RF público (1.200, 7 archivos) — Lock % / rho_64 | 72,92 % / 0,5754 | 63,00 % / 0,5500 | 78,75 % / 0,7435 | **83,42 % / 0,7634** | 83,92 % / 0,7656 |
| Crowded SIR Stress (1.200, 0 a -15 dB) — Lock % / rho_64 | 42,17 % / 0,4325 | 36,08 % / 0,4291 | 49,25 % / 0,5165 | **56,92 % / 0,5506** | 46,83 % / 0,5172 |
| USRP B210 OTA Mixtures (1.000, 49 tramas OTA reales) — Lock % / rho_64 | 55,90 % / 0,4480 | 44,50 % / 0,4272 | 62,70 % / 0,5886 | **70,10 % / 0,6231** | 68,50 % / 0,6093 |
| USRP B210 Simultaneous OTA (300, doble TX en vivo, 60 celdas) — Lock % / All SER | 37,00 % / 50,11 % | 36,67 % / 53,24 % | 50,67 % / 41,94 % | **55,67 % / 39,90 %** | 58,67 % / 39,42 % |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas de propósito general, ya que el modelo es específico de procesamiento de señal RF y no está orientado a tareas de texto general.

## Requisitos de hardware

- **VRAM estimada (inferencia)**: para el checkpoint 4B en precisión completa (fp16/bf16) se requiere aproximadamente 8-9 GB; el 1,7B requiere unos 4 GB y el 0,6B unos 2 GB. El codificador RF congelado añade 145,86 MiB. Compact-MT cabe en menos de 1 GB.
- **GPU recomendadas**: H100, A100 o L40S para el 4B en producción con sondeo cerrado; RTX 4090 (24 GB) sobrada para el 4B y sus baselines; RTX 3090 o RTX 4080 para 1,7B.
- **Consumer GPU**: sí, tanto 0,6B como 1,7B caben en GPUs de 8-12 GB (RTX 3060 Ti, RTX 4060, RTX 4070), y el 4B en RTX 4090 o RTX 3090.
- **Opciones de despliegue**: el repositorio publica checkpoints PyTorch (.pt) cargables con la librería `pytorch`; no se proporcionan conversiones GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI. El pipeline_tag es `other`, no `text-generation`.
- **Latencia y throughput**: no disponibles en la información proporcionada. El modelo opera sobre prefijos KV en caché, lo que amortiza el coste computacional del tronco entre sondeos sucesivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Lock % en Multi-Source RF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadioThink-4B (GRPO) | 4B | no disponible | 83,42 % | Apache 2.0 | Hugging Face (erskine/RadioThink) |
| RadioThink-1.7B | 1,7B | no disponible | Evaluado bajo mismo calendario; resultados no detallados en la card | Apache 2.0 | Hugging Face (mismo repo) |
| RadioThink-0.6B | 0,6B | no disponible | Evaluado bajo mismo calendario; resultados no detallados en la card | Apache 2.0 | Hugging Face (mismo repo) |
| FiLM-MCLDNN | 11,13 MiB | no disponible | 63,00 % (0 probes) | Apache 2.0 | Mismo repo (baseline incluido) |
| Signal Transformer | 18,62 MiB | no disponible | no disponible | Apache 2.0 | Mismo repo (baseline incluido) |

No se dispone de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- **Dominio muy restringido**: el modelo está diseñado exclusivamente para procesamiento de señal RF y no es apto para tareas generales de texto, código o razonamiento.
- **Idioma**: sólo inglés, lo que limita su uso en instrucciones en castellano u otros idiomas.
- **Sesgos y dominio**: depende de los siete archivos públicos de RF y del hardware USRP B210 usado en la evaluación; el rendimiento fuera de esos escenarios (otras bandas, otras tasas de muestreo, otros SDR) no está validado.
- **Alucinación**: siendo un modelo generativo con razonamiento intermedio, puede emitir diagnósticos plausibles pero incorrectos sobre bandas laterales de interferencia; las evaluaciones muestran tasas de bloqueo del 55-83 %, no del 100 %.
- **Contexto**: el sondeo cerrado está limitado a K_max = 3; el modelo no puede explorar más subbandas de las presupuestadas.
- **Licencia**: Apache 2.0 permite uso comercial, pero la dependencia del backbone Qwen3 y del codificador preentrenado debe verificarse en los términos de sus respectivas licencias (no detalladas en el repositorio de RadioThink).
- **Caveat de producción**: el modelo se carga con `pytorch` y `pipeline_tag: other`; el despliegue requiere infraestructura personalizada, no hay servicio estándar de inferencia de texto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/erskine/RadioThink
- Dataset (validación y benchmark OTA USRP B210): https://huggingface.co/datasets/erskine/RadioThink
- Repositorio de código: https://github.com/MetrixJaxon/RadioThink
- Modelos base: https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3-1.7B, https://huggingface.co/Qwen/Qwen3-0.6B
