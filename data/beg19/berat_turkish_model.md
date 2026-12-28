# BEG19/Berat_Turkish_Model

## Resumen

Berat_Turkish_Model es un modelo de lenguaje base de 124,28 millones de parámetros, entrenado desde cero y exclusivamente en turco por BERAT EGEMEN GÖK (usuario de Hugging Face BEG19). Tanto el tokenizador (BPE byte-level de 32.768 piezas) como los pesos se han entrenado específicamente para este proyecto, sin partir de inicializaciones de modelos existentes. Su propósito es servir como base preentrenada para generar texto en turco y como punto de partida para ajuste fino posterior.

El modelo sigue una arquitectura Llama de tipo decoder-only con 14 capas, dimensión oculta de 768, 12 cabezas de atención y ventana de contexto de 2.048 tokens. Se ha entrenado sobre 4,70 mil millones de tokens procedentes de Wikipedia en turco y del subconjunto turco de FineWeb2-HQ, utilizando una única NVIDIA A100-SXM4 de 40 GB durante 13,4 horas.

Su relevancia radica en ser un ejemplo reproducido de entrenamiento from-scratch para un idioma de recursos medios como el turco, con licencia Apache 2.0 y pesos en safetensors, lo que permite inspeccionarlo, reproducirlo y reutilizarlo en investigación y en desarrollos comerciales sin restricciones de licencia. No obstante, al ser un modelo base sin instrucción, no está preparado para chat ni para seguimiento de órdenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 124.278.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de estilo Llama con 14 capas, dimensión oculta de 768, dimensión de la capa feed-forward de 2.048, 12 cabezas de atención y embeddings atados entre entrada y salida. Incorpora RMSNorm para normalización, codificación posicional rotatoria (RoPE) y activación SwiGLU. El tokenizador es un BPE byte-level de 32.768 piezas entrenado desde cero con reglas de segmentación adaptadas al turco: no aplica reglas de abreviaturas del inglés y conserva los sufijos junto al apóstrofo, como en `Ankara'da`.

El entrenamiento se realizó sobre 2.000 millones de tokens únicos (0,21 mil millones de Wikipedia en turco bajo licencia CC BY-SA 3.0 / GFDL y 1,79 mil millones de FineWeb2-HQ tur_Latn bajo ODC-By 1.0), con aproximadamente 2,4 pasadas sobre el corpus y un 0,1 % de documentos reservados para validación. Se usó AdamW (β₁ 0,9, β₂ 0,95, weight decay 0,1), clipping de gradiente 1,0, pico de learning rate 0,001 con 200 pasos de calentamiento, esquema warmup-stable-decay con reducción de tipo 1−√ en el último 20 % del entrenamiento, batch de 524.288 tokens por paso y 8.972 pasos totales en precisión mixta bf16 con PyTorch y Transformers. La pérdida final de entrenamiento fue 3,058 y la de validación 2,923. No se documenta ningún proceso de RLHF, DPO ni ajuste instructivo.

## Capacidades

- Generación de texto en turco: continuación de texto coherente a nivel de frase y párrafo en dominios cubiertos por el corpus (enciclopédico y web).
- Modelo base: está optimizado para continuación de texto, no para seguir instrucciones ni mantener conversaciones.
- Capacidad multilingüe: limitada al turco; no se ha entrenado en otros idiomas y no se documenta transferencia multilingüe.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni evaluación.
- Generación de código: no se documenta; el corpus no incluye fuentes de código.
- Tool calling y function calling: no disponibles; no es un modelo instructivo ni de agentes.
- Visión, audio y multimodalidad: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible; la model card no lo menciona.

## Casos de uso

- Punto de partida para ajuste fino instructivo en turco: el modelo está preentrenado en el idioma y se puede aplicar SFT para construir un asistente conversacional turco con un coste de entrenamiento bajo.
- Evaluación de tokenizadores en turco: el BPE de 32.768 piezas con reglas específicas para sufijos permite analizar la eficiencia de compresión y la calidad de la segmentación en morfología aglutinante turca.
- Experimentos de scaling laws y reproducibilidad: con un corpus de 2.000 millones de tokens, 8.972 pasos y una A100, sirve como referencia reproducible en el estudio de dinámicas de entrenamiento desde cero en idiomas de recursos medios.
- Generación de texto para completar artículos o textos descriptivos: puede ampliar fragmentos de texto enciclopédico con un contexto de 2.048 tokens y parámetros de muestreo como `temperature=0.8`, `top_p=0.95` y `repetition_penalty=1.1`.
- Base para modelos de dominio específico: al ser un modelo pequeño y rápido, resulta adecuado para ajustar sobre corpus jurídicos, educativos o periodísticos en turco y desplegarse en entornos con pocos recursos.
- Prototipado de pipelines de generación con la librería `transformers` o `text-generation-inference`: su tamaño de 0,2 GB en el repositorio y su compatibilidad con el ecosistema estándar facilitan integraciones en entornos de investigación y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de entrenamiento y validación (3,058 y 2,923 respectivamente), sin evaluaciones en MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM para inferencia: en bfloat16 los 124,28 millones de parámetros ocupan aproximadamente 0,25 GB de pesos; con caché KV para contextos de 2.048 tokens el consumo total queda por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con soporte de bf16 o fp16, incluida la propia A100-SXM4 de 40 GB usada para entrenar; también funciona en tarjetas de gama inferior.
- GPU de consumo: cabe holgadamente en GPUs integradas, tarjetas con 4 GB o menos, e incluso en CPU para inferencia básica.
- Opciones de despliegue: `transformers` (documentado en la model card, con `dtype=` a partir de transformers 4.56), `pipeline("text-generation")` y, por compatibilidad de etiquetas, `text-generation-inference` y endpoints compatibles.
- Latencia y throughput: no se han publicado mediciones. El entrenamiento consumió 13,4 horas en una A100-SXM4 de 40 GB para 8.972 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| Berat_Turkish_Model | 124,28 M | 2.048 | 4,70 mil millones de tokens, turco only | Apache 2.0 | Base, from-scratch |
| GPT-2 (124M) | 124 M | 1.024 | Inglés, no documentado here | MIT (según publicación) | Referencia arquitectónica de tamaño similar; no específico de turco |
| TinyLlama-1.1B | 1,1 mil millones | 2.048 | 3 billones de tokens, inglés/chino | Apache 2.0 | Modelo base multilingüe más grande |

No se dispone de comparativas publicadas con otros modelos base centrados en turco dentro de la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base y no ha recibido ajuste instructivo ni de chat: no responde a órdenes, no sigue instrucciones y produce continuación libre de texto.
- Tamaño reducido: el conocimiento factual es limitado y la probabilidad de generar contenido erróneo o inventado es alta, como admite la propia model card.
- Sesgos de datos: puede reflejar sesgos e incluso contenidos inapropiados presentes en el corpus web y en Wikipedia en turco.
- Mono-idioma: solo turco; no se garantiza comportamiento en otros idiomas ni en scripts fuera del alfabeto latino.
- Contexto limitado a 2.048 tokens: no apto para tareas que exijan ventanas largas.
- No verificado de forma sistemática: no se han publicado evaluaciones, por lo que no se recomienda su uso en decisiones importantes sin validación humana.
- Licencia: los pesos son Apache 2.0, pero los datos subyacentes tienen sus propias licencias (CC BY-SA 3.0 / GFDL para Wikipedia y ODC-By 1.0 para FineWeb2-HQ), lo que puede condicionar la atribución derivada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BEG19/Berat_Turkish_Model
- Dataset Wikipedia en turco: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
