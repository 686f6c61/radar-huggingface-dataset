# kirtanpadh/apertus-4b-indic-transfer-lora

## Resumen

`kirtanpadh/apertus-4b-indic-transfer-lora` es un adaptador LoRA (PEFT) publicado por el usuario kirtanpadh sobre el modelo base `swiss-ai/Apertus-v1.1-4B-Instruct`, un transformer denso de 4.000 millones de parametros con licencia abierta y entrenamiento completamente abierto sobre FineWeb-2 (1.811 idiomas). El adaptador de la raiz del repositorio corresponde al experimento `FT-Hindi`: un ajuste fino con LoRA (`r=16`, `alpha=32`, todas las capas lineales, BF16, 1 epoca) sobre 5.500 ejemplos paralelos de instrucciones en hindi extraidos de `ai4bharat/indic-align` (`OpenAssistant_T` + `Dolly_T`).

El proposito del repositorio no es tanto ofrecer un modelo de produccion como documentar un estudio controlado de transferencia entre lenguas: si saber hindi acelera el aprendizaje de marathi, gujarati, tamil y telugu en LLMs, y de que depende (exposicion previa en el pretraining, escala del modelo y barrera de escritura/tokenizador). El estudio compara cuatro modelos Instruct abiertos (Apertus 4B, Apertus 1.5B, SmolLM3-3B y Qwen3-4B) con 32 ejecuciones de LoRA en BF16 y mas de 60 evaluaciones, usando datos estrictamente paralelos y disjuntos por `doc_id`.

Es relevante ahora porque cuantifica empiricamente un fenomeno poco estudiado en modelos multilingues de codigo abierto: la transferencia entre lenguas de la India depende criticamente de que el modelo haya visto esas lenguas y escrituras durante el pretraining, y la transliteracion a devanagari degrada el rendimiento frente a entrenar en la escritura nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `swiss-ai/Apertus-v1.1-4B-Instruct`) con adaptadores LoRA acoplados via PEFT |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repositorio de 0,4 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en BF16; el modelo base admite cuantizacion estandar de transformers/llama.cpp, no documentada en la ficha) |
| Idiomas soportados | Hindi (hi), marathi (mr), gujarati (gu), tamil (ta), telugu (te) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | peft |
| Modelo base | swiss-ai/Apertus-v1.1-4B-Instruct |
| Datasets de entrenamiento | ai4bharat/indic-align (`OpenAssistant_T` + `Dolly_T`), ai4bharat/IndicIFBench (evaluacion) |
| Hiperparametros LoRA | r=16, alpha=32, todas las capas lineales, BF16, 1 epoca, 5.500 ejemplos paralelos |
| Descargas / likes | 0 / 0 (estado en el momento de la consulta) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `swiss-ai/Apertus-v1.1-4B-Instruct`, un transformer denso de 4B de parametros entrenado con datos y receta completamente abiertos (FineWeb-2, 1.811 idiomas, tokenizador Tekken BPE de 131k entradas). El ajuste fino es un LoRA estandar de rango 16 y alpha 32 aplicado a todas las capas lineales, en precision BF16 y durante una sola epoca, sobre 5.500 ejemplos paralelos de instrucciones en hindi con `doc_id` estrictamente disjuntos respecto al conjunto de evaluacion (500 ejemplos paralelos reservados).

El repositorio contiene ademas adaptadores de una sola lengua bajo `adapters/` (`ft_mr`, `ft_ta`, `ft_gu_native`) y documenta tres experimentos controlados. El primero mide transferencia cruzada mediante Bits-Per-Character (BPC) sobre tokens de asistente, una metrica invariante al tokenizador y a la escritura. El segundo compara el aprendizaje de marathi partiendo del modelo base frente a partir del adaptador `FT-Hindi`, con checkpoints a 250, 1.000, 2.500 y 5.000 ejemplos. El tercero contrasta entrenamiento en gujarati nativo (`guj_Gujr`) frente a transliteracion 1-a-1 a devanagari (`gu_deva`). No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto e instrucciones en hindi, marathi, gujarati, tamil, telugu e ingles, heredadas del modelo base y reforzadas por el adaptador en hindi.
- Transferencia cruzada entre lenguas de la India: el adaptador entrenado solo en hindi mejora el BPC en las cinco lenguas indias evaluadas (hi -0,093; mr -0,048; gu -0,058; ta -0,060; te -0,064), superando al control entrenado en ingles (-0,041 a -0,048).
- Mejora de la adherencia a la escritura objetivo en `IndicIFBench`: de 0,70-0,89 a 0,91-0,97.
- Aprendizaje acelerado de una tercera lengua: partir de `FT-Hindi` da una ventaja de eficiencia de muestras de aproximadamente 3x-4x en los primeros 250 ejemplos de marathi.
- Capacidad de seguir instrucciones multilingues en el dominio de los datasets `OpenAssistant_T` y `Dolly_T`.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Estudio de transferencia entre lenguas: el adaptador sirve como punto de partida reproducible para investigar si el conocimiento de hindi acelera el aprendizaje de otras lenguas indias, usando los mismos `doc_id` paralelos y la metrica BPC.
- Ajuste fino de bajo coste en lenguas indias de bajos recursos: con 5.500 ejemplos y una sola epoca de LoRA en BF16 se obtiene un adaptador que mejora todas las lenguas evaluadas, lo que reduce el coste frente a un fine-tuning completo de 4B.
- Curriculo de entrenamiento multilingue: usar `FT-Hindi` como inicializacion antes de ajustar en marathi, tamil, gujarati o telugu, aprovechando la ventaja de 3x-4x en eficiencia de muestras en regimen de pocos datos.
- Evaluacion de adherencia a la escritura: el adaptador eleva la adherencia a la escritura objetivo en `IndicIFBench` a 0,91-0,97, util para sistemas que deben responder en la escritura nativa del usuario y no en transliteracion.
- Base para decisiones de tokenizacion y escritura: los resultados del experimento 3 (gujarati nativo 0,7789 BPC frente a devanagari 0,9874 BPC en Apertus-4B) sirven para justificar entrenar en escritura nativa en lugar de transliterar.
- Investigacion comparativa de modelos: el repositorio documenta el mismo protocolo aplicado a Apertus 4B, Apertus 1.5B, SmolLM3-3B y Qwen3-4B, lo que permite reutilizar la metodologia para evaluar nuevos modelos abiertos.
- Prototipado de asistentes multilingues en hindi y lenguas vecinas: el adaptador puede cargarse con PEFT sobre el modelo base para tareas de generacion de texto e instrucciones en hindi con mejoras medibles en marathi, gujarati, tamil y telugu.

## Benchmarks y rendimiento

Los resultados publicados en la model card se expresan en Bits-Per-Character (BPC) sobre tokens de asistente; valores mas negativos o menores indican mejor rendimiento.

Transferencia cruzada del adaptador `FT-Hindi` (Apertus-4B, delta BPC respecto al modelo base):

| Lengua | Delta BPC (`FT-Hindi`) | Delta BPC (`FT-English`, control) |
|---|---|---|
| Hindi (hi) | -0,093 | -0,041 a -0,048 |
| Marathi (mr) | -0,048 | -0,041 a -0,048 |
| Gujarati (gu) | -0,058 | -0,041 a -0,048 |
| Tamil (ta) | -0,060 | -0,041 a -0,048 |
| Telugu (te) | -0,064 | -0,041 a -0,048 |

Aprendizaje de marathi partiendo de Base frente a `FT-Hindi` (BPC de marathi):

| Modelo | @250 ejemplos (Base → desde `FT-Hindi`) | Ventaja @250 | @5.000 ejemplos (Base → desde `FT-Hindi`) |
|---|---|---|---|
| Apertus-v1.1-4B-Instruct | 0,8793 → 0,8478 | -0,0315 | 0,8067 → 0,8049 |
| Apertus-v1.1-1.5B-Instruct | 1,0261 → 0,9938 | -0,0323 | 0,9380 → 0,9354 |
| SmolLM3-3B | 1,3001 → 1,2593 | -0,0408 | 0,9345 → 0,9295 |
| Qwen3-4B | 0,7941 → 0,7166 | -0,0775 | 0,6579 → 0,6465 |

Ablacion de escritura en gujarati (mismos 5.500 ejemplos, escritura nativa frente a transliteracion a devanagari):

| Modelo | Gujarati nativo (`guj_Gujr`) | Transliterado (`gu_deva`) |
|---|---|---|
| Apertus-4B | 0,7789 BPC | 0,9874 BPC |
| Qwen3-4B | 0,5194 BPC | 0,6977 BPC |

La transliteracion a devanagari empeoro ademas el hindi entre +0,20 y +0,59 BPC y el marathi entre +0,44 y +0,82 BPC en todos los modelos. La adherencia a la escritura objetivo en `IndicIFBench` paso de 0,70-0,89 a 0,91-0,97 con el adaptador. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base denso de 4B en BF16 se situa en torno a 8-9 GB solo de pesos, y en cuantizacion de 4 bits en torno a 2,5-3 GB, cifras estimadas y no confirmadas en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; por tamano del modelo base (4B) es compatible con GPU de consumo de 8-16 GB en cuantizacion, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: PEFT sobre `transformers` para cargar el adaptador junto al modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.
- Coste de entrenamiento documentado: 32 ejecuciones de LoRA en BF16, r=16, alpha=32, 1 epoca sobre 5.500 ejemplos; no se indica hardware ni horas de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Exposicion a lenguas indias en pretraining | Tokenizador | Papel en el estudio | Licencia |
|---|---|---|---|---|---|
| Apertus-v1.1-4B-Instruct (base de este adaptador) | 4B | Si, 1.811 idiomas (FineWeb-2) | Tekken BPE 131k | Ancla multilingue masiva | Abierta (modelo completamente abierto) |
| Apertus-v1.1-1.5B-Instruct | 1,5B | Si, misma receta FineWeb-2 | Mismo tokenizador | Control de escala | Abierta |
| SmolLM3-3B | 3B | No (solo 6 lenguas europeas) | No disponible | Control sin exposicion a lenguas indias | Abierta |
| Qwen3-4B | 4B | Si (pesos abiertos) | Vocabulario de 151k | Referencia multilingue 4B | Pesos abiertos |

La comparativa de rendimiento del estudio muestra que, sin exposicion previa a lenguas indias (SmolLM3-3B), la transferencia desde hindi se limita al marathi (misma escritura, -0,043) y es casi nula en gujarati (-0,005), tamil (-0,008) y telugu (-0,003), mientras que el adaptador de marathi provoca interferencia negativa en el resto (hi +0,080, gu +0,185, ta +0,053, te +0,070). En Apertus-1.5B, con los mismos datos y tokenizador, la transferencia se concentra en la misma familia y escritura (hi ↔ mr), mientras que Apertus-4B generaliza de forma uniforme entre familias indoarias y dravidicas. Qwen3-4B obtiene los mejores valores absolutos de BPC en marathi y la mayor ventaja inicial (-0,0775 a 250 ejemplos).

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en hindi; las mejoras en marathi, gujarati, tamil y telugu son transferencia indirecta, no ajuste directo, y son de menor magnitud (-0,048 a -0,064 BPC frente a -0,093 en hindi).
- El alcance de los datos de entrenamiento se limita a 5.500 ejemplos paralelos de `OpenAssistant_T` y `Dolly_T`; no hay evidencia en la ficha de generalizacion a dominios fuera de esos datasets.
- La transferencia depende de que el modelo base haya visto lenguas indias en el pretraining: con modelos sin esa exposicion (SmolLM3-3B) el adaptador puede degradar otras lenguas.
- Entrenar en transliteracion a devanagari en lugar de la escritura nativa degrada el rendimiento en gujarati y causa interferencia negativa en hindi y marathi; no se recomienda ese enfoque.
- No se han publicado datos de sesgos, tasas de alucinacion, latencia ni evaluaciones estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion indicada es 2026-12-25; no hay evidencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 del adaptador permite uso comercial, pero el modelo base `swiss-ai/Apertus-v1.1-4B-Instruct` tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su disponibilidad en el modelo base.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/kirtanpadh/apertus-4b-indic-transfer-lora
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct
- Modelo base de control de escala: https://huggingface.co/swiss-ai/Apertus-v1.1-1.5B-Instruct
- Modelo de control sin exposicion a lenguas indias: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo de referencia multilingue: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de instrucciones paralelas: https://huggingface.co/datasets/ai4bharat/indic-align
- Dataset de evaluacion: https://huggingface.co/datasets/ai4bharat/IndicIFBench
