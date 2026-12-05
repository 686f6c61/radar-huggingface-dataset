# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen
semsimula-ladder-live-owt-d384-l2-attention-potential es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el investigador dimitarpg13 dentro de su línea de trabajo semsimula, que explora arquitecturas no transformer y libres de atención formuladas desde principios de mecánica lagrangiana y campos de potencial escalar. El modelo pertenece a la generación 3 de un estudio escalonado (ladder study) pre-registrado, en el que cada brazo del estudio se entrena con un presupuesto de tokens idéntico para aislar el efecto de cada mecanismo.

Concretamente, esta ficha corresponde al brazo `attention_potential` en L=2: un campo de intercambio conservativo (una interacción de tipo atención escrita como potencial) superpuesto a un modelo base sin intercambio, con todos los caminos de gradiente activos. El modelo tiene 77,4 M de parámetros, se entrenó sobre OpenWebText y declara una perplejidad de validación de 54,21 en bloques de 512 tokens. Su interés es fundamentalmente de investigación: mide si un campo de atención conservativo aporta algo frente a la misma arquitectura sin él, y el resultado declarado por el autor es negativo.

La relevancia actual no reside en su rendimiento absoluto (queda un 8,8% por encima de un GPT-2 pequeño emparejado en presupuesto), sino en la metodología: comparaciones con presupuesto de tokens igualado, pre-registro de hipótesis y bandas de aceptación, y ablaciones de mecanismo que permiten atribuir diferencias de perplejidad a decisiones arquitectónicas concretas en lugar de a variaciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no transformer, libre de atención, con campo de intercambio conservativo (potencial escalar) y registros virtuales |
| Parametros totales | 77,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (checkpoint nativo de la librería pytorch); no se declara GGUF ni safetensors |
| Dimensión del modelo | d=384 |
| Profundidad / niveles | L=2 |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo se enmarca en la familia Fock-PARFLM, una arquitectura no transformer y sin mecanismo de atención clásico que organiza el cómputo en torno a un espacio de Fock con registros virtuales y un canal inverso ("reverse channel"). Sobre esa base se añade un campo de intercambio conservativo: una interacción de tipo atención expresada como el gradiente de un potencial escalar, lo que garantiza que la fuerza sea conservativa. La innovación de esta generación 3 respecto a la generación 2 es que todos los caminos de gradiente relevantes (`relax_grad_path`, `vphi_grad_path`, `xi_grad_path`) están activos: la pérdida propaga gradiente hacia tokens anteriores a través de Vφ, de ξ y de las fuentes y el enrutamiento del campo de intercambio, mientras que en la generación 2 esos tres caminos estaban desconectados.

El entrenamiento se realizó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens, idéntico al de todos los brazos de la generación 2 y al GPT-2 emparejado de la comparativa, con el mismo corpus, tokenizer y lotes de validación. No se menciona RLHF ni DPO. El autor reporta salud del run: cero activaciones de watchdog, cero picos de pérdida, una tasa de clipping del 1,4% (9 de 650 pasos registrados, norma máxima 1,14, todos entre los pasos 20.000 y 27.500), norma global de gradiente que sube de 0,43 a 0,91 en la fase de learning rate constante y baja a 0,75 en la fase de decaimiento, y 1,68 s/paso en una única sesión de Colab. El run fue pre-registrado: el punto 51 con banda 46–56 quedó congelado antes del entrenamiento y el valor real (54,21) cayó dentro de la banda, aunque la línea clave (superar en más de un 2% al modelo L=2 sin intercambio) no se cumplió.

## Capacidades
- Generación de texto autorregresiva en inglés, con contexto de 512 tokens.
- Modelado de lenguaje a nivel de token orientado a investigación; no se documentan ajustes por instrucciones ni por preferencias.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.
- No se declara modo de razonamiento explícito, visión, audio ni otras modalidades.
- Sirve como artefacto de ablación: permite comparar directamente el efecto del campo de intercambio conservativo frente a su gemelo sin campo y frente a variantes con rutas de gradiente desconectadas.

## Casos de uso
- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado (mismo corpus, tokenizer, presupuesto y lotes de validación) para estudiar si un campo de atención conservativo aporta ganancia medible.
- Ablación de mecanismos: comparar esta ficha con `semsimula-ladder-live-owt-d384-l2-none` (el mismo modelo sin campo de intercambio) permite atribuir la diferencia de perplejidad (2,1% peor) al campo y no al presupuesto de entrenamiento.
- Estudio de convenciones de gradiente: frente a su gemelo de generación 2 con fuentes desconectadas (80,90 de perplejidad), este modelo baja a 54,21, un 33,0% menos, lo que lo convierte en evidencia útil sobre el impacto de mantener vivos los caminos de gradiente.
- Reproducción de experimentos pre-registrados: el run documenta predicciones congeladas, bandas de aceptación y métricas de salud del entrenamiento, útil para quienes investigan prácticas de reproducibilidad.
- Experimentos de modelado de lenguaje a pequeña escala: con 77,4 M de parámetros y un repositorio de 0,6 GB, se puede entrenar y evaluar en hardware modesto (una sesión de Colab a 1,68 s/paso) para probar variantes del mecanismo.
- Docencia y divulgación: ilustra cómo se diseña una escalera de ablaciones con presupuesto igualado y cómo se interpretan diferencias de perplejidad dentro del ruido de evaluación.
- Generación de texto exploratoria en inglés: puede usarse para muestreo cualitativo, aunque su perplejidad (54,21) está lejos de modelos pequeños convencionales y no se recomienda para producción.

## Benchmarks y rendimiento

| Modelo | Perplejidad de validación (OpenWebText, bloque 512) | Parámetros | Diferencia frente a este modelo |
|---|---:|---:|---:|
| Este modelo (L=2, attention_potential, gradientes vivos) | 54,21 | 77,4 M | — |
| no-exchange, Fock activo, gradientes vivos, L=4 (Gen 3) | 50,10 | 76,8 M | +8,2% |
| no-exchange, Fock activo, gradientes vivos, L=2 (Gen 3) | 53,12 | 76,8 M | +2,1% |
| conservative-only, gradientes vivos, L=2 (Gen 3) | 57,76 | 76,6 M | −6,1% |
| attention_potential con enrutamiento endurecido, todo vivo, L=2 (Gen 3) | 52,90 | 77,4 M | +2,5% |
| attention_potential, solo campo de intercambio vivo, L=2 (sonda Gen 2) | 61,11 | 77,4 M | −11,3% |
| Brazo attention (Gen 2, L=2) | 63,51 | 77,4 M | −14,6% |
| Brazo attention_potential con todas las fuentes desconectadas (Gen 2, L=2) | 80,90 | 77,4 M | −33,0% |
| gpt2-matched (L=8) | 49,81 | 33,7 M | +8,8% |

El valor "settled" es la media de las tres últimas evaluaciones (54,17, 54,35, 54,12); el mejor valor fue 52,44 en el paso 31.000 y el final 54,12. En el paso 3.000 el modelo registraba 118,14 frente a 133,74 de su sonda padre (−11,7%) y 123,59 del modelo L=2 sin intercambio con gradientes vivos en el mismo paso. La métrica ω·dt, con mediana esperada en la banda L=2 de [3,3, 4,2], quedó en 2,07, fuera de banda. Los resultados están declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; con 77,4 M de parámetros en precisión de 32 bits el checkpoint ocupa aproximadamente 0,3 GB, y el repositorio completo 0,6 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: al tratarse de un modelo de investigación de 77,4 M de parámetros, cualquier GPU consumer reciente es suficiente; el autor entrenó en una única sesión de Colab, lo que sugiere GPUs tipo T4 o superiores.
- Cabe en GPU consumer: sí, sin restricciones prácticas de memoria.
- Opciones de despliegue: al publicarse únicamente como pesos PyTorch con código propio (no se declaran pesos GGUF ni safetensors), el despliegue requiere cargar el checkpoint con PyTorch y el código del autor (`model_parf_multixi.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 1,68 s/paso durante el entrenamiento en Colab; no se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (semsimula Gen 3, L=2) | 77,4 M | 512 | 54,21 | CC BY 4.0 | Pesos PyTorch en Hugging Face |
| semsimula Gen 3, L=2, sin intercambio | 76,8 M | 512 | 53,12 | CC BY 4.0 | Pesos PyTorch en Hugging Face |
| semsimula Gen 3, L=4, sin intercambio | 76,8 M | 512 | 50,10 | CC BY 4.0 | Pesos PyTorch en Hugging Face |
| gpt2-matched (L=8) | 33,7 M | 512 | 49,81 | no disponible en la información | Pesos PyTorch en Hugging Face |

La comparación relevante es interna a la escalera semsimula, ya que el autor iguala presupuesto de tokens, corpus, tokenizer y lotes de validación entre todos los brazos. Frente a GPT-2 pequeño emparejado, este modelo es un 8,8% peor en perplejidad con más del doble de parámetros. No se dispone de comparaciones con modelos convencionales de tamaño similar bajo el mismo presupuesto.

## Limitaciones y advertencias
- El propio autor concluye que el campo de intercambio conservativo, tal como se entrenó, no aporta nada: este modelo es un 2,1% peor que el mismo modelo sin el campo, y la versión con enrutamiento endurecido solo mejora un 0,4% a la variante sin campo, dentro del ruido de evaluación.
- El precio de la conservatividad no se mide en este trabajo; requeriría reentrenar el brazo `attention` no conservativo con gradientes vivos.
- La hipótesis pre-registrada clave no se cumplió: se esperaba superar en más del 2% al modelo L=2 sin intercambio y el resultado quedó un 2,1% por debajo; además, la métrica ω·dt (2,07) quedó fuera de la banda esperada [3,3, 4,2].
- Perplejidad de 54,21 en OpenWebText, un 8,8% peor que un GPT-2 pequeño emparejado en presupuesto; no es un modelo competitivo para generación de texto en producción.
- Contexto limitado a 512 tokens, insuficiente para la mayoría de aplicaciones conversacionales o de documentos largos.
- Solo inglés; no se declara soporte multilingüe.
- No se documentan ajustes por instrucciones, RLHF ni DPO, por lo que no cabe esperar un comportamiento alineado ni seguimiento fiable de instrucciones.
- Riesgo de alucinación no evaluado; no se publican métricas de factualidad ni de sesgo.
- Los resultados son declarados por el autor y no verificados de forma independiente; la model card no incluye evaluaciones de terceros.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de idoneidad para producción.
- No se declaran pesos en formatos estándar de inferencia (GGUF, safetensors) ni compatibilidad con servidores de inferencia habituales, lo que complica su despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección Gen 3 con gradientes vivos: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo sin intercambio, L=2, Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gemelo sin intercambio, L=4, Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante conservative-only, L=2, Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante con enrutamiento endurecido (QK normalizado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Sonda padre Gen 2 con solo el campo de intercambio vivo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo attention_potential Gen 2 con fuentes desconectadas: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- GPT-2 emparejado en presupuesto: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
