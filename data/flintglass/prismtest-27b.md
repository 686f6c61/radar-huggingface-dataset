# flintglass/PrismTest-27B

## Resumen

PrismTest-27B es un ajuste fino supervisado (SFT) mediante LoRA de rango 32 sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por Flintglass Labs. Su propósito es muy concreto: generar tests unitarios de alta calidad para código Python, con especial énfasis en casos límite y en la detección de mutaciones sutiles introducidas en el código bajo prueba. El entrenamiento se realizó exclusivamente sobre el corpus sintético PrismTest-Hard-Corpus, compuesto por tests verificados por mutación, sin comentarios y distribuidos en 14 dominios de ingeniería del software.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y cuenta con cuantizaciones GGUF publicadas en un repositorio separado. Su relevancia radica en que aborda una tarea de ingeniería de software muy específica (generación de tests con capacidad de matar mutantes) donde el modelo base sin ajustar obtiene resultados muy inferiores: el ajuste multiplica por más de tres la tasa de detección de mutantes limpios (de 19,45% a 68,00%) manteniendo cero falsos positivos sobre código correcto.

La arquitectura subyacente es la del modelo base Qwen3.8-27B, un transformer de 27 mil millones de parámetros con ventana de contexto no especificada en la información disponible. El modelo está orientado a inglés y a generación de texto conversacional, con etiquetas específicas para testing unitario, mutation testing y agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27B (según denominación del modelo base; no verificado en la información) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en repositorio separado (flintglass/PrismTest-27B-GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un fine-tune SFT con LoRA de rango 32 (r=32) sobre Qwen/Qwen3.8-27B, realizado con la infraestructura Tinker. No se modifican los pesos base más allá de la adaptación LoRA fusionada, por lo que la arquitectura es la del modelo Qwen3.8-27B, cuyos detalles internos (tipo de atención, número de capas, dimensión oculta) no se documentan en la información proporcionada.

El entrenamiento utilizó exclusivamente el dataset flintglass/PrismTest-Hard-Corpus, un corpus 100% sintético generado por un pipeline dual de mutación (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b) bajo licencia Apache-2.0. Los tests están verificados por mutación, con comentarios eliminados mediante tokenize, y cubren 14 dominios de ingeniería disjuntos entre particiones. El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre validation.jsonl (300 módulos, mejor tasa de mutantes limpios del 63,17%). No se menciona RLHF ni DPO; el proceso es SFT puro sobre datos sintéticos.

## Capacidades

- Generación de tests unitarios en Python orientados a casos límite y detección de mutaciones.
- Razonamiento sobre código: identificación de comportamientos sutiles y condiciones de contorno.
- Generación de tests con restricción de longitud (media de 22,3 líneas y 213 tokens por test en evaluación).
- Capacidad de mantener cero falsos positivos sobre código correcto (gating estricto en clean_code).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: etiquetado como coding-agent, pero sin detalles técnicos en la model card.
- Capacidades multilingües: limitadas a inglés según la metadata.
- Modo thinking: no se menciona; no se documentan etiquetas think.
- Visión y audio: no disponibles.

## Casos de uso

- Generación de tests en pipelines de CI/CD: el modelo produce tests compactos (unas 22 líneas de media) que pueden insertarse automáticamente en suites de integración continua para elevar la cobertura de casos límite sin inflar el tiempo de ejecución.
- Refuerzo de suites de tests existentes: dado un módulo Python, el modelo genera tests adicionales que detectan mutantes que las suites originales no capturan, útil en equipos que miden mutation score como métrica de calidad.
- Auditoría de código heredado: aplicar el modelo sobre módulos sin tests para generar una primera red de seguridad antes de refactorizaciones, aprovechando su capacidad de matar mutantes sutiles.
- Agente de código en entornos de desarrollo: integrado en un agente que recibe un diff o un módulo y devuelve tests verificables, con la ventaja de que el modelo está entrenado para no generar falsos positivos sobre código correcto.
- Evaluación de calidad de tests: usar el modelo como generador de referencia para comparar suites existentes y detectar puntos ciegos en la cobertura de mutaciones.
- Formación y revisión de código: generar ejemplos de tests de casos límite para documentar el comportamiento esperado de APIs internas, reduciendo el tiempo de onboarding en equipos de ingeniería.
- Investigación en generación de código: servir como baseline ajustado en estudios sobre mutation testing y calidad de tests, con licencia Apache-2.0 que facilita la reproducibilidad.

## Benchmarks y rendimiento

Evaluación sobre PrismTest-Hard (hard_test, n = 500 módulos / 2.000 mutantes ocultos, 4 dominios no vistos), temperatura 0,0 y max_tokens 768 en sandbox Python 3.10 aislado.

| Modelo | Clean Mutation Kill Rate ↑ | All-4 Kill@1 ↑ | Clean Pass Rate ↑ | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTest-27B (Ep 2) | 68,00% | 52,40% | 75,60% | 22,3 | 213,0 |
| Qwen3.8-27B (base sin ajustar) | 19,45% | 16,20% | 38,00% | 68,9 | 764,7 |
| Gemma-4-31B-IT | 64,10% | 57,60% | 71,40% | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60% | 35,80% | 41,80% | 50,2 | 664,3 |
| Qwen3.6-35B-A3B | 33,05% | 25,60% | 36,80% | 64,0 | 768,0 |
| Qwen3.8-27B (referencia) | 24,30% | 20,80% | 40,60% | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10% | 17,40% | 32,40% | 70,7 | 763,1 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (27B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 60-64 GB.
- GPU recomendadas: A100 80GB, H100 80GB o dos GPU de 40 GB en paralelo. En consumer GPU no cabe en BF16.
- Cuantizaciones GGUF: permiten reducir requisitos; en Q4 el peso ronda los 15-16 GB, lo que puede caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se especifican cuantizaciones concretas ni sus requisitos exactos.
- Opciones de despliegue: vLLM o TGI para BF16 en servidor; llama.cpp u Ollama para GGUF en local; Tinker para fine-tuning adicional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTest-27B | 27B (denominación) | No disponible | 68,00% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Gemma-4-31B-IT | 31B | No disponible | 64,10% | No disponible en la información | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 39,60% | No disponible en la información | Hugging Face |
| Qwen3.8-27B (base) | 27B | No disponible | 19,45% | No disponible en la información | Hugging Face |

PrismTest-27B supera a Gemma-4-31B-IT en Clean Mutation Kill Rate (68,00% frente a 64,10%) con menos líneas de test por módulo (22,3 frente a 41,9) y menos tokens (213 frente a 579). Gemma-4-31B-IT, sin embargo, obtiene mejor All-4 Kill@1 (57,60% frente a 52,40%). Frente al modelo base Qwen3.8-27B, el ajuste supone una mejora de 48,55 puntos en Clean Mutation Kill Rate.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: aunque las particiones usan dominios de ingeniería disjuntos, el riesgo de sobreajuste al estilo del corpus generador es real.
- Solo soporta inglés según la metadata; el rendimiento en otros idiomas no está evaluado.
- Tarea muy especializada: no es un modelo generalista y su rendimiento fuera de generación de tests Python no está documentado.
- Riesgo de alucinación en APIs inexistentes o firmas incorrectas, especialmente en módulos fuera de los 14 dominios de entrenamiento.
- La tasa de falsos positivos se garantiza como 0% solo bajo el gating de clean_code en el benchmark; en producción puede haber casos no cubiertos.
- El tamaño de parámetros (27B) proviene de la denominación del modelo base y no está verificado; el recuento de parámetros del repo es sin verificar según la información de Hugging Face.
- No se documentan detalles de contexto máximo, tool calling ni modo thinking, lo que limita la planificación de integraciones avanzadas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B por si impusieran requisitos adicionales no reflejados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTest-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTest-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Dataset PrismDiff-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Dataset PrismPatch-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
