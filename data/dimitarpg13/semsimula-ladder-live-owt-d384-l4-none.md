# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen

`semsimula-ladder-live-owt-d384-l4-none` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Fock-PARFLM) de modelos de lenguaje "conservativos" basados en mecánica lagrangiana. No es un transformer ni utiliza atención: se trata de un energy-based model con potencial escalar, geometría riemanniana (métrica de Jacobi) y un mecanismo de "espacio de Fock" con registros virtuales y canal inverso. El modelo tiene 76,8 millones de parámetros, una dimensión de 384 y L=4 capas, y se ha entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512).

Su relevancia es fundamentalmente metodológica: forma parte de un estudio pre-registrado de ablación ("ladder study") que compara variantes de mecanismo (con y sin campo de intercambio, con y sin potencial de atención, con gradientes vivos o desconectados) bajo un presupuesto de tokens idéntico. Esta variante concreta es la "Generación 3" con gradientes vivos en todos los caminos aplicables, y logra una perplejidad de validación de 50,10 en OpenWebText (bloque 512), lo que supone una mejora del 30,2 % frente a su gemelo de Generación 2 con fuentes desconectadas (71,75) y elimina la inversión de profundidad observada anteriormente (L=4 peor que L=2).

El modelo está pensado para investigación en arquitecturas alternativas a la atención, no para uso en producción general. Su licencia es CC-BY-4.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (modelo de lenguaje conservativo, energy-based, sin atención; potencial escalar lagrangiano con métrica de Jacobi, registros virtuales y canal inverso; integrador BAOAB con CFC) |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,6 GB) |
| Dimension del modelo (d) | 384 |
| Numero de capas (L) | 4 |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |
| Dataset | Skylion007/openwebtext |
| Memoria de inferencia | constante (constant-memory-inference, según tags) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM ("Particle-Field Language Model" en espacio de Fock), una arquitectura no-transformer y sin atención en la que la dinámica de los tokens se describe mediante un potencial escalar conservativo Vθ(ξ, h) + Vφ y fuerzas que son el gradiente de dicho potencial en las coordenadas propias de cada token, con el contexto fijo. La integración temporal se realiza con el esquema BAOAB (integrador simpléctico de dinámica molecular) y CFC, sobre una geometría riemanniana definida por la métrica de Jacobi. El modelo incorpora registros virtuales y un "canal inverso" (reverse channel) que aplica una fuerza de registro a token, y un potencial gaussiano anisotrópico. Una propiedad destacada es la inferencia con memoria constante, al no requerir una matriz de atención que crezca con la longitud.

Esta variante concreta es la "Generación 3" del estudio, en la que todos los caminos de gradiente aplicables están vivos: el gradiente de la pérdida alcanza los tokens anteriores a través de Vφ (como fuentes de pares) y a través de ξ (los canales de contexto). En la Generación 2 ambas fuentes estaban desconectadas (`detach`), por lo que los tokens anteriores nunca se entrenaban como contexto. El único cambio respecto al gemelo de Generación 2 (run 4, no publicado) es la convención de gradiente (`vphi_grad_path='live'`, `xi_grad_path='live'` en `model_parf_multixi.py`), manteniendo exactamente el mismo forward pass. El entrenamiento se realizó en dos sesiones de Colab, reanudando desde el checkpoint del paso 27.000 con estado del optimizador; se registraron 0 watchdog, 0 spikes y un 0,5 % de clip-hit (3 de 650 pasos registrados, norma máxima 1,96). El estudio está pre-registrado (punto 57, banda 52–63, congelada en el paso 3.000 antes de la extensión).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 50,10 en OpenWebText (bloque 512).
- Inferencia con memoria constante, al ser una arquitectura sin atención.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés (etiqueta `en`).
- No se ha documentado modo de razonamiento (thinking), visión ni audio.
- El modelo está orientado a investigación en mecanismos de arquitectura (ablación de campo de intercambio, potencial de atención, rutado endurecido, gradientes vivos).

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como brazo de control en estudios comparativos de mecanismos (con/sin campo de intercambio, con/sin potencial de atención) bajo presupuesto de tokens idéntico, permitiendo aislar el efecto de cada componente.
- Estudio de convenciones de gradiente: al compararse directamente con su gemelo de Generación 2 (fuentes desconectadas, PPL 71,75), permite cuantificar el impacto de propagar gradientes a través de Vφ y ξ (mejora del 30,2 %).
- Validación de estudios pre-registrados: el modelo forma parte de un protocolo con predicciones congeladas antes de la extensión (punto 57, banda 52–63), útil como caso de estudio de metodología científica reproducible en ML.
- Experimentos de dinámica molecular aplicada a lenguaje: la combinación de BAOAB, CFC y métrica de Jacobi permite investigar integradores simplécticos y geometría riemanniana en modelos de lenguaje.
- Evaluación de inferencia con memoria constante: adecuado para probar escenarios donde la memoria no debe crecer con la longitud de contexto, aunque el contexto entrenado es de 512 tokens.
- Reproducción de bajo coste: con 76,8 M de parámetros y un repo de 0,6 GB, es viable reproducir el entrenamiento en entornos con recursos limitados (el autor lo entrenó en dos sesiones de Colab), lo que facilita la verificación independiente de resultados.
- Benchmark de perplejidad en OpenWebText: puede usarse como referencia de perplejidad para modelos pequeños entrenados con 532,48 M de tokens en el mismo corpus y tokenizador.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | PPL (OpenWebText val, bloque 512) | vs este modelo | vs GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| **este modelo (L=4)** | **50,10** | — | **1,006×** | 76,8 M |
| no-exchange, Fock on, gradientes vivos (Gen 3, L=2) | 53,12 | −5,7 % | 1,066× | 76,8 M |
| attention_potential, todo vivo (Gen 3, L=2) | 54,21 | −7,6 % | 1,088× | 77,4 M |
| attention_potential con rutado endurecido (Gen 3, L=2) | 52,90 | −5,3 % | 1,062× | 77,4 M |
| conservative-only, gradientes vivos (Gen 3, L=2) | 57,76 | −13,3 % | 1,160× | 76,6 M |
| attention_potential, campo de intercambio vivo (Gen 2 probe, L=2) | 61,11 | −18,0 % | 1,227× | 77,4 M |
| brazo attention (Gen 2, L=2) | 63,51 | −21,1 % | 1,275× | 77,4 M |
| brazo no-exchange (Gen 2, L=2) | 66,98 | −25,2 % | 1,345× | 76,8 M |
| run 4, mismo modelo con fuentes desconectadas (Gen 2, L=4) | 71,75 | −30,2 % | 1,440× | 76,8 M |
| brazo gpt2-matched (L=8) | 49,81 | +0,6 % | 1,000× | 33,7 M |

Notas del autor:

- "Settled" es la media de las tres últimas evaluaciones (50,05; 50,77; 49,48); el mejor y último valor fue 49,48 en el paso 32.500. El entrenamiento seguía mejorando al final.
- Mejora del 30,2 % frente a su gemelo de Generación 2 solo por la convención de gradiente, y del 13,3 % frente al modelo Gen 3 de L=2.
- Paridad con el GPT-2 emparejado en tokens: la diferencia es de 0,29 PPL, dentro del ruido de evaluación (rebote de 1–3 PPL entre pasos). El número de parámetros no está emparejado (2,3×; unos 19 M de la diferencia corresponden a la cabeza de salida no atada), la línea base no está ajustada y es el doble de profunda (L=8), y es una sola semilla. No se ha ejecutado una línea base emparejada en parámetros.
- En el paso 3.000: 119,77 frente a 138,94 de run 4 (−13,8 %), dentro de la banda pre-registrada 112–135.
- Coste por paso: 3,12 s/paso frente a 1,64 s/paso del L=2 (1,9×).
- Todos los modelos de la tabla ven exactamente 532.480.000 tokens, con el mismo corpus, tokenizador y lotes de validación.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,8 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,31 GB, y en fp16/bf16 unos 0,15 GB, a lo que hay que sumar el estado de inferencia (que, según los tags, es de memoria constante).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1–2 GB de VRAM, dado el tamaño del modelo.
- Opciones de despliegue: el modelo se distribuye en PyTorch (`library_name: pytorch`) y requiere el código de la familia SemSimula (`model_parf_multixi.py`); no se ha documentado soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estándar es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles; el autor reporta 3,12 s/paso de entrenamiento para L=4 frente a 1,64 s/paso para L=2, pero no datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none (este) | 76,8 M | 512 | 50,10 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, L=2) | 76,8 M | 512 | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7 M | 512 | 49,81 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none (Gen 2, L=2) | 76,8 M | 512 | 66,98 | CC-BY-4.0 | Hugging Face |

La comparativa se limita a los brazos de la misma familia SemSimula publicados en la model card. No se dispone de comparación con modelos externos de la misma categoría (modelos de lenguaje conservativos o energy-based sin atención) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción; su propósito es la ablación de mecanismos arquitectónicos.
- Solo inglés: la etiqueta de idioma es `en` y el entrenamiento se hizo exclusivamente sobre OpenWebText.
- Contexto limitado a 512 tokens: no se ha documentado extensión de contexto ni evaluación por encima de ese bloque.
- Riesgo de alucinación: no se ha evaluado; con una perplejidad de 50,10 en un modelo de 76,8 M de parámetros, la calidad de generación es propia de un modelo pequeño de investigación.
- Comparación con GPT-2 no concluyente: la paridad declarada (50,10 frente a 49,81) se basa en una sola semilla, con parámetros no emparejados (2,3×), línea base sin ajustar y el doble de profundidad; no se ha ejecutado una línea base emparejada en parámetros.
- Resultados no verificados: el model-index marca la métrica como `verified: false`; los números proceden del autor.
- Pre-registro incumplido al alza: el valor real (50,10) quedó por debajo de la banda pre-registrada (52–63), lo que el autor califica de "miss on the good side".
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y no se ha probado su idoneidad comercial.
- Dependencia de código propio: requiere el código de la familia SemSimula (`model_parf_multixi.py`) y no es compatible directamente con herramientas estándar de despliegue de transformers.
- Sesgos: no se han documentado sesgos específicos, pero el corpus OpenWebText hereda los sesgos de texto web en inglés.
- Entrenamiento en Colab: el entrenamiento se realizó en dos sesiones de Colab, lo que puede afectar a la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante attention_potential Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante attention_potential con rutado endurecido Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante conservative-only Gen 3 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante attention_potential con campo de intercambio vivo (Gen 2 probe, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange Gen 2 L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched L=8: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
