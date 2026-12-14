# angc2/qwen3-14b-numeracy-symreg-grpo

## Resumen

`angc2/qwen3-14b-numeracy-symreg-grpo` es un adaptador LoRA de rango 128 sobre el modelo base Qwen/Qwen3-14B, desarrollado por el usuario angc2 para la competición White Circle Halo (track ft-hf). Su propósito es la regresión simbólica: dado un conjunto de datos tabulares con columnas numéricas y una columna objetivo, el modelo genera una única fórmula matemática que predice dicha columna; posteriormente las constantes de la fórmula se ajustan por mínimos cuadrados.

El adaptador se entrenó en dos fases sobre una GPU H200: primero un ajuste supervisado (SFT) de aritmética con 1.024 problemas generados con Number Cookbook (5 épocas, learning rate 2e-5, batch 16, conservando la época 4 en el paso 256), y después un entrenamiento con GRPO sobre 270 tareas sintéticas de regresión construidas a partir de leyes científicas conocidas. La recompensa combina el error NMSE en filas reservadas y una penalización por número de nodos del árbol de sintaxis abstracta (AST).

Es relevante porque explora si un ajuste específico en aritmética y razonamiento numérico mejora la capacidad de un LLM de 14.000 millones de parámetros para descubrir relaciones funcionales en datos tabulares, una tarea clásica de descubrimiento científico. Los resultados son modestos: una mejora media del 11,3 % en NMSE respecto al modelo base en diez conjuntos de datos públicos, pero solo en dos de las tres semillas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128) sobre transformer Qwen3-14B |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-14B en la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18` mediante PEFT, con rango LoRA 128. El entrenamiento consta de dos etapas ejecutadas en una única GPU H200 con las imágenes de entrenamiento de Halo.

La primera etapa es un SFT de aritmética (numeracy SFT) sobre 1.024 problemas generados con Number Cookbook (commit `46aefaaf`), durante 5 épocas con learning rate 2e-5 y batch 16; se conservó la época 4 (paso 256) por tener la menor pérdida de validación. La segunda etapa aplica GRPO sobre 270 tareas sintéticas de regresión derivadas de leyes científicas conocidas: en cada ronda se muestrean 8 fórmulas para cada una de 4 tareas, con recompensa `max(0, 1/(1+NMSE) - 0.001 * nodos_AST)` evaluada en filas reservadas de la misma tarea, learning rate 5e-6, sin término KL y con modo de razonamiento activado (etiquetas think). El paso 32 se fijó antes de cualquier evaluación con datos reales.

Los datos de entrenamiento están publicados en `angc2/qwen3-14b-numeracy-symreg-data`. El autor reconoce que solo hubo una ejecución por etapa, que la pérdida de validación del SFT aumentó tras la época 4 y que la recompensa de validación del GRPO se mantuvo plana, por lo que no se afirma convergencia en ninguna de las dos fases.

## Capacidades

- Generación de fórmulas simbólicas para regresión sobre datos tabulares numéricos: dada una tabla con columna objetivo, produce una expresión matemática predictiva.
- Razonamiento numérico y aritmética reforzados mediante el SFT con problemas de Number Cookbook.
- Modo de razonamiento (etiquetas think) activado durante el entrenamiento con GRPO.
- Ajuste posterior de constantes por mínimos cuadrados sobre las fórmulas generadas (parte del pipeline de evaluación, no del modelo en sí).
- Muestreo de múltiples fórmulas candidatas (8 por conjunto de datos en la evaluación) con selección por validación.
- Capacidades heredadas de Qwen3-14B (generación de texto, código, multilingüismo, tool calling): no verificadas específicamente para este adaptador en la información disponible.

## Casos de uso

- Descubrimiento de leyes físicas o empíricas a partir de datos experimentales: el modelo propone una fórmula cerrada interpretable que, tras ajustar sus constantes por mínimos cuadrados, puede compararse con modelos teóricos conocidos; es adecuado porque genera expresiones simbólicas en lugar de cajas negras.
- Modelado de eficiencia energética en edificios: en el conjunto Building (UCI Energy Efficiency), donde el adaptador mostró mejora en las tres semillas, puede usarse para derivar fórmulas de consumo a partir de variables arquitectónicas y climáticas.
- Automatización de pipelines de análisis exploratorio: integrado en un flujo que recibe un CSV, muestrea 8 fórmulas candidatas, ajusta constantes en un conjunto de entrenamiento y selecciona la mejor en validación antes de reportar el NMSE en test.
- Educación e interpretabilidad de modelos: generar expresiones matemáticas legibles que expliquen relaciones entre variables, útiles en entornos docentes o de auditoría de datos.
- Prototipado en competiciones de machine learning tabular: el pipeline de muestreo y ajuste por mínimos cuadrados sirve como baseline simbólico frente a modelos de gradient boosting.
- Investigación sobre razonamiento numérico en LLM: el adaptador y su dataset permiten estudiar si el SFT aritmético y el GRPO mejoran la capacidad de razonamiento sobre números en tareas de descubrimiento de fórmulas.
- Generación de características simbólicas para modelos posteriores: las fórmulas propuestas pueden convertirse en variables derivadas que alimenten un modelo tabular clásico.

## Benchmarks y rendimiento

Evaluación en diez conjuntos de datos públicos de regresión no usados en entrenamiento (Wine Quality, Yacht, Building, Auto MPG, Abalone, Power Plant, Forest Fires, Appliances, Traffic y CO2). Para cada conjunto se muestrean 8 fórmulas, se ajustan las constantes con 144 filas de entrenamiento, se elige una fórmula en validación y se reporta el NMSE en test (menor es mejor).

| Mean test NMSE | Seed 20261214 | Seed 20261215 | Seed 20261216 | Mean |
|---|---:|---:|---:|---:|
| Base model | 0.3300 | 0.3130 | 0.4538 | 0.3656 |
| This adapter | 0.3070 | 0.3225 | 0.3433 | 0.3243 |

La media es un 11,3 % inferior, pero solo mejora en dos de las tres semillas. La ganancia procede del conjunto Building (tres formas de edificio no vistas en el conjunto de test), donde el adaptador es mejor en todas las semillas; en los otros nueve conjuntos es peor más veces que mejor.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la evaluación con vLLM 0.32.0 requiere una GPU con al menos 141 GB, como una H200, sirviendo el adaptador sobre el modelo base Qwen3-14B.
- GPU recomendadas: H200 (141 GB) para el pipeline de evaluación completo con vLLM; no se documentan otras configuraciones.
- GPU de consumo: no disponible en la información proporcionada; el adaptador LoRA es pequeño (repo de 2,1 GB), pero el modelo base de 14B en bfloat16 excede la VRAM de GPUs de consumo típicas sin cuantización.
- Opciones de despliegue: PEFT + Transformers (ejemplo en la model card) y vLLM 0.32.0 (usado en la evaluación de la competición). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mean test NMSE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| angc2/qwen3-14b-numeracy-symreg-grpo | LoRA r128 sobre Qwen3-14B | No disponible | 0.3243 | Apache 2.0 | Hugging Face (1 descarga) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 0.3656 | Apache 2.0 | Hugging Face |
| Otros adaptadores de regresión simbólica | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base Qwen3-14B en la propia evaluación del autor. No se proporcionan datos de otros modelos de regresión simbólica comparables.

## Limitaciones y advertencias

- Una sola ejecución por etapa: una segunda ejecución con el mismo código produjo un adaptador SFT distinto en Building, por lo que las ganancias de una única ejecución deben interpretarse con cautela.
- La pérdida de validación del SFT aumentó tras la época 4 y la recompensa de validación del GRPO se mantuvo plana; el autor no afirma que ninguna etapa haya convergido.
- Mejora inconsistente: la ganancia media del 11,3 % procede casi por completo de un único conjunto (Building) y solo se observa en dos de las tres semillas; en nueve de los diez conjuntos el adaptador es peor más veces que mejor.
- El adaptador está especializado en regresión simbólica sobre datos numéricos tabulares; no se documentan capacidades generales ni multilingües verificadas.
- Requiere el modelo base Qwen3-14B en la revisión exacta `40c069824f4251a91eefaf281ebe4c544efd3e18` para reproducir los resultados.
- La evaluación con vLLM exige una GPU de al menos 141 GB (H200), lo que limita su despliegue en infraestructura convencional.
- Licencia Apache 2.0 en el adaptador; deben respetarse también las condiciones del modelo base Qwen3-14B.
- Riesgo de alucinación en la generación de fórmulas: el pipeline mitiga parcialmente este riesgo mediante muestreo de 8 candidatas, ajuste por mínimos cuadrados y selección por validación, pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/angc2/qwen3-14b-numeracy-symreg-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/angc2/qwen3-14b-numeracy-symreg-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de la competición (mencionado en la model card, sin URL): no disponible
