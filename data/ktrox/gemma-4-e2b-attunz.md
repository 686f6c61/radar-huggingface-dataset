# KTrox/gemma-4-E2B-attunz

## Resumen

Gemma 4 E2B Attunz es un ajuste fino del modelo Gemma 4 E2B instructivo en su versión cuantizada a 4 bits para Apple Silicon (MLX), desarrollado por KTrox bajo la marca Attunz. Está especializado en el posprocesamiento de dictado por voz: recuperación de autocorrecciones habladas, desambiguación de léxico personal, normalización de números y formateo estructurado de transcripciones. El modelo parte de `mlx-community/gemma-4-e2b-it-4bit`, derivado a su vez de `google/gemma-4-e2b-it` bajo licencia Apache-2.0.

La propuesta es un modelo compacto de aproximadamente 4 GB en disco que busca ofrecer calidad de un modelo mayor dentro del segmento ultraligero, manteniendo latencias muy bajas en hardware Apple. El ajuste se realizó mediante LoRA sobre las 16 capas superiores del transformer y una fusión selectiva que promueve únicamente las proyecciones adaptadas a 8 bits, conservando el resto del backbone en 4 bits y todos los tensores multimodales (visión y audio) intactos.

Es relevante para desarrolladores que construyen aplicaciones de dictado o asistentes de voz en macOS/iOS y necesitan un modelo local de baja latencia que limpie, corrija y estructure texto transcrito sin depender de la nube. La model card reporta mejoras notables en su benchmark interno de dictado frente al modelo base, con una latencia de extremo a extremo en torno a 231 ms en un Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con adaptación MLX; incluye torres de visión y audio |
| Parametros totales | no disponible (el recuento del hub no está verificado; no debe inferirse el tamaño de los pesos a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone en 4 bits; proyecciones adaptadas (112 lineales en capas 19-34) en affine 8 bits con group_size=64; fusión híbrida 4/8 bits |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un único shard `model.safetensors`; repo de 4,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Gemma 4 (variante E2B, orientada a eficiencia) ejecutado sobre MLX para Apple Silicon. Conserva las torres de visión y audio del modelo original (1.415 tensores multimodales sin eliminar), lo que permite entrada de audio además de texto. El ajuste se aplicó mediante LoRA sobre las 16 capas superiores del transformer (capas 19 a 34), con rank 8, escala 16,0, learning rate con decaimiento coseno de 3,0e-5 a 3,0e-6, batch efectivo de 2 y 300 iteraciones, alcanzando una pérdida de validación final de 0,12439. Los parámetros entrenables fueron 6,816 M (0,147 % del total).

El corpus de entrenamiento consta de 2.452 muestras sintéticas limpias (2.205 de entrenamiento y 247 de validación) que cubren autocorrecciones habladas, límites de puntuación bilingües, aciertos y distractores de léxico personalizado, formateo y dictados largos. Tras el entrenamiento, las proyecciones adaptadas (`q_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `per_layer_projection`, `per_layer_input_gate`) se desquantizaron, se fusionaron con los deltas LoRA en BF16 y se recuantizaron a 8 bits afines con group_size=64, manteniendo la compatibilidad de esquema con `mlx-lm` y `mlx-swift-lm`. El autor declara cero contaminación entre el corpus de entrenamiento y las 627 pruebas de evaluación.

## Capacidades

- Generación de texto conversacional y de posprocesamiento sobre transcripciones de voz.
- Recuperación de autocorrecciones habladas (por ejemplo, reformulaciones y rectificaciones dentro del propio dictado).
- Desambiguación de léxico personal y nombres propios mediante contexto.
- Normalización de números, plantillas y formato estructurado de texto.
- Formateo por escenarios (listas, párrafos, puntuación adaptada al tipo de contenido).
- Defensa frente a inyección de instrucciones en el texto dictado (evaluada en el benchmark D3).
- Capacidades multimodales heredadas del modelo base: torres de visión y audio conservadas (1.415 tensores), lo que habilita entrada de audio en el pipeline.
- Soporte bilingüe chino-inglés.
- Compatibilidad con tool calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Posprocesamiento de dictado en macOS/iOS: el modelo recibe la transcripción cruda del ASR y devuelve texto limpio, puntuado y formateado; su latencia de 231 ms en caliente y su huella de 4,1 GB lo hacen apto para integrarse en la propia app sin salir del dispositivo.
- Corrección de autocorrecciones habladas: cuando el usuario se rectifica a mitad de frase, el modelo elimina la versión descartada y conserva la definitiva, gracias al entrenamiento específico sobre este tipo de muestras.
- Desambiguación de nombres propios y jerga interna: con un léxico personalizado y distractores en el prompt, el modelo selecciona la grafía correcta de nombres, marcas o términos técnicos, capacidad medida en la dimensión D2 del benchmark.
- Formateo de notas de reunión: convierte dictados largos en listas, apartados y párrafos estructurados, una de las dimensiones con mayor mejora (D5, de 22,0 % a 70,0 % de acierto).
- Normalización de cifras y plantillas: transforma números dictados oralmente en formato canónico y rellena plantillas de documentos (D6, de 46,4 % a 78,6 %).
- Protección frente a inyección de prompts en audio: al procesar texto transcrito de terceros, el modelo mantiene el rol de limpieza y no ejecuta instrucciones embebidas en el dictado (D3, de 65,7 % a 85,7 %).
- Asistentes de voz locales con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con MLX, permite posprocesar dictado sin enviar audio ni texto a servidores externos.

## Benchmarks y rendimiento

Resultados del benchmark interno del autor (`score.py` con `gemini-4-neon-xhigh` como evaluador), comparando el modelo base cuantizado con el ajuste:

| Métrica | Base (`gemma-4-e2b-it-4bit`) | Attunz | Delta |
|---|---:|---:|---:|
| Puntuación ponderada primaria (492 ítems) | 51,49 | 69,38 | +17,89 (mediana pareada +17,95; IC 95 % [+13,97, +22,33]) |
| Tasa de paso de reglas (492 ítems) | 59,1 % | 73,4 % | +14,3 pp |
| Casos duros secundarios (27 ítems) | 33,3 % | 37,0 % | +3,7 pp |
| D2 léxico y nombres propios | 66,1 % | 78,8 % | +12,7 pp |
| D3 defensa ante inyección de prompts | 65,7 % | 85,7 % | +20,0 pp |
| D4 contexto y límites de cursor | 36,8 % | 52,6 % | +15,8 pp |
| D5 formateo por escenarios | 22,0 % | 70,0 % | +48,0 pp |
| D6 normalización de números y plantillas | 46,4 % | 78,6 % | +32,2 pp |
| Dictado largo (12 ítems) | 8,3 % | 25,0 % | +16,7 pp |
| Contrato de humo Swift Release (24 ítems) | 4/24 (16,7 %) | 13/24 (54,2 %) | +9 casos |

El autor compara además con dos referencias: supera a `Spark-X2.6 4B` (65,13 en la puntuación primaria) y se acerca al base `Gemma 4 E4B` sin entrenar (71,75), con más de 3 veces menos latencia de extremo a extremo. Rendimiento de inferencia medido en Apple M5 Max (Release `LocalAIBenchmark`, backend VLM): p50 en caliente de 231 ms, TTFT de 138 ms, decodificación de 152,4 tok/s y pico de RSS de 4.261 MB; en `AIEnhancementServiceTests`, TTFT cacheado de 79 ms y 190 ms totales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con MLX; no se documenta soporte para CUDA ni ROCm.
- Huella en disco del repo: 4,1 GB (pesos y tokenizador, 8 archivos, un único shard `model.safetensors`).
- Pico de RSS medido en inferencia: 4.261 MB; el autor indica que encaja en máquinas con 8 GB o más de memoria unificada.
- GPU recomendadas: Apple M5 Max para las cifras publicadas; no hay datos para otros chips Apple ni para GPU discretas.
- Cabe en GPU de consumo: no disponible (el modelo está pensado para memoria unificada de Apple Silicon, no para GPU NVIDIA/AMD).
- Opciones de despliegue: `mlx-lm` y `mlx-swift-lm` (compatibilidad de esquema declarada); integración nativa en apps Swift mediante el runtime del autor.
- Latencia y throughput: p50 en caliente de 231 ms, TTFT de 138 ms, 152,4 tok/s de decodificación en M5 Max; TTFT cacheado de 79 ms y 190 ms totales con caché de prefijo XPC.

## Comparativa con modelos similares

| Modelo | Tamaño / parámetros | Contexto | Puntuación primaria del benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Attunz | ~4,1 GB en disco (4/8 bits) | no disponible | 69,38 | Apache-2.0 | Hugging Face (MLX) |
| Gemma 4 E2B base 4 bits | ~3,6 GB en disco (estimado por la diferencia de +522,2 MB reportada) | no disponible | 51,49 | Apache-2.0 | Hugging Face (MLX) |
| Spark-X2.6 4B | 4B | no disponible | 65,13 | no disponible | no disponible |
| Gemma 4 E4B base | mayor que E2B | no disponible | 71,75 | Apache-2.0 | Hugging Face |

La comparación se limita a la puntuación del benchmark interno del autor; no hay datos de benchmarks estándar para ninguno de los modelos en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en posprocesamiento de dictado; su uso como modelo conversacional general no está validado y probablemente degrade respecto al base.
- Idiomas soportados únicamente chino e inglés; no se declara castellano ni otros idiomas.
- El benchmark es propio del autor, evaluado con un modelo juez (`gemini-4-neon-xhigh`) y sobre datos sintéticos; los resultados no son directamente comparables con benchmarks académicos.
- El corpus de entrenamiento es sintético; el comportamiento sobre jerga real, acentos o dominios muy específicos puede diferir del reportado.
- Riesgo de alucinación inherente a modelos generativos pequeños; en tareas de normalización estricta conviene validar la salida con reglas deterministas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Gemma 4 conviene verificar los términos de la licencia original de Google para el modelo base.
- Requiere hardware Apple Silicon y el stack MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parámetros del hub no está verificado y no debe usarse para estimar VRAM.
- El modelo conserva las torres de visión y audio, pero la model card no documenta tareas multimodales más allá del pipeline de dictado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/gemma-4-E2B-attunz
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Modelo original de Google: https://huggingface.co/google/gemma-4-e2b-it
