# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia SemSimula, un programa experimental de modelos de lenguaje "conservativos" basados en mecánica lagrangiana y potenciales escalares en lugar de la atención transformer. Este checkpoint concreto es la variante de primer orden (FO-b) del modelo PMX-K16, con 16 "pozos" de modo Poisson, entrenado sobre OpenWebText con un presupuesto exacto de 532,48 millones de tokens.

El modelo resuelve una pregunta de investigación muy concreta y pre-registrada: si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un flujo de gradiente de primer orden entrenado de la misma forma rinde igual. La respuesta declarada por el autor es que, con 16 pozos, el primer orden supera ligeramente a su gemelo de segundo orden (perplejidad 53,73 frente a 54,24, una mejora del 0,9%), mientras que sin pozos el segundo orden aportaba un 4,9%.

Se trata de un modelo de 384 dimensiones de estado latente, sin atención, con inferencia de memoria constante, orientado exclusivamente a inglés y publicado bajo licencia CC-BY-4.0. Su relevancia es fundamentalmente científica: es un punto de datos en un estudio de ablación de mecanismos, no un modelo pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula conservativa, no-transformer y sin atención; flujo de gradiente de primer orden sobre potencial gaussiano anisotrópico con 16 pozos de modo Poisson (PMX-K16), integrador BAOAB, geometría riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible (dimensión de estado d384, 2 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de la escalera SemSimula y se describe como un "modelo de lenguaje conservativo": en lugar de atención, la evolución del estado sigue un flujo de gradiente derivado de un potencial escalar, con pozos de modo Poisson que actúan como registros de modo. Esta variante concreta (sufijo fob) implementa un flujo de primer orden verdadero: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin ninguna variable de velocidad. La integración numérica emplea el esquema BAOAB y la geometría se trata con métrica de Jacobi sobre geodésicas riemannianas. La inferencia tiene memoria constante por construcción, al ser un modelo sin atención.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el mismo presupuesto y calendario que su gemelo de segundo orden, arrancando desde el paso 0 con semilla 0. Ambos runs ven los mismos lotes de entrenamiento y evaluación, de modo que su diferencia se mide emparejada (correlación de 0,999 entre sus cambios de evaluación paso a paso). No se menciona RLHF ni DPO; el objetivo es modelado de lenguaje autorregresivo puro medido por perplejidad.

## Capacidades

- Generación de texto autorregresiva en inglés, evaluada mediante perplejidad sobre tokens de validación de OpenWebText.
- Modelado de lenguaje con memoria constante en inferencia (sin caché KV de atención).
- Capacidad de investigación: ablación de mecanismos (primer frente a segundo orden, número de pozos, presencia o ausencia de pozos) con pares emparejados por paso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- Capacidades especiales: ninguna de tipo thinking mode, visión o audio; la "capacidad especial" es su naturaleza física conservativa y la geometría riemanniana del espacio de estados.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para estudiar si la atención es imprescindible en modelado de lenguaje a pequeña escala, gracias a su presupuesto de tokens idéntico al de sus gemelos.
- Estudios de ablación reproducibles: al estar pre-registrado y emparejado por paso con su gemelo de segundo orden, permite replicar la comparación primer/segundo orden sin reentrenar.
- Experimentos de memoria constante: útil para entornos con restricciones estrictas de memoria donde una caché KV creciente es inviable, ya que la inferencia no escala en memoria con la longitud.
- Docencia e ilustración de modelos basados en energía: el potencial escalar y los pozos de modo Poisson son un ejemplo didáctico concreto de modelos de lenguaje physics-informed.
- Reproducción de resultados académicos: con 532,48 millones de tokens y semilla fija, otro grupo puede reentrenar y verificar la perplejidad declarada de 53,73.
- Base para investigación en geometría riemanniana aplicada al lenguaje: la métrica de Jacobi y las geodésicas abren líneas sobre cómo representar el espacio latente, no sobre producto final.
- No se recomienda para atención al cliente, generación de código en producción ni pipelines de CI/CD: no hay evidencia de calidad generativa más allá de la perplejidad ni soporte de herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad a bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 53,73 |

Comparación emparejada con su gemelo de segundo orden y con otros pares de la serie (perplejidad, menor es mejor):

| Par | Corpus, tokens | Segundo orden | Primer orden (este) | Diferencia |
|---|---|---:|---:|---:|
| OpenWebText, 16 pozos (este par) | 532,5M | 54,24 | 53,73 | −0,9% |
| OpenWebText, sin pozos | 532,5M | 58,32 | 61,16 | +4,9% |
| OpenWebText, 64 pozos | 532,5M | 54,63 | 54,02 | −1,1% |
| OpenWebText, 2 pozos | 532,5M | 54,71 | 53,81 | −1,6% |
| TinyStories, sin pozos | 315M | 5,16 | 5,28 | +2,3% |
| TinyStories, 2 pozos | 315M | 4,99 | 4,96 | −0,5% |
| Código Python, sin pozos | 315M | 6,00 | 6,55 | +9,2% |
| Código Python, 2 pozos | 315M | 5,71 | 5,62 | −1,6% |

Mejor perplejidad observada durante el entrenamiento: 51,82 en el paso 31.000. Las tres últimas evaluaciones fueron 53,77, 53,81 y 53,61.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, lo que sugiere que el checkpoint completo cabe holgadamente en cualquier GPU consumer moderna (8 GB o menos).
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño de repositorio, una RTX 3060 o superior sería suficiente en memoria, aunque no se documenta rendimiento.
- Cabe en GPU consumer: sí, presumiblemente, dado el tamaño del repositorio de 0,3 GB.
- Opciones de despliegue: solo se declara PyTorch; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, y al no ser transformer es improbable que estos motores lo carguen sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PMX-K16) | no disponible (d384, 2 capas) | no disponible | 53,73 | CC-BY-4.0 | Hugging Face |
| semsimula PMX-K16 (segundo orden) | no disponible (d384, 2 capas) | no disponible | 54,24 | CC-BY-4.0 | Hugging Face |
| semsimula FO-b-OWT (sin pozos) | no disponible (d384, 2 capas) | no disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| semsimula PM64-PMX16 | no disponible (d384, 2 capas) | no disponible | 54,63 (segundo orden) | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer convencionales de tamaño equivalente en la información proporcionada; los únicos comparables documentados son los otros checkpoints de la misma serie SemSimula.

## Limitaciones y advertencias

- Modelo de investigación: no hay evidencia de calidad generativa, coherencia ni seguridad más allá de la perplejidad; no debe usarse en producción.
- Solo inglés; sin capacidades multilingües documentadas.
- Sin soporte documentado de tool calling, agentes ni instrucciones; no es un modelo ajustado por instrucciones.
- Riesgo de alucinación: no evaluado; al ser un modelo de modelado puro sin alineamiento, es esperable un comportamiento no controlado.
- Sesgos: no documentados, pero OpenWebText hereda los sesgos de los textos web en inglés.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está validado para ningún uso comercial.
- Ecosistema limitado: al no ser transformer, la compatibilidad con motores de inferencia estándar no está garantizada.
- Los resultados de perplejidad están declarados por el autor y marcados como no verificados; la comparación primer/segundo orden es de magnitud muy pequeña (0,9%) y debe interpretarse con cautela pese al emparejamiento por paso.
- El autor reporta que una de sus predicciones pre-registradas (MS2a) falló, lo que subraya el carácter exploratorio del resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante sin pozos (FO-b-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (escalera OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (pre-registro, §9): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
