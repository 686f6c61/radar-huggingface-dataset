# abooka8/ITER-5-Qwen3-4B-NeuralMemory-v15

## Resumen

ITER-5-Qwen3-4B-NeuralMemory-v15 (NM15) es un paquete de investigación publicado por el usuario abooka8 que añade una capa de memoria de trabajo neuro-simbólica sobre el modelo base Qwen/Qwen3-4B, congelado durante todo el proceso. El sistema combina el transformer original (4.022.468.096 parámetros con embeddings atados) con componentes entrenados adicionales de enrutamiento y memoria que suman unos 22 MB de pesos, hasta un total registrado de 4.028.006.586 parámetros.

El objetivo concreto no es mejorar la generación de texto general, sino resolver tareas acotadas de memoria explícita y aritmética sobre estados digitados en peticiones locales: pequeños programas modulares, expresiones booleanas, cadenas clave-valor y relatos de localización. Para la generación ordinaria se utiliza la pasada forward nativa de Qwen3-4B; la capa de memoria solo interviene cuando el parser detecta sintaxis soportada y el router lo decide.

Es relevante ahora como ejemplo de investigación de arquitecturas híbridas simbólico-neuronales de bajo coste paramétrico: demuestra que se pueden añadir capacidades de seguimiento de estado con unos pocos cientos de miles de parámetros entrenados sobre un modelo congelado, sin adaptadores fusionados ni conmutadores globales. El alcance declarado es limitado y experimental, con interfaz de completado cruda y prompts de hasta 4.096 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Qwen3-4B congelado (transformer) más capa de memoria neuro-simbólica con parsers explícitos y celdas entrenadas |
| Parámetros totales | 4.028.006.586 registrados (4.022.468.096 de Qwen3-4B con embeddings atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el régimen de enrutamiento probado |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés y ruso (gramática de enrutamiento bilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (paquete Python personalizado; el modelo base se descarga por separado) |

Desglose de parámetros adicionales declarado por el autor:

| Componente | Parámetros |
|---|---:|
| Qwen3-4B congelado con embeddings atados | 4.022.468.096 |
| Proyecciones activas K=1 de extracción y condicionamiento | 5.114.368 |
| Copias de normalización de enrutamiento en FP32 | 196.096 |
| Celdas y cabezas de memoria previas | 225.840 |
| Cabeza de acarreo (carry head) | 2.186 |
| Total registrado | 4.028.006.586 |

## Arquitectura y entrenamiento

El diseño mantiene un único conjunto de parámetros de Qwen que sirve a la vez como modelo de lenguaje y como vista de características de solo lectura. Esa vista empaqueta temporalmente las proyecciones y permuta los canales Q/K para la convención de rotaciones adyacentes por pares, y solo ella aplica las proyecciones residuales K=1 usadas por las cabezas de lectura heredadas. No hay adaptadores fusionados ni conmutadores a nivel de modelo: la generación ordinaria usa la pasada forward nativa con una caché KV nueva. El token de memoria tiene probabilidad de al menos 0,55 en la mezcla, de modo que la decodificación voraz puede emitirlo directamente.

La parte simbólica incluye parsers explícitos que reconocen sintaxis soportada, eventos, nombres, palabras ordinales hasta veinte y relaciones. Los componentes entrenados son el puntero, los clasificadores de tiempo y fase, la puerta (gate), celdas booleanas y de comparación, una celda de salto asociativo y registros CP16. NM15 conserva los pesos de NM14 y añade una cabeza de acarreo entrenada con 2.186 parámetros. Por cada operación, el parser resuelve cada operando a un registro y a un punto de su historial; la celda CP16 predice el residuo y una red 23 → 64 → 10 predice la decena con signo a partir de dos distribuciones de dígitos y la operación. El decodificador combina ambas como 10 × decena + residuo, y las peticiones de módulo 10 usan solo el residuo. El umbral de confianza aritmética es 0,95 y una regla aparte cuenta las sentencias lineales soportadas.

El alcance aritmético cubre una sola suma, resta o multiplicación sobre estados digitados, opcionalmente con un literal, con resultados completos entre −9 y 81. La cabeza de acarreo se entrenó sobre las 300 combinaciones ordenadas de par de dígitos y operación, con perturbaciones de entrada durante 1.400 épocas, eligiendo la semilla 1847 de entre seis ejecuciones por mínima probabilidad perturbada. Los 600 casos completos y modulares verifican consistencia de implementación en ese dominio finito y no miden extrapolación. El entorno probado fue Linux, Python 3.12, PyTorch 2.14.1 con CUDA 12.6, Transformers 5.27.1 y una Tesla V100 de 32 GB.

## Capacidades

- Seguimiento de memoria de trabajo local por petición: pequeños programas modulares, expresiones booleanas y cadenas clave-valor.
- Aritmética sobre estados digitados: una suma, resta o multiplicación con resultado completo o módulo 10.
- Relatos de localización simples y relaciones entre entidades.
- Reconocimiento de eventos, nombres, palabras ordinales hasta veinte y referencias históricas del tipo `x[0]` o `y[2]`.
- Generación de texto ordinaria delegada en Qwen3-4B congelado (sin mejoras atribuibles a la capa de memoria).
- Enrutamiento bilingüe inglés-ruso con umbral de confianza de 0,95 para la rama aritmética.
- Interfaz de completado cruda con `max_new_tokens`, devolución de `raw_text` y `decision`, y control de `enabled=False` para generación voraz simple.
- Estado aislado por petición: no se almacena historial de conversación.

No se declaran capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multiturno.

## Casos de uso

- Evaluación de investigación en arquitecturas neuro-simbólicas: el paquete sirve como referencia reproducible para estudiar cómo una capa entrenada de bajo coste se acopla a un LLM congelado sin tocar pesos base, con `evaluation.json` y manifiestos de checksums.
- Seguimiento de estado en fragmentos de código didáctico: el parser sigue asignaciones y actualizaciones módulo 10 y responde preguntas del tipo "resta la x final a la x inicial" con el valor `-7` del ejemplo de la model card, útil para tutoriales y problemas de traza.
- Verificación de aritmética acotada en pipelines de pruebas: las 600 comprobaciones completas y modulares permiten usar el router como comprobador consistente en un dominio finito de 300 combinaciones de par de dígitos y operación.
- Procesamiento bilingüe inglés-ruso de expresiones booleanas y comparaciones: la gramática de enrutamiento cubre ambos idiomas, adecuado para prototipos que mezclen enunciados en los dos idiomas.
- Cadenas clave-valor y consultas de memoria en asistentes de laboratorio: la memoria local por petición permite resolver asociaciones explícitas dentro de una misma solicitud de hasta 4.096 tokens.
- Banco de pruebas de regresión frente a Qwen3-4B: al congelar el base y comparar salidas con la pasada nativa, resulta útil para validar que una capa externa no altera la generación original en 10.600 comprobaciones de enrutamiento.

## Benchmarks y rendimiento

| Benchmark | NM15 | Qwen3-4B | NM13.2 | Victorias / derrotas de NM15 frente a NM13.2 |
|---|---:|---:|---:|---:|
| HumanEval | 115/164 (70,1 %) | 115/164 (70,1 %) | 89/164 (54,3 %) | 32 / 6 |
| MBPP saneado | 182/257 (70,8 %) | 182/257 (70,8 %) | 172/257 (66,9 %) | 19 / 9 |
| GSM8K | 268/300 (89,3 %) | 268/300 (89,3 %) | 238/300 (79,3 %) | 40 / 10 |
| ARC-Challenge | 633/1172 (54,0 %) | 633/1172 (54,0 %) | 626/1172 (53,4 %) | 80 / 73 |
| MMLU-57 | 820/1140 (71,9 %) | 820/1140 (71,9 %) | 830/1140 (72,8 %) | 45 / 55 |
| HellaSwag | 583/1000 (58,3 %) | 583/1000 (58,3 %) | 612/1000 (61,2 %) | 47 / 76 |
| WinoGrande | 835/1267 (65,9 %) | 835/1267 (65,9 %) | 874/1267 (69,0 %) | 114 / 153 |

Los resultados de NM15 y Qwen3-4B coinciden exactamente en todos los benchmarks generales, lo que es consistente con el diseño: la capa de memoria no altera la generación ordinaria. En 5.300 preguntas se ejecutaron generaciones o elecciones nuevas en la ruta NM15 limpia, con cero lecturas en 10.600 comprobaciones de enrutamiento sobre 9.159 cadenas distintas. Las cifras de NM13.2 proceden de predicciones archivadas re-puntuadas en este paquete.

## Requisitos de hardware

- Entorno probado: una GPU Tesla V100 de 32 GB por worker de inferencia; cada worker ocupa una sola GPU.
- VRAM estimada: no disponible de forma explícita en la documentación; el modelo base Qwen3-4B más aproximadamente 22 MB de pesos de memoria y enrutamiento, con proyecciones activas de 5,1 millones de parámetros.
- GPU recomendadas: V100 32 GB como referencia validada; no se documentan pruebas en A100, H100 ni RTX 4090.
- Ajuste en GPU de consumo: no disponible; no se han publicado mediciones para tarjetas consumer.
- Opciones de despliegue: paquete Python personalizado del repositorio (`python -m pip install -r requirements.txt`, ejecución con `demo.py`), con soporte offline mediante la variable `NM14_BASE_DIR` apuntando a una instantánea local sin modificar de Qwen. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5-Qwen3-4B-NeuralMemory-v15 | 4.028.006.586 | 4.096 tokens | MMLU-57 71,9 %, GSM8K 89,3 %, HumanEval 70,1 % | Apache 2.0 | Repo Hugging Face de abooka8, 0 descargas |
| Qwen/Qwen3-4B | 4.022.468.096 | No disponible en la información dada | Idéntico a NM15 en todos los benchmarks generales reportados | Apache 2.0 | Disponible como modelo base en Hugging Face |
| ITER-5-Qwen3-4B-NeuralMemory-v14 | No disponible | No disponible | Versión previa sin cabeza de acarreo; NM15 incorpora 32/6 victorias frente a NM13.2 en HumanEval | Apache 2.0 | Repo Hugging Face de abooka8 |

La comparación relevante es frente al propio Qwen3-4B: NM15 no mejora los benchmarks generales ni pretende hacerlo, sino que añade memoria y aritmética acotadas. Frente a la versión previa NM14, el cambio principal documentado es la cabeza de acarreo de 2.186 parámetros y el dominio aritmético ampliado. No se han identificado en la información disponible otros modelos de memoria neuro-simbólica comparables.

## Limitaciones y advertencias

- Alcance aritmético restringido: solo una suma, resta o multiplicación sobre estados digitados, opcionalmente con un literal; resultados entre −9 y 81. La división, las expresiones arbitrarias y el lenguaje natural sin restricciones quedan fuera del alcance probado.
- Los 600 casos completos y modulares validan consistencia de implementación en un dominio finito de 300 combinaciones y no miden extrapolación.
- Requisito de interfaz: es un completado crudo, sin historial de conversación ni estado compartido entre peticiones; cada petición lleva su propio estado.
- Contexto de enrutamiento probado solo hasta 4.096 tokens y con `ITER5_WIDE` sin definir.
- El modelo no está listo para producción: 0 descargas, 1 like y librería personalizada fuera del ecosistema estándar de Hugging Face.
- Los resultados de benchmarks no muestran mejoría frente a Qwen3-4B; cualquier uso que espere mejoras generales de calidad es inapropiado.
- Riesgo de alucinación: no documentado específicamente para esta versión, pero aplicable al componente Qwen3-4B congelado en la rama de generación libre.
- Sesgos: no documentados en la información proporcionada.
- Licencia: Apache 2.0, sin restricciones de uso comercial declaradas; el modelo base Qwen3-4B se descarga por separado y mantiene su propia licencia.
- La información de la búsqueda web encontrada no guarda relación con el modelo y no aporta datos adicionales.

## Enlaces

- Repo principal: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v15
- Versión previa NM14: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v14
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Resultado de búsqueda encontrado: https://www.nytimes.com/wirecutter/reviews/how-to-dispose-of-cooking-oil-at-home/ (no relacionado con el modelo; se incluye por aparecer en la búsqueda)
