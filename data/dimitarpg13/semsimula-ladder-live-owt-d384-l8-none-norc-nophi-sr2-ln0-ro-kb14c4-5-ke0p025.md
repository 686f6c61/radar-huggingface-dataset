# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025

## Resumen

Este modelo es una variante experimental de investigación, denominada "arm KB-KE", desarrollada por dimitarpg13 dentro de una línea de trabajo sobre modelos de lenguaje conservativos ("semsimula"). No es un transformer convencional: carece de bloques de atención y se basa en un potencial escalar y mecánica lagrangiana, con una arquitectura que permite variar el número de pasos de integración ("depth knob") sobre una pila de capas. El modelo parte del checkpoint de SR2-NP-L8-LN0 en el paso 22.500 y se entrena hasta el paso 32.500 sobre OpenWebText.

La innovación concreta de esta variante es añadir una penalización de energía cinética a la pérdida del "fine walk" (caminata fina de 14 pasos), con el objetivo de que las caminatas gruesas (4 o 5 pasos) se aproximen más a la fina. El resultado experimental es que la penalización funciona como predice la teoría (reduce la energía cinética un tercio y acerca las caminatas gruesas a la fina), pero no mejora la perplejidad: todos los recuentos salvo 7 pasos son entre 0,002 y 0,004 nats peores que el modelo base "arm KB". Se publica como registro del experimento, no como un modelo recomendado para uso productivo.

El modelo tiene 384 dimensiones de modelo, 8 capas, se entrenó sobre OpenWebText en inglés y se distribuye bajo licencia CC-BY-4.0. El repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer (sin bloques de atención), basado en potencial escalar lagrangiano y geometría de Riemann; integrador exacto BAOAB/CFC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint de PyTorch (repositorio de 0,3 GB, librería pytorch) |

Especificaciones adicionales del diseño:

| Parametro | Valor |
|---|---|
| Dimension del modelo | 384 (d384) |
| Numero de capas | 8 (l8) |
| Recuento de pasos de profundidad | variable (depth_walk); 7 pasos es el entrenado por defecto, 14 el fine walk |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Metrica | perplejidad |
| Paso de entrenamiento | 32.500 (parte de 22.500 de SR2-NP-L8-LN0) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("semsimula") que sustituye los bloques de atención por un formalismo de mecánica lagrangiana con potencial gaussiano anisotrópico y espacio de Fock. La inferencia se realiza mediante un integrador exacto (BAOAB/CFC) que recorre las capas 1 a 7 en N pasos; la capa 0 mantiene un único paso entrenado. La métrica de Jacobi y las geodésicas de Riemann determinan la dinámica de la caminata. El número de pasos N se controla con el atributo `model.depth_walk`, que no se guarda con los pesos y debe fijarse tras cargar el checkpoint; además, `model.reencode_velocity` debe estar en `True` (valor por defecto), ya que sin él la caminata es incorrecta.

El entrenamiento parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y continúa hasta el 32.500 sobre los mismos lotes de OpenWebText. Cada paso del optimizador recorre cada lote dos veces: una caminata fina de 14 pasos con la pérdida de lenguaje más λ·E, donde E = Σ‖Δh‖²/(d·τ) sobre los pasos posteriores a la capa 0, promediado sobre tokens, con λ = 0,025; y una caminata gruesa de 4 o 5 pasos con 0,3 veces su propia pérdida de lenguaje más su divergencia KL respecto a la caminata fina. La penalización de energía cinética se inspira en la regularización de flujos continuos de Finlay et al. (ICML 2020) para reducir el coste de integración. No se entrenó ningún transformer con este objetivo; los autores citan LayerDrop y LayerSkip como trabajos relacionados, pero no los comparan empíricamente.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación con control de profundidad variable: el atributo `depth_walk` permite ejecutar la caminata en 4, 5, 7, 10, 14, 21 o 28 pasos sobre las capas 1 a 7.
- No dispone de bloques de atención; no se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés.
- Capacidad de ablación de mecanismos y estudio de escalera ("ladder study") con gradientes en vivo, según las etiquetas del repositorio.

## Casos de uso

- Investigación sobre modelos conservativos: el modelo sirve para reproducir y auditar el efecto de la penalización de energía cinética sobre la caminata de profundidad, comparando sus perplejidades con las de arm KB en los distintos recuentos de pasos.
- Estudio de ablación de profundidad variable: permite medir cómo varía la perplejidad al cambiar `depth_walk` entre 4 y 28 pasos, útil para analizar la relación entre coste de integración y calidad de la caminata.
- Análisis de la regularización de flujos: valida empíricamente si una penalización de energía cinética acerca las caminatas gruesas a la fina, con datos de divergencia KL y energía cinética por recuento de pasos.
- Docencia y divulgación sobre mecánica lagrangiana aplicada a modelos de lenguaje: el modelo ilustra el uso de potenciales escalares, integradores BAOAB y geodésicas de Riemann en lugar de atención.
- Reproducción de experimentos pre-registrados: las tres predicciones pre-registradas del estudio se cumplieron, por lo que el checkpoint sirve como referencia verificable.
- Evaluación comparativa de checkpoints intermedios: al compartir lotes y presupuesto de tokens con arm KB y SR2-NP-L8-LN0, permite comparaciones controladas de perplejidad en el paso 31.000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de perplejidad sobre 12 lotes de 4 × 512 tokens de validación, leídos en CPU en el paso 31.000:

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, perplejidad | 49,48 | 49,09 | 49,64 | 48,84 | 48,84 | 48,93 | 48,98 |
| arm KB, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| Este modelo por encima de arm KB, nats | 0,0022 | 0,0026 | 0,0004 | 0,0033 | 0,0034 | 0,0036 | 0,0035 |
| Este modelo por encima de SR2-NP-L8-LN0 a 7 pasos, nats | 0,018 | 0,010 | 0,022 | 0,005 | 0,005 | 0,007 | 0,008 |
| Este modelo, energía cinética | 0,441 | 0,452 | 0,425 | 0,468 | 0,463 | 0,439 | 0,432 |
| arm KB, energía cinética | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |

Brecha respecto a la propia caminata de 14 pasos, en nats:

| Pasos | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo | 0,0082 | 0,0164 | 0,0028 | 0,0010 | 0,0001 | 0,0002 |
| arm KB | 0,0110 | 0,0194 | 0,0035 | 0,0016 | 0,0002 | 0,0003 |

Los errores estándar de las diferencias entre brazos son de 0,0004 a 0,0006 nats. La energía cinética es un 28 % menor que en arm KB a 4 y 5 pasos y un 34-35 % menor a partir de 10 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que con pesos en precisión completa el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por el tamaño del repositorio (0,3 GB) es viable en GPU de consumo (RTX 4090, RTX 3090, etc.).
- Cabe en GPU de consumo: sí, según el tamaño del repositorio.
- Opciones de despliegue: la model card indica ejecución en CPU para la evaluación de perplejidad; no se documentan vLLM, llama.cpp, Ollama ni TGI. La carga requiere construir el modelo según la sección de reproducción de la model card y fijar `model.depth_walk` y `model.reencode_velocity = True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (7 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (arm KB-KE) | no disponible (d384, l8) | no disponible | 49,64 | CC-BY-4.0 | Hugging Face |
| arm KB | no disponible (d384, l8) | no disponible | 49,63 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-LN0 | no disponible (d384, l8) | no disponible | 49,62 (implicita: 0,022 nats por debajo de este modelo) | CC-BY-4.0 | Hugging Face |

La comparativa con transformers estándar de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación: la propia model card indica que, para uso, arm KB es mejor en todos los recuentos salvo 7 pasos; este checkpoint se publica como registro del experimento de energía cinética.
- La penalización de energía cinética empeora la perplejidad en todos los recuentos salvo 7 pasos (entre 0,002 y 0,004 nats peores que arm KB).
- `depth_walk` no se guarda con los pesos: si se deja en `None`, el modelo ejecuta la caminata entrenada de 7 pasos, que es precisamente el recuento donde el knob falla.
- `reencode_velocity` debe permanecer en `True`; en caso contrario, la caminata es incorrecta.
- Solo soporta inglés; no hay datos sobre sesgos, alucinación ni rendimiento fuera de distribución.
- No es un transformer: no hay soporte documentado de tool calling, agentes, visión ni modo de pensamiento; las herramientas de despliegue habituales (vLLM, llama.cpp, Ollama) no están documentadas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está validado para producción.
- Los resultados de perplejidad proceden de 12 lotes de 4 × 512 tokens de validación en CPU; no hay benchmarks estándar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025
- Modelo base arm KB: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Colección de profundidad variable (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Notas de diagnóstico de la escalera de profundidad (celda 6b-7): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper LayerDrop: https://arxiv.org/abs/1909.11556
- Paper LayerSkip: https://arxiv.org/abs/2404.16710
