# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de su programa SemSimula, una línea de trabajo que explora modelos de lenguaje no basados en transformers ni en atención, construidos sobre mecánica lagrangiana y potenciales escalares conservativos. Este checkpoint concreto, denominado SR2-NP (SR2 sin fuerza de pares), es la primera pieza entrenada del programa de productización del autor: elimina por completo la fuerza de pares enrutada del modelo SR2 y deja como único mecanismo de interacción entre tokens cinco canales de contexto enrutados por contenido (ξ).

El modelo tiene 76.434.307 parámetros y se entrena desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos de 32 secuencias de 512 tokens), el mismo corpus, tokenizer y lotes de validación que el resto de la escalera experimental. Su resultado principal es una perplejidad de validación asentada de 58,51 en bloques de 512 tokens, solo un 0,3 % peor que SR2 pese a prescindir de la fuerza de pares, lo que respalda la hipótesis del autor de que el núcleo conservativo puede sostener el rendimiento sin ese componente y abaratar la inferencia.

Es relevante ahora porque documenta un experimento de ablación de mecanismos preregistrado, con predicciones y probabilidades fijadas antes del entrenamiento (las tres se cumplieron), y porque demuestra que un modelo sin atención puede competir con un GPT-2 pequeño (1,175× su perplejidad) a una fracción del coste computacional de entrenamiento. No es un modelo para producción, sino una pieza de investigación sobre arquitecturas alternativas a la atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, dinámica lagrangiana e integrador exacto (BAOAB) en espacio de Fock |
| Parametros totales | 76.434.307 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloques de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se documenta safetensors ni GGUF |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de la escalera SemSimula y se describe como un modelo de lenguaje conservativo: en lugar de atención, la interacción entre tokens se modela mediante un potencial escalar y fuerzas conservativas derivadas de él, con los modos rígidos integrados como osciladores amortiguados exactos mediante el integrador BAOAB. La variante SR2-NP elimina la fuerza de pares enrutada V_φ (sin red de score, sin enrutamiento top-k y sin potencial de pares), de modo que el único camino de información entre tokens son los cinco canales de contexto enrutados por contenido ξ. La geometría subyacente se describe como riemanniana, con métrica de Jacobi y geodésicas, y el espacio de estados se organiza en espacio de Fock con potencial gaussiano anisotrópico.

El entrenamiento se hizo desde cero sobre OpenWebText con 32.500 pasos de 32 secuencias de 512 tokens, mismo schedule y semilla que SR2, y sin recocido de learning rate ni fases phi (de ahí los sufijos norc y nophi). El autor reporta salud del entrenamiento: ningún paso omitido ni disparadores de watchdog o picos en la salida superviviente hasta el paso 28.000, y la norma global del gradiente superó 1,0 en 1 de 560 pasos registrados (paso 300, 1,08, durante el warm-up). El coste fue de 0,68 s por paso en una A100 de 40 GB, con pico de memoria de 15,1 GB en entrenamiento y 19,4 GB con evaluación.

## Capacidades

- Generación de texto en inglés: modelo de lenguaje autorregresivo para continuación de texto y modelado de lenguaje.
- Modelado de lenguaje a nivel de token con contexto de 512 tokens.
- Razonamiento de siguiente token sin mecanismos de atención; no se documentan capacidades de razonamiento multi-paso explícitas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni planificación multi-paso.
- Multilingüe: no; únicamente inglés.
- Sin modo thinking, visión, audio ni otras modalidades.
- Valor principal: servir como brazo de ablación para estudiar el papel de la fuerza de pares en la familia SemSimula.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como referencia reproducible para estudiar si un núcleo conservativo sin fuerza de pares puede igualar a uno con ella, con la misma semilla, corpus y presupuesto de tokens.
- Ablación de mecanismos en estudios preregistrados: permite contrastar predicciones fijadas antes del entrenamiento (las llamadas NP1, NP2 y NP3) contra resultados observados, un caso práctico de metodología científica aplicada a modelos de lenguaje.
- Reproducción de experimentos de modelado de lenguaje a pequeña escala: con 532 millones de tokens y 76 millones de parámetros, es viable reentrenarlo o afinarlo en una sola A100 de 40 GB para replicar la escalera.
- Estudio de eficiencia computacional: su coste de 0,68 s por paso y 15,1 GB de pico de memoria lo hacen útil para comparar el coste de entrenamiento frente a variantes con fuerza de pares (SR2: 1,62 s por paso; K4-R6: 1,10 s por paso y 31,2 GB).
- Generación de texto de dominio general en inglés para evaluación cualitativa: útil para inspeccionar la fluidez y coherencia de un modelo sin atención en muestras cortas, no para producción.
- Base para palancas posteriores del programa de productización: el autor lo define como la base sobre la que medir las mejoras posteriores orientadas a abaratar la inferencia del núcleo conservativo.

## Benchmarks y rendimiento

| Modelo | Fuerza de pares | Parámetros | PPL asentada (OpenWebText, bloque 512) | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (SR2-NP) | Ninguna | 76.434.307 | 58,51 | — | 1,175× |
| SR2 (Gen 3) | Entrenada | 76.572.110 | 58,32 | +0,3 % | 1,171× |
| K4-R6 (Gen 3, banco menor) | Entrenada | 64.761.802 | 59,61 | −1,8 % | 1,197× |
| Brazo gpt2-matched | No disponible | No disponible | 49,81 | +17,5 % | 1,000× |

Detalles adicionales reportados por el autor: la PPL asentada es la media de las tres últimas evaluaciones (58,45; 58,54; 58,55); el mejor valor fue 56,71 en el paso 31.000 (SR2: 56,49, también en el paso 31.000). La brecha frente a SR2 nunca supera 0,009 nats en las 65 evaluaciones compartidas: este modelo es ligeramente inferior en la fase estable (−0,0035 nats de media entre los pasos 1.625 y 21.125) y ligeramente superior al final (+0,0027 nats en las últimas 14 evaluaciones). La ganancia en la fase de decaimiento es de 0,187 nats frente a 0,193 de SR2. Las predicciones preregistradas NP1, NP2 y NP3 se cumplieron. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,4 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,3 GB de pesos, y el repositorio completo pesa 0,6 GB.
- GPU recomendadas: el autor reporta entrenamiento en una A100 de 40 GB (pico de 15,1 GB en entrenamiento y 19,4 GB con evaluación); para inferencia basta con GPUs consumer de gama media o incluso CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: el autor solo documenta PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, 0,68 s por paso en una A100 de 40 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (SR2-NP) | 76,4 M | 512 | 58,51 | CC BY 4.0 | Hugging Face |
| SR2 (Gen 3) | 76,6 M | 512 | 58,32 | No disponible en la información | Hugging Face |
| K4-R6 (Gen 3) | 64,8 M | 512 | 59,61 | No disponible en la información | Hugging Face |
| Brazo gpt2-matched | No disponible | 512 | 49,81 | No disponible en la información | Hugging Face |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, GPT-2 pequeño) solo está disponible a través de la referencia indirecta del autor: este modelo tiene 1,175× la perplejidad del brazo gpt2-matched. No se dispone de datos de benchmarks estándar para comparar con alternativas externas a la familia SemSimula.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 512 tokens, insuficiente para la mayoría de aplicaciones reales con documentos largos.
- Riesgo de alucinación y de texto incoherente inherente a un modelo de 76 millones de parámetros entrenado con 532 millones de tokens.
- Sin datos publicados sobre sesgos; el corpus OpenWebText es texto web en inglés y puede arrastrar sesgos de esa fuente.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- La arquitectura no es transformer, por lo que las herramientas estándar de inferencia y cuantización (vLLM, llama.cpp, GGUF) pueden no ser compatibles.
- El resultado de perplejidad es una única métrica de validación; no hay evaluación en tareas downstream que respalde su calidad general.
- El checkpoint se describe como parte de una escalera experimental con resultados parcialmente dependientes de la fase de entrenamiento; los datos de la model card cubren hasta el paso 28.000 en la sección de salud del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo K4-R6 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de la etapa 3 (productización): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3_SR2_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
