# AmplifiedAccess/Luganda-gemma-1b-it

## Resumen

Luganda-gemma-1b-it es un adaptador LoRA (QLoRA) sobre el modelo instruction-tuned google/gemma-3-1b-it, desarrollado por AmplifiedAccess para traduccion bidireccional ingles-luganda y conversacion en luganda. El luganda es una lengua bantu hablada por mas de 10 millones de personas en Uganda, y la mayoria de los LLM generalistas apenas la cubren: el modelo base Gemma 3 1B obtiene un BLEU de 0,06 en ingles-luganda, practicamente ruido. Este adaptador eleva esa cifra a 13,85 BLEU y 46,59 chrF++, lo que demuestra que un ajuste fino eficiente sobre un modelo de 1B puede abrir una lengua de bajos recursos a tareas de traduccion y asistencia conversacional.

El modelo no modifica la arquitectura del base: es un adaptador PEFT de 52 MB (13,05M parametros entrenables, el 2,0% del total) que se aplica sobre los pesos base cuantizados en 4 bits NF4. El entrenamiento se hizo con 94.542 ejemplos derivados de 42.019 pares paralelos limpios (SALT y corpus Kimera), en una sola epoca sobre una Tesla T4 en unas 8 horas. Es, por tanto, un artefacto ligero, reproducible y desplegable en hardware de consumo.

Su relevancia actual es doble: por un lado, demuestra un patron replicable para lenguas africanas de bajos recursos con presupuesto minimo; por otro, advierte de una dependencia critica: los pesos LoRA se entrenaron contra pesos base en 4 bits, de modo que cargar el modelo en 8 bits o en precision completa degrada la calidad de traduccion. Es un modelo para evaluar y prototipar, no un sistema listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B Instruct) con adaptador LoRA |
| Parametros totales | No disponible con precision; el adaptador anade 13,05M parametros entrenables (2,0% del total) sobre un base de 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso secuencias de 256 tokens como maximo |
| Tipos de cuantizacion | Base entrenado y recomendado para inferencia en 4-bit NF4 con doble cuantizacion y compute dtype bf16; 8-bit y precision completa no recomendados |
| Idiomas soportados | Ingles (en) y luganda (lg) |
| Licencia | Gemma (terminos de uso de Google para la familia Gemma) |
| Formato de pesos | Adaptador PEFT en safetensors (repo de 0,1 GB); requiere el base google/gemma-3-1b-it |
| Metodo de ajuste | QLoRA, rango 16, alpha 32, dropout 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Dataset de entrenamiento | Sunbird SALT (23.943 pares) + Kimera English-Luganda Parallel Corpus (18.076 pares tras deduplicar) |
| Epocas | 1 |
| Learning rate | 2e-4 con schedule coseno |
| Batch efectivo | 16 (8 x 2 acumulacion de gradiente) |
| Precision de entrenamiento | bf16 |
| Optimizador | paged AdamW 8-bit |
| Perdida final | Entrenamiento 1,55; validacion 1,26 |
| Tiempo de entrenamiento | ~8 horas en Tesla T4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 3 1B Instruct de Google, un transformer decoder-only instruction-tuned con tokenizer propio. Sobre el se entrena un adaptador LoRA de rango 16 y alpha 32 aplicado a las siete proyecciones lineales del bloque (atencion y MLP), con dropout de 0,05. El base se mantiene congelado en 4 bits NF4 durante el entrenamiento, de ahi la denominacion QLoRA. No hay cambios en la atencion, ni decodificacion especulativa, ni modulos nuevos: es un ajuste fino parametro-eficiente puro y duro.

El corpus de entrenamiento se construye a partir de 42.019 pares paralelos ingles-luganda: 23.943 del dataset SALT de Sunbird (traduccion profesional multilingue sobre agricultura, salud y sociedad) y 18.076 del corpus Kimera tras eliminar duplicados. A partir de esos pares se generan 94.542 ejemplos repartidos en tres tareas: traduccion ingles-luganda, traduccion luganda-ingles y conversacion en luganda. El split es 90/5/5. Se entrena una sola epoca con batch efectivo 16, learning rate 2e-4 y secuencias de 256 tokens. La curva de perdida muestra convergencia estable: de 2,07 en el paso 500 a 1,24-1,29 en el paso 5.500, con la validacion siguiendo de cerca (1,26 final), sin senales claras de sobreajuste. No se menciona RLHF ni DPO; es SFT supervisado.

La innovacion practica no esta en la arquitectura sino en la receta: demostrar que con 52 MB de adaptador, una T4 y 8 horas se obtiene una mejora de dos ordenes de magnitud en BLEU para una lengua de bajos recursos. El detalle critico es la coherencia de cuantizacion: como el adaptador se entreno contra pesos base en 4 bits, la inferencia debe replicar esa configuracion.

## Capacidades

- Traduccion bidireccional ingles-luganda con multiples plantillas de prompt ("Translate to Luganda:", "Convert this to English:", etc.).
- Conversacion en luganda cuando se le pide responder en ese idioma ("Respond in Luganda:", "Yogera mu Luganda:").
- Generacion de texto conversacional multi-turno heredada del base Gemma 3 1B Instruct.
- Comprension de instrucciones en ingles y en luganda, con capacidad de seguir formatos de prompt variados gracias al entrenamiento con plantillas multiples.
- No se documenta soporte de tool calling ni function calling especifico para este adaptador.
- No se documenta modo thinking, vision ni audio; el base Gemma 3 1B es texto.
- Capacidad multilingue limitada a los dos idiomas del entrenamiento; no hay evidencia de transferencia a otras lenguas bantu.

## Casos de uso

- Traduccion de documentacion sanitaria y agricola: el corpus SALT cubre explicitamente salud, agricultura y sociedad, por lo que el modelo es adecuado para traducir materiales de extension agraria o folletos de salud publica del ingles al luganda con revision humana posterior.
- Localizacion de interfaces y contenido web: con prompts estables y decodificacion determinista (do_sample=False) se pueden traducir cadenas cortas de UI y articulos, integrando el adaptador en un pipeline de pre-traduccion que un revisor nativo pule.
- Asistente conversacional en luganda para atencion ciudadana: el modelo responde en luganda cuando se le indica, lo que permite prototipar bots de informacion publica para hablantes que no dominan el ingles.
- Herramienta de apoyo a traductores: como generador de borradores con chrF++ 46,59, sirve para producir una primera version que el traductor humano edita, reduciendo tiempo frente a traducir desde cero.
- Investigacion en NLP de bajos recursos: el adaptador y la receta QLoRA son una linea base reproducible para experimentar con otras lenguas bantu o ampliar el corpus con mas pares.
- Educacion y preservacion linguistica: generacion de material didactico bilingue y ejercicios de practica de luganda para escuelas y programas de revitalizacion.
- Prototipado rapido en hardware de consumo: al necesitar solo una GPU con 4 bits y 52 MB de adaptador, permite iterar en local antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 100 ejemplos reservados del split de test, mezclando ingles-luganda y luganda-ingles, procedentes de SALT y del corpus Kimera. No es una evaluacion FLORES, por lo que no es directamente comparable con modelos evaluados en ese benchmark.

| Modelo | BLEU | chrF++ |
|---|---|---|
| Gemma 3 1B base (sin ajuste) | 0,06 | 8,84 |
| Luganda-gemma-1b-it | 13,85 | 46,59 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Gemma 3 1B en 4-bit NF4 ocupa del orden de 1 GB de pesos; con overhead de activaciones y contexto, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; el autor entreno en una Tesla T4.
- Cabe en GPU consumer: si, es uno de sus puntos fuertes; el adaptador pesa 52 MB y el base cuantizado es minimo.
- Opciones de despliegue: transformers + peft + bitsandbytes es la via documentada; llama.cpp u Ollama requeririan fusionar el adaptador con el base y cuantizar a GGUF, lo que no esta documentado por el autor y podria alterar la calidad por la dependencia de la cuantizacion 4-bit original.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento de 8 horas en T4 da una idea del orden de magnitud, pero no hay cifras de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luganda-gemma-1b-it | 1B + 13,05M adaptador | No disponible (entrenado a 256) | QLoRA sobre Gemma 3 1B para en-luganda | Gemma | Hugging Face, 55 descargas |
| Gemma 3 1B Instruct (base) | 1B | No disponible en esta ficha | Modelo generalista instruction-tuned | Gemma | Hugging Face, ampliamente usado |
| Modelos Swahili de AmplifiedAccess (mencionados en la model card) | No disponible | No disponible | Ajuste para swahili evaluado en FLORES | No disponible | No disponible |

La comparacion directa con otros adaptadores para luganda no esta disponible en la informacion proporcionada; el propio autor advierte que sus modelos swahili se evaluaron en FLORES y estos resultados no son comparables. Frente al base Gemma 3 1B, la mejora es de 13,79 puntos de BLEU y 37,75 de chrF++, lo que constituye la referencia mas solida.

## Limitaciones y advertencias

- Dependencia critica de la cuantizacion: los pesos LoRA se entrenaron contra el base en 4-bit NF4; cargar en 8-bit o precision completa degrada las traducciones segun el autor.
- Evaluacion limitada: solo 100 ejemplos reservados y no es FLORES, por lo que los numeros no son comparables con benchmarks estandar ni verificados de forma independiente.
- Riesgo de alucinacion: como todo modelo generativo de 1B, puede inventar terminos, nombres propios o cifras en la traduccion; requiere revision humana en contextos sensibles (salud, legal, administrativo).
- Cobertura de dominio sesgada al corpus: SALT y Kimera cubren agricultura, salud y sociedad; el rendimiento en dominios tecnicos, juridicos o cientificos no esta evaluado.
- Contexto de entrenamiento corto (256 tokens): las entradas largas pueden degradar la calidad aunque el base soporte mas contexto.
- Solo dos idiomas: no hay evidencia de transferencia a otras lenguas bantu ni de calidad conversacional multi-turno mas alla de lo anecdótico.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google para Gemma, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar.
- Sin datos de sesgos: no se ha publicado analisis de sesgos de genero, etnicos o dialectales en luganda.
- Madurez baja: 55 descargas, 0 likes y creado en 2026; no hay senales de uso en produccion ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmplifiedAccess/Luganda-gemma-1b-it
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset SALT: https://huggingface.co/datasets/Sunbird/salt
- Corpus Kimera English-Luganda: https://github.com/kimrichies/English-Luganda-Parallel-corpus
