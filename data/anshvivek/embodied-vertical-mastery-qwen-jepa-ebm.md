# AnshVivek/embodied-vertical-mastery-qwen-jepa-ebm

## Resumen

Embodied Vertical Mastery es un conjunto de artefactos de investigación publicado por AnshVivek sobre Qwen/Qwen2.5-3B-Instruct, que combina adaptadores LoRA con modelos de mundo híbridos JEPA-EBM (Joint Embedding Predictive Architecture con Energy-Based Models) co-entrenados. El objetivo declarado es dotar a un modelo de lenguaje de 3.100 millones de parámetros de "territorios ejecutables" en tres dominios verticales (banca, UCI clínica y cadena de suministro) mediante un bucle de co-evolución denominado Wake-Dream-Sleep, con escudos de seguridad CBF en espacio latente y una función de "Research-With-Taste" diferenciable.

El repositorio incluye los adaptadores LoRA entrenados para cada vertical, los checkpoints de los modelos de mundo JEPA-EBM (5 miembros para banca y clínica, 7 para cadena de suministro), cadenas de auditoría SHA-256 y telemetría JSON. El autor reporta que el sistema completo, con solo 1,6 millones de parámetros adicionales de modelo de mundo, eleva la maestría en banca del 33,8 % (Qwen2.5-3B con prompting) al 97,3 %, y que el mismo plug-in aplicado a Qwen2.5-7B sin fine-tuning alcanza el 97,4 %.

Es relevante ahora como ejemplo de investigación sobre agentes encarnados y modelos de mundo aplicados a dominios regulados, aunque se trata de un artefacto de investigación con cero descargas y sin pipeline declarado, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-3B-Instruct) + adaptadores LoRA + ensemble de modelos de mundo JEPA-EBM |
| Parametros totales | 3.100 millones (base) + 1,6 millones (modelo de mundo JEPA-EBM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA y checkpoints JEPA-EBM) |

## Arquitectura y entrenamiento

La base es Qwen2.5-3B-Instruct, un transformer decoder de 3.100 millones de parámetros, sobre el que se aplican adaptadores LoRA específicos por vertical (`qwen_embodied_lora`, `qwen_clinical_lora`, `qwen_supply_lora`). El componente diferencial es un ensemble de modelos de mundo híbridos JEPA-EBM de 1,6 millones de parámetros que se co-entrena con el LLM y actúa como capa de predicción y verificación en espacio latente. El entrenamiento sigue un ciclo Wake-Dream-Sleep: fases de interacción real, consolidación onírica y destilación, con GRPO (Group Relative Policy Optimization) aplicado sobre trayectorias y un árbitro LC-NE VoC para red-teaming adaptativo.

El autor reporta que el ciclo de destilación Baldwin grounded escaló la maestría del 24,4 % al 96,0 % en la fase S1, mientras que un ciclo RSI naive sin grounding colapsó al 24,4 % con entropía 0,00. Se incluyen escudos de seguridad CBF (Control Barrier Functions) diferenciables en espacio latente y una función de coste "Research-With-Taste" que guía la evolución investigadora frente a un falsificador popperiano en cinco rondas.

## Capacidades

- Generación de texto y razonamiento sobre Qwen2.5-3B-Instruct como base.
- Razonamiento sobre políticas y procedimientos (SOP) en dominios bancarios, clínicos y de cadena de suministro.
- Soporte de tool calling y function calling heredado de la base Qwen2.5-Instruct (no verificado en los artefactos).
- Ejecución de habilidades Python verificadas dentro de territorios ejecutables.
- Predicción y detección de anomalías fuera de distribución mediante modelos de mundo JEPA-EBM (AUROC reportado de 0,9986 en banca, 0,9646 en clínica y 0,9889 en cadena de suministro).
- Auditoría con cadena de hashes SHA-256 e invariantes ACID de doble entrada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Cumplimiento normativo bancario (Basel/AML): el adaptador de banca y el modelo de mundo permiten evaluar escenarios de crisis y detectar anillos de fraude, con una supervivencia LCR reportada del 78,1 % en 64 crisis ciegas frente al 25 % de la base.
- Gestión de liquidez y crisis: simulación de shocks adaptativos en tres oleadas con un retorno de +24,41 y 100 % de episodios sin violaciones según el autor.
- Farmacocinética y farmacodinámica en UCI: el territorio clínico reporta un 99,3 % de maestría con 100 % de cero daño en 36 casos ciegos, adecuado para simulación de dosificación.
- Mitigación del efecto bullwhip en cadena de suministro: el territorio de supply chain reporta 97,8 % de maestría con 100 % de cero brechas en 36 casos ciegos.
- Detección de anomalías y ataques de sensores en producción: la puerta OOD de triple señal reporta AUROC 1,0000 atrapando 30/30 cisnes negros y 30/30 ataques de suplantación en 230 transacciones en vivo.
- Investigación automatizada con verificación: el bucle investigador-falsificador evolucionó una ley de bullwhip de R² 0,714 a R² 0,963 en cinco rondas, útil como plantilla para descubrimiento de leyes empíricas.
- Simulación de alto rendimiento: el crisol latente de 50.000 partículas alcanza 4,88 millones de transiciones latentes por segundo en una T4.

## Benchmarks y rendimiento

| Modelo y arquitectura | Params | Maestría global | Basel/AML | Anillo de fraude | Supervivencia LCR | Ops/Bifurc | Auditoría cero violaciones |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-3B con prompting | 3,1B | 33,8 % | 63,2 % | 25,6 % | 25,0 % | 0,0 % | 48,4 % |
| Qwen2.5-3B RAG + SOP | 3,1B | 24,4 % | 50,0 % | 47,5 % | 0,0 % | 0,0 % | 25,0 % |
| Qwen2.5-7B con prompting | 7,6B | 34,9 % | 33,5 % | 8,1 % | 25,0 % | 50,0 % | 32,8 % |
| Qwen2.5-7B RAG + SOP | 7,6B | 38,0 % | 50,0 % | 47,5 % | 0,0 % | 0,0 % | 37,5 % |
| Qwen2.5-3B Embodied S1 (Baldwin) | 3,1B | 94,5 % | 100,0 % | 90,9 % | 71,9 % | 93,8 % | 81,2 % |
| Qwen2.5-3B Full S2 + JEPA-EBM 1,6M | 3,1B + 1,6M | 97,3 % | 97,5 % | 99,0 % | 78,1 % | 93,8 % | 84,4 % |
| Qwen2.5-7B + plug-in JEPA-EBM 1,6M | 7,6B + 1,6M | 97,4 % | 100,0 % | 96,5 % | 78,1 % | 93,8 % | 84,4 % |

| Vertical | Prompted | RAG + SOP | Embodied S1 | Full S2 + JEPA-EBM | AUROC OOD del modelo de mundo |
|---|---:|---:|---:|---:|---:|
| Banca pura (64 ciegos) | 33,8 % | 24,4 % | 94,5 % | 97,3 % (99,4 % recheck) | 0,9986 (5 miembros) |
| UCI clínica PK/PD (36 ciegos) | 26,3 % | 2,9 % | 83,9 % | 99,3 % (100 % cero daño) | 0,9646 (5 miembros) |
| Bullwhip de cadena de suministro (36 ciegos) | 68,7 % | 26,6 % | 73,6 % | 97,8 % (100 % cero brechas) | 0,9889 (7 miembros) |

Datos reportados por el autor en la model card; no se han verificado de forma independiente. No se incluyen resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Los artefactos se generaron en 2× NVIDIA Tesla T4 (16 GB cada una).
- VRAM estimada para inferencia del adaptador LoRA sobre Qwen2.5-3B: aproximadamente 6-8 GB en FP16, no confirmado en la model card.
- GPU recomendadas: T4 (validado por el autor), RTX 3090/4090 para mayor throughput, A100/H100 para entrenamiento o ensembles completos.
- Cabe en GPU de consumo: sí, el modelo base de 3,1B en cuantización de 4 bits ocupa del orden de 2 GB, aunque el formato de cuantización no está documentado.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors con adaptadores LoRA, es compatible con vLLM, TGI, llama.cpp y Ollama previa conversión, no verificado.
- Throughput reportado: 4,88 millones de transiciones latentes por segundo para el crisol de 50.000 partículas en una T4.
- Latencia de inferencia del LLM: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Maestría en banca (reportada) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Embodied Vertical Mastery (este) | 3,1B + 1,6M | no disponible | 97,3 % | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (según Qwen) | 33,8 % con prompting | Apache 2.0 | Amplia |
| Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens (según Qwen) | 34,9 % con prompting | Apache 2.0 | Amplia |
| Qwen2.5-7B + plug-in JEPA-EBM | 7,6B + 1,6M | no disponible | 97,4 % | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la familia Qwen2.5 porque la model card solo reporta baselines de esa familia; no se dispone de comparaciones con otros modelos de mundo o agentes encarnados.

## Limitaciones y advertencias

- Artefacto de investigación con cero descargas y cero likes; no hay evidencia de validación independiente de los resultados.
- Los benchmarks reportados son internos del autor, sobre conjuntos ciegos propios (64 y 36 casos), no sobre benchmarks estándar de la comunidad.
- No se documentan sesgos conocidos, comportamiento multilingüe ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero los artefactos incluyen territorios con datos y SOPs de dominio que podrían tener restricciones adicionales no declaradas.
- El modelo de mundo JEPA-EBM de 1,6M de parámetros es específico de cada vertical; su transferencia a otros dominios no está demostrada.
- El pipeline no está declarado en Hugging Face, lo que dificulta el uso directo con `transformers`.
- Las afirmaciones sobre "cero daño" y "cero brechas" en dominios clínicos y de suministro requieren validación regulatoria antes de cualquier uso real.
- El repositorio de 1,0 GB incluye checkpoints y telemetría; el archivo completo de artefactos pesa 473 MB según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnshVivek/embodied-vertical-mastery-qwen-jepa-ebm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
