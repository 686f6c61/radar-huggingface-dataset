# kswanjitsu/medgemma-interp-crosscoder

## Resumen

Los crosscoders `medgemma-interp-crosscoder` son dos artefactos de interpretabilidad entrenados por el autor independiente kswanjitsu sobre la capa 19 de dos modelos: `google/gemma-4-E4B-it` y `google/medgemma-2-E4B-it`. Un crosscoder es una extensión de los sparse autoencoders (SAE) que aprende un diccionario de características compartido entre dos modelos, de modo que permite comparar qué representaciones internas son comunes y cuáles son específicas de cada uno. En este caso, el objetivo declarado es estudiar qué cambió dentro de MedGemma 2 tras el ajuste médico respecto a su modelo base Gemma 4.

El estudio está preregistrado (OSF: https://osf.io/e9zcf, actualización 7) y el autor advierte explícitamente de que estos crosscoders no alcanzaron el umbral de calidad fijado: la varianza no explicada en texto de retención fue de 0,307 para Gemma 4 y 0,289 para MedGemma 2, frente al criterio de menos de 0,3 para ambos. Además, solo una característica resultó específica de un modelo, por lo que la hipótesis registrada H4 no pudo contrastarse.

Por tanto, no se trata de un modelo generativo sino de pesos de interpretabilidad (dos ficheros PyTorch de aproximadamente 2,7 GB en total) publicados "para constancia, no como herramienta recomendada". Su relevancia es metodológica: documenta un intento reproducible de comparar representaciones entre un modelo generalista y su variante afinada en dominio médico, con código, metadatos y hashes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (diccionario de características sparse) sobre flujos residuales de transformers; 32.768 características, ~64 activas por token |
| Parametros totales | No disponible (no es un modelo de lenguaje; diccionario de 32.768 características) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrenado con secuencias de 1.024 tokens) |
| Tipos de cuantizacion | No disponible (pesos en bf16) |
| Idiomas soportados | No disponible (entrenado con texto web en inglés y abstracts de PubMed) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) con `state`, `scale`, `limit`, `d`, `features` y `k`; metadatos en JSON y reporte en TXT |
| Modelos base | google/gemma-4-E4B-it y google/medgemma-2-E4B-it |
| Capa analizada | 19 |
| Tamano del repo | 2,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Cada fichero (`.pt`) contiene un crosscoder de 32.768 características que lee simultáneamente los flujos residuales tras la capa 19 de Gemma 4 E4B y de MedGemma 2 E4B sobre los mismos tokens, y reconstruye cada modelo con su propio decodificador. La sparseidad es de aproximadamente 64 características activas por token. Los dos ficheros publicados (`main_seed0.pt` y `main_seed1.pt`) son idénticos salvo por la semilla, lo que permite evaluar la estabilidad del entrenamiento.

El entrenamiento utilizó 51,2 millones de tokens en secuencias de 1.024 tokens, con una composición del 50 % de texto web (`HuggingFaceFW/fineweb`, `sample-10BT`) y 50 % de abstracts de PubMed (`uiyunkim-hub/pubmed-abstract`), ambos en revisiones fijas documentadas en `main_meta.json`. Se realizaron 12.207 pasos en unas 3 horas, con torch 2.11.0, transformers 5.26.0 y pesos completos de los modelos en bf16. El código de entrenamiento, carga y análisis está en `scripts/crosscoder.py` del repositorio del estudio (tag `v1.0-preprint`).

## Capacidades

- Extracción de características interpretables compartidas entre Gemma 4 E4B y MedGemma 2 E4B en la capa 19.
- Comparación de representaciones internas entre un modelo generalista y su variante afinada en dominio médico.
- Reconstrucción de los flujos residuales de cada modelo mediante decodificadores independientes.
- Análisis de sparseidad con ~64 características activas por token.
- Reproducibilidad: hashes SHA-256 publicados para ambos ficheros y metadatos de fuentes, revisiones y versiones de librerías.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar el crosscoder para inspeccionar qué direcciones del espacio residual comparten Gemma 4 y MedGemma 2 y cuáles divergen tras el ajuste médico.
- Auditoría de ajuste fino en dominio: analizar si el entrenamiento con datos médicos introduce características nuevas o reutiliza las existentes, usando el par de semillas para estimar estabilidad.
- Reproducción de estudios preregistrados: replicar el análisis de `main_report.txt` sobre texto de retención con los mismos datos y revisiones fijadas.
- Metodología de evaluación de SAEs y crosscoders: usar la varianza no explicada reportada (0,307 y 0,289) como referencia para calibrar umbrales de calidad en experimentos similares.
- Docencia y formación: ilustrar con un caso real, incluido su fracaso parcial, cómo se diseña y se reporta un crosscoder entre dos modelos emparentados.
- Base para experimentos futuros: punto de partida para reentrenar con mayor presupuesto de tokens o distintas capas si se busca superar el umbral de calidad del estudio.

## Benchmarks y rendimiento

| Metrica | Gemma 4 E4B | MedGemma 2 E4B | Umbral del estudio |
|---|---|---|---|
| Varianza no explicada en texto de retención | 0,307 | 0,289 | < 0,3 en ambos |
| Características específicas de un modelo | 1 en total | 1 en total | No disponible |
| Hipótesis H4 | No contrastable | No contrastable | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- Almacenamiento: 2,7 GB para el repositorio completo; cada fichero `.pt` ocupa aproximadamente la mitad.
- Memoria: los ficheros se cargan con `torch.load(path, map_location="cpu")`, por lo que la carga y el análisis básico pueden hacerse en CPU con memoria RAM suficiente para el diccionario y los estados.
- GPU: para ejecutar los modelos base y extraer activaciones de la capa 19 se necesita hardware capaz de mover Gemma 4 E4B y MedGemma 2 E4B en bf16; no se especifican GPU concretas en la información disponible.
- Cabe en GPU de consumo: no disponible (depende de los modelos base, no del crosscoder).
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante PyTorch y el script `crosscoder.py` del repositorio del estudio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelos base | Características | Capa | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| medgemma-interp-crosscoder (este) | Gemma 4 E4B + MedGemma 2 E4B | 32.768 | 19 | MIT | Varianza no explicada 0,307 / 0,289; por debajo del umbral |
| SAE estándar de un solo modelo | Un único modelo | No disponible | No disponible | No disponible | No disponible |
| Crosscoder de la literatura (p. ej. estudios de comparación entre modelos) | Pares de modelos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros crosscoders comparables en la información proporcionada; la comparativa se limita a la categoría metodológica.

## Limitaciones y advertencias

- El propio autor declara que los crosscoders no alcanzaron el umbral de calidad del estudio y que se publican para constancia, no como herramienta recomendada.
- La varianza no explicada en texto de retención supera o roza el criterio fijado (0,307 y 0,289 frente a menos de 0,3), lo que limita la fiabilidad de las características extraídas.
- Solo una característica resultó específica de un modelo, por lo que la hipótesis H4 no pudo contrastarse.
- El entrenamiento se limita a 51,2 millones de tokens y a la capa 19; no hay garantía de que los resultados generalicen a otras capas o dominios.
- El corpus es mitad texto web en inglés y mitad abstracts de PubMed; el comportamiento en otros idiomas, incluido el castellano, no está caracterizado.
- Los ficheros son pickles de PyTorch: deben cargarse solo si se confía en su procedencia, ya que `torch.load` puede ejecutar código arbitrario.
- La licencia MIT del artefacto no sustituye a los términos de uso de Gemma 4 E4B y MedGemma 2 E4B, que se aplican a cualquier uso conjunto con esos modelos.
- Sin descargas ni validación externa en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kswanjitsu/medgemma-interp-crosscoder
- Estudio preregistrado (OSF): https://osf.io/e9zcf
- Repositorio de código: https://github.com/kswanjitsu/medgemma2-interp (tag `v1.0-preprint`)
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base MedGemma 2 E4B: https://huggingface.co/google/medgemma-2-E4B-it
- Dataset de texto web: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de abstracts de PubMed: https://huggingface.co/datasets/uiyunkim-hub/pubmed-abstract
