# AletheiaAING/sabiyarn-0.6B

## Resumen

SabiYarn-0.6B-Base es un modelo de lenguaje base (no instruido) de 650,2 millones de parámetros desarrollado por AletheiaAING, orientado a lenguas africanas con inglés, francés y árabe como acompañantes. Cubre 19 códigos de idioma, entre ellos yoruba (yo), igbo (ig), hausa (ha), pcm, suajili (sw), amárico (am), tigriña (ti), zulú (zu), xhosa (xh), shona (sn), kinyarwanda (rw), twi (tw), akánico (ak), ewé (ee), fon (fon) y wólof (wo). El modelo está preentrenado sobre 33,7 mil millones de tokens con una arquitectura transformer de 40 capas y una ventana de entrenamiento de 512 tokens.

Su relevancia radica en dos factores. Por un lado, ofrece un vocabulario byte-level BPE de 81.920 tokens construido específicamente para lenguas africanas, lo que reduce la fragmentación de texto en idiomas habitualmente subrepresentados. Por otro, incorpora formatos de etiquetas durante el preentrenamiento (traducción, pares instrucción-respuesta y etiquetas de idioma) que permiten usar el modelo en tareas concretas sin ajuste previo, aunque con fiabilidad limitada en direcciones no inglesas. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SabiYarn dense), con embeddings de entrada y salida atados |
| Parámetros totales | 650.205.184 (650,2 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens de entrenamiento (entradas más largas no verificadas) |
| Tipos de cuantización | No disponible (pesos publicados en fp32; el autor recomienda cargar en bf16) |
| Idiomas soportados | yo, ig, ha, pcm, sw, am, ti, zu, xh, sn, rw, tw, ak, ee, fon, wo, en, fr, ar |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`, 2,6 GB) |

Detalles adicionales de arquitectura: 40 capas, tamaño oculto 1024, feed-forward 3584 con SwiGLU, 16 cabezas de consulta y 8 de clave-valor (GQA), dimensión por cabeza 64, QK-norm por cabeza. Posiciones rotatorias con base 500.000 en 30 capas y sin rotación posicional en cada cuarta capa. Vocabulario de 81.920 tokens byte-level BPE.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 650,2 M de parámetros con embeddings atados, atención con 16 cabezas de consulta y 8 de clave-valor (GQA con ratio 2:1), QK-norm por cabeza y RoPE con base 500.000 aplicado en 30 de las 40 capas, dejando cada cuarta capa sin rotación posicional. El feed-forward usa SwiGLU con dimensión intermedia 3584. La arquitectura está definida en dos ficheros propios del repositorio (`configuration_sabiyarn.py` y `modeling_sabiyarn.py`), por lo que requiere `trust_remote_code=True`; el autor indica compatibilidad verificada con transformers 4.51.3, 4.57.1, 5.0.0, 5.14.1 y 5.27.1.

El preentrenamiento consumió 33,7 mil millones de tokens (33.705.951.232) en una única pasada sin repeticiones. La mezcla final procede de una muestra estratificada del corpus multilingüe del autor (27,79 B de tokens, con etiquetas de idioma exactas por documento) más una mezcla de etapas anteriores tomada de tres shards del mismo corpus (3,52 B de tokens, con etiquetas estimadas). Los datos se formatearon con etiquetas de traducción (`<translate>…<xxx>`), pares instrucción-respuesta (`<prompt>…<response>`), etiquetas de idioma de tres letras y `</s>` como fin de documento. No se menciona RLHF, DPO ni ajuste por instrucciones: es un checkpoint base. El autor advierte de que las etiquetas de chat (`<|user|>`, `<|assistant|>`, `<tool_call>`, `<think>`, etc.) existen en el vocabulario pero no se vieron en entrenamiento, por lo que carecen de significado aprendido.

## Capacidades

- Generación de texto autoregresiva en 19 idiomas, con foco en lenguas africanas.
- Continuación de texto sin formato especial (el autor recomienda no anteponer `<s>` ni `</s>`).
- Traducción mediante la etiqueta `<translate>`, con mayor fiabilidad hacia inglés que desde inglés.
- Pares instrucción-respuesta mediante `<prompt>…<response>`, con calidad limitada por ser modelo base.
- Etiquetado de idioma mediante códigos de tres letras (`<yor>`, `<hau>`, `<ibo>`, `<swh>`, `<twi>`, `<eng>`, `<afr>`, `<fra>`, `<tir>`, `<amh>`, etc.).
- Decodificación greedy o con muestreo (temperatura, top-p, repetition penalty) y generación por lotes con padding a la izquierda.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: esas etiquetas no se entrenaron.
- No es un modelo de chat: `apply_chat_template` proporciona el formato para ajuste fino, no un comportamiento conversacional.

## Casos de uso

- Traducción hacia inglés de textos en lenguas africanas: usar `<translate>TEXTO<eng>` con decodificación greedy; es la dirección más fiable según el autor y resulta adecuada para normalizar contenido multilingüe en pipelines de datos.
- Generación y aumento de corpus para lenguas de bajos recursos: el modelo puede continuar pasajes en yoruba, hausa, suajili o amárico para crear datos sintéticos de entrenamiento o evaluación, aprovechando su vocabulario BPE específico.
- Punto de partida para ajuste fino por instrucciones: el repositorio incluye `chat_template.jinja` con el formato `<s><|user|>…</s><|assistant|>…</s>` y soporte opcional de definiciones de herramientas, pensado para que terceros entrenen un modelo conversacional sobre esta base.
- Clasificación o etiquetado lingüístico: las etiquetas de idioma de tres letras permiten construir tareas de identificación de idioma o segmentación de documentos multilingües en corpus africanos.
- Investigación en tokenización multilingüe: el vocabulario de 81.920 tokens permite estudiar la eficiencia de compresión de texto en lenguas africanas frente a tokenizadores genéricos.
- Prototipado en entornos con recursos limitados: con 650 M de parámetros y pesos cargables en bf16, cabe en una GPU de consumo para experimentos de generación y evaluación sin infraestructura dedicada.
- Evaluación comparativa de modelos base multilingües: sirve como referencia de línea base para medir pérdida por token en pasajes retenidos de cinco idiomas (el autor reporta ~3,4 sin `</s>` inicial frente a 5,9-7,2 con él).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado por el autor es la pérdida por token en 30 pasajes retenidos en cinco idiomas: aproximadamente 3,4 sin `</s>` inicial y entre 5,9 y 7,2 con él.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6 GB en fp32; ~1,3 GB en bf16/fp16; ~0,7-0,9 GB en cuantizaciones de 4-8 bits (estimación a partir del tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado en 4.51.3 a 5.27.1); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera portar los ficheros de modelado.
- Latencia y throughput: no disponibles. El autor solo indica que la generación por lotes funciona con padding a la izquierda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SabiYarn-0.6B-Base | 650,2 M | 512 tokens | 19 (foco africano) | CC-BY-4.0 | Base, vocabulario BPE de 81.920 tokens |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Multilingüe amplio | Apache 2.0 | Base e instruido disponibles; sin foco africano específico |
| SmolLM2-360M | ~362 M | 8.192 tokens | Principalmente inglés | Apache 2.0 | Base e instruido; cobertura africana limitada |
| AfroLM / modelos africanos pequeños | Variable | Variable | Lenguas africanas | Variable | No disponible en la información proporcionada |

La comparativa se basa en categorías conocidas de modelos de tamaño similar; no se dispone de datos de benchmarks del modelo para comparar rendimiento numérico.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue conversaciones ni instrucciones complejas de forma fiable.
- La traducción desde inglés hacia lenguas pequeñas es poco fiable a este tamaño; el autor recomienda few-shot o ajuste fino.
- Ventana de contexto de 512 tokens: entradas más largas no han sido verificadas y el rendimiento puede degradarse.
- Anteponer `<s>` o `</s>` duplica aproximadamente la pérdida por token; usar `add_special_tokens=False`.
- Las etiquetas de chat, tool calling, resumen, QA, NER, sentimiento, clasificación, diacritización y razonamiento existen en el vocabulario pero no se entrenaron, por lo que no funcionan sin ajuste fino.
- Riesgo de alucinación y deriva del texto fuente en generación libre, especialmente en idiomas de bajos recursos.
- Sesgos desconocidos: no se documenta análisis de sesgos en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar obligaciones de atribución en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar `configuration_sabiyarn.py` y `modeling_sabiyarn.py` antes de desplegar.
- Los pesos se publican en fp32 (2,6 GB); cargar en bf16 para reducir memoria.

## Enlaces

- Hugging Face: https://huggingface.co/AletheiaAING/sabiyarn-0.6B
- Ficheros de arquitectura en el repositorio: `configuration_sabiyarn.py`, `modeling_sabiyarn.py`
- Plantilla de chat: `chat_template.jinja` en el repositorio
- Tokenizador: `tokenizer.json` en el repositorio (lista de códigos de tres letras)
