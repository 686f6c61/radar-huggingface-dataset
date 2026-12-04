# autotrust/inkling-2-mini-concise

## Resumen

inkling-2-mini-concise es un checkpoint derivado de thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text desarrollado por Thinking Machines. La variante la publica el usuario autotrust en Hugging Face y su objetivo es concreto: reducir el exceso de razonamiento (overthinking) del modelo original, que segun su propia model card tendia a quedarse atrapado en bucles de razonamiento largos o a re-verificar su trabajo sin avanzar. El resultado es un modelo que piensa entre un 6 % y un 15 % menos de tokens en las pruebas realizadas, sin perdidas significativas de precision.

Tecnicamente no es un fine-tuning ni un reentrenamiento: es una edicion de pesos de rango uno y sin gradientes (weight-space programming). Se lee una direccion a partir de las activaciones internas del propio modelo y se compila en seis matrices de pesos de las capas de atencion de la seccion coda. Todo lo demas es identico byte a byte al modelo base, incluidos los expertos en NVFP4/MXFP8, el especulador DSpark y la torre de vision.

Con 26.388.646.440 parametros totales y un repositorio de 20,3 GB, el modelo hereda la licencia Apache-2.0 del base y esta pensado para despliegues con vLLM en hardware Blackwell o, con ajustes, en Hopper. Es relevante ahora porque demuestra que se puede modificar el comportamiento de razonamiento de un modelo grande con una intervencion minima y reproducible, sin reentrenar y sin tocar el resto de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con nucleo en bucle (looped-transformer) y mezcla de expertos (MoE); torre de vision; especulador DSpark |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan un maximo de 32k tokens) |
| Tipos de cuantizacion | pesos en BF16 para las capas editadas; expertos en NVFP4/MXFP8; tag 8-bit y modelopt; sin recuantizacion respecto al base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta ademas a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (model-wsp-edit.safetensors y model-stripped.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con un nucleo en bucle: las capas 6 a 17 se ejecutan tres veces por token, mientras que las capas 18 a 23 (la seccion coda) se ejecutan una sola vez. Incorpora mezcla de expertos con pesos en NVFP4/MXFP8, una torre de vision para entrada de imagenes y un especulador DSpark para decodificacion especulativa. Esta variante no entrena: aplica una edicion de pesos de rango uno sobre las seis matrices `model.llm.layers.{18..23}.attn.wo_ud.weight`, es decir, la proyeccion de salida de la atencion de las capas coda.

La edicion sigue la formula `W ← W + α · n · d″ uᵀ / ‖u‖²` con α = 0,1, donde `d` es la direccion de "a punto de terminar de pensar", calculada como la media del estado residual parcial sobre los ultimos 48 tokens de razonamiento menos el resto del razonamiento, medida sobre 283 trazas de MATH-train de nivel 5. Se elimina la componente de `d` alineada con una direccion de seguimiento de instrucciones (IFEval menos razonamiento de codigo) y se corrige por la convolucion corta de atencion (`attn_sconv`). El tamano relativo de la modificacion es de 0,14 a 0,29 % por capa. El nucleo en bucle no se toca y el resto de tensores permanece identico al original.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto) gracias a la torre de vision y al pipeline image-text-to-text.
- Modo de razonamiento (thinking) con etiquetas think y un parametro `reasoning_effort` con valor por defecto 0,9.
- Razonamiento mas conciso: reduce el numero de tokens de pensamiento entre un 6 % y un 15 % segun la tarea.
- Rendimiento en codigo y matematicas: evaluado en LiveCodeBench v6 y en tareas de codigo, matematicas y ciencia.
- Seguimiento de instrucciones: evaluado en IFBench, con una ligera perdida de 2 puntos en la configuracion conservadora.
- Capacidades de conocimiento cientifico: evaluado en GPQA Diamond.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: tag endpoints_compatible.

## Casos de uso

- Razonamiento cientifico con presupuesto de tokens ajustado: en tareas tipo GPQA Diamond el modelo mantiene o mejora la precision (+1,5 puntos) con un 7,8 % menos de tokens de pensamiento, lo que reduce coste por consulta en entornos de investigacion.
- Generacion de codigo en produccion: en LiveCodeBench v6 mejora 2,3 puntos y recorta un 5,7 % los tokens, util para pipelines de generacion y revision de codigo donde la latencia importa.
- Evaluacion de problemas matematicos de nivel alto: el modelo se selecciono sobre trazas de MATH-train de nivel 5, por lo que es adecuado para tutoria o resolucion asistida de problemas matematicos complejos.
- Sistemas de razonamiento con limite de contexto: al reducir los tokens de pensamiento, disminuye la probabilidad de truncar la respuesta en ventanas de 32k tokens (de 42 a 40 casos truncados en GPQA, de 53 a 48 en LiveCodeBench).
- Despliegue de alto rendimiento con vLLM: con decodificacion agregada de 3,6 a 5,3 mil tokens por segundo en una H200 con 100 a 256 peticiones concurrentes, encaja en servicios de inferencia con alta concurrencia.
- Sustitucion directa del modelo base: al ser identico byte a byte salvo seis tensores, se puede desplegar con el mismo contenedor y la misma configuracion, lo que simplifica la migracion en sistemas ya en produccion con Inkling-2-Mini.
- Analisis de documentos con imagen y texto: al conservar la torre de vision intacta, sirve para tareas de comprension de documentos escaneados o capturas con razonamiento posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor, con vLLM, thinking activado (`reasoning_effort` 0,9), temperatura 0,9, maximo 32k tokens y una H200. Δ calculado por pares de problema con intervalo de confianza bootstrap al 95 %.

| Benchmark | Base | concise (α=0,1) | Δ precision [IC 95 %] | Δ tokens de pensamiento [IC 95 %] | Truncados a 32k |
|---|---|---|---|---|---|
| GPQA Diamond (198 × 2) | 80,8 | 82,3 | +1,5 [−1,0, +4,0] | −7,8 % [−12,9, −2,8] | 42 → 40 |
| LiveCodeBench v6 (175, 2025-01 a 2025-04) | 65,1 | 67,4 | +2,3 [−2,9, +7,4] | −5,7 % [−10,7, −0,7] | 53 → 48 |
| IFBench (300, loose) | 78,3 | 76,3 | −2,0 [−6,7, +2,3] | −14,5 % [−22,7, −5,6] | 4 → 4 |
| 13 tareas held-out de codigo, matematicas y ciencia × 3 | 35/39 | 36/39 | +2,6 [−5,1, +10,3] | −13,3 % [−21,6, −1,7] | 0 → 0 |

Tokens de pensamiento medios, base a concise: GPQA 11.207 a 10.332; LiveCodeBench 14.775 a 13.930; IFBench 4.998 a 4.273; tareas held-out 8.093 a 7.019.

Barrido de α realizado por el autor (columnas de precision como Δ frente al base):

| α | GPQA | LCB v6 | IFBench | held-out (de 39) | Tokens de pensamiento (GPQA / LCB / IFBench / held-out) |
|---|---|---|---|---|---|
| 0,1 (este modelo) | +1,5 | +2,3 | −2,0 | 36 | −8 % / −6 % / −15 % / −13 % |
| 0,2 | +2,5 | +3,4 | −4,7 | 34 | −10 % / −9 % / −31 % / −21 % |
| 0,25 | +1,8 | +2,9 | −5,3 | 34 | −12 % / −14 % / −35 % / −35 % |
| 0,275 | +2,3 | +2,3 | −5,3 | 31 | −13 % / −13 % / −35 % / −45 % |
| 0,5 | +1,5 | −6,9 | −15,3 | 26 | −42 % / −63 % / −63 % / −59 % |
| 0,7 | −16,7 | −29,1 | −33,0 | 17 | −82 % / −93 % / −85 % / −83 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,3 GB en safetensors con las capas editadas en BF16 y los expertos en NVFP4/MXFP8; el autor no publica una cifra de VRAM pico.
- GPU recomendadas: Blackwell (DGX Spark) con la imagen oficial `vllm/vllm-openai:inkling-2-mini`; tambien funciona en Hopper (H100/H200) con ajustes.
- Ajuste necesario en Hopper: la imagen oficial en el commit 7cb5dae incluye kernels MoE solo para SM100, por lo que el autor uso `_moe_C_stable_libtorch.abi3.so` de la imagen `vllm/vllm-openai:nightly-x86_64` (2026-11-21, SM90) y redirigio `ops/conv_mix.py` a su ruta de respaldo SM12x para SM90.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `vllm serve autotrust/inkling-2-mini-concise --reasoning-parser inkling`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en una H200, decodificacion agregada de aproximadamente 3,6 a 5,3 mil tokens por segundo con 100 a 256 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| autotrust/inkling-2-mini-concise (este) | 26,4 mil millones | no disponible (evals a 32k) | Apache-2.0 | Edicion de pesos para reducir overthinking; GPQA 82,3; LCB v6 67,4 |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 mil millones | no disponible | Apache-2.0 | GPQA 80,8; LCB v6 65,1; tiende a bucles de razonamiento largos |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- La edicion es una intervencion sobre pesos, no un entrenamiento: no hay datos de fine-tuning ni garantia de generalizacion fuera de los benchmarks evaluados.
- IFBench empeora 2,0 puntos (de 78,3 a 76,3), con un intervalo de confianza que incluye cero pero con tendencia negativa; el seguimiento de instrucciones es el punto mas fragil.
- No escalar α por encima de 0,25: a 0,5 la precision cae de forma severa y a 0,7 el modelo pierde entre 16,7 y 33 puntos segun el benchmark.
- La seleccion de α se hizo sobre MATH-train y se confirmo en benchmarks; las tareas held-out nunca se usaron para seleccion, pero el conjunto de evaluacion es limitado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base conserva su comportamiento en ese aspecto.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Restricciones de uso: ademas de Apache-2.0, el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines.
- En Hopper el despliegue requiere parches manuales (kernel MoE de SM90 y ruta de respaldo de `conv_mix.py`); no es una instalacion directa con la imagen oficial.
- Sesgos conocidos: no disponible.
- El repositorio se distribuye en dos safetensors (`model-wsp-edit.safetensors` y `model-stripped.safetensors`); hay que cargar ambos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autotrust/inkling-2-mini-concise
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Archivos de la edicion (directions.npz, hook de captura vLLM y scripts): carpeta `edit/` del repositorio en Hugging Face
- Referencia metodologica: weight-space programming (Takehi et al., 2026) y replicacion con coincidencia de norma de Concept Country (2026); no se proporcionan URL directas
