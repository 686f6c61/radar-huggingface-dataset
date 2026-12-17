# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación de 77,4 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13`, dentro de su línea "SemSimula". No es un transformer al uso: se presenta como un Fock-PARFLM (un modelo de lenguaje con arquitectura de espacio de Fock y registros virtuales), sin mecanismo de atención clásico, con un campo de intercambio conservativo formulado como potencial escalar derivado de mecánica lagrangiana. Se trata de la "generación 3" de una escalera de ablaciones pre-registrada: todos los caminos de gradiente que aplican están activos ("live gradients"), a diferencia de su gemelo de generación 2, donde varios estaban desconectados.

El modelo se entrenó sobre OpenWebText en inglés con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo que el resto de brazos de la escalera y que un GPT-2 emparejado. Su resultado principal es una perplejidad de validación de 54,21 en bloques de 512 tokens, un 33% mejor que su gemelo de generación 2 (80,90) gracias únicamente al cambio en la convención de gradientes. Sin embargo, el propio autor documenta que el campo de intercambio conservativo no aporta mejora medible: el modelo rinde un 2,1% peor que la variante sin ese campo (53,12).

Es relevante ahora como pieza de evidencia negativa y de metodología reproducible en investigación de arquitecturas alternativas al transformer: demuestra que la propagación completa de gradientes a través de los canales internos produce ganancias grandes y limpias, mientras que el mecanismo físico añadido (el campo conservativo de intercambio) no mejora el ajuste en el régimen entrenado. Su valor es científico y de ablación, no de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no transformer, sin atención clásica; campo de intercambio conservativo (potencial escalar), espacio de Fock, registros virtuales, canal inverso |
| Parametros totales | 77,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento y evaluación (bloques de 512); longitud máxima soportada no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); repo de 0,6 GB; formatos concretos de fichero no disponibles |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM, una arquitectura no transformer y sin atención que combina un mecanismo de espacio de Fock con registros virtuales y un canal inverso ("reverse channel"). Sobre el modelo base sin intercambio se añade un campo de intercambio conservativo: una interacción de tipo atención escrita como gradiente de un potencial escalar, con fuentes y enrutamiento propios. El brazo se denomina `attention_potential`, con L=2 (dos capas o niveles de interacción, según la nomenclatura de la escalera). La innovación de esta generación 3 es que el gradiente de la pérdida alcanza los tokens anteriores a través de tres rutas que en la generación 2 estaban desconectadas (`relax_grad_path`, `vphi_grad_path` y `xi_grad_path` en `model_parf_multixi.py`), manteniendo el forward idéntico al de su gemelo de generación 2.

El entrenamiento usa OpenWebText (split de validación para evaluación), en inglés, con 532.480.000 tokens exactos y el mismo tokenizador y lotes de validación que el resto de brazos. Se entrenó en una sesión de Colab a 1,68 s/paso, con fase de learning rate constante y posterior decaimiento. El autor reporta salud del run: 0 watchdogs, 0 picos, 1,4% de clip-hit (9 de 650 pasos registrados, norma máxima 1,14, entre los pasos 20.000 y 27.500); la norma global del gradiente subió de 0,43 a 0,91 en la fase constante y bajó a 0,75 en el decaimiento. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo de preentrenamiento de investigación.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con contexto de 512 tokens.
- No dispone de mecanismo de atención clásico; las interacciones entre tokens se modelan mediante el campo de intercambio conservativo y los registros virtuales.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio. El modelo está orientado a ablación de mecanismos y estudio de gradientes, no a uso conversacional.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: reproducir la escalera de ablaciones con presupuesto de tokens fijo (532,48 M) y comparar la convención de gradientes contra los brazos de generación 2 y 3 publicados por el autor.
- Estudio de propagación de gradientes en modelos con canales internos separados: el modelo sirve como caso controlado para medir el efecto de activar o desconectar rutas de gradiente (por ejemplo, comparar 54,21 frente a 80,90 del gemelo con fuentes desconectadas).
- Validación de hipótesis pre-registradas en entrenamiento de LM: el autor fija antes del run un punto (51) y una banda (46–56) y reporta el resultado real (54,21), lo que convierte al modelo en ejemplo de protocolo de pre-registro aplicado a arquitecturas.
- Benchmark de perplejidad en OpenWebText a escala pequeña (77,4 M de parámetros): útil como referencia rápida de perplejidad para modelos no transformer en la misma ventana de contexto de 512 tokens.
- Enseñanza y divulgación de modelos basados en energía y formulaciones lagrangianas: el modelo ilustra cómo escribir una interacción tipo atención como potencial escalar conservativo y qué ocurre al entrenarlo.
- Reproducción de experimentos en hardware modesto: con 77,4 M de parámetros y un repo de 0,6 GB, es viable reentrenar o evaluar variantes en una única GPU de consumo o en una sesión de Colab, como hizo el autor.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`). Todos los modelos de la tabla comparten presupuesto de entrenamiento (532,48 M tokens), corpus, tokenizador y lotes de validación.

| Modelo | Perplejidad (settled) | Diferencia frente a este modelo | Ratio vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| **Este modelo** (L=2, gen 3) | **54,21** | — | 1,088× | 77,4 M |
| Sin intercambio, mecanismo Fock activo, gradientes vivos, L=4 (gen 3) | 50,10 | +8,2% | 1,006× | 76,8 M |
| Sin intercambio, mecanismo Fock activo, gradientes vivos, L=2 (gen 3) | 53,12 | +2,1% | 1,066× | 76,8 M |
| Solo conservativo, gradientes vivos, L=2 (gen 3) | 57,76 | −6,1% | 1,160× | 76,6 M |
| `attention_potential` con enrutamiento endurecido (QK normalizado), L=2 (gen 3) | 52,90 | +2,5% | 1,062× | 77,4 M |
| `attention_potential`, solo el campo de intercambio con gradiente vivo, L=2 (sonda gen 2) | 61,11 | −11,3% | 1,227× | 77,4 M |
| Brazo `attention` (gen 2, L=2) | 63,51 | −14,6% | 1,275× | 77,4 M |
| Brazo `attention_potential` con todas las fuentes desconectadas (gen 2, L=2) | 80,90 | −33,0% | 1,624× | 77,4 M |
| Brazo `gpt2-matched` (L=8) | 49,81 | +8,8% | 1,000× | 33,7 M |

Notas del autor sobre el resultado:

- "Settled" es la media de las tres últimas evaluaciones (54,17, 54,35, 54,12); mejor valor 52,44 en el paso 31.000; final 54,12.
- La mejora del 33,0% frente al gemelo de generación 2 se atribuye únicamente a la convención de gradientes; también es un 11,3% mejor que la sonda padre, donde solo el gradiente del campo de intercambio estaba activo.
- El campo de intercambio conservativo, tal como se entrenó, no aporta: este modelo es un 2,1% peor que el mismo modelo sin el campo. Lideró entre los pasos 3.000 y 8.000 (5–7 puntos de perplejidad de ventaja) y perdió la ventaja hacia el paso 10.000 a medida que crecía el gradiente del campo.
- La versión con enrutamiento QK normalizado (`-rfqk`) mejora a 52,90 (2,4% mejor que este modelo), pero solo un 0,4% mejor que el modelo sin el campo, dentro del ruido de evaluación.
- El coste de la conservatividad no se mide aquí: requiere reentrenar el brazo `attention` no conservativo con gradientes vivos.
- En el paso 3.000: 118,14 frente a 133,74 de la sonda padre (−11,7%) y 123,59 del modelo L=2 sin intercambio con gradientes vivos en el mismo paso.
- Pre-registro: punto 51, banda 46–56, fijados antes del run; real 54,21, dentro de la banda. La línea clave (superar en más de un 2% al modelo L=2 sin intercambio, es decir, ~52,1 o menos) no se cumple: es un 2,1% peor. La mediana de ω·dt en la banda L=2 [3,3, 4,2] fue 2,07, un fallo.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 77,4 M de parámetros, en precisión completa (FP32) los pesos ocupan aproximadamente 310 MB; en FP16/BF16 unos 155 MB. El repo de 0,6 GB sugiere pesos en FP32 junto con otros artefactos.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cualquier GPU con 2 GB o más de VRAM debería alojar el modelo en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4090) y en GPUs integradas con suficiente memoria compartida; no hay cifras oficiales de latencia.
- Opciones de despliegue: la librería declarada es `pytorch`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no transformer, es improbable que funcione sin adaptación en los motores de inferencia estándar.
- Latencia y throughput: no disponibles. El único dato de velocidad es de entrenamiento: 1,68 s/paso en una sesión de Colab con lotes de 32 × 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OpenWebText (settled) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (Fock-PARFLM `attention_potential`, L=2, gen 3) | 77,4 M | 512 | 54,21 | CC-BY-4.0 | Hugging Face, pytorch |
| `semsimula-ladder-live-owt-d384-l2-none` (mismo modelo sin campo de intercambio) | 76,8 M | 512 | 53,12 | no disponible en la información | Hugging Face |
| `semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` (enrutamiento QK normalizado) | 77,4 M | 512 | 52,90 | no disponible en la información | Hugging Face |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` (GPT-2 emparejado por presupuesto) | 33,7 M | no disponible | 49,81 | no disponible en la información | Hugging Face |

La comparativa relevante es interna a la escalera SemSimula: todos los brazos comparten corpus, tokenizador y presupuesto de tokens, de modo que las diferencias de perplejidad son atribuibles al mecanismo y no al entrenamiento. Frente a arquitecturas estándar de tamaño similar (por ejemplo, GPT-2 de 124 M) no hay datos comparables en la información proporcionada; el único anclaje es el GPT-2 emparejado de 33,7 M, que obtiene 49,81 (este modelo es 1,088× su perplejidad).

## Limitaciones y advertencias

- El campo de intercambio conservativo no aporta mejora medible según el propio autor: el modelo es un 2,1% peor que la variante sin el campo.
- La línea pre-registrada clave no se cumple (se esperaba superar en más de un 2% al modelo sin intercambio; el resultado es un 2,1% peor) y la mediana de ω·dt (2,07) queda fuera de la banda prevista [3,3, 4,2].
- El coste de la conservatividad no está medido: falta reentrenar el brazo `attention` no conservativo con gradientes vivos.
- Solo inglés; no hay datos de capacidades multilingües.
- Contexto de 512 tokens, insuficiente para tareas que requieran documentos largos.
- Es un modelo de preentrenamiento de investigación: no hay ajuste por instrucciones, ni RLHF/DPO, ni evaluación de seguridad, ni soporte documentado de tool calling o agentes.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al entrenarse sobre OpenWebText se esperan los sesgos propios de ese corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para producción.
- Arquitectura no transformer y no estándar: los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) no están documentados como compatibles.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- La búsqueda web asociada no aportó información relevante sobre el modelo; solo devolvió un perfil de LinkedIn sin relación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección de generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo de generación 2 (`attention_potential`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Variante sin intercambio, L=2, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante sin intercambio, L=4, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante solo conservativa, L=2, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante con enrutamiento endurecido (`-rfqk`): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Sonda padre (solo campo de intercambio con gradiente vivo): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo `attention` de generación 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- GPT-2 emparejado por presupuesto: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Perfil del autor: https://huggingface.co/dimitarpg13
