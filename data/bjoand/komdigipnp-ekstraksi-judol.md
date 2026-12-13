# Bjoand/KomdigiPNP-ekstraksi-judol

## Resumen

KomdigiPNP Ekstraksi Judol es un adaptador LoRA de extraccion de entidades especializado en comentarios en indonesio sobre juego online ilegal (judol). Lo desarrolla el usuario Bjoand sobre el modelo base Qwen3-4B-Base, y su funcion no es clasificar comentarios, sino extraer dos categorias estructuradas: nombres de sitios u operadores de apuestas como `keywords` y terminos de apuesta, invitaciones, ofertas o afirmaciones promocionales como `remarks`. Cada categoria se devuelve en pares de arrays `*_raw` (cita literal) y `*_clean` (forma normalizada), alineados por indice.

El modelo resuelve un problema concreto de moderacion de contenido y analisis de fraude: identificar menciones de operadores de juego ilegal en hilos de comentarios sin marcar como promocion las quejas de usuarios que mencionan el mismo operador. Se presenta como la version v12 de una serie de iteraciones, entrenada con QLoRA de 4 bits sobre el checkpoint de Unsloth del base, y publicada unicamente como pesos de adaptador (0,1 GB) que requieren cargar el modelo base completo por separado.

La relevancia es acotada y practica: es una herramienta de extraccion de informacion en un dominio muy especifico (indonesio, apuestas online) con metricas de evaluacion publicadas sobre un conjunto de test de 977 ejemplos. No es un modelo de proposito general ni un clasificador de toxicidad, y su licencia no esta declarada en el repositorio, aunque el base upstream es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el base |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base Qwen3-4B ronda los 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento uso secuencias de 2.048 tokens) |
| Tipos de cuantizacion | Adaptador en safetensors; base entrenado con QLoRA de 4 bits (bnb-4bit); inferencia de ejemplo en BF16 |
| Idiomas soportados | Indonesio (id) |
| Licencia | No disponible en el repositorio; el base upstream Qwen3-4B-Base es Apache 2.0 (incluido en LICENSE.upstream) |
| Formato de pesos | safetensors (adapter_model.safetensors, pesos LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizo mediante SFT con QLoRA de 4 bits: rank 16, alpha 32, 2 epocas, learning rate 2e-4 y longitud de secuencia de 2.048 tokens. El run se denomina `qwen3_4b_base_sft_splits_90_10_v12` y uso 8.296 ejemplos de entrenamiento, 1.084 de validacion y 977 de test. El adaptador se entreno sobre la variante 4-bit de Unsloth del base, pero la inferencia de referencia se hace cargando el base en BF16 y aplicando el adaptador con PEFT.

La innovacion tecnica principal no esta en la arquitectura, sino en el diseno de la salida: el modelo genera JSON con arrays emparejados `keywords_raw`/`keywords_clean` y `remarks_raw`/`remarks_clean`, donde cada elemento raw es una cita exacta del comentario y su pareja clean es la forma normalizada. La model card indica explicitamente que el modelo no es un clasificador y que las quejas que mencionan un operador no se marcan como promocion. El tokenizer y la plantilla ChatML se cargan desde el repositorio del adaptador, y el system prompt se distribuye como fichero `system_prompt.txt`.

## Capacidades

- Extraccion de entidades en indonesio: identifica nombres de sitios y operadores de juego online como `keywords`.
- Deteccion de terminos de apuesta, invitaciones, ofertas y afirmaciones promocionales como `remarks`.
- Salida JSON estructurada con arrays paralelos raw/clean alineados por indice.
- Diferenciacion entre mencion y promocion: una queja que cita un operador no se etiqueta como claim promocional.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`).
- No soporta tool calling ni function calling de forma declarada.
- No se documentan capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al indonesio.

## Casos de uso

- Moderacion de comentarios en foros y redes: el modelo procesa cada comentario y devuelve los operadores citados y los terminos promocionales, lo que permite priorizar revision humana sobre los que contienen `remarks` no vacios en lugar de sobre todas las menciones.
- Deteccion de promocion encubierta de apuestas: al separar `keywords` de `remarks`, un comentario que solo menciona un sitio dentro de una queja no dispara la alerta de promocion, reduciendo falsos positivos en colas de moderacion.
- Analisis de fraude y monitorizacion de marca: agregar los `keywords_clean` extraidos de miles de comentarios permite construir un inventario de operadores mencionados y su frecuencia sin etiquetado manual.
- Enriquecimiento de datasets para entrenamiento posterior: las parejas raw/clean sirven como datos de supervision para normalizar variantes ortograficas de nombres de sitios y terminos de apuesta.
- Construccion de pipelines de extraccion en tiempo casi real: al ser un adaptador LoRA sobre un base de 4B, puede desplegarse con vLLM o TGI en una sola GPU y procesar lotes de comentarios con `do_sample=False` para salidas deterministas.
- Investigacion sobre contenido de juego ilegal: extraer terminos promocionales y operadores de corpus de comentarios indonesios para estudios de propagacion o de eficacia de campanas de moderacion.
- Filtrado previo en sistemas de atencion al cliente o comunidades: marcar comentarios que contienen ofertas de apuestas antes de que lleguen a moderadores humanos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 977 ejemplos de test:

| Metrica | Score |
|---|---:|
| JSON valido | 99,80% |
| Esquema valido | 99,80% |
| Pares raw/clean alineados | 97,65% |
| Coincidencia completa | 66,94% |
| F1 strict `keywords_clean` | 94,57% |
| F1 strict `remarks_clean` | 77,49% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el base Qwen3-4B completo para inferencia.
- VRAM estimada para el base en BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- En cuantizacion de 4 bits del base, la huella de pesos baja a unos 2,5-3 GB, permitiendo inferencia en GPUs consumer de 8 GB.
- GPUs recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090 (24 GB) para BF16 comodo; RTX 3090 o 4080 para 4 bits.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con el base cuantizado a 4 bits.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp si se convierte el base a GGUF y se aplica el adaptador compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP Ekstraksi Judol (este) | Base 4B + LoRA | No disponible | Extraccion de entidades judol en indonesio | No disponible (base Apache 2.0) | Hugging Face, pesos de adaptador |
| Qwen3-4B-Base | ~4B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas de extraccion de entidades en indonesio | No disponible | No disponible | NER generico | No disponible | No disponible |

No se dispone de comparaciones de rendimiento con otros modelos especializados en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en indonesio; no se garantiza comportamiento en otros idiomas.
- El modelo no es un clasificador: no debe usarse como unica base para decisiones de moderacion, tal como advierte el propio autor.
- La coincidencia completa es del 66,94%, lo que implica que en un tercio de los casos la salida no coincide exactamente con la referencia; el F1 de `remarks_clean` (77,49%) es notablemente inferior al de `keywords_clean` (94,57%).
- Riesgo de alucinacion en las citas raw: aunque el 97,65% de los pares estan alineados, conviene validar que cada `*_raw` sea substring exacto del comentario original.
- La licencia del adaptador no esta declarada; para uso comercial debe verificarse con el autor, aunque el base upstream es Apache 2.0.
- El contexto de entrenamiento fue de 2.048 tokens; comentarios mas largos pueden degradar la extraccion.
- No se publican datos crudos ni predicciones por comentario, solo el informe agregado de metricas.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4-bit de Unsloth usada en entrenamiento: https://huggingface.co/unsloth/Qwen3-4B-Base-unsloth-bnb-4bit
- System prompt: https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol/blob/main/system_prompt.txt
- Licencia upstream: https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol/blob/main/LICENSE.upstream
- Informe de metricas: https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol/blob/main/evaluation/metrics.json
