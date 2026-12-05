# BeardedMonster/gemma-3-270m-translate-best

## Resumen

gemma-3-270m-translate-best es un modelo de traducción automática desarrollado por BeardedMonster (Aletheia AI) que traduce del inglés a 77 lenguas africanas. Se construye a partir de un ajuste fino supervisado y posterior aprendizaje por refuerzo con GRPO sobre el modelo base google/gemma-3-270m-it de Google, un transformer decoder-only de 270 millones de parámetros. El modelo resuelve un problema concreto: la escasa cobertura de traducción de alta calidad hacia lenguas africanas de bajos recursos en sistemas abiertos y ligeros.

La relevancia actual del modelo reside en su tamaño reducido (268.098.176 parámetros reales según safetensors) combinado con una cobertura lingüística amplia: 77 lenguas objetivo de entrenamiento más 8 adicionales marcadas como zero-shot no soportadas. El autor reporta una media de chrF++ de 31,7 en el subconjunto core y 34,1 en el extendido de FLORES+ devtest (45 lenguas, decodificación greedy), frente a 25,1 y 28,7 antes del RL.

El modelo selecciona el idioma destino mediante el nombre de la lengua en el prompt y antepone una etiqueta de tres letras a la traducción. Solo traduce de inglés a lengua africana, no en sentido inverso ni entre lenguas africanas. Su licencia es de uso comercial libre con atribución obligatoria al autor, sujeta además a los términos de uso de Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), ajuste fino de google/gemma-3-270m-it |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor recomienda max_model_len de 4096 en vLLM y advierte de degradación en documentos largos |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor usa bfloat16) |
| Idiomas soportados | Inglés (origen) y 77 lenguas africanas de destino entrenadas con RL, más 8 zero-shot no soportadas (nde, fat, knc, gaa, men, luy, tzm, ful) |
| Licencia | Other: uso comercial libre con atribución a "Translation models by Aletheia AI" y cita del paper; sujeto a Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, en su variante de texto de 270 millones de parámetros, partiendo de google/gemma-3-270m-it. El autor aplica primero un ajuste fino supervisado (SFT) y después aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), una técnica de RL sin modelo crítico separado que optimiza la política directamente a partir de recompensas comparativas por grupo. El pipeline declarado es text-generation y la tarea es traducción.

El entrenamiento se orienta exclusivamente a la dirección inglés a lengua africana, con el idioma destino especificado por nombre en el prompt y una etiqueta de tres letras como prefijo de salida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni la función de recompensa empleada en el RL. El autor reporta que el RL mejora la media de chrF++ en FLORES+ devtest de 25,1 a 31,7 (core) y de 28,7 a 34,1 (extendido), lo que cuantifica el efecto del refuerzo. El script es latino salvo amárico y tigriña, que emplean escritura etiópica.

## Capacidades

- Traducción del inglés a 77 lenguas africanas entrenadas con RL, seleccionando el destino por nombre en el prompt.
- Salida con etiqueta de tres letras al inicio (por ejemplo `yor `) seguida de la traducción, que el usuario debe eliminar.
- Manejo de una frase o un párrafo corto por prompt; admite decodificación greedy, beam search y penalización de repetición.
- Cobertura de lenguas con escritura latina y, para amárico y tigriña, escritura etiópica.
- Ocho lenguas adicionales reconocidas en el prompt pero marcadas como zero-shot no soportadas, no recomendadas para uso.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidad multilingüe limitada a la dirección inglés a lengua africana; no traduce en sentido inverso ni entre lenguas africanas.

## Casos de uso

- Traducción de contenido sanitario y educativo: el modelo puede traducir frases y párrafos cortos del inglés a lenguas como yoruba, hausa o suajili para materiales comunitarios, aprovechando su tamaño reducido para despliegue en entornos con recursos limitados.
- Localización de interfaces y mensajes de aplicaciones: al aceptar instrucciones de una frase por prompt, encaja en pipelines que traducen cadenas cortas de UI hacia las 77 lenguas entrenadas.
- Atención al cliente en lenguas africanas: puede generar respuestas o mensajes de soporte en la lengua del usuario a partir de un texto fuente en inglés, con decodificación greedy para resultados deterministas.
- Traducción de subtítulos y textos breves: su comportamiento estable con beam search de 4 haces (+0,66 chrF++ sobre greedy) lo hace adecuado para líneas de subtítulo de una sola frase.
- Investigación en traducción de bajos recursos: sirve como línea base ligera y reproducible (270M parámetros) para comparar con NLLB-200 en las 44 lenguas compartidas, con una diferencia reportada de 3,1 chrF++ frente a NLLB-200-3.3B en el subconjunto core.
- Despliegue en dispositivos o servidores modestos: con 268 millones de parámetros y pesos en bfloat16, puede servirse con vLLM o transformers en hardware consumer, útil para organizaciones con presupuesto limitado.
- Generación de datos multilingües sintéticos: puede producir traducciones de referencia en inglés a lengua africana para aumentar corpus de entrenamiento de otros sistemas, siempre con revisión humana.

## Benchmarks y rendimiento

Resultados reportados por el autor en FLORES+ devtest (45 lenguas, decodificación greedy) mediante chrF++:

| Metrica | Antes de RL | Despues de RL |
|---|---|---|
| Subconjunto core (48 frases) | 25,1 | 31,7 |
| Subconjunto extendido | 28,7 | 34,1 |

Comparación en las 44 lenguas compartidas con NLLB-200 (subconjunto core):

| Modelo | Diferencia chrF++ frente a este modelo |
|---|---|
| NLLB-200-3.3B | +3,1 a favor de NLLB |
| NLLB-200-distilled-600M | +0,7 a favor de NLLB |

Ajustes de decodificación medidos por el autor: beam search con 4 haces aporta +0,66 chrF++ sobre greedy (20 lenguas x 200 frases); una penalización de repetición de 1,1 reduce chrF++ en 1,48; el muestreo rinde peor que greedy. En documentos completos, la decodificación greedy finaliza el 98, 97, 92, 65, 42 y 31 % de los documentos con aproximadamente 64, 256, 512, 1.024, 2.048 y 4.096 tokens de origen respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 268 millones de parámetros ocupan aproximadamente 0,54 GB de pesos, más overhead de activaciones y caché KV; cabe holgadamente en GPUs con 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (código de ejemplo con AutoModelForCausalLM y bfloat16) y vLLM (max_model_len 4096, temperatura 0,0, stop_token_ids [106]). No se documentan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; el tamaño reducido sugiere latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ core) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-270m-translate-best | 268M | no disponible (recomendado 4096 en vLLM) | 31,7 | Comercial con atribución + Gemma Terms | Hugging Face |
| NLLB-200-3.3B | 3.300M | no disponible | 34,8 (3,1 por encima) | CC-BY-NC (no comercial) | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 32,4 (0,7 por encima) | CC-BY-NC (no comercial) | Hugging Face |

La comparación se limita a las 44 lenguas compartidas con NLLB-200 en el subconjunto core. Este modelo ofrece un tamaño mucho menor y licencia de uso comercial, a cambio de una calidad ligeramente inferior a NLLB-200-distilled-600M y claramente inferior a NLLB-200-3.3B en esas lenguas.

## Limitaciones y advertencias

- Solo traduce de inglés a lengua africana; no soporta la dirección inversa ni traducción entre lenguas africanas.
- Ocho lenguas del prompt (nde, fat, knc, gaa, men, luy, tzm, ful) son zero-shot no soportadas; para nde y knc el modelo ni siquiera emite la etiqueta.
- Degradación severa en documentos largos: solo el 31 % de los documentos de 4.096 tokens de origen se completan con greedy; el autor recomienda dividir en frases.
- Riesgo de alucinación y de traducciones inexactas en lenguas de bajos recursos, coherente con su tamaño de 270M y su calidad inferior a NLLB-200 en las lenguas comparadas.
- La salida incluye una etiqueta de tres letras que debe eliminarse manualmente; el prompt exige dos espacios tras los dos puntos y ningún mensaje de sistema.
- El muestreo y la penalización de repetición empeoran la calidad; se recomienda greedy o beam search.
- Licencia comercial con atribución obligatoria ("Translation models by Aletheia AI") y cita del paper; además aplican los Gemma Terms of Use y la Prohibited Use Policy, que imponen restricciones adicionales.
- No se documentan sesgos específicos ni evaluación de robustez más allá de FLORES+ y otros benchmarks citados parcialmente.
- No hay datos publicados sobre cuantización ni sobre despliegue en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-270m-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Paper citado por el autor: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
