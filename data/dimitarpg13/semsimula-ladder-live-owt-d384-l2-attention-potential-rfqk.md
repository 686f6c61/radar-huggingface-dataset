# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de su línea de trabajo "SemSimula", dedicada a explorar arquitecturas de lenguaje alternativas a los transformers. Se trata de un modelo de tipo "conservative language model" (modelo de lenguaje conservativo) basado en mecánica lagrangiana, con un campo de potencial escalar y un mecanismo de "exchange field" con enrutamiento normalizado por QK. Pertenece a la generación 3 de su escalera de ablaciones ("ladder study"), en la que todos los caminos de gradiente aplicables están activos ("live gradients").

El modelo es un PARFLM (Fock-space, virtual registers, reverse channel) de 77,4 millones de parámetros, con 384 dimensiones ocultas y L=2 capas, entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512). Su objetivo no es competir con modelos de producción, sino servir como pieza de un estudio de ablación pre-registrado que compara variantes arquitectónicas bajo un presupuesto de cómputo idéntico. La innovación concreta de esta variante es el endurecimiento del enrutamiento del campo de intercambio mediante normalización L2 de queries y keys (similitud coseno con escala aprendida por cabeza, acotada) y un recorte de gradiente propio de 0,3 para los parámetros del campo.

Es relevante ahora porque documenta, con métricas de perplejidad y auditorías de causalidad, que un campo de atención conservativo endurecido recupera el rendimiento perdido por una versión sin endurecer (2,4 % mejor), pero que el campo sigue sin aportar una mejora medible frente a la variante sin campo cuando la ruta de registros virtuales está activa. Es material de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM conservativo, no transformer, sin atención clásica, con campo de potencial escalar y enrutamiento QK-normalizado |
| Parametros totales | 77,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch), no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se describe como un modelo de lenguaje conservativo inspirado en mecánica lagrangiana, con un campo de potencial escalar y un mecanismo de espacio de Fock con registros virtuales y canal inverso ("reverse channel"). No es un transformer ni usa atención clásica: el model card lo etiqueta explícitamente como "non-transformer" y "attention-free". La variante concreta de esta ficha añade un "exchange field" cuyo enrutamiento se ha endurecido mediante normalización L2 de queries y keys, de modo que cada puntuación es una similitud coseno multiplicada por una escala logarítmica aprendida por cabeza, acotada a un máximo de 100 e inicializada en 1/0,07. Se añaden ocho parámetros nuevos (uno por cabeza) y los parámetros del campo reciben su propio recorte de gradiente de 0,3.

El entrenamiento se realizó sobre OpenWebText con 32.500 pasos de 32 secuencias de 512 tokens, es decir, 532.480.000 tokens, el mismo presupuesto que el resto de modelos de la escalera de ablación. El model card menciona un estudio pre-registrado con dos predicciones congeladas antes de la ejecución, ambas falladas: se predijo una perplejidad asentada de 52,1 o inferior (real: 52,90) y que el gradiente del campo de intercambio se mantendría plano dentro de ±25 % de su valor en el paso 5.000 (real: subió aproximadamente un 90 %, de 0,43 a 0,82, impulsado por la proyección de valores W_v, que la normalización QK no toca). El run se completó en una única sesión de Colab a 1,67 s/paso, con 0 activaciones del watchdog, 0 picos y un 1,4 % de pasos con recorte de gradiente (9 de 650 registrados, entre los pasos 19.700 y 26.000). Se realizaron siete auditorías del monitor de fugas SCAF, todas limpias, con perturbación futura exactamente 0 y un impuesto de fuga inferior a 1,9e-4 nats.

## Capacidades

- Generación de texto en inglés: el pipeline declarado es `text-generation` y el modelo se entrenó sobre OpenWebText.
- Modelado de lenguaje autorregresivo con causalidad verificada: las auditorías confirman que la perturbación futura es exactamente 0 y que la independencia de lote es exactamente 0.
- Razonamiento de siguiente token bajo una formulación de energía conservativa, no mediante atención softmax.
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe: solo inglés declarado.
- No se documentan modos especiales como thinking, visión o audio.
- Capacidad de investigación: sirve como punto de comparación en una escalera de ablaciones con presupuesto de tokens idéntico.

## Casos de uso

- Estudio de ablación arquitectónica: el modelo se usa como una pieza más de la escalera de generación 3 de SemSimula, comparando su perplejidad asentada (52,90) con la de variantes sin campo de intercambio, sin registros virtuales o con menos capas, siempre bajo el mismo presupuesto de 532,48 millones de tokens.
- Investigación sobre modelos de lenguaje conservativos: permite reproducir y auditar la hipótesis de que un campo de potencial escalar con enrutamiento coseno acotado puede sustituir parcialmente a una ruta de registros virtuales, dado que el model card reporta que ambos mecanismos se sustituyen en gran medida.
- Verificación de causalidad en arquitecturas no transformer: el modelo incorpora auditorías SCAF con perturbación futura nula, útil para investigadores que necesitan validar que una arquitectura sin atención clásica sigue siendo estrictamente causal.
- Docencia y divulgación sobre alternativas al transformer: con 77,4 millones de parámetros y un repositorio de 0,6 GB, es lo bastante pequeño para ejecutarse en entornos de investigación modestos y explicar mecánica lagrangiana aplicada al lenguaje.
- Reproducción de estudios pre-registrados: el model card documenta predicciones congeladas y sus fallos, lo que lo convierte en un ejemplo práctico de metodología de investigación con pre-registro en machine learning.
- Análisis de estabilidad de gradientes: los registros de recorte de gradiente, norma global y evolución del gradiente del campo permiten estudiar empíricamente la dinámica de entrenamiento de campos conservativos con escalas aprendidas por cabeza.
- Comparación de presupuestos de tokens iguales: sirve como referencia para medir cuánto rendimiento se obtiene por parámetro y por token en arquitecturas alternativas frente a un transformer pequeño emparejado (el brazo gpt2-matched de 33,7 millones de parámetros alcanza 49,81 de perplejidad).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en el model card (no verificados de forma independiente):

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | Frente a este modelo | Frente a GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, rfqk) | 52,90 | — | 1,062× | 77,4 M |
| Sin exchange, Fock activo, live, L=4 | 50,10 | +5,6 % | 1,006× | 76,8 M |
| Sin exchange, Fock activo, live, L=2 | 53,12 | −0,4 % | 1,066× | 76,8 M |
| attention_potential sin endurecer, L=2 | 54,21 | −2,4 % | 1,088× | 77,4 M |
| Conservative-only, live, L=2 | 57,76 | −8,4 % | 1,160× | 76,6 M |
| gpt2-matched (L=8) | 49,81 | +6,2 % | 1,000× | 33,7 M |

Notas del autor: la perplejidad asentada es la media de las tres últimas evaluaciones (52,83, 53,05, 52,81); la mejor fue 50,97 en el paso 31.000 y la final 52,81; evaluaciones consecutivas cerca del final difieren en torno a ±2 puntos de perplejidad. En el paso 3.000 el modelo registra 113,52, frente a 118,14 del modelo sin endurecer (−3,9 %) y 123,59 del modelo live L=2 sin exchange en el mismo paso. La variante conservative-only con este campo pero sin lectura de registros asienta en 54,27, un 6,0 % por debajo del conservative-only.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 77,4 millones de parámetros, en fp32 los pesos ocupan aproximadamente 310 MB y en fp16 unos 155 MB, más el estado del optimizador y activaciones si se entrena.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una única sesión de Colab, lo que sugiere que cabe en GPUs de consumo tipo T4 o superiores.
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque no hay confirmación explícita del autor.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch (`library_name: pytorch`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 1,67 s/paso durante el entrenamiento; no se documenta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (rfqk, L=2) | 77,4 M | no disponible | 52,90 | CC-BY-4.0 | Hugging Face |
| semsimula ladder live L=4 sin exchange | 76,8 M | no disponible | 50,10 | CC-BY-4.0 (misma familia) | Hugging Face |
| semsimula ladder live L=2 sin exchange | 76,8 M | no disponible | 53,12 | CC-BY-4.0 (misma familia) | Hugging Face |
| semsimula gpt2-matched (L=8) | 33,7 M | no disponible | 49,81 | CC-BY-4.0 (misma familia) | Hugging Face |

No se dispone de comparación con modelos de otras familias (por ejemplo, GPT-2 pequeño, Pythia o modelos transformer de tamaño similar) más allá de la referencia relativa a GPT-2 que el propio autor incluye en su tabla, expresada como ratio (1,062×). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Es un modelo de investigación, no un modelo de producción: no se documentan evaluaciones en tareas downstream más allá de la perplejidad.
- El autor reconoce que el campo de intercambio endurecido "sigue sin añadir nada medible" frente al modelo sin campo (0,4 %, dentro del ruido de evaluación), por lo que la innovación principal no demuestra una ganancia clara.
- Las dos predicciones pre-registradas fallaron, lo que indica que el comportamiento del entrenamiento no se ajustó a lo esperado.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La longitud de contexto efectiva no está documentada; el entrenamiento usa bloques de 512 tokens.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados; al entrenarse sobre OpenWebText, es previsible que herede sesgos del corpus web, pero el autor no lo analiza.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un modelo de investigación sin garantías de calidad, su uso en producción no está respaldado por evaluaciones.
- El model card reporta que en la auditoría del paso 32.500 las perplejidades honesta y estándar se imprimieron como `nan`, aunque la prueba de perturbación futura leyó exactamente 0; conviene verificar los pesos finales antes de reutilizarlos.
- No hay soporte documentado de tool calling, agentes ni cuantización, lo que limita su integración en pipelines estándar.
- El repositorio es pequeño (0,6 GB) y tiene 298 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo base sin endurecer (L=2, attention_potential): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante sin exchange, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante sin exchange, L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante conservative-only, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante conservative-only con campo y sin registros: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Brazo gpt2-matched (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
