# DreamStarPaint/AetherTTS

## Resumen

AetherTTS es un backbone de síntesis de voz (TTS) publicado por DreamStarPaint que sustituye dos operadores nucleares del bloque Transformer de GPT-2 —la similitud de atención `q·k/√d` y el FFN `gelu(c_fc(x))`— por operadores físicos de una red neuronal física (PMNN): sincronización de fase de Kuramoto y modulación por resonancia/onda estacionaria. El modelo se implementa sobre el backbone GPT del sistema IndexTTS-2.5 de IndexTeam (TTS zero-shot de aproximadamente 0,8B parámetros) y reutiliza sus pesos de forma literal: a κ=μ=0 la salida es bit-exacta respecto al modelo original (mismo sha256 en el WAV sintetizado).

El interés técnico del proyecto es metodológico más que de rendimiento: demuestra que es posible insertar un término físico de acoplamiento de fase (un escalar κ por capa, inicializado a cero) y una ganancia de resonancia lorentziana más una modulación posicional de onda estacionaria en el FFN sin reentrenar, sin cirugía de pesos y con rollback exacto. No obstante, el repositorio no incluye pesos κ/μ entrenados: en el estado publicado el término físico es idénticamente cero y la física queda pendiente de calibración.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors/PyTorch, con un repositorio de 8,5 GB, y está orientado a clonación de voz zero-shot y síntesis de voz multilingüe heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone GPT-2 modificado (PMNN): atención con término de sincronización de fase de Kuramoto y FFN con ganancia de resonancia lorentziana y modulación de onda estacionaria; componentes no Transformer (frontend de texto, códec semántico, vocoder) heredados de IndexTTS-2.5 |
| Parámetros totales | Aproximadamente 0,8B (checkpoint `gpt.pth` de IndexTTS-2.5); 290 claves `gpt.*` más 96 claves físicas (123.312 elementos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor reporta ejecución en bf16 y fp32; no se documentan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | No disponibles (heredados del modelo base IndexTTS-2.5; la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`gpt.pth`) y safetensors en el repositorio |

## Arquitectura y entrenamiento

El backbone es un GPT-2 de 24 capas y dimensión 1280 en el que se reemplazan exactamente dos operadores. En la atención, la similitud `q·k/√d` se amplía con un canal de sincronización de fase pura: `q·k/√d + κ·(1/√C)·Σ_c cos(φ_q − φ_k)`, aplicado antes del softmax. En el FFN, la activación `gelu(c_fc(x))` se sustituye por `h_phys = h ⊙ A(ω) ⊙ (1 + SW(p))` seguido de una interpolación `h = h + μ(h_phys − h)`, donde `A(ω) = 1/√((ω_d²−ω_n²)² + (2γω_d)²)` es una ganancia de resonancia lorentziana por canal y `SW(p) = Σ_m cos(k_m·p + φ_m)` con `k_m = 2π(m+1)/N_ref` es una modulación posicional de onda estacionaria con número de onda absoluto, desacoplada de la longitud de secuencia. Se conservan sin cambios las proyecciones QKV y de salida (Conv1D), el particionado multi-cabeza, la máscara causal, el softmax, LayerNorm y las conexiones residuales.

El argumento teórico del diseño es que la sincronización de Kuramoto es el gradiente de la energía del modelo XY, `∂U/∂θ_i = Σ_j W_ij · sin(θ_j − θ_i)`, y que `cos(θ_j − θ_i)` coincide con el producto interno de dos vectores unitarios; por tanto `q·k = |q||k|·cos(Δθ)` codifica magnitud y dirección, mientras que el término de Kuramoto aporta alineamiento normalizado solo en fase. El autor no reporta entrenamiento nuevo: los pesos del checkpoint original se reutilizan bit a bit y κ/μ se inicializan a cero. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) zero-shot sobre el pipeline de IndexTTS-2.5, con salida de audio a 22,05 kHz.
- Clonación de voz zero-shot a partir de audio de referencia, heredada del modelo base.
- Generación autorregresiva de códigos semánticos mediante muestreo con `temperature` y `top_p`.
- Decodificación con caché KV (prefill más decodificación token a token), verificada frente a la pasada completa con una diferencia de 4,8e-07.
- Modo físico opcional: al fijar κ y μ a valores no nulos se activa el canal de sincronización de fase y la modulación resonante del FFN.
- Rollback exacto: con κ=μ=0 la salida reproduce bit a bit la del modelo original (23/23 tokens idénticos, logits con diferencia 0,0, WAV con sha256 idéntico).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Clonación de voz zero-shot para doblaje y locución: el modelo sintetiza voz a partir de una referencia de audio usando el pipeline de IndexTTS-2.5, lo que permite generar variantes de una misma voz para distintos guiones sin reentrenamiento.
- Investigación en operadores físicos para arquitecturas de lenguaje: el repositorio incluye la suite de verificación completa y un parche de integración mínimo, de modo que un grupo de investigación puede medir el efecto de κ y μ sobre WER de ASR y similitud de hablante sin tocar los pesos del checkpoint.
- Auditoría de transparencia de sustituciones arquitectónicas: al ofrecer un modo κ=μ=0 bit-exacto, sirve como banco de pruebas para validar que un reemplazo de operador no introduce regresiones numéricas antes de escalar a modelos mayores.
- Generación de audio en entornos con recursos limitados: el autor reporta ejecución del backbone de 0,8B en una RTX 3050 Laptop de 4 GB con pico de memoria de 0,90 GB en bf16, lo que permite experimentar en GPU de consumo.
- Prototipado de sistemas de accesibilidad (lectura de texto a voz) sobre el modelo base, aprovechando la licencia Apache 2.0 para integrarlo en productos propios.
- Estudio de dinámica de muestreo en TTS: al variar κ se desplaza la trayectoria de muestreo completa (a κ=0,05 la secuencia semántica diverge desde el código 8, con 15,1% de acuerdo de prefijo y correlación de onda de 0,005), lo que permite analizar sensibilidad del muestreo a perturbaciones del operador de atención.
- Evaluación comparativa de métricas de calidad de voz: el autor subraya que el término físico debe juzgarse con escucha humana, WER de ASR y similitud de hablante, no con correlación de forma de onda, lo que convierte al modelo en un caso de estudio metodológico.

## Benchmarks y rendimiento

Los datos publicados por el autor se miden sobre el `gpt.pth` real de 0,8B de IndexTTS-2.5 en una RTX 3050 Laptop de 4 GB.

| Criterio | Resultado |
|---|---|
| Alineamiento de pesos | 290 claves `gpt.*` coincidentes; faltan exactamente las 96 claves físicas (123.312 elementos); inesperadas: 0 |
| Equivalencia numérica (fp32, escala pequeña) | Diferencia de `last_hidden_state` = 0,0 |
| Ruta con caché KV | Prefill + decodificación token a token frente a forward completo = 4,8e-07 |
| Escala completa (24 capas / 1280 dim / pesos reales / bf16) | Diferencia = 0,0; memoria pico 0,90 GB |
| Ruta completa de inferencia (`GPT2InferenceModel.generate`) | 23/23 tokens idénticos; diferencia de logits = 0,0 |

| Configuración (audio real, 22,05 kHz, semilla 42) | Códigos semánticos | Duración | Tiempo total | RTF |
|---|---|---|---|---|
| Referencia GPT-2 oficial | 89 | 3,51 s | 59,6 s | 18,0 |
| AetherTTS κ=0 | 89 | 3,51 s | 65,3 s | 18,7 |
| AetherTTS κ=0,05 | 86 | 3,39 s | 70,5 s | 20,8 |

| κ | Desviación relativa | Std de salida | Std del término de fase | Ruta rápida |
|---|---|---|---|---|
| 0,00 | 0 | 0,0692 | 1,517 | activada |
| 0,01 | No disponible (dato truncado en la model card) | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER o similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 0,90 GB en bf16 para el backbone completo de 24 capas y dimensión 1280; el pipeline completo de IndexTTS-2.5 (frontend, códec y vocoder) requiere más memoria, no cuantificada en la model card.
- GPU recomendadas: el autor valida el funcionamiento en una RTX 3050 Laptop de 4 GB; no se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en el rango de 4 GB para el backbone en bf16.
- Opciones de despliegue: el código es PyTorch y se integra mediante un parche mínimo sobre IndexTTS-2.5; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 18,0 en la referencia, 18,7 con κ=0 y 20,8 con κ=0,05; tiempo total de 59,6 s, 65,3 s y 70,5 s respectivamente para una utterance de 3,51 s, 3,51 s y 3,39 s. El término físico añade aproximadamente un 10% de sobrecoste en tiempo total a κ=0,05.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherTTS | ~0,8B | No disponible | Backbone GPT-2 con operadores físicos PMNN sobre IndexTTS-2.5 | Apache 2.0 | Hugging Face (DreamStarPaint/AetherTTS), 0 descargas, 1 like |
| IndexTTS-2.5 (IndexTeam) | ~0,8B en el backbone GPT | No disponible | TTS zero-shot con GPT-2 y códec semántico | No disponible en la información proporcionada | ModelScope (modelo base) |
| Alternativas TTS zero-shot de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa con datos es frente al propio IndexTTS-2.5: a κ=0 la salida es byte a byte idéntica, y a κ=0,05 diverge en códigos semánticos y forma de onda. No se dispone de datos de otros sistemas TTS zero-shot en la información proporcionada.

## Limitaciones y advertencias

- El término físico está desactivado por defecto: el `gpt.pth` oficial no contiene κ ni μ, por lo que tras la carga valen exactamente 0 y el término físico es idénticamente nulo. El repositorio no incluye pesos κ/μ entrenados.
- No es una reescritura libre de componentes Transformer: solo se sustituyen dos operadores nucleares; se mantienen proyecciones QKV y de salida, particionado multi-cabeza, máscara causal, softmax, LayerNorm y conexiones residuales, además del frontend de texto, el códec semántico y el vocoder.
- «Audio distinto» no equivale a «mejor» ni «peor»: cualquier κ no nulo desplaza toda la trayectoria de muestreo (`temperature`/`top_p`), de modo que se obtiene una utterance diferente, no una versión mejorada de la misma. La evaluación debe hacerse con escucha humana, WER de ASR y similitud de hablante, no con correlación de forma de onda.
- Riesgo de alucinación y artefactos de voz: no se documentan métricas de fidelidad, WER ni similitud de hablante para el modo con física activada.
- Idiomas soportados no especificados en la model card; dependen del modelo base IndexTTS-2.5.
- Licencia Apache 2.0 en el repositorio, pero la licencia y condiciones del modelo base IndexTTS-2.5 no se detallan en la información disponible; conviene verificarlas antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta, creado y actualizado el 18 de diciembre de 2026: no hay evidencia de uso en producción ni de validación por terceros.
- El pipeline de Hugging Face no está declarado (`Pipeline: no disponible`), por lo que la integración requiere el parche manual sobre IndexTTS-2.5.
- La tabla de barrido de κ está truncada en la model card (solo se publica la fila κ=0,00 completa y el inicio de κ=0,01), lo que impide evaluar el comportamiento del término físico en todo el rango.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DreamStarPaint/AetherTTS
- Modelo base IndexTTS-2.5 en ModelScope: https://www.modelscope.cn/models/IndexTeam/IndexTTS-2.5
- README en chino referenciado en la model card: README_zh.md (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios de código) en la información proporcionada.
