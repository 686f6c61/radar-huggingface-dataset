# dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched

## Resumen

El modelo `semsimula-ladder-owt-d384-l2-gpt2-matched` es una implementación de referencia de tipo GPT-2 de pequeño tamaño (d=384, 2 capas) entrenada sobre OpenWebText por el investigador independiente dimitarpg13. No es un modelo de propósito general destinado a producción, sino un brazo de control dentro de un estudio pre-registrado de ablación de mecanismos denominado "SemSimula mechanism ladder" (generación 2). Su función es servir de línea base contra la que se comparan cuatro variantes de una arquitectura física-inspirada llamada Fock-PARFLM, que integra un sistema mecánico amortiguado en el espacio semántico con un campo de intercambio no conservativo.

La relevancia del checkpoint es metodológica: todos los brazos del estudio ven exactamente 532.480.000 tokens de entrenamiento (32.500 pasos × 32 × 512), sobre el mismo corpus, tokenizador y lotes de validación, de modo que cualquier diferencia de perplejidad puede atribuirse al mecanismo y no al presupuesto de cómputo. El modelo alcanza una perplejidad de validación de 49,81 en bloques de 512 tokens, el mejor resultado de la escalera, lo que cuantifica el coste de sustituir la atención transformer convencional por los mecanismos físicos propuestos.

Arquitecturalmente es un transformer decoder-only estándar de estilo GPT-2, con dimensión oculta 384 y 2 capas, empaquetado en PyTorch y publicado bajo licencia CC-BY-4.0. Su interés práctico es limitado fuera del contexto de investigación; su valor reside en la reproducibilidad del experimento y en la documentación detallada de las predicciones pre-registradas y de las correcciones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (d=384, L=2) |
| Parametros totales | no disponible (repo de 0,3 GB; no se declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de bloque usada en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint nativo, `library_name: pytorch`); no se ofrece safetensors ni GGUF |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Perplejidad de validación | 49,81 (bloque 512, media de las tres últimas evaluaciones de 500 pasos) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional de la familia GPT-2, con dimensión de modelo 384 y 2 capas. Se trata del brazo "reference architecture" de la escalera de mecanismos SemSimula: el punto de partida sin ninguno de los componentes físicos (campo de intercambio, potencial escalar, mecanismo de registro) que introducen las otras cuatro variantes. Al ser un transformer estándar, el cambio de convención de gradientes que invalida la generación 2 de la escalera no le afecta, por lo que el mismo checkpoint sirve de ancla tanto para la generación 2 como para la 3.

El entrenamiento se realizó sobre OpenWebText con un presupuesto fijo y comparable entre todos los brazos: 32.500 pasos con tamaño de lote 32 y longitud de secuencia 512, lo que suma 532.480.000 tokens. La model card no detalla la composición exacta del dataset más allá de OpenWebText, ni especifica si hubo fases de RLHF, DPO o ajuste supervisado; por el contexto del estudio (ablación de mecanismos arquitectónicos) es razonable asumir preentrenamiento puro con objetivo de modelado de lenguaje autorregresivo, aunque este extremo no se declara explícitamente. La evaluación se realiza en el split de validación de OpenWebText con perplejidad en bloques de 512 tokens, promediando las tres últimas evaluaciones de 500 pasos ("settled PPL").

La innovación del trabajo no está en este checkpoint, sino en el marco experimental que lo rodea: predicciones pre-registradas antes de ejecutar los entrenamientos, ordenación de resultados como hipótesis falsable, y una revisión posterior que retira dos interpretaciones erróneas (el "precio de la conservatividad" y el "precio del mecanismo de Fock") tras descubrir que el detach de tensores en el campo conservativo eliminaba el gradiente hacia los estados ocultos. Con el mismo campo escrito sobre tensores vivos, esa variante baja de 80,90 a 61,11 de perplejidad.

## Capacidades

- Generación de texto autorregresiva en inglés, con calidad propia de un modelo de 2 capas y 384 dimensiones entrenado sobre OpenWebText.
- Modelado de lenguaje a nivel de token con contexto de 512 tokens; adecuado para experimentos controlados de perplejidad, no para conversación larga.
- Servir como línea base reproducible para comparaciones de mecanismos arquitectónicos bajo presupuesto de tokens idéntico.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se reportan evaluaciones en otros idiomas.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni otras modalidades.
- No se documentan capacidades de código o matemáticas evaluadas de forma específica.

## Casos de uso

- Reproducción de experimentos de ablación: el checkpoint permite replicar la perplejidad de referencia de 49,81 sobre OpenWebText y verificar la metodología del estudio SemSimula sin reentrenar desde cero.
- Línea base en investigación de arquitecturas físicas-inspiradas: cualquier propuesta que sustituya la atención transformer por mecanismos lagrangianos o de campo puede compararse contra este modelo con presupuesto de tokens fijo, aislando el efecto del mecanismo.
- Docencia sobre transformers pequeños: su tamaño (d=384, L=2) y su naturaleza GPT-2 estándar lo hacen manejable para ilustrar el funcionamiento interno de un decoder-only y el efecto de la profundidad y la anchura en la perplejidad.
- Estudio de escalado controlado: al fijar 532 millones de tokens, sirve para analizar curvas de aprendizaje y estabilidad del entrenamiento en modelos pequeños con corpus web.
- Validación de pipelines de evaluación de perplejidad: útil para comprobar que un arnés de evaluación (tokenizador, longitud de bloque, promediado de las últimas evaluaciones) reproduce cifras publicadas antes de aplicarlo a modelos mayores.
- Análisis de metodología pre-registrada: el ecosistema de la escalera (cinco brazos con enlaces cruzados) es un caso de estudio sobre cómo documentar predicciones, resultados y correcciones posteriores en investigación abierta.
- Generación de texto de baja exigencia en inglés: puede emplearse para pruebas de humo de infraestructura de inferencia (carga de checkpoints PyTorch, generación con temperatura, decodificación greedy), sin expectativas de calidad conversacional.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index, no verificados de forma independiente.

| Modelo (brazo de la escalera) | Mecanismo eliminado | Perplejidad de validación (bloque 512) | Ratio vs GPT-2 |
|---|---|---:|---:|
| Matched GPT-2 baseline (este modelo) | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| Control solo conservativo, mecanismo de Fock desactivado | mecanismo de Fock (ruta registro-a-token) | 87,93 | 1,765× |

Gaps medidos entre brazos según la model card:

| Comparación | Valor |
|---|---|
| Baseline GPT-2 → Fock-PARFLM con campo de intercambio | 49,81 → 63,51: +13,70 PPL (+27,5%) |
| Campo de intercambio activo → campo como potencial | 63,51 → 80,90: +17,39 PPL (+27,4%) |
| Campo de intercambio activo → sin campo de intercambio | 63,51 → 66,98: +3,47 PPL (+5,5%) |
| Sin campo de intercambio → campo conservativo | 66,98 → 80,90: +13,92 PPL (+20,8%) |
| Sin campo de intercambio → control solo conservativo | 66,98 → 87,93: +20,95 PPL (+31,3%) |

Corrección posterior documentada: con el mismo campo conservativo escrito sobre tensores vivos (sin detach), el brazo `attention_potential` baja a 61,11 de perplejidad, por debajo de los 63,51 del brazo con campo de intercambio, con una tasa de clip-hit del 0,8 % frente al 29,2 % (una sola semilla). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repo de 0,3 GB y una arquitectura de 2 capas y 384 dimensiones, la inferencia en FP32 cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también funciona en CPU para pruebas puntuales.
- Cabe en GPU consumer: sí, con margen amplio; incluso en iGPU o CPU para generación de baja exigencia.
- Opciones de despliegue: al ser un checkpoint PyTorch sin versiones GGUF ni safetensors publicadas, el despliegue requiere cargar los pesos con PyTorch y un script de generación propio; no hay integración directa documentada con vLLM, llama.cpp, Ollama o TGI. La conversión a GGUF sería posible pero no está publicada.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la latencia por token debería ser de milisegundos en GPU consumer, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| semsimula-ladder-owt-d384-l2-gpt2-matched (este) | no declarados (d=384, L=2) | 512 | 49,81 | CC-BY-4.0 | Hugging Face |
| GPT-2 small (referencia de la familia) | 124 M | 1.024 | no disponible en esta ficha | MIT | Hugging Face |
| Fock-PARFLM, campo de intercambio activo (mismo estudio) | no declarados (d=384, L=2) | 512 | 63,51 | CC-BY-4.0 | Hugging Face |
| Fock-PARFLM, sin campo de intercambio (mismo estudio) | no declarados (d=384, L=2) | 512 | 66,98 | CC-BY-4.0 | Hugging Face |

La comparación con GPT-2 small no es directa: este modelo usa d=384 y L=2, por debajo de la configuración de GPT-2 small (d=768, L=12), y un presupuesto de tokens fijado en 532 millones. Los datos de perplejidad de GPT-2 small sobre OpenWebText en las mismas condiciones no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción, atención al cliente ni generación de contenido de calidad.
- Tamaño muy reducido (d=384, L=2): la calidad de generación será notablemente inferior a la de modelos de mayor escala; la perplejidad de 49,81 es alta en términos absolutos.
- Contexto limitado a 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo inglés; no se han evaluado capacidades en otros idiomas.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo, inherente a un modelo pequeño entrenado sobre corpus web sin ajuste posterior documentado.
- No se documentan sesgos específicos, pero OpenWebText es un corpus web con los sesgos propios de ese origen; no se ha realizado auditoría de sesgos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para ese fin.
- Pesos solo en formato PyTorch; la ausencia de GGUF o safetensors complica el despliegue en herramientas estándar de inferencia.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La model card documenta correcciones metodológicas posteriores (retirada de dos interpretaciones y del brazo `attention_potential` como resultado válido), lo que exige leer la ficha completa antes de citar cifras.
- Entrenado con una sola semilla en los brazos corregidos; las diferencias pequeñas de perplejidad pueden no ser estadísticamente significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo Fock-PARFLM con campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo Fock-PARFLM con campo como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo Fock-PARFLM sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Perfil del autor: https://huggingface.co/dimitarpg13
