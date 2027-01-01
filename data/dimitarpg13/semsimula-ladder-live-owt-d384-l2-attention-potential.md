# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación de 77,4 M de parámetros desarrollado por el usuario `dimitarpg13` dentro de la línea de trabajo "semsimula" (Fock-PARFLM). No es un transformer: se trata de un modelo no basado en bloques de atención, con formulación física de mecánica lagrangiana, campo escalar de potencial y modelo basado en energía, entrenado sobre OpenWebText en inglés.

Esta variante corresponde al brazo `attention_potential` de nivel L=2 de la "escalera" (ladder) de ablaciones pre-registradas, en su generación 3, donde todos los caminos de gradiente aplicables están activos (incluidos los del campo de intercambio conservativo, ξ y Vφ). Su relevancia es metodológica: sirve para medir de forma aislada qué aporta un campo de intercambio conservativo tipo atención frente al mismo modelo sin ese campo, con presupuesto de tokens idéntico (532.480.000 tokens) al resto de brazos y al GPT-2 emparejado.

Contexto y cuantizaciones no están documentados en la información disponible. Resultados declarados por el autor: perplejidad de validación de 54,21 en OpenWebText (bloque 512, media de las tres últimas evaluaciones cada 500 pasos), un 2,1 % peor que el mismo modelo sin el campo de intercambio (53,12) y 1,088× la perplejidad del GPT-2 emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no transformer, sin bloque de atencion; modelo lagrangiano informado por fisica con campo escalar de potencial, campo de intercambio conservativo ("attention potential") y canales virtuales (reverse channel, virtual registers) |
| Parametros totales | 77,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio de pytorch, 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM ("particle-field" con espacio de Fock y registros virtuales), un diseño no transformer que sustituye el bloque de atención por dinámicas con estructura de mecánica lagrangiana: un potencial escalar Vφ, variables ξ y un campo de intercambio conservativo presentado como una interacción tipo atención escrita en forma de potencial. En esta generación 3, `relax_grad_path`, `vphi_grad_path` y `xi_grad_path` están en modo `live`, de modo que el gradiente de la pérdida llega a los tokens anteriores a través de Vφ, ξ y las fuentes y el enrutamiento del campo de intercambio; en la generación 2 esos tres caminos estaban desacoplados (detached). El pase forward es exactamente el mismo que el de su gemelo de la generación 2.

El entrenamiento se realizó sobre OpenWebText en inglés con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de brazos de la escalera y que el GPT-2 emparejado. No se documentan fases de RLHF ni DPO. El autor reporta salud del entrenamiento estable (0 alertas de watchdog, 0 picos, 1,4 % de recortes de gradiente con norma máxima 1,14 entre los pasos 20.000 y 27.500; norma de gradiente global de 0,43 a 0,91 y caída a 0,75 en la fase de decaimiento; 1,68 s/paso en una sesión de Colab).

## Capacidades

- Generación de texto autoregresiva en inglés (`pipeline_tag: text-generation`), volcada en el estudio de ablaciones de mecanismo.
- Experimentación física e interpretabilidad: permite comparar contribuciones de mecanismos (campo de intercambio conservativo, canales virtuales y gradientes activos) bajo presupuesto de tokens idéntico.
- Despliegue como modelo de investigación para generar continuaciones de 512 tokens en CPU/GPU.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, matemáticas avanzadas, código, visión ni audio.
- Capacidades multilingües limitadas al inglés declarado.
- No tiene modo "thinking"; no se mencionan etiquetas think.

## Casos de uso

- Reproducción de ablaciones de mecanismo: el modelo permite aislar el efecto del campo de intercambio conservativo frente al brazo sin campo (53,12 frente a 54,21 PPL) con el mismo corpus y presupuesto, para validar conclusiones metodológicas.
- Investigación en alternativas al transformer: sirve como punto de partida para estudiar arquitecturas energéticas y lagrangianas sin bloque de atención con coste de cómputo reducido (1,68 s/paso en Colab, 77,4 M de parámetros).
- Pruebas de interpretabilidad de caminos de gradiente: al estar `live` los tres canales (Vφ, ξ y campo de intercambio), se puede analizar la contribución de cada rama de retropropagación al desenlace de entrenamiento.
- Generación de texto de dominio acotado en laboratorio: continuaciones de fragmentos de 512 tokens sobre estilo web inglés, para análisis de perplejidad y comparación con modelos emparejados.
- Docencia en aprendizaje automático: caso de estudio reproducible de un diseño no transformer con licencia CC-BY-4.0 para materiales curriculares.
- Evaluación de pre-registración y rigor experimental: permite verificar resultados frente a la predicción (banda 46–56, valor real 54,21) y frente a criterios de éxito declarados.
- No apto para producción, atención al cliente, código, tool calling ni razonamiento de múltiples pasos, capacidades para las que el modelo no está entrenado ni evaluado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), en OpenWebText validación, bloque 512:

| Modelo | PPL settled | Frente a GPT-2 | Parámetros |
|---|---:|---:|---:|
| Este modelo (L=2, `attention_potential`, live) | 54,21 | 1,088× | 77,4 M |
| No-exchange, Fock on, live, L=4 | 50,10 | 1,006× | 76,8 M |
| No-exchange, Fock on, live, L=2 (sin campo de intercambio) | 53,12 | 1,066× | 76,8 M |
| Conservative-only, live, L=2 (sin reverse channel) | 57,76 | 1,160× | 76,6 M |
| `attention_potential` con enrutamiento endurecido (rfqk), live, L=2 | 52,90 | 1,062× | 77,4 M |
| `attention_potential`, solo campo de intercambio live (sonda Gen 2, L=2) | 61,11 | 1,227× | 77,4 M |
| Brazo `attention` (Gen 2, L=2) | 63,51 | 1,275× | 77,4 M |
| Brazo `attention_potential` Gen 2 (fuentes detached, L=2) | 80,90 | 1,624× | 77,4 M |
| Brazo `gpt2-matched` (L=8) | 49,81 | 1,000× | 33,7 M |

Desglose adicional: settled = media de las tres últimas evaluaciones (54,17; 54,35; 54,12); mejor valor 52,44 en el paso 31.000; final 54,12. En el paso 3.000: 118,14 frente a 133,74 de la sonda padre (−11,7 %) y 123,59 del modelo L=2 sin intercambio live. Pre-registración: punto 51, banda 46–56, valor real 54,21 (dentro de la banda); el criterio de superar al modelo L=2 sin intercambio en más de un 2 % no se cumple (es un 2,1 % peor). ω·dt mediano en la banda L=2 [3,3; 4,2]: 2,07 (fallo del criterio). El autor concluye que el campo de intercambio conservativo, tal como está entrenado, no añade nada medible.

No se han publicado resultados de benchmarks en la información disponible más allá de la perplejidad en OpenWebText.

## Requisitos de hardware

- Tamaño de pesos: 77,4 M de parámetros; repositorio de 0,6 GB en formato pytorch.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por tamaño del modelo, es plausible ejecutarlo en GPU de consumo (RTX 3060, RTX 4090), aunque no hay mediciones declaradas.
- GPU recomendadas: no disponible; el autor entrenó en una sesión de Colab (1,68 s/paso), lo que indica viabilidad en hardware modesto.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al no ser un transformer estándar, la compatibilidad con frameworks de inferencia convencionales no está garantizada.
- Latencia y throughput: no disponibles; solo el dato de entrenamiento de 1,68 s/paso en Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (L=2, `attention_potential`, live) | 77,4 M | no disponible | 54,21 | CC-BY-4.0 | Hugging Face |
| No-exchange, Fock on, live, L=2 | 76,8 M | no disponible | 53,12 | no disponible | Hugging Face (mismo autor) |
| `attention_potential` rfqk, live, L=2 | 77,4 M | no disponible | 52,90 | no disponible | Hugging Face (mismo autor) |
| `gpt2-matched` (L=8) | 33,7 M | no disponible | 49,81 | no disponible | Hugging Face (mismo autor) |

No se dispone de alternativas externas comparables en la información proporcionada (el estudio compara únicamente contra sus propios brazos y un GPT-2 emparejado). No hay datos de contexto, licencia ni benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para ninguno de los modelos comparados.

## Limitaciones y advertencias

- Modelo estrictamente de investigación: no está diseñado ni evaluado para tareas de producción, tool calling, agentes o razonamiento multi-paso.
- Solo inglés; cualquier uso multilingüe no está soportado.
- Riesgo alto de alucinación y salidas incoherentes: la perplejidad es 1,088× la de un GPT-2 emparejado y el modelo es un 2,1 % peor que su propio brazo sin campo de intercambio.
- El autor declara que el campo de intercambio conservativo, tal como está entrenado, no añade mejora medible; el criterio de pre-registración de superar al brazo sin campo en más del 2 % no se cumple.
- El coste de la conservatividad no está medido (requiere reentrenar el brazo `attention` no conservativo con gradientes live).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero las restricciones específicas del autor sobre el código y los datos asociados no se detallan.
- No hay resultados de benchmarks más allá de perplejidad; cualquier afirmación sobre calidad general del modelo requeriría evaluación independiente.
- Al ser un diseño no transformer, la compatibilidad con herramientas estándar de inferencia y cuantización no está documentada.
- Sesgos no documentados; el corpus OpenWebText hereda los sesgos habituales de texto web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Gemelo Gen 2 (fuentes detached): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Variante con enrutamiento endurecido (rfqk, Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Sonda padre (campo live, Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo `attention` Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Sin campo de intercambio, live, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Sin campo de intercambio, live, L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Conservative-only, live, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- GPT-2 emparejado (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
