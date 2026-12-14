# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del programa "semsimula", una línea de trabajo que explora modelos de lenguaje no-transformer y sin atención basados en mecánica lagrangiana y campos de potencial escalar. El modelo pertenece a la generación 3 ("Gen 3") del estudio escalonado (ladder study) y constituye el brazo `attention_potential` con L=2: un campo de intercambio conservativo (una interacción tipo atención escrita como potencial) sobre el modelo base sin intercambio, con todos los caminos de gradiente activos ("live").

El modelo resuelve un problema de investigación concreto: medir si un campo de intercambio conservativo aporta ganancia predictiva frente a un modelo equivalente sin ese campo, con presupuesto de tokens, corpus, tokenizador y lotes de validación idénticos. Tiene 77,4M de parámetros totales, dimensión d384, dos capas (L=2) y se entrena sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512).

Es relevante ahora porque forma parte de un estudio pre-registrado con ablaciones de mecanismo controladas: el autor congela predicciones antes de cada ejecución y publica los resultados, incluidos los fallos. En este caso, el campo conservativo no aporta mejora medible (el modelo es un 2,1% peor que su gemelo sin campo), lo que convierte la ficha en un dato útil para quien investigue arquitecturas alternativas al transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no-transformer, sin atención, basada en mecánica lagrangiana y potencial escalar; campo de intercambio conservativo) |
| Parametros totales | 77,4M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería pytorch; repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM, una variante no-transformer y sin atención que modela la interacción entre tokens como un sistema físico: un campo de intercambio conservativo expresado como potencial escalar, con canales de "reverse channel" y registros virtuales en espacio de Fock. La variante `attention_potential` añade una interacción tipo atención escrita como potencial sobre el modelo base sin intercambio. La innovación de la Gen 3 respecto a la Gen 2 es el convenio de gradientes: los caminos `relax_grad_path`, `vphi_grad_path` y `xi_grad_path` están todos en modo `'live'`, de modo que el gradiente de la pérdida alcanza tokens anteriores a través de Vφ, de ξ y de las fuentes y el enrutamiento del campo de intercambio. En la Gen 2 esos tres caminos estaban desconectados (detached).

El entrenamiento usa OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos, batch 32, bloque 512), idéntico al de todos los brazos de la Gen 2 y al GPT-2 emparejado de la comparativa, de forma que cualquier diferencia en la tabla es atribuible al modelo y no al presupuesto. La ejecución se realizó en una única sesión de Colab a 1,68 s/paso, con 0 activaciones del watchdog, 0 picos de pérdida y un 1,4% de pasos con clipping (9 de 650 registrados, norma máxima 1,14, entre los pasos 20.000 y 27.500). La norma global del gradiente subió de 0,43 a 0,91 durante la fase de learning rate constante y bajó a 0,75 en la fase de decaimiento. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés: el pipeline declarado es `text-generation` y el modelo se evalúa por perplejidad en OpenWebText.
- Modelado de lenguaje autorregresivo con contexto de bloque de 512 tokens.
- Interacción mediante campo de intercambio conservativo con enrutamiento QK (en la variante `rfqk`).
- Gradientes completamente activos a través de los canales Vφ, ξ y del campo de intercambio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como brazo de control en estudios de ablación de mecanismo, ya que comparte presupuesto de tokens, corpus y tokenizador con sus gemelos, lo que permite aislar el efecto de un componente concreto (el campo de intercambio conservativo).
- Reproducción de estudios pre-registrados: el autor publica predicciones congeladas antes de cada ejecución y los resultados posteriores, de modo que el modelo es útil para validar metodologías de pre-registro en machine learning.
- Análisis de convenios de gradiente: comparar este modelo con su gemelo de Gen 2 (perplejidad 80,90) cuantifica el efecto de mantener vivos los caminos de gradiente (54,21), un 33,0% mejor solo por el convenio.
- Docencia y divulgación sobre modelos físicos: la formulación lagrangiana y de potencial escalar permite ilustrar mecanismos de atención alternativos en cursos de arquitecturas de deep learning.
- Experimentación de bajo coste: con 77,4M de parámetros y un repositorio de 0,6 GB, se puede ejecutar en hardware modesto para probar variantes del código `model_parf_multixi.py`.
- Estudio de estabilidad de entrenamiento: los registros de norma de gradiente, clipping y picos de pérdida permiten analizar la dinámica de optimización de un modelo no-transformer con learning rate constante y decaimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Perplejidad (OpenWebText, bloque 512) | Parámetros |
|---|---:|---:|
| Este modelo (L=2, Gen 3) | 54,21 | 77,4M |
| Sin intercambio, Fock activo, live, L=4 (Gen 3) | 50,10 | 76,8M |
| Sin intercambio, Fock activo, live, L=2 (Gen 3) | 53,12 | 76,8M |
| Solo conservativo, live, L=2 (Gen 3) | 57,76 | 76,6M |
| attention_potential con enrutamiento endurecido, live, L=2 (Gen 3) | 52,90 | 77,4M |
| attention_potential, solo campo de intercambio live (Gen 2, sonda) | 61,11 | 77,4M |
| Brazo attention (Gen 2, L=2) | 63,51 | 77,4M |
| Brazo attention_potential, todo detached (Gen 2, L=2) | 80,90 | 77,4M |
| gpt2-matched (L=8) | 49,81 | 33,7M |

La perplejidad "settled" es la media de las tres últimas evaluaciones (54,17, 54,35, 54,12); la mejor fue 52,44 en el paso 31.000 y la final 54,12. Frente a GPT-2 emparejado, este modelo es 1,088× peor. En el paso 3.000 registró 118,14 frente a 133,74 de su sonda padre (−11,7%) y 123,59 del modelo sin intercambio live en el mismo paso. La predicción pre-registrada (punto 51, banda 46–56) se cumplió, pero la línea clave (superar en más de un 2% al modelo sin intercambio, es decir, ~52,1 o menos) no se cumplió: quedó un 2,1% peor. La mediana de ω·dt fue 2,07, fuera de la banda esperada [3,3, 4,2].

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 77,4M de parámetros, en fp32 ocuparía aproximadamente 310 MB de pesos y en fp16 unos 155 MB, más memoria de activaciones y contexto.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna debería poder alojarlo.
- Cabe en GPU consumer: sí, por el tamaño del modelo (77,4M de parámetros), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: no se documentan; la librería declarada es pytorch y el código de referencia es `model_parf_multixi.py`, por lo que la integración con vLLM, llama.cpp, Ollama o TGI no está soportada de forma nativa.
- Latencia y throughput: no disponibles; el único dato es 1,68 s/paso durante el entrenamiento en una sesión de Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (Gen 3, L=2) | 77,4M | bloque 512 | 54,21 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, L=2) | 76,8M | bloque 512 | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk (Gen 3, L=2) | 77,4M | bloque 512 | 52,90 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7M | bloque 512 | 49,81 | CC-BY-4.0 | Hugging Face |

Las alternativas comparables son los propios brazos del estudio semsimula, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El campo de intercambio conservativo no aporta mejora medible: este modelo es un 2,1% peor que el mismo modelo sin el campo (53,12 frente a 54,21).
- El coste de la conservatividad no se ha medido: requiere reentrenar el brazo `attention` no conservativo con gradientes live.
- La variante con enrutamiento QK endurecido (52,90) solo mejora un 0,4% al modelo sin campo, dentro del ruido de evaluación, por lo que el campo sigue sin aportar nada medible.
- La predicción pre-registrada clave no se cumplió y la mediana de ω·dt quedó fuera de la banda esperada.
- Modelo de investigación: no está pensado para producción ni para uso comercial directo, aunque la licencia CC-BY-4.0 lo permitiría con atribución.
- Solo soporta inglés y no se documentan capacidades multilingües.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 77,4M de parámetros entrenado con 532M de tokens, su calidad generativa es limitada.
- No se documentan sesgos conocidos, pero el corpus OpenWebText presenta los sesgos habituales de texto web en inglés.
- No se documentan cuantizaciones ni formatos de pesos alternativos, lo que dificulta el despliegue con herramientas estándar.
- La perplejidad declarada no está verificada de forma independiente (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 (attention_potential, todo detached): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda padre Gen 2 (solo campo de intercambio live): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Modelo sin intercambio, Gen 3, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Modelo sin intercambio, Gen 3, L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante solo conservativa, Gen 3, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante con enrutamiento endurecido, Gen 3, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo attention Gen 2, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- GPT-2 emparejado (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
