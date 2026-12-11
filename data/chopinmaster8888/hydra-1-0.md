# ChopinMaster8888/Hydra-1.0

## Resumen

Hydra-1.0 es un modelo de lenguaje causal de 360 millones de parámetros especializado en razonamiento paso a paso, desarrollado por el usuario ChopinMaster8888 (firmado como Matterhorn3838 en la model card) y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino supervisado (SFT) de HuggingFaceTB/SmolLM2-360M sobre un subconjunto filtrado y ordenado por currículum del dataset open-thoughts/OpenThoughts-114k, con el objetivo de que el modelo descomponga problemas de matemáticas, ciencia y lógica en bloques estructurados de pensamiento y solución antes de emitir una respuesta final.

El modelo emplea delimitadores de turno ChatML junto con tokens de razonamiento dedicados (begin_of_thought, end_of_thought, begin_of_solution, end_of_solution), lo que permite separar explícitamente la cadena de pensamiento de la respuesta final y facilita la extracción programática de resultados mediante el formato \boxed{}. Su ventana de contexto está limitada a 2.048 tokens, coherente con el tamaño del modelo y con el régimen de entrenamiento.

Su relevancia actual radica en el interés por modelos de razonamiento ligeros que puedan ejecutarse en dispositivos de borde o en GPUs de consumo, sirviendo como punto de partida para experimentación con cadenas de pensamiento y como checkpoint base para etapas posteriores de post-entrenamiento (RFT, DPO o alineamiento específico de dominio). Con solo 51 descargas y 1 like en el momento de la consulta, es un modelo de nicho y de reciente creación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de SmolLM2-360M) |
| Parámetros totales | 361.824.960 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el autor documenta fp16 y fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Hydra-1.0 es un transformer causal decoder-only heredado de SmolLM2-360M, sin modificaciones arquitectónicas estructurales más allá de la ampliación del vocabulario con seis tokens especiales: los delimitadores ChatML (im_start, im_end) y los tokens de razonamiento (begin_of_thought, end_of_thought, begin_of_solution, end_of_solution). El ajuste fino se realizó sobre un subconjunto de 3.243 ejemplos de alta señal seleccionados entre 18.992 conversaciones candidatas de OpenThoughts-114k, con secuencias filtradas entre 256 y 2.048 tokens para evitar truncar las soluciones finales en formato \boxed{} y ordenadas de menor a mayor longitud para aplicar aprendizaje por currículum.

El entrenamiento empleó precisión mixta fp16 con pesos maestros en float32, 3 épocas, tamaño de lote efectivo de 64 (batch de 1 por dispositivo con 32 pasos de acumulación de gradiente en 2 GPUs), tasa de aprendizaje 4e-5 con scheduler coseno y 10 pasos de calentamiento, optimizador adamw_bnb_8bit y ruido NEFTune con alpha 5.0. Se aplicó enmascaramiento de pérdida solo sobre los tokens de completación, de modo que los gradientes actualizan exclusivamente los tramos de razonamiento y solución del asistente. El total fue de 153 pasos, aproximadamente 15-20 minutos sobre 2 GPUs NVIDIA T4. No se documenta ninguna innovación en decodificación (sin decodificación especulativa ni atención lineal).

## Capacidades

- Generación de texto y razonamiento paso a paso mediante cadenas de pensamiento estructuradas en bloques de pensamiento y solución.
- Resolución de problemas verbales de matemáticas de nivel escolar y álgebra introductoria de competición.
- Razonamiento científico y lógico de introducción, orientado a preguntas de opción múltiple y problemas descompuestos.
- Formato de respuesta controlado: emisión de la respuesta final dentro de \boxed{} para su extracción programática.
- Soporte de plantilla de conversación ChatML con turnos de sistema, usuario y asistente.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking nativo más allá de los tokens de razonamiento propios.
- Uso previsto como checkpoint base para SFT adicional, RFT, DPO o alineamiento de dominio.

## Casos de uso

- Experimentación con cadenas de pensamiento en local: el modelo cabe en cualquier GPU de consumo y permite iterar sobre plantillas de razonamiento estructurado con los tokens de pensamiento y solución, sin necesidad de infraestructura en la nube.
- Resolución de problemas verbales de matemáticas en entornos educativos: puede descomponer ejercicios de aritmética y álgebra introductoria en pasos intermedios y devolver la respuesta en \boxed{}, lo que facilita la validación automática por parte de un corrector.
- Generación de datos sintéticos de razonamiento: al ser un checkpoint SFT entrenado sobre OpenThoughts, puede emplearse para producir trazas de razonamiento que alimenten pipelines de destilación o de rechazo-muestreo en modelos mayores.
- Base para post-entrenamiento de dominio: sirve como punto de partida para aplicar DPO o RFT sobre datos específicos (por ejemplo, razonamiento científico de nivel ARC) aprovechando que su licencia Apache 2.0 permite uso comercial y modificación.
- Prototipado en dispositivos de borde: con 361 millones de parámetros y un checkpoint de aproximadamente 725 MB en fp16, es viable desplegarlo en entornos con recursos limitados para asistentes de razonamiento offline.
- Evaluación comparativa de técnicas de SFT: su receta de entrenamiento documentada (currículum, enmascaramiento de completación, NEFTune) lo convierte en un caso de referencia reproducible para estudiar el efecto de estas técnicas en modelos pequeños.
- Filtrado y verificación de respuestas matemáticas: la separación explícita entre pensamiento y solución permite integrar el modelo en pipelines donde un verificador simbólico comprueba el resultado final extraído del bloque de solución.

## Benchmarks y rendimiento

El autor declara evaluación con lighteval sobre GSM8K (0-shot), MATH-500 (0-shot), IFEval (0-shot), ARC-Challenge, ARC-Easy, MMLU, MMLU-Pro, HellaSwag, WinoGrande, TruthfulQA (MC), BBH, GPQA-Diamond y MuSR, empleando decodificación greedy (temperatura 0.0, max_new_tokens 1024) para las tareas generativas. Sin embargo, en la información proporcionada no se incluyen los valores numéricos de dichos benchmarks.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7-1 GB de pesos más overhead de activaciones y caché KV; en la práctica menos de 2 GB para contextos de 2.048 tokens.
- VRAM estimada en fp32: aproximadamente 1,5 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó sobre 2x NVIDIA T4, por lo que T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe holgadamente en GPU de consumo, incluidas GPUs de portátil con 6-8 GB e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag declarado), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque no se documenta su publicación.
- Latencia y throughput estimados: no disponible; el autor solo reporta tiempos de entrenamiento (15-20 minutos en 2x T4 para 153 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1.0 | 361,8 M | 2.048 | SFT de razonamiento sobre SmolLM2-360M | Apache 2.0 | Hugging Face (51 descargas) |
| SmolLM2-360M (base) | 361,8 M | 8.192 (según model card original de SmolLM2) | Modelo base generalista | Apache 2.0 | Hugging Face (ampliamente adoptado) |
| SmolLM2-360M-Instruct | 361,8 M | 8.192 (según model card original de SmolLM2) | Ajuste instruct generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 | Instruct generalista multilingüe | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y parámetros de los modelos comparables corresponden a sus fichas públicas habituales; los valores de rendimiento comparado no están disponibles en la información proporcionada. Hydra-1.0 reduce el contexto respecto a su base (2.048 frente a los 8.192 típicos de SmolLM2) porque el ajuste se realizó con longitud máxima de 2.048 tokens.

## Limitaciones y advertencias

- Capacidad de parámetros limitada: con 360 M de parámetros el recuerdo factual es escaso y puede cometer errores aritméticos o lógicos en problemas de varios pasos.
- Riesgo de alucinación y sobre-razonamiento: al estar entrenado para generar bloques de pensamiento extensos, puede producir pasos intermedios plausibles pero incorrectos o entrar en bucles con indicaciones ambiguas.
- Sesgos heredados del corpus de preentrenamiento de SmolLM2-360M y de los datos de destilación de OpenThoughts-114k.
- Contexto limitado a 2.048 tokens: las entradas más largas quedan fuera de alcance y el modelo no está pensado para recuperación de conocimiento de dominio abierto.
- Idioma limitado al inglés; no se declaran capacidades en castellano ni en otros idiomas.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica; tampoco es adecuado para tareas que requieran conocimiento actualizado del mundo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor recomienda verificar programáticamente las salidas (extracción de \boxed{} o votación por mayoría) y no desplegar sin supervisión humana en flujos críticos.
- Advertencia de trazabilidad: el código de ejemplo de la model card referencia el identificador Matterhorn3838/SmolLM2-360M-OpenThoughts-v1, distinto del ID del repositorio ChopinMaster8888/Hydra-1.0; conviene comprobar que se carga el checkpoint correcto.
- Modelo de nicho con muy poca adopción (51 descargas, 1 like) y sin resultados numéricos de benchmarks publicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-1.0
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/1910.09700
- DOI asociado: https://doi.org/10.57967/hf/12297
