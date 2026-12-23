# DavidOrtegit123/SwiftCoder-0.5B-RLVR

## Resumen

SwiftCoder-0.5B-RLVR es un modelo de generacion de codigo en Swift de 494 millones de parametros (0,5B) desarrollado por DavidOrtegit123, obtenido mediante ajuste fino del modelo base Qwen2.5-Coder-0.5B-Instruct. El entrenamiento combina SFT hibrido verificado por compilador (5.367 muestras, reparto 80/20), GRPO con el compilador Swift 6.4.3 en el bucle (RLVR, 100 pasos) y un Model Soup que mezcla los checkpoints SFT v3 y GRPO v3 con un peso alfa de 0,35. El objetivo es especializar un modelo sub-1B en la generacion de codigo Swift que compile y pase pruebas unitarias.

Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parametros, entrenado con recompensas verificadas por compilador, puede superar a modelos de 3 a 14 veces su tamano en benchmarks especificos de Swift, con un coste de inferencia muy bajo. En la comparacion emparejada de diciembre de 2026 frente al modelo base, mejora la tasa de acierto en HumanEval-Swift de un 24,6% a un 41,7% en las 120 tareas sin coincidencia directa en el conjunto de entrenamiento (+17,1 puntos, IC del 95%: +10,0 a +24,6).

El modelo esta pensado para escenarios de generacion de codigo Swift de bajo coste, integracion en IDE y pipelines de CI, aunque presenta advertencias importantes sobre solapamiento con benchmarks publicos y sobre la seleccion del checkpoint final usando dichos benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el release se publica en bf16; el repo pesa 1,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | other / mixed-sources-see-model-card (ver seccion de licencias en la model card) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2 con 494M de parametros. Sobre esa base se aplica un pipeline de tres etapas: primero un SFT hibrido 80/20 con 5.367 muestras verificadas por compilador (SFT v3); despues un entrenamiento con GRPO (RLVR) de 100 pasos con el compilador Swift 6.4.3 ejecutandose en el bucle de recompensa, con un reparto 40/60 de datos de RLVR (GRPO v3); y finalmente un Model Soup en el mismo basin que combina los pesos de SFT v3 y GRPO v3 con la formula `0,65 * SFT v3 + 0,35 * GRPO v3`.

La innovacion principal es el uso de recompensas verificadas por compilador (RLVR) en un modelo de codigo especializado en Swift, junto con la tecnica de Model Soup para fusionar los checkpoints de SFT y RL sin degradar el rendimiento. El autor documenta tambien una auditoria de solapamiento con HumanEval-Swift: se detectaron coincidencias directas en 38 de las 158 tareas del conjunto supervisado v3, y hasta 84 contando variantes modificadas, lo que condiciona la interpretacion de las metricas.

## Capacidades

- Generacion de codigo Swift a partir de instrucciones en lenguaje natural, con protocolo de prompting zero-shot.
- Generacion de codigo que compila: el 75,9% de las respuestas del release compilan en HumanEval-Swift, frente al 50,0% del modelo base.
- Razonamiento sobre problemas de programacion de nivel HumanEval-Swift y SwiftEval-25.
- Capacidad conversacional (etiqueta conversational en el Hub), heredada de la base Instruct.
- Entrenamiento orientado a RLVR con verificacion por compilador, lo que favorece la correccion sintactica del codigo generado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.
- Soporte multilingue limitado al ingles para las instrucciones; el codigo generado es Swift.

## Casos de uso

- Autocompletado y generacion de codigo Swift en IDE: el modelo puede integrarse como backend local de generacion de funciones Swift a partir de firmas y comentarios, con un coste de inferencia minimo al ser de 0,5B parametros.
- Generacion de tests unitarios en Swift: dado un fragmento de codigo, el modelo puede proponer casos de prueba que compilen, aprovechando su tasa de compilacion del 75,9% en HumanEval-Swift.
- Pipelines de CI/CD para reparacion de codigo: el modelo puede generar parches o funciones alternativas cuando una compilacion Swift falla, y validarse automaticamente con el compilador en el pipeline.
- Educacion y asistencia a desarrolladores noveles en Swift: respuestas conversacionales zero-shot sobre problemas de programacion de nivel basico, con latencia baja en hardware consumer.
- Prototipado rapido de utilidades Swift en entornos con recursos limitados: al caber en GPU consumer, permite ejecutar generacion de codigo en portatiles o estaciones sin GPU dedicada de gama alta.
- Evaluacion de tecnicas RLVR: el modelo sirve como referencia reproducible para investigar el efecto de GRPO con recompensas de compilador y de Model Soup en modelos sub-1B.
- Generacion de fragmentos Swift para scripts de automatizacion en macOS/Linux: tareas acotadas de una sola funcion donde el modelo base ya parte de un 50% de compilacion y el release lo eleva al 75,9%.

## Benchmarks y rendimiento

Resultados historicos del autor con Swift 6.4.3 (`-swift-version 5 -Onone`), prompting zero-shot, conjunto completo (incluye tasas de compilacion). HumanEval-Swift solapa con los datos de entrenamiento v3; los datos de SwiftEval-25 no se han auditado con el mismo estandar. Las diferencias entre parentesis son diferencias historicas frente al modelo base y no estiman mejora en tareas no vistas.

| Modelo / Etapa | Parametros | SwiftEval-25 pass@1 | SwiftEval-25 pass@5 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B (baseline, off) | 0,8B | 0,0% | — | 4,0% | 9,5% | 38,6% |
| Qwen3-0.6B (baseline, off) | 0,6B | 0,0% | — | 7,2% | 13,9% | 40,5% |
| Qwen3-0.6B (baseline, on) | 0,6B | 3,2% | — | 5,6% | 13,9% | 22,1% |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | 8,0% | — | 12,8% | 25,3% | 50,0% |
| + SFT v1 (1.068 verificadas) | 0,5B | 8,0% | 8,0% | 13,6% | 30,4% (+5,1) | 63,9% (+13,9) |
| + SFT v2 (1.975 verificadas) | 0,5B | 12,0% | 16,0% | 16,0% | 33,5% (+8,2) | 65,2% (+15,2) |
| + GRPO v2 (RL desbalanceado) | 0,5B | 6,4% | 8,0% | 18,4% | 39,2% (+13,9) | 73,4% (+23,4) |
| + SFT v3 (5.367, 80/20 hibrido) | 0,5B | 12,0% | 28,0% | 23,2% | 39,9% (+14,6) | 74,7% (+24,7) |
| + GRPO v3 (100 pasos, 40/60 RLVR) | 0,5B | 11,2% | 16,0% | 28,0% | 41,1% (+15,8) | 79,7% (+29,7) |
| + Soup(SFT v3, GRPO v3, alfa=0,35) (este modelo) | 0,5B | 15,2% (+7,2) | 32,0% (8/25) | 31,2% (+18,4) | 41,8% (+16,5) | 75,9% (+25,9) |
| Ref: Qwen2.5-Coder-1.5B-Instruct | 1,5B (3x) | 7,2% | — | 7,2% | 40,5% | 69,6% |
| Ref: Qwen3-1.7B (off) | 1,7B (3,4x) | 11,2% | — | 15,2% | 40,5% | 67,7% |
| Ref: CodeLlama-7b-Instruct-hf | 7B (14x) | 17,6% | 24,0% | 24,8% | 25,9% | 60,1% |
| Ref: Qwen3-4B (off) | 4B (8x) | 20,0% | 24,0% | 24,0% | 55,1% | 79,7% |
| Ref: Qwen2.5-Coder-3B-Instruct | 3B (6x) | 22,4% | 32,0% | 27,2% | 62,7% | 81,0% |

Comparacion emparejada con el modelo base (diciembre de 2026; dos semillas 101 y 202, temperatura 0,2, top-p 0,95, bf16, imagen Docker `swift:6.4` sin red):

| Tareas HumanEval-Swift | Modelo base | Este modelo | Diferencia | IC 95% |
|---|---:|---:|---:|---|
| 120 sin coincidencia directa en entrenamiento | 24,6% | 41,7% | +17,1 | +10,0 a +24,6 |
| 74, excluyendo tambien variantes modificadas | 29,1% | 48,0% | +18,9 | +9,5 a +29,1 |
| 158 completas | 25,6% | 43,0% | +17,4 | +10,8 a +24,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Por tamano (494M parametros), en bf16 los pesos ocupan aproximadamente 1 GB y en cuantizacion de 8 bits aproximadamente 0,5 GB; el repo completo pesa 1,0 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y en aceleradores de datacenter (A100, H100) con uso de memoria minimo.
- Cabe en GPU consumer: si, al ser un modelo sub-1B; no se detallan modelos concretos probados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible en el Hub). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-Swift pass@1 | SwiftEval-25 pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SwiftCoder-0.5B-RLVR (este modelo) | 0,5B | No disponible | 41,8% (historico) / 41,7% en 120 tareas limpias | 15,2% | other (mixed-sources) | Hugging Face, transformers |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | No disponible | 25,3% | 8,0% | Apache 2.0 (heredada del base, no confirmada en la ficha) | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | 40,5% | 7,2% | Apache 2.0 (no confirmada en la ficha) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible | 62,7% | 22,4% | Apache 2.0 (no confirmada en la ficha) | Hugging Face |
| CodeLlama-7b-Instruct-hf | 7B | No disponible | 25,9% | 17,6% | Llama 2 (no confirmada en la ficha) | Hugging Face |

El modelo supera al base de 0,5B en +16,5 puntos en HumanEval-Swift y +7,2 en SwiftEval-25, iguala aproximadamente a Qwen2.5-Coder-1.5B-Instruct en HumanEval-Swift con un tercio de los parametros, y queda por debajo de Qwen2.5-Coder-3B-Instruct (62,7% frente a 41,8%). Las licencias de los modelos de referencia no se detallan en la informacion proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Solapamiento con benchmarks: la auditoria detecto coincidencias directas en 38 de 158 tareas de HumanEval-Swift en los datos SFT v3, y hasta 84 contando variantes modificadas; las listas de solapamiento son un limite inferior, por lo que pueden existir coincidencias no detectadas.
- Seleccion del checkpoint con benchmarks publicos: el peso del Model Soup (alfa=0,35) se eligio comparando puntuaciones que incluian HumanEval-Swift, por lo que la mejora reportada es probablemente algo optimista.
- Comparacion no preplanificada: la comparacion emparejada con el base surgio de una comprobacion posterior contra un modelo mas nuevo, no de un protocolo disenado de antemano.
- Las metricas historicas de conjunto completo no establecen mejora en tareas no vistas; solo la comparacion emparejada de diciembre de 2026 ofrece una estimacion con intervalo de confianza.
- Un experimento posterior con un conjunto de entrenamiento mas pequeno y limpio (835 filas) rindio un 29,6% en las 120 tareas, 12,1 puntos por debajo de este modelo.
- Cobertura idiomatica: solo ingles para instrucciones; no hay soporte multilingue documentado.
- Longitud de contexto: no disponible; no se puede asumir la del modelo base sin verificacion.
- Licencia: `other` con nombre `mixed-sources-see-model-card`; las condiciones para uso comercial dependen de las fuentes de datos y deben consultarse en la seccion de licencias de la model card antes de desplegar en produccion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo de 0,5B, la fiabilidad en tareas fuera de Swift es limitada (el base obtiene un 25,3% en HumanEval-Swift).
- El modelo esta especializado en Swift; su utilidad en otros lenguajes no esta evaluada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR
- Seccion de fuentes de datos y licencias: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR#data-sources-and-licenses
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
