# merileijona/exact-circuit-real-product-124m

## Resumen

El modelo `exact-circuit-real-product-124m` es un decodificador GPT-2 de 124.428.416 parámetros entrenado desde cero por el autor independiente merileijona (Juhani Merilehto) para una tarea muy concreta: recibir una petición en inglés totalmente especificada y escribir un programa OpenQASM 2.0 completo y no medido que prepare un estado cuántico de producto real sobre dos o tres cúbits. No es un modelo de propósito general, sino un especialista de dominio entrenado sobre un corpus sintético de circuitos exactos.

La relevancia del modelo no está en su tamaño ni en su rendimiento generalista, sino en el enfoque: demuestra que un transformer pequeño, entrenado desde cero con datos sintéticos perfectamente verificables, puede resolver con altísima precisión una tarea formal con validación automática (comparación del circuito generado con el estado ideal salvo fase global). El autor reporta 3.197/3.200 aciertos en los paneles de redacción fijos y 400/400 en un panel sintético emparejado nuevo.

Esta es la release "candidate 8" de la línea de inicialización aleatoria del proyecto. El modelo solo admite inglés, dos o tres cúbits con factores reales independientes y semiángulos con signo asignados explícitamente, todos los cúbits parten de cero, y requiere usar el harness oficial del autor para reproducir el formato de entrada y la decodificación greedy en CUDA. Una pipeline genérica de Transformers puede producir respuestas distintas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 |
| Parámetros totales | 124.428.416 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el harness usa byte-BPE nativo) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repo | 0,5 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer autoregresivo con arquitectura GPT-2 y 124,4 millones de parámetros, entrenado desde cero (sin inicialización a partir de pesos preentrenados). El transporte de tokens es byte-BPE nativo, definido por el harness del autor, y la decodificación de referencia es greedy sobre CUDA.

El entrenamiento se realizó sobre el dataset sintético `merileijona/exact-circuit-specialists-training`, en su rama `real-product`, que contiene ejemplos de continuación final y el orden de muestreo. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del corpus, ni sobre si se aplicaron etapas de RLHF o DPO. La innovación técnica principal no es arquitectónica sino metodológica: la tarea tiene una verificación formal automática (el verificador compara el primer circuito generado con el estado ideal solicitado salvo fase global) y solo devuelve el circuito si la comprobación pasa; en caso contrario lo retiene.

## Capacidades

- Generación de programas OpenQASM 2.0 completos y no medidos, incluyendo la directiva `qelib1.inc`.
- Preparación de estados cuánticos de producto real sobre dos o tres cúbits.
- Manejo de factores reales independientes por cúbit y de semiángulos con signo asignados explícitamente.
- Interpretación de peticiones en inglés con formato y redacción específicos aceptados por el harness.
- Uso de radianes como unidad angular.
- Verificación automática de corrección salvo fase global mediante el verificador del proyecto.
- No soporta tool calling, function calling, razonamiento multi-paso general, visión, audio ni otras capacidades fuera de su dominio.

## Casos de uso

- Generación de circuitos de preparación de estado en flujos de trabajo de computación cuántica: el modelo escribe directamente el OpenQASM 2.0 para estados de producto real de 2-3 cúbits, lo que permite incorporarlo como paso de síntesis en prototipos de algoritmos cuánticos.
- Docencia y material didáctico de computación cuántica: dado que la salida es un programa OpenQASM verificable, sirve para generar ejemplos de circuitos con estado final conocido y comprobable automáticamente.
- Pruebas de pipelines de verificación cuántica: el modelo y su verificador asociado permiten validar herramientas que comparan circuitos con estados ideales salvo fase global.
- Investigación en especialización de modelos pequeños: sirve como caso de estudio reproducible de un transformer de 124M entrenado desde cero sobre datos sintéticos con validación formal, útil para estudiar límites de la especialización estrecha.
- Generación de datasets sintéticos de circuitos: las salidas verificadas pueden reutilizarse para ampliar corpus de entrenamiento o evaluación de otros modelos del mismo dominio.
- Integración en entornos de CI para validación de generadores cuánticos: el harness y el benchmark público permiten ejecutar comprobaciones automáticas de regresión sobre la capacidad del modelo de producir circuitos correctos.

## Benchmarks y rendimiento

| Panel de evaluación | Resultado |
|---|---|
| Ocho paneles de redacción fijos | 3.197/3.200 |
| Panel sintético emparejado nuevo | 400/400 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son resultados de desarrollo y confirmación sobre paneles sintéticos declarados por el autor, no evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (124M de parámetros), con overhead adicional de activaciones y del harness de decodificación; no se dispone de cifras oficiales.
- GPU recomendadas: el harness de referencia usa decodificación greedy en CUDA; cualquier GPU NVIDIA con suficiente VRAM para el modelo y el contexto debería ser viable, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño (124M de parámetros); no se detallan modelos concretos probados.
- Opciones de despliegue: transformers con el harness oficial del proyecto; el modelo está etiquetado como compatible con text-generation-inference y endpoints. El autor advierte que una pipeline genérica de Transformers puede generar respuestas distintas a las del harness.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (especialistas en generación de circuitos OpenQASM entrenados desde cero con verificación formal).

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo estados de producto real sobre dos o tres cúbits, con factores reales independientes y semiángulos con signo explícitos; todos los cúbits parten de cero.
- Solo inglés y solo el formato de petición aceptado por el harness; otras redacciones o idiomas pueden producir salidas incorrectas o distintas.
- La corrección depende del harness oficial (transporte byte-BPE nativo y decodificación greedy en CUDA); una pipeline genérica de Transformers puede dar otra respuesta.
- Los resultados reportados (3.197/3.200 y 400/400) son del autor sobre paneles sintéticos propios; no hay evaluación independiente ni con peticiones arbitrarias en lenguaje natural ni en hardware real.
- Riesgo de alucinación en peticiones fuera de distribución: el modelo puede generar circuitos sintácticamente válidos pero incorrectos; el verificador mitiga esto reteniendo la salida cuando falla, pero no sustituye una validación externa.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Sin datos publicados sobre sesgos, contexto máximo ni composición del entrenamiento más allá del dataset sintético declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/exact-circuit-real-product-124m
- Repositorio del harness: https://github.com/juhanimerilehto/exact-circuit-specialists
- Informe técnico: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/main/REPORT.md
- Dataset de entrenamiento (rama real-product): https://huggingface.co/datasets/merileijona/exact-circuit-specialists-training/tree/de570d29e3ceb2c8b729151ed14e082ce9762aa3/real-product
- Benchmark público de reproducibilidad: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-benchmark
