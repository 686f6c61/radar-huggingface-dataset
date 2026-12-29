# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen

`semsimula-ladder-live-owt-d384-l2-none` es un modelo de lenguaje experimental de 76,8 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del programa de investigación SEMSIMULA (Fock-PARFLM), una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. El modelo no contiene bloque de atención: la dinámica entre tokens se modela mediante fuerzas derivadas de un potencial Vθ(ξ, h) + Vφ y un "canal inverso" de registros virtuales, integradas con un esquema BAOAB y métrica de Jacobi en geometría riemanniana.

Esta variante concreta corresponde al brazo "no-exchange" con L=2 de la generación 3 del estudio ladder pre-registrado, entrenada sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512). La diferencia respecto a su gemelo de generación 2 es que todos los caminos de gradiente están activos (`vphi_grad_path='live'`, `xi_grad_path='live'`), de modo que los tokens anteriores reciben gradiente como contexto a través de Vφ y ξ, lo que reduce la perplejidad de validación un 20,7% (de 66,98 a 53,12) sin cambiar el recuento de parámetros ni la pasada forward.

Su relevancia es fundamentalmente investigadora: sirve como evidencia experimental controlada sobre si los mecanismos de registro virtual aprenden información útil (8,0% de mejora frente al modelo solo conservativo a igual profundidad) y sobre el efecto de la profundidad en esta familia de modelos, todo ello con criterios de pre-registro congelados antes de la ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no-transformer (modelo de lenguaje conservativo, sin bloque de atención; dinámica lagrangiana con potencial anisotrópico gaussiano, esquema BAOAB, métrica de Jacobi) |
| Parámetros totales | 76,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones y el entrenamiento usan bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,6 GB; librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo pertenece a la línea Fock-PARFLM de SEMSIMULA: un modelo de lenguaje conservativo en el que la fuerza sobre cada token es el gradiente de un potencial escalar Vθ(ξ, h) + Vφ evaluado en las coordenadas del propio token con el contexto fijo, más la fuerza registro-a-token del canal inverso. Incorpora registros virtuales en espacio de Fock (`parflm`, `virtual-registers`, `reverse-channel`), un potencial gaussiano anisotrópico (`cfc`, `baoab`) y geometría riemanniana con métrica de Jacobi. No hay bloque de atención en ninguna capa. Esta configuración concreta es el brazo "no-exchange" con L=2 (profundidad 2) de la generación 3, cuyos interruptores de gradiente están todos en modo `live`: los orígenes de Vφ y la entrada de contexto ξ son tensores vivos, de forma que el gradiente alcanza a los tokens anteriores; el autor verificó antes del entrenamiento que la pasada forward es bit-idéntica a la del gemelo de generación 2 (máx. |Δlogit| = 0) y que el gradiente desde un paso de capa hacia tokens anteriores pasa de exactamente 0 a no nulo.

El entrenamiento usa OpenWebText con el mismo corpus, tokenizador y lotes de validación que todos los brazos de la generación 2 y el GPT-2 emparejado: 32.500 pasos × 32 de lote × 512 tokens = 532.480.000 tokens exactos, a 1,64 s/paso en una sesión de Colab. El estudio está pre-registrado (punto 53, banda 50–57, congelado antes de la ejecución) y el autor reporta salud de ejecución: 0 watchdog, 0 picos, 0,2% de clip-hit (1 de 650 pasos registrados, norma máxima 1,01). El monitor de fugas de causalidad SCAF fue CLEAN en las siete auditorías (el detalle posterior no está disponible en la información proporcionada).

## Capacidades

- Generación de texto autorregresiva en inglés mediante integración física por pasos (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con ventana de 512 tokens en entrenamiento y evaluación.
- Sin atención: la mezcla de contexto se realiza mediante fuerzas de potencial y canales de contexto ξ.
- Registros virtuales en espacio de Fock con canal inverso, mecanismo que el autor cuantifica en un 8,0% de mejora de perplejidad frente al modelo solo conservativo.
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling, agentes, visión, audio, modo razonamiento: no disponibles.

## Casos de uso

- Reproducción de experimentos de ablación: el modelo está diseñado para compararse con sus gemelos de la ladder (Gen 2 detached, L=4, atención-potencial, solo conservativo) bajo presupuesto de tokens idéntico; se usaría como punto de referencia en estudios de mecanismos.
- Evaluación de la convención de gradientes: permite medir directamente el efecto de propagar gradiente a los tokens como contexto (−20,7% de perplejidad frente a su gemelo con orígenes desacoplados) en un entorno controlado.
- Investigación sobre alternativas no-transformer: sirve como banco de pruebas para modelos sin atención en tareas de modelado de lenguaje con perplejidad comparable a GPT-2 (1,066× la perplejidad de GPT-2 según la tabla del autor).
- Estudio del escalado en profundidad: junto al brazo L=4 (50,10 de perplejidad con el mismo presupuesto), permite aislar el retorno de añadir capas en esta familia a coste de 1,9× por paso.
- Prototipado de dinámica física en modelos de lenguaje: los diagnósticos de la model card (ω·dt mediano 3,40, inercia de Vφ con |share| < 0,05) se usarían para validar la formulación lagrangiana antes de escalar.
- Docencia y formación en IA: el modelo, de pequeño tamaño, ilustra de forma verificable conceptos de modelos basados en energía y mecánica lagrangiana frente a la atención estándar.
- Generación de texto exploratoria con checkpoints PyTorch de 0,6 GB para análisis de muestras cualitativas en el dominio OpenWebText.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Perplejidad de validación (OpenWebText, split validation) | 53,12 | Bloque de 512 tokens, "settled" (media de las últimas tres evaluaciones de 500 pasos); verificada: no |

Desglose reportado por el autor: las tres últimas evaluaciones fueron 53,01, 53,29 y 53,07; mejor valor 51,27 en el paso 31.000; final 53,07. En el paso 3.000 marcó 123,59 frente a 140,61 del gemelo Gen 2 (−12,1%), por debajo del criterio pre-registrado de ≤ 137,1.

| Modelo | Perplejidad settled | Diferencia vs. este modelo | Ratio vs. GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, live) | 53,12 | — | 1,066× | 76,8 M |
| No-exchange, live, L=4 (Gen 3) | 50,10 | +6,0% | 1,006× | 76,8 M |
| attention_potential, live, L=2 (Gen 3) | 54,21 | −2,0% | 1,088× | 77,4 M |
| attention_potential con routing endurecido, live, L=2 (Gen 3) | 52,90 | +0,4% | 1,062× | 77,4 M |
| Solo conservativo, live, L=2 (Gen 3) | 57,76 | −8,0% | 1,160× | 76,6 M |
| attention_potential, campo de intercambio live (Gen 2 probe, L=2) | 61,11 | −13,1% | 1,227× | 77,4 M |
| Brazo attention (Gen 2, L=2) | 63,51 | −16,4% | 1,275× | 76,6 M aprox. |
| Arm no-exchange Gen 2 con orígenes desacoplados (L=2) | 66,98 | −20,7% | 1,345× | 76,8 M |
| gpt2-matched (L=8) | 49,81 | +6,6% | 1,000× | 33,7 M |

Nota: el autor indica que todos los modelos de la tabla comparten presupuesto de 532.480.000 tokens, corpus, tokenizador y lotes de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,8 M de parámetros en FP32 los pesos ocupan unos 0,3 GB y en FP16 unos 0,15 GB, por lo que cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en una sesión de Colab (1,64 s/paso), lo que sugiere hardware de gama media tipo T4 o similar.
- Cabe en GPU consumer: sí, por tamaño de pesos; no se especifica ningún modelo concreto.
- Opciones de despliegue: solo librería `pytorch` según la metadata; no se indica integración con vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF.
- Latencia y throughput: no disponibles; el autor solo reporta 1,64 s/paso de entrenamiento y 3,12 s/paso para la variante L=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Perplejidad OpenWebText (settled) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-none (este) | 76,8 M | 53,12 | CC-BY-4.0 | Hugging Face (711 descargas) |
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | 50,10 | CC-BY-4.0 (según la colección Gen 3) | Hugging Face |
| gpt2-matched (L=8) del mismo programa | 33,7 M | 49,81 | no disponible en la información proporcionada | Hugging Face (dimitarpg13) |
| GPT-2 de referencia | no disponible en la información proporcionada | no disponible (solo ratio 1,066× frente a este modelo) | no disponible en la información proporcionada | no aplica |

## Limitaciones y advertencias

- Modelo de investigación: la model card lo etiqueta como `research`, no como modelo para producción; no hay evidencia de evaluación en tareas downstream (MMLU, HumanEval, GSM8K, etc.).
- Solo inglés; no se documenta soporte multilingüe.
- Contexto de entrenamiento y evaluación limitado a bloques de 512 tokens; no se especifica la longitud de contexto máxima soportada.
- Perplejidad de validación (53,12) sin verificar (`verified: false` en el model-index) y con dispersión entre evaluaciones (51,27–53,29).
- Arquitectura experimental sin comunidad de usuarios (0 likes, 711 descargas) y sin herramientas de despliegue estándar (GGUF, vLLM, Ollama, TGI no documentadas).
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos habituales de textos web filtrados de Reddit.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se documentan restricciones adicionales.
- La comparación de profundidad L=2 frente a L=4 señala un margen mayor que la dispersión de las últimas tres evaluaciones, pero el autor advierte que cuesta 1,9× por paso de entrenamiento.
- La pasada forward es bit-idéntica a la de la generación 2; cualquier diferencia de comportamiento respecto a su gemelo proviene únicamente del flujo de gradiente en el backward.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo L=4 live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo attention_potential live L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing endurecido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo solo conservativo live L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Sonda Gen 2 attention_potential con campo de intercambio live: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
