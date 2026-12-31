# listeningpost/LP-Cyber-31B

## Resumen

LP-Cyber-31B es un modelo de decisión tipada orientado a ciberseguridad creado por Listening Post. No se entrena desde cero: parte del checkpoint fundacional google/gemma-4-31B-it y del ancla listeningpost/LP-Decision-31B, y fusiona en el espacio de pesos cuatro especialistas de decisión en ciberseguridad de la misma base (tardellirs/duumvir-decider, sthanika-ai/Sieve-31B-v4, Poindexter-Labs/Copernicus-31B y plantwaterer/kudhab) mediante Weight-Space Programming sin retropropagación.

La técnica empleada descrita por el autor es un merging de capas enrutado por norma y no opositor para texto, con guardas estrictas de compatibilidad por coseno a nivel de tensor para la parte de visión. El modelo se evalúa con Cyber-Jev-Bench en la categoría Large (>=20B, US Apache-2.0), pista de texto, con 31.274B parámetros declarados.

Su relevancia es doble: por un lado, ofrece una distribución en espacio de pesos de capacidades específicas de ciberseguridad sin necesidad de fine-tuning con GPU masiva; por otro, mantiene licencia Apache-2.0 y linaje íntegramente estadounidense sobre Gemma 4 31B, lo que facilita su uso comercial y su auditoría de trazabilidad. La ganancia declarada frente al ancla es marginal (index oficial 75.32 frente a 75.26), lo que conviene tener en cuenta al evaluar el coste-beneficio de su despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/gemma-4-31B-it (familia Gemma 4); no se detalla en la información proporcionada si es densa o MoE |
| Parametros totales | 31,274B (según la model card, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.071 tokens (valor usado en el ejemplo de ejecución con max_length=131071) |
| Tipos de cuantizacion | fp8 mencionado en la configuración de ejecución; no se enumeran otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint resultante de fusión en el espacio de pesos, no de un entrenamiento adicional. La base es google/gemma-4-31B-it, sobre la que se aplica una receta de merging denominada cyber_top4_a18_mid_mlp que mezcla cuatro especialistas de decisión en ciberseguridad (tardellirs/duumvir-decider, sthanika-ai/Sieve-31B-v4, Poindexter-Labs/Copernicus-31B y plantwaterer/kudhab) junto con el ancla listeningpost/LP-Decision-31B.

El proceso descrito es Weight-Space Programming con cero retropropagación: en la pista de texto se emplea un enrutamiento por capas no opositor y preservador de norma; en visión se usa merging coherente en todas las zonas con guardas estrictas de compatibilidad por coseno tensor a tensor. No se reportan datos de entrenamiento (tokens, composición del dataset) ni fases de RLHF o DPO, ya que el modelo hereda las capacidades de la base y solo recombina pesos de especialistas. Tampoco se documentan innovaciones de decodificación, atención lineal u otras variantes de arquitectura propias; la innovación reside exclusivamente en el método de fusión.

## Capacidades

- Decisiones tipadas en escenarios de ciberseguridad mediante la suite Cyber-Jev-Bench (pista de texto).
- Razonamiento y generación de texto heredados de la base Gemma 4 31B-it.
- Capacidades de visión, posibles gracias a las guardas de compatibilidad por coseno aplicadas a los tensores de visión en el merging.
- Ventana de contexto larga: la configuración de ejecución admite hasta 131.071 tokens.
- Soporte de tool calling y agentes: no disponible en la información proporcionada (aunque la base Gemma 4 31B-it los ofrece habitualmente, la card no lo detalla).
- Multilingüe: no disponible.
- Modos especiales (thinking, audio): no disponible.

## Casos de uso

- Clasificación de decisiones de ciberseguridad en pipelines de SOC: el modelo produce decisiones tipadas evaluables con Cyber-Jev-Bench, lo que permite integrarlo como decider en flujos automatizados de triaje con contexto largo.
- Análisis de incidentes con ventanas extensas: la ventana de 131.071 tokens permite cargar registros extensos, trazas o informes completos y obtener decisiones sobre severidad, categoría o siguiente acción.
- Evaluación comparativa de especialistas: su linaje trazable (ancla + cuatro especialistas) lo hace útil como baseline reproducible frente a los modelos originales en pruebas de decisión.
- Investigación en Weight-Space Programming: sirve como caso de estudio reproducible de merging de capas enrutado por norma y guardas de coseno, con la receta cyber_top4_a18_mid_mlp documentada.
- Auditoría y cumplimiento en entornos regulados: al ser Apache-2.0 con linaje íntegramente estadounidense sobre Gemma 4 31B, encaja en organizaciones que exigen trazabilidad de licencias y origen.
- Despliegue con cuantización FP8 en GPU profesional: el ejemplo oficial usa fp8=true y reporta latencias p50 de 86,59 ms en RTX PRO 6000 para batch=1, lo que resulta adecuado para servicios de decisión con requisitos de latencia subsegundo en el percentil 50.

## Benchmarks y rendimiento

Resultados de la validación "Decision Index 0.3 Honesty Check" publicados por el autor:

| Metrica | Anchor Baseline | LP-Cyber-31B | Delta |
|---|---:|---:|---:|
| All-25k Official Index | 75,26 | 75,32 | +0,05 |
| DEV-24 Split | 80,59 | 80,68 | +0,10 |
| Untouched UNSEEN-13 Split | 65,33 | 65,31 | -0,02 |

Latencia medida en una sola GPU RTX PRO 6000 con batch=1: p50 = 86,59 ms, media = 444,79 ms, p80 = 377,78 ms.

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. El repositorio ocupa 163,2 GB, y el ejemplo de ejecución usa fp8=true; el dato de VRAM necesaria para inferencia no se publica.
- GPU recomendadas: RTX PRO 6000 (la única con latencia reportada: p50 86,59 ms a batch=1). Para el tamaño de 31,274B en fp8 se requiere al menos una GPU profesional con suficiente memoria para el peso y el estado de inferencia; la card no especifica modelos alternativos.
- GPU de consumo: no disponible; no se documenta despliegue en RTX 4090 ni tarjetas similares.
- Opciones de despliegue: el flujo oficial usa el paquete decision_index (github.com/machinepulse-ai/karpo-decision, commit e5826d41e36c58e9e0829e4329c66c955903ddcd) con el motor DecisionIndexEngine. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Throughput y latencia: solo se reporta la latencia por petición en RTX PRO 6000 (p50 86,59 ms, media 444,79 ms, p80 377,78 ms a bs=1); el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Cyber-31B | 31,274B | 131.071 tokens | Index 75,32 (All-25k), DEV-24 80,68, UNSEEN-13 65,31 | Apache-2.0 | Hugging Face, 57 descargas |
| listeningpost/LP-Decision-31B (ancla) | no especificado | no disponible | Index 75,26 (All-25k), DEV-24 80,59, UNSEEN-13 65,33 | no disponible en esta ficha | Hugging Face |
| google/gemma-4-31B-it (base) | no especificado en esta ficha | no disponible | no disponible aquí | no disponible en esta ficha | Hugging Face |
| Especialistas fusionados (duumvir-decider, Sieve-31B-v4, Copernicus-31B, kudhab) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Comparado con el ancla LP-Decision-31B, LP-Cyber-31B mejora ligeramente en el índice oficial (+0,05) y en DEV-24 (+0,10), pero retrocede 0,02 puntos en el conjunto no visto UNSEEN-13. No hay datos públicos en esta información sobre los especialistas individuales para comparar cifras concretas.

## Limitaciones y advertencias

- Mejora marginal sobre el ancla: el índice oficial solo sube 0,05 puntos y el split no visto empeora 0,02, lo que sugiere que la ganancia práctica puede no justificar el coste de despliegue frente a LP-Decision-31B.
- El recuento de parámetros (31,274B) está sin verificar según la propia información de Hugging Face.
- Sesgos conocidos: no se documentan en la model card; al heredar de Gemma 4 31B-it, los sesgos de la base pueden persistir, aunque no se cuantifican.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks solo cubren decisiones tipadas de Cyber-Jev-Bench, no generación abierta.
- Idiomas: no se declaran idiomas soportados en la información del modelo, pese a que la base Gemma es multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 31B-it puede estar sujeto a términos adicionales de Google que conviene revisar antes de producción.
- Advertencia de fusión: el autor describe guardas estrictas por coseno para visión, pero no se publican métricas de visión independientes; la calidad en tareas visuales tras el merging no está validada en la información proporcionada.
- Despliegue dependiente de un stack concreto: la ejecución documentada requiere el paquete karpo-decision a un commit específico, lo que puede afectar a la mantenibilidad a largo plazo.
- Sin resultados de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K, lo que dificulta comparar el modelo fuera de la suite propietaria del autor.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-31B
- Repositorio del motor de ejecución: https://github.com/machinepulse-ai/karpo-decision (commit e5826d41e36c58e9e0829e4329c66c955903ddcd)
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ancla: https://huggingface.co/listeningpost/LP-Decision-31B
- Especialista 1: https://huggingface.co/tardellirs/duumvir-decider
- Especialista 2: https://huggingface.co/sthanika-ai/Sieve-31B-v4
- Especialista 3: https://huggingface.co/Poindexter-Labs/Copernicus-31B
- Especialista 4: https://huggingface.co/plantwaterer/kudhab
