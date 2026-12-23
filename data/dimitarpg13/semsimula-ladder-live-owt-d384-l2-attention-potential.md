# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación de 77,4 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: pertenece a la familia Fock-PARFLM, un modelo de lenguaje de espacio de Fock con registros virtuales y canal inverso, en el que la interacción tipo atención se formula como un campo de intercambio conservativo derivado de un potencial escalar, en lugar de un bloque de atención convencional. Esta variante concreta (`attention_potential`, L=2) corresponde a la generación 3 del estudio escalera del autor, en la que todos los caminos de gradiente aplicables están activos ("live gradients").

El modelo se entrenó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos de la generación 2 y al GPT-2 emparejado de la comparativa del autor, de modo que las diferencias de perplejidad reflejan diferencias entre arquitecturas y no entre presupuestos de entrenamiento. Su perplejidad de validación asentada es 54,21 en bloques de 512 tokens, un 1,088× la de GPT-2 en la misma configuración.

Su relevancia es fundamentalmente metodológica: forma parte de una ablación de mecanismos pre-registrada que compara atención clásica, campos de potencial conservativo y modelos sin intercambio, y documenta de forma explícita que el campo de intercambio conservativo, tal como se entrenó, no aporta mejora medible frente al modelo sin campo (es un 2,1 % peor). Es un artefacto de investigación reproducible, no un modelo destinado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no transformer, sin bloque de atención); campo de intercambio conservativo tipo atención formulado como potencial escalar, con registros virtuales, canal inverso y espacio de Fock |
| Parametros totales | 77,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el entrenamiento y la evaluación se realizan con bloques de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`, `library_name: pytorch`); tamaño del repositorio 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM, una arquitectura de lenguaje no transformer construida sobre un espacio de Fock con registros virtuales y un canal inverso. La interacción tipo atención se implementa como un campo de intercambio conservativo: una interacción escrita como gradiente de un potencial escalar, en lugar de un bloque de atención estándar. La variante `attention_potential` añade ese campo de intercambio conservativo sobre el modelo base sin intercambio, con exactamente el mismo pase hacia delante que su gemelo de la generación 2. La generación 3 se distingue por tener todos los caminos de gradiente activos (`relax_grad_path`, `vphi_grad_path` y `xi_grad_path` en estado `'live'` en `model_parf_multixi.py`): la pérdida llega ahora a tokens anteriores a través de Vφ, de ξ y de las fuentes y el enrutamiento del campo de intercambio, que en la generación 2 estaban desconectados.

El entrenamiento se realizó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos, lote de 32, secuencia de 512), el mismo corpus, tokenizador y lotes de validación que el resto de brazos de la escalera y que el GPT-2 emparejado. El autor documenta salud del entrenamiento: 0 activaciones del watchdog, 0 picos, 1,4 % de pasos con clipping (9 de 650 pasos registrados, norma máxima 1,14, todos entre los pasos 20.000 y 27.500), norma global de gradiente que sube de 0,43 a 0,91 en la fase de tasa de aprendizaje constante y baja a 0,75 en el decaimiento; una sesión de Colab, ejecución desde cero, 1,68 s/paso. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés: el pipeline declarado es `text-generation`.
- Modelado de lenguaje autorregresivo evaluado mediante perplejidad en OpenWebText (validación, bloques de 512 tokens).
- Interacción tipo atención implementada como campo de intercambio conservativo con fuentes y enrutamiento diferenciables.
- Mecanismo Fock con registros virtuales y canal inverso, con todos los caminos de gradiente activos en esta generación.
- Etiquetas think: no se menciona soporte de modo de razonamiento ni etiquetas think en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si una interacción tipo atención formulada como potencial conservativo puede sustituir a un bloque de atención estándar con el mismo presupuesto de tokens (532,48 M) y el mismo corpus (OpenWebText).
- Ablación de mecanismos pre-registrada: permite reproducir la comparación entre el brazo `attention_potential` (54,21 PPL), el modelo sin campo de intercambio (53,12 PPL) y el brazo conservativo puro (57,76 PPL), todos con gradientes activos y el mismo presupuesto.
- Estudio de convenciones de gradiente: el modelo documenta una mejora del 33,0 % de perplejidad frente a su gemelo de generación 2 (80,90 PPL) atribuida únicamente a mantener vivos los caminos de gradiente, lo que lo convierte en un caso de estudio sobre cómo el grafo de diferenciación afecta al resultado final.
- Reproducción de experimentos de física informada en modelos de lenguaje: los tags `lagrangian-mechanics`, `energy-based-model` y `physics-informed` indican que el modelo puede usarse como base para probar formulaciones de potencial escalar en modelos de lenguaje.
- Evaluación de estabilidad de entrenamiento en entornos de recursos limitados: el autor reporta una ejecución completa en una sesión de Colab a 1,68 s/paso, lo que hace del modelo un candidato para validar protocolos de entrenamiento de bajo coste con presupuesto de tokens fijo.
- Referencia negativa en diseño de arquitecturas: dado que el campo conservativo no aporta mejora medible (2,1 % peor que el modelo sin campo), el modelo es útil como evidencia documentada de un diseño que no funcionó, para evitar repetir la misma línea en proyectos similares.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validación) | Perplejidad asentada en bloque 512 (media de las tres últimas evaluaciones de 500 pasos) | 54,21 |

Comparativa interna de la escalera, con el mismo presupuesto de 532,48 M de tokens (datos del autor):

| Modelo | PPL asentada | Frente a este modelo | Frente a GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, `attention_potential`, Gen 3) | 54,21 | — | 1,088× | 77,4 M |
| Sin intercambio, mecanismo Fock activo, gradientes vivos, L=4 (Gen 3) | 50,10 | +8,2 % | 1,006× | 76,8 M |
| Sin intercambio, mecanismo Fock activo, gradientes vivos, L=2 (Gen 3) | 53,12 | +2,1 % | 1,066× | 76,8 M |
| Solo conservativo, gradientes vivos, L=2 (Gen 3) | 57,76 | −6,1 % | 1,160× | 76,6 M |
| `attention_potential` con enrutamiento endurecido, todo vivo, L=2 (Gen 3) | 52,90 | +2,5 % | 1,062× | 77,4 M |
| `attention_potential`, solo campo de intercambio vivo, L=2 (sonda Gen 2) | 61,11 | −11,3 % | 1,227× | 77,4 M |
| Brazo `attention` (Gen 2, L=2) | 63,51 | −14,6 % | 1,275× | 77,4 M |
| Brazo `attention_potential` con todas las fuentes desconectadas (Gen 2, L=2) | 80,90 | −33,0 % | 1,624× | 77,4 M |
| Brazo `gpt2-matched` (L=8) | 49,81 | +8,8 % | 1,000× | 33,7 M |

Detalles adicionales reportados: la PPL asentada es la media de las tres últimas evaluaciones (54,17; 54,35; 54,12); mejor valor 52,44 en el paso 31.000; valor final 54,12. En el paso 3.000: 118,14 frente a 133,74 de la sonda padre (−11,7 %) y 123,59 del modelo L=2 sin intercambio con gradientes vivos en el mismo paso. Pre-registro: punto 51, banda 46–56 fijada antes de la ejecución; real 54,21, dentro de la banda. La línea clave del pre-registro (superar al modelo L=2 sin intercambio en más de un 2 %, es decir, ~52,1 o menos) no se cumple: es un 2,1 % peor. La mediana de ω·dt en la banda L=2 [3,3; 4,2] fue 2,07, lo que el autor califica de fallo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 77,4 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 310 MB; en fp16/bf16, unos 155 MB. El repositorio ocupa 0,6 GB.
- GPU recomendadas: no disponible. El autor reporta que el entrenamiento completo se ejecutó en una sesión de Colab a 1,68 s/paso, lo que indica que el modelo cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, por tamaño (77,4 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible. La model card solo declara `library_name: pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer (sin bloque de atención) los motores estándar de inferencia no son aplicables sin trabajo adicional.
- Latencia y throughput estimados: no disponible para inferencia; solo se reporta 1,68 s/paso durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (512, asentada) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (`attention_potential`, L=2, Gen 3) | 77,4 M | bloques de 512 en entrenamiento/evaluación | 54,21 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-none` (Gen 3, L=2, sin intercambio) | 76,8 M | bloques de 512 | 53,12 | no disponible en la información | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` (Gen 3, L=2, enrutamiento endurecido) | 77,4 M | bloques de 512 | 52,90 | no disponible en la información | Hugging Face |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` (L=8) | 33,7 M | bloques de 512 | 49,81 | no disponible en la información | Hugging Face |

Los tres modelos comparables pertenecen al mismo estudio escalera del mismo autor, comparten corpus, tokenizador, presupuesto de tokens (532,48 M) y lotes de validación, por lo que la comparación es directa. Frente al modelo sin campo de intercambio, este modelo es un 2,1 % peor; frente a la variante con enrutamiento QK normalizado, un 2,5 % peor; frente al GPT-2 emparejado, un 8,8 % peor en perplejidad con más del doble de parámetros. No se dispone de datos de modelos externos a la escalera en la información proporcionada.

## Limitaciones y advertencias

- El campo de intercambio conservativo no aporta mejora medible: este modelo es un 2,1 % peor que el mismo modelo sin el campo, y la variante con enrutamiento endurecido solo mejora un 0,4 % sobre el modelo sin campo, dentro del ruido de evaluación.
- La línea clave del pre-registro no se cumple (se esperaba ~52,1 o menos y se obtuvo 54,21), y la mediana de ω·dt (2,07) queda fuera de la banda pre-registrada [3,3; 4,2].
- El coste de la conservatividad no está medido: requiere reentrenar el brazo `attention` no conservativo con gradientes vivos.
- El modelo solo está entrenado y evaluado en inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto no está documentada más allá de los bloques de 512 tokens usados en entrenamiento y evaluación.
- Riesgo de alucinación: no evaluado; el modelo no tiene datos de benchmarks de generación más allá de la perplejidad, ni de tool calling, agentes o razonamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Arquitectura no transformer sin bloque de atención: los motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) no son compatibles sin adaptación, y no se documentan formatos cuantizados.
- Métrica no verificada: la perplejidad de 54,21 está marcada como `verified: false` en el `model-index`.
- Reproducibilidad limitada: el entrenamiento se ejecutó en una única sesión de Colab, con 1,68 s/paso; no se documentan semillas ni múltiples ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 (`attention_potential`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Modelo sin intercambio, L=4 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Modelo sin intercambio, L=2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Solo conservativo, L=2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- `attention_potential` con enrutamiento endurecido (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Sonda padre (Gen 2, solo campo de intercambio vivo): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo `attention` (Gen 2, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo `gpt2-matched` (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
