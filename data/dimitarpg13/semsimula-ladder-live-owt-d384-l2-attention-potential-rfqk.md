# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen

semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk es un modelo de lenguaje de investigación de tipo "conservative language model" desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer al uso: se presenta como un modelo "attention-free" y "non-transformer" basado en mecánica lagrangiana, con un potencial escalar y un campo de intercambio ("exchange field") que actúa como mecanismo de enrutamiento entre registros virtuales. El modelo forma parte de un estudio escalonado ("ladder study") pre-registrado que compara ablaciones de mecanismos bajo un presupuesto de tokens idéntico.

La variante concreta que nos ocupa corresponde a la generación 3 del proyecto, con todas las rutas de gradiente activas ("live gradients") y una versión endurecida del campo de intercambio: el enrutamiento usa similitud coseno con una escala logit aprendida y recortada por cabeza (normalización QK), y los parámetros del campo tienen su propio recorte de gradiente a 0,3. El modelo tiene 77,4 millones de parámetros, una longitud de bloque de 512 tokens y está entrenado sobre OpenWebText con 532,48 millones de tokens (32.500 pasos × 32 × 512).

Su relevancia es fundamentalmente investigadora: sirve para medir si los mecanismos físicos conservativos (campos de potencial, espacio de Fock, registros virtuales) aportan algo frente a arquitecturas más simples bajo un presupuesto de cómputo controlado. El resultado declarado es que el campo endurecido recupera lo que la versión sin endurecer perdía, pero sigue sin aportar una mejora medible frente al modelo sin campo de intercambio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conservative language model (Fock-PARFLM), no transformer, attention-free, con campo de intercambio y potencial escalar |
| Parámetros totales | 77,4 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloque de 512 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (checkpoint nativo; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM, una arquitectura no transformer y sin atención tradicional que modela la computación como un sistema conservativo con un potencial escalar y mecánica lagrangiana. Incorpora un "campo de intercambio" que enruta información entre registros virtuales; en esta variante el enrutamiento se normaliza con similitud coseno y una escala logit por cabeza (σ = min(exp λ, 100), inicializada en 1/0,07), con ocho parámetros nuevos, uno por cabeza. Los parámetros del campo tienen un recorte de gradiente propio de 0,3. El modelo tiene L=2 capas y una dimensión oculta de 384.

El entrenamiento usa OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos, batch 32, bloque 512), idéntico al de todos los modelos de la tabla comparativa, con el mismo corpus, tokenizer y lotes de validación. No se menciona RLHF, DPO ni ajuste por preferencias; es un modelo base de investigación. El autor reporta un estudio pre-registrado con dos predicciones congeladas antes de la ejecución, ambas falladas: se predijo una perplejidad asentada de 52,1 o inferior (real 52,90) y un gradiente del campo plano dentro de ±25 % (subió cerca del 90 %, de 0,43 a 0,82, impulsado por la proyección de valores W_v). Se reportan además auditorías de causalidad con el monitor SCAF: fuga limpia en las siete auditorías, perturbación futura exactamente 0 y coste de fuga ≤ 1,9e-4 nats.

## Capacidades

- Generación de texto en inglés sobre corpus tipo web (OpenWebText).
- Modelado de lenguaje autorregresivo con causalidad verificada (perturbación futura nula en las auditorías).
- Razonamiento de tipo experimental: el interés es medir mecanismos, no capacidades de propósito general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para estudiar si los mecanismos conservativos (potencial escalar, campo de intercambio) aportan ventaja frente a diseños más simples bajo presupuesto de tokens fijo.
- Ablación de mecanismos en publicaciones: el modelo forma parte de una escalera de variantes con el mismo corpus y tokenizer, lo que permite aislar el efecto de interruptores concretos (normalización QK, recorte de gradiente del campo, registros virtuales).
- Reproducción de estudios pre-registrados: útil para equipos que quieran replicar el protocolo de predicciones congeladas y evaluar la salud del entrenamiento (recortes de gradiente, picos, normas).
- Validación de causalidad en modelos generativos: las auditorías SCAF y las pruebas de perturbación futura pueden reutilizarse como banco de pruebas para verificar que un modelo no filtra información del futuro.
- Docencia y divulgación sobre modelado del lenguaje: con 77,4 M de parámetros y 0,6 GB de repositorio, es ligero y adecuado para demostrar conceptos de energía, potencial y conservatividad en modelos de lenguaje.
- Experimentación con tokenizadores y presupuestos de entrenamiento: al fijar 532,48 M de tokens y validación común, sirve para estudiar el efecto del presupuesto en la perplejidad sin confundidores de duración.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre OpenWebText (split de validación), perplejidad a bloque 512, media de las tres últimas evaluaciones de 500 pasos ("settled"):

| Modelo | Perplejidad asentada | Frente a este modelo | Frente a GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2) | 52,90 | — | 1,062× | 77,4 M |
| Sin intercambio, mecanismo Fock activo, L=4 (Gen 3) | 50,10 | +5,6 % | 1,006× | 76,8 M |
| Sin intercambio, mecanismo Fock activo, L=2 (Gen 3) | 53,12 | −0,4 % | 1,066× | 76,8 M |
| attention_potential sin endurecimiento, L=2 (Gen 3) | 54,21 | −2,4 % | 1,088× | 77,4 M |
| Solo conservativo, gradientes vivos, L=2 (Gen 3) | 57,76 | −8,4 % | 1,160× | 76,6 M |
| Brazo gpt2-matched (L=8) | 49,81 | +6,2 % | 1,000× | 33,7 M |

Detalles declarados: las tres últimas evaluaciones fueron 52,83, 53,05 y 52,81; la mejor fue 50,97 en el paso 31.000 y la final 52,81. Las evaluaciones consecutivas al final difieren en torno a ±2 puntos de perplejidad. En el paso 3.000 el modelo marcaba 113,52, frente a 118,14 del modelo sin endurecer (−3,9 %) y 123,59 del modelo L=2 sin intercambio con gradientes vivos. El autor concluye que el endurecimiento recupera lo perdido (2,4 % mejor que la misma variante sin él) pero que el campo sigue sin aportar mejora medible (0,4 % frente al modelo sin campo, dentro del ruido de evaluación).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (77,4 M de parámetros); en fp32 rondaría 0,3 GB de pesos, más activaciones y caché para bloques de 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura no estándar, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; lo previsible es cargarlo con PyTorch y el código del repositorio del autor.
- Latencia y throughput: no disponibles. El autor reporta 1,67 s/paso durante el entrenamiento en una sesión de Colab, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo | 77,4 M | 512 | 52,90 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3) | 76,8 M | 512 | 53,12 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-attention-potential (Gen 3) | 77,4 M | 512 | 54,21 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7 M | 512 | 49,81 | CC BY 4.0 | Hugging Face |

La comparación relevante es interna al proyecto semsimula, ya que no se han publicado comparaciones con modelos de propósito general de tamaño similar en la información disponible. El brazo gpt2-matched, con menos de la mitad de parámetros, obtiene mejor perplejidad que este modelo, lo que el propio autor usa como referencia de coste.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso comercial directo, pese a que la licencia CC BY 4.0 lo permitiría con atribución.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto muy corto (512 tokens), insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinación alto por tratarse de un modelo base pequeño entrenado con un presupuesto limitado de tokens y sin ajuste por preferencias.
- No se documentan evaluaciones de sesgo; al entrenarse sobre OpenWebText es esperable que herede sesgos del corpus web.
- El propio autor reporta que el mecanismo diferencial (campo de intercambio) no aporta mejora medible frente a la variante sin campo, por lo que su valor es experimental, no funcional.
- Las dos predicciones pre-registradas fallaron, lo que indica que el comportamiento del entrenamiento no se ajusta a las expectativas teóricas del diseño.
- La arquitectura no estándar puede complicar el despliegue con herramientas habituales (vLLM, llama.cpp, Ollama, TGI); requiere el código del autor.
- El repositorio es pequeño (0,6 GB) y las descargas son bajas (417), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante sin endurecimiento: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante sin campo de intercambio (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante sin campo de intercambio (L=4): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante solo conservativa: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante con campo y sin lectura de registros: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
