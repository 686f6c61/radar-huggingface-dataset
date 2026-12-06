# BeardedMonster/gemma-3-1b-rl-translate-best

## Resumen

`gemma-3-1b-rl-translate-best` es un modelo de traducción automática inglés → lenguas africanas desarrollado por BeardedMonster (Aletheia AI), obtenido mediante fine-tuning supervisado (SFT) y posterior aprendizaje por refuerzo con GRPO sobre `google/gemma-3-1b-it`. El modelo es una copia idéntica en pesos de `BeardedMonster/gemma-3-1b-translate-best`, publicada como duplicado para facilitar el acceso y la replicabilidad. Su propósito es cubrir la traducción hacia 125 etiquetas de lengua africanas, un segmento tradicionalmente desatendido por los modelos multilingües de gran escala.

Con aproximadamente 1.000 millones de parámetros (999.885.952 reales según safetensors), el modelo se posiciona en el segmento de 1B, lo que permite despliegue en hardware modesto. La dirección de traducción es exclusivamente inglés → lengua africana, con una sola frase o párrafo corto por prompt. De las 125 etiquetas, 105 cuentan con datos de SFT y 20 carecen de ellos, por lo que no pueden traducirse de forma fiable.

La relevancia actual del modelo radica en su rendimiento comparativo: en FLORES+ devtest (54 lenguas, decodificación greedy) alcanza chrF++ 35,28, spBLEU 14,03 y AfriCOMET 0,681 (40 lenguas), superando a NLLB-200-distilled-600M en las 44 lenguas compartidas (37,93 frente a 35,94) y quedando justo por detrás de NLLB-200-3.3B (38,09). Todo ello con un modelo de 1B parámetros y licencia de uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card usa `max_model_len=4096` en vLLM |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors bfloat16) |
| Idiomas soportados | Ingles (origen) y 125 etiquetas de lengua africana (105 con datos de SFT; 20 sin datos: ibb, bin, dag, bbj, fat, gaa, her, men, luy, ish, dua, wes, ber, zgh, aar, bci, ary, aeb, teo, adh) |
| Licencia | other (uso comercial libre con atribucion obligatoria a "Translation models by Aletheia AI" y cita del paper; se aplican ademas los Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 en su variante de texto de 1B parámetros. Sobre esa base se aplicó un proceso de dos etapas: primero fine-tuning supervisado (SFT) con datos de traducción inglés → lenguas africanas, y después aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), una técnica de RL que optimiza la política comparando respuestas dentro de un grupo de muestras. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que 105 de las 125 etiquetas cuentan con datos de SFT.

El modelo emplea el chat template de Gemma 3 y produce como respuesta una etiqueta de lengua (un token, por ejemplo `<yor>`) seguida de la traducción y el token `<end_of_turn>`. Las etiquetas son tokens ordinarios, no especiales, por lo que `skip_special_tokens=True` las conserva y deben eliminarse explícitamente con una expresión regular. Se recomienda decodificación greedy (`do_sample=False` o `temperature=0`) y `max_new_tokens=256` para frases o párrafos cortos (los benchmarks usaron 768). En vLLM puede añadirse `frequency_penalty=0.1` para mitigar bucles de repetición en entradas largas.

## Capacidades

- Traducción de inglés a 105 lenguas africanas con datos de entrenamiento (yoruba, hausa, igbo, suajili, zulú, amhárico, somalí, afrikáans, entre otras).
- Traducción de una frase o párrafo corto por prompt; no está diseñado para documentos largos en una sola llamada.
- Salida estructurada con etiqueta de lengua de tres letras al inicio de la respuesta.
- Soporte de chat template de Gemma 3 y despliegue compatible con Transformers y vLLM (incluido servidor compatible con OpenAI).
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a la dirección inglés → lengua africana; no se documenta traducción inversa ni entre lenguas africanas.

## Casos de uso

- Traducción de contenido editorial y noticias a lenguas africanas de amplia difusión: el modelo permite convertir titulares y párrafos del inglés a yoruba, hausa, suajili o zulú con un solo prompt por frase, adecuado para redacciones que publican en varios idiomas.
- Localización de interfaces y mensajes de producto: frases cortas de UI (botones, avisos, correos transaccionales) pueden traducirse por lotes con vLLM, enviando varias lenguas en un mismo batch para reducir latencia.
- Atención al cliente en lenguas locales: integrado en un pipeline que detecte el idioma del usuario y traduzca respuestas desde el inglés, el modelo cubre lenguas con poca representación en modelos comerciales.
- Subtitulado y doblaje de material formativo: división del texto en frases y traducción secuencial con decodificación greedy para mantener consistencia terminológica en guiones educativos.
- Investigación en PLN de bajos recursos: el modelo sirve como línea base reproducible de 1B parámetros para experimentos de traducción a lenguas africanas, con benchmarks públicos (FLORES+, NTREX-128, MAFAND-MT) para comparar.
- Traducción de documentación técnica y sanitaria: párrafos cortos de guías y folletos pueden traducirse por sentencias, con revisión humana posterior dada la naturaleza crítica del contenido.
- Generación de material multilingüe para ONG y administraciones: despliegue en servidor compatible con OpenAI para que equipos no técnicos envíen texto en inglés y reciban la versión en la lengua local.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Cobertura |
|---|---|---|---|
| FLORES+ devtest | chrF++ | 35,28 | 54 lenguas |
| FLORES+ devtest | spBLEU | 14,03 | 54 lenguas |
| FLORES+ devtest | AfriCOMET | 0,681 | 40 lenguas |
| NTREX-128 | chrF++ (segun model card) | 40,05 | 24 lenguas |
| MAFAND-MT | chrF++ (segun model card) | 44,21 | 15 lenguas |
| FLORES+ (44 lenguas compartidas con NLLB) | chrF++ | 37,93 frente a 35,94 de NLLB-200-distilled-600M y 38,09 de NLLB-200-3.3B | 44 lenguas |
| Lenguas compartidas con TranslatePsy-AfriSLM-0.8B | chrF++ | 45,18 frente a 45,27 | 19 lenguas |

Los datos provienen de la model card; la metrica exacta de NTREX-128 y MAFAND-MT no se especifica más allá del valor numérico. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo está especializado en traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2 GB para los pesos (1B parámetros × 2 bytes), más overhead de activaciones y caché KV; con `max_model_len=4096` el consumo total se mantiene por debajo de 4-6 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con contexto moderado; A100, H100 o L40S para despliegues de alto throughput con vLLM.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; también en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: Transformers (>= 4.56), vLLM (`vllm serve ... --max-model-len 4096`), servidor compatible con OpenAI vía vLLM y text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño de 1B y la decodificación greedy con `max_new_tokens=256` sugieren latencias bajas en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES+ chrF++ (44 lenguas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-rl-translate-best | 1B | no disponible (vLLM usa 4096) | 37,93 | other (comercial con atribucion + Gemma Terms) | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 35,94 | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| NLLB-200-3.3B | 3.3B | no disponible | 38,09 | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| TranslatePsy-AfriSLM-0.8B | 0,8B | no disponible | 45,18 frente a 45,27 en 19 lenguas compartidas | no disponible | Hugging Face |

La comparación con NLLB se basa en las 44 lenguas de FLORES+ compartidas; el modelo supera a la variante destilada de 600M y queda ligeramente por detrás de la de 3.3B pese a tener un tercio de parámetros. Frente a TranslatePsy-AfriSLM-0.8B queda muy cerca en las 19 lenguas comunes.

## Limitaciones y advertencias

- Solo traduce inglés → lengua africana; no soporta traducción inversa ni entre lenguas africanas.
- 20 de las 125 etiquetas carecen de datos de SFT y no pueden traducirse de forma fiable (ibb, bin, dag, bbj, fat, gaa, her, men, luy, ish, dua, wes, ber, zgh, aar, bci, ary, aeb, teo, adh).
- Recomendado para una frase o párrafo corto por prompt; los documentos largos deben dividirse en sentencias, lo que puede degradar la coherencia discursiva.
- Riesgo de bucles de repetición en entradas largas; la model card sugiere `frequency_penalty=0.1` en vLLM como mitigación.
- Riesgo de alucinación y de traducciones inexactas en dominios especializados (términos técnicos, jurídicos o médicos), dado el tamaño de 1B y la cobertura desigual de datos por lengua.
- Sesgos potenciales heredados de Gemma 3 y de los corpus de entrenamiento, no documentados explícitamente en la model card.
- Licencia "other": uso comercial permitido con atribución obligatoria a "Translation models by Aletheia AI" y cita del paper; además se aplican los Gemma Terms of Use y la Prohibited Use Policy de Google, que restringen ciertos usos.
- El modelo es un duplicado de `BeardedMonster/gemma-3-1b-translate-best`; conviene verificar cuál de los dos repositorios se mantiene actualizado.
- No se documentan resultados de benchmarks de razonamiento, código o matemáticas, por lo que no debe emplearse fuera de su dominio de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-1b-rl-translate-best
- Modelo original (mismos pesos): https://huggingface.co/BeardedMonster/gemma-3-1b-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Paper de referencia: citado en la model card como "accompanying paper"; el enlace directo no está disponible en la información proporcionada.
