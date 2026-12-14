# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob es un modelo de lenguaje de investigación desarrollado por dimitarpg13, publicado en Hugging Face bajo licencia CC-BY-4.0. Forma parte de la colección "Semantic Simulation Gen 3", un estudio escalonado (ladder study) pre-registrado que compara arquitecturas conservativas no-transformer frente a modelos basados en atención. Este modelo concreto es la variante de primer orden (first-order gradient flow) de su gemelo de segundo orden PM2-PMX16, entrenado sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

El modelo emplea un núcleo conservativo basado en un potencial escalar y mecánica lagrangiana, con dos pozos de modo Poisson (Poisson-mode wells) y 16 canales PMX. La arquitectura es deliberadamente no-transformer y libre de atención (attention-free), con inferencia de memoria constante. Su relevancia es fundamentalmente científica: sirve para aislar el efecto de la dinámica de segundo orden (velocidad e inercia) frente a la de primer orden en modelos conservativos, manteniendo todo lo demás idéntico.

Con 384 dimensiones ocultas y 2 capas (según la nomenclatura d384-l2 del identificador), el modelo logra una perplejidad de validación de 53,81 en el bloque 512, superando ligeramente a su gemelo de segundo orden (54,71) y situándose a la par del mejor modelo conservativo de la serie cuando este se ejecutó. No es un modelo pensado para producción, sino una pieza de un experimento controlado sobre dinámica de gradientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer, attention-free, basado en potencial escalar y mecánica lagrangiana (primer orden, flujo de gradiente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "semsimula", un enfoque de simulación semántica que modela el lenguaje como un sistema físico conservativo. En lugar de atención, utiliza un potencial escalar con dos pozos de modo Poisson (PM2) y 16 canales PMX, con dinámica de primer orden: el resorte congelado de los pozos y los modos rígidos se relajan de forma exacta, sin velocidad en ningún punto. La geometría subyacente es riemanniana (métrica de Jacobi, geodésicas riemannianas), y el entrenamiento emplea integradores tipo BAOAB y formulaciones cFC (coarse-grained field). El identificador indica 384 dimensiones ocultas y 2 capas.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), siguiendo el presupuesto y el calendario del ladder Gen 3, desde el paso 0 con semilla 0, idéntico a su gemelo de segundo orden y al par K=16. Esto permite comparaciones emparejadas: las ejecuciones ven los mismos lotes de entrenamiento y evaluación, con correlación de 0,999 entre sus cambios de evaluación paso a paso. El estudio está pre-registrado en el repositorio GitHub del autor (First_vs_Second_Order_Series.md).

## Capacidades

- Generación de texto autoregresiva en inglés sobre el dominio de OpenWebText (texto web general).
- Modelado de lenguaje con perplejidad competitiva dentro de su familia experimental.
- Inferencia con memoria constante (constant-memory inference) gracias a su naturaleza no-transformer y libre de atención.
- Participación en estudios de ablación de mecanismos (mechanism ablation) y comparaciones emparejadas de dinámica.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, visión ni audio.
- Capacidades multilingües: únicamente inglés según la model card.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de referencia controlado para medir el efecto de la dinámica de primer orden frente a la de segundo en modelos conservativos, con presupuesto de tokens y semilla idénticos.
- Estudios de ablación reproducibles: al compartir lotes de entrenamiento y evaluación con su gemelo, permite análisis emparejados de diferencias de perplejidad con intervalos estrechos.
- Experimentos de mecánica lagrangiana aplicada al lenguaje: útil para validar formulaciones de potencial escalar, pozos de modo Poisson y geometría riemanniana en modelado de lenguaje.
- Benchmarking de eficiencia de memoria: su inferencia de memoria constante lo hace adecuado para probar despliegues con requisitos de memoria acotados frente a transformers de tamaño comparable.
- Reproducción de estudios pre-registrados: investigadores pueden replicar el ladder Gen 3 y verificar las conclusiones publicadas sobre primer vs segundo orden.
- Docencia y divulgación: ejemplo didáctico de modelo energy-based y conservativo aplicado a generación de texto, con código y resultados abiertos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, asentado) | OpenWebText validation | 53,81 |
| Perplejidad de validación (mejor, paso 31.000) | OpenWebText validation | 51,90 |

Comparación emparejada dentro de la serie (perplejidad, menor es mejor):

| Par | Segundo orden | Primer orden (este modelo) | Diferencia |
|---|---:|---:|---:|
| OpenWebText, 2 pozos PM2-PMX16 | 54,71 | 53,81 | −1,6% |
| OpenWebText, 16 pozos PMX-K16 | 54,24 | 53,73 | −0,9% |
| OpenWebText, 64 pozos PMX | 54,63 | 54,02 | −1,1% |
| OpenWebText, sin pozos | 58,32 | 61,16 | +4,9% |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,3 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPUs de consumo, aunque no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Muy probablemente sí dado el tamaño del repo, pero no está documentado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería es PyTorch puro y la arquitectura no-transformer probablemente requiere código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-PMX16) | no disponible (d384, 2 capas) | 512 (entrenamiento) | 53,81 | CC-BY-4.0 | Hugging Face |
| semsimula PM2-PMX16 (segundo orden) | no disponible | 512 | 54,71 | CC-BY-4.0 | Hugging Face |
| semsimula FO-b-PMX-K16 | no disponible | 512 | 53,73 | CC-BY-4.0 | Hugging Face |
| semsimula SR2 (sin pozos) | no disponible | 512 | 58,32 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer convencionales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está diseñado ni validado para uso en producción.
- Entrenado únicamente en inglés y sobre OpenWebText, por lo que su dominio y cobertura lingüística son limitados.
- Perplejidad de validación elevada (53,81) en términos absolutos, muy lejos de modelos transformer modernos; no apto para generación de calidad general.
- Riesgo de alucinación y de texto incoherente presumiblemente alto dado el tamaño y el presupuesto de entrenamiento, aunque no se documenta explícitamente.
- Contexto de entrenamiento corto (bloques de 512 tokens); no se especifica ventana de inferencia.
- No se documentan sesgos específicos, pero al entrenar sobre texto web puede heredar sesgos del corpus.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero la falta de soporte en frameworks estándar (vLLM, llama.cpp) dificulta su despliegue.
- Resultados de benchmarks no verificados de forma independiente (verified: false).
- Requiere código específico del autor para cargar y ejecutar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Modelo FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (ladder OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio GitHub del autor (documento pre-registrado): https://github.com/dimitarpg13/s
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
