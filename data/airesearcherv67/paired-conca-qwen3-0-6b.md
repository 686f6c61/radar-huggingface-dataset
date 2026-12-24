# airesearcherv67/paired-conca-qwen3-0.6b

## Resumen

El repositorio `airesearcherv67/paired-conca-qwen3-0.6b` no contiene un modelo de lenguaje en sentido estricto, sino un conjunto de diccionarios de interpretabilidad mecanística entrenados sobre las activaciones internas de Qwen3-0.6B. Los diccionarios implementan dos métodos propuestos por los autores: Paired ConCA (un encoder lineal con LayerNorms separadas para los bloques de contenido y estilo, y penalización de esparsidad exponencial) y Paired SAE (un sparse autoencoder con activación ReLU y penalización L1), más una variante de Paired ConCA con penalización de cambio esparso (`sparse-change`, lambda_Delta = 10).

Estos diccionarios se entrenan con supervisión por pares: paráfrasis (mismo hecho, distinta redacción) y pares contrafactuales de edición mínima (misma redacción, un hecho cambiado). El objetivo es separar coordenadas de contenido, que controlan atributos concretos de la escena, de coordenadas de estilo. La relevancia práctica es que permiten ediciones causales de una sola coordenada sobre el residual stream de Qwen3-0.6B, con tasas de éxito conjunto del 64,4 % (Paired ConCA a 16x) y del 66,9 % (variante sparse-change a 8x) manteniendo más del 94 % de las demás respuestas sin alterar.

El repositorio pesa 0,3 GB e incluye tres familias de diccionarios con tres semillas cada una, así como ficheros de configuración, coordenadas calibradas, diagnósticos de reconstrucción y curvas de entrenamiento. La licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diccionarios sobre activaciones (Paired ConCA: encoder lineal con LayerNorms separadas y esparsidad exponencial; Paired SAE: ReLU SAE con L1) |
| Parametros totales | No disponible (el diccionario no es un modelo de parámetros; anchura de código = 4096, d = 1024) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (es un diccionario; el modelo base Qwen3-0.6B determina el contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-0.6B, no declarados en el repo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B (28 bloques decodificadores, dimensión d = 1024). Los diccionarios operan sobre el residual stream tras la salida del bloque 14 (indexado 0, `model.layers[14]`), con una anchura de código de 4096 dividida en un bloque de contenido C (coordenadas 0-1023) y un bloque de estilo S (coordenadas 1024-4095). La entrada son activaciones en crudo; el escalado de entrada usado en el entrenamiento está plegado en los pesos.

En Paired ConCA, el encoder es lineal con LayerNorms independientes para C y S y una penalización de esparsidad exponencial. Paired SAE aplica la misma supervisión por pares sobre un código ReLU con penalización L1. La variante `sparse-change` añade una penalización L1 sobre el cambio de contenido de cada edición mínima, con lambda_Delta = 10. Cada familia incluye tres semillas: Paired ConCA (333328, 879564, 204321), Paired SAE (993576, 815056, 576953) y sparse-change (993576, 815056, 576953). El entrenamiento combina pares de paráfrasis y pares contrafactuales de edición mínima; no se indica el número de tokens ni el dataset exacto.

## Capacidades

- Edición causal de una sola coordenada sobre el residual stream del bloque 14 de Qwen3-0.6B.
- Separación explícita de contenido (C) y estilo (S) mediante LayerNorms y anchuras de bloque fijas (1024 y 3072).
- Codificación y decodificación de activaciones: `model.encode(h)` sobre tensores `[N, 1024]` y `model.decode(z)`.
- Intervención por coordenada con `delta_t = gamma * (z_t(target)[j] - z_t(source)[j]) * W_dec[:, j]` aplicada a partir del primer token en que dos prompts difieren.
- Calibración de fuerza (`gamma`) para maximizar el éxito conjunto multiplicando el delta; la fuerza óptima según la model card es 16x para Paired ConCA y Paired SAE, y 8x para la variante sparse-change.
- Ficheros auxiliares por semilla: coordenadas calibradas (`coordinates.json`), errores de reconstrucción (`diagnostics.json`) y curva de entrenamiento (`log.json`).

## Casos de uso

- Auditoría de representaciones internas: usar `model.encode(h)` sobre activaciones capturadas de Qwen3-0.6B para localizar coordenadas asociadas a atributos concretos de una escena y verificar qué FACTOR del prompt altera esas coordenadas.
- Intervención controlada en generación: aplicar la edición de coordenada para cambiar un atributo de la escena manteniendo intactas las demás respuestas, útil para construir conjuntos de datos contrafactuales sin reentrenar el modelo base.
- Investigación en seguridad y mecanística: medir cuánto control causal tiene una coordenada sobre una respuesta y documentar con `diagnostics.json` el coste de reconstrucción de cada diccionario.
- Evaluación comparativa de métodos: reproducir la tabla del paper (éxito conjunto frente a respuestas preservadas) cargando las tres familias y las tres semillas para comparar Paired ConCA frente a Paired SAE y frente a la variante con penalización de cambio esparso.
- Construcción de probes para monitorización: emplear las coordenadas calibradas como selector de atributos y combinar las activaciones codificadas con clasificadores simples para detectar cambios de contenido frente a cambios de estilo.
- Reproducibilidad científica: validar el protocolo de calibración del `gamma` elegido (16x o 8x) sobre los pares de calibración para recalcular las métricas de éxito conjunto y preservación.

## Benchmarks y rendimiento

El autor publica resultados sobre 280 pares contrafactuales con escenas y redacciones no vistas (20 por valor objetivo), promediados sobre 3 semillas. "Joint" es el porcentaje de ediciones en que la respuesta editada pasa al valor solicitado sin cambiar ninguna otra respuesta sobre la escena; "kept" es el porcentaje de otras respuestas que permanecen sin cambios.

| Fuerza | Paired ConCA joint / kept (%) | Paired SAE joint / kept (%) | sparse-change joint / kept (%) |
|---|---|---|---|
| 1x | 0.0 / 99.9 | 0.0 / 100.0 | 0.1 / 99.9 |
| 2x | 0.4 / 99.9 | 0.0 / 100.0 | 5.6 / 99.9 |
| 4x | 11.2 / 99.9 | 9.8 / 99.9 | 42.3 / 99.9 |
| 8x | 48.0 / 99.4 | 48.9 / 99.9 | **66.9 / 98.9** |
| 16x | **64.4 / 94.4** | **52.3 / 99.2** | 54.0 / 95.2 |
| 32x | 42.1 / 81.9 | 42.3 / 94.2 | 25.1 / 81.3 |
| 64x | 15.4 / 64.0 | 27.3 / 81.2 | 9.9 / 56.9 |

La fuerza óptima (en negrita) se elige sobre pares de calibración maximizando el éxito conjunto con al menos un 94 % de respuestas preservadas: 16x para Paired ConCA y Paired SAE, y 8x para la variante sparse-change.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 0,3 GB; un diccionario individual cabe con holgura en CPU y en GPU consumer.
- GPU recomendadas: no se requieren GPU de datacenter (A100, H100); la evaluación de ediciones se hace sobre activaciones de Qwen3-0.6B, que ocupa un orden de 0,6 B de parámetros.
- GPU consumer: cualquier GPU con al menos 4-6 GB de VRAM permite cargar Qwen3-0.6B en fp16 junto con los diccionarios; el diccionario en sí funciona también en CPU.
- Opciones de despliegue: inferencia del modelo base con vLLM, llama.cpp, Ollama o Hugging Face Transformers; el diccionario se carga con `load_dictionary` / `from_hub` del repositorio de código del paper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Método | Supervisión | Penalización | Éxito conjunto máximo (tabla) | Licencia | Repo |
|---|---|---|---|---|---|
| Paired ConCA | Pares paráfrasis + contrafactuales | Esparsidad exponencial | 64.4 % a 16x (kept 94.4 %) | MIT | airesearcherv67/paired-conca-qwen3-0.6b |
| Paired SAE | Pares paráfrasis + contrafactuales | L1 sobre código ReLU | 52.3 % a 16x (kept 99.2 %) | MIT | airesearcherv67/paired-conca-qwen3-0.6b |
| Paired ConCA sparse-change | Pares paráfrasis + contrafactuales | L1 sobre cambio de contenido (lambda_Delta = 10) | 66.9 % a 8x (kept 98.9 %) | MIT | airesearcherv67/paired-conca-qwen3-0.6b |

No se proporcionan en la información disponible diccionarios comparables de otros autores sobre el mismo bloque y capa de Qwen3-0.6B.

## Limitaciones y advertencias

- Es un diccionario de interpretabilidad, no un modelo generativo: sin el código del paper y el modelo base Qwen3-0.6B no se puede usar.
- Los resultados se miden sobre pares contrafactuales con escenas y redacciones no vistas (280 pares, 20 por valor objetivo); el éxito conjunto decae de forma pronunciada fuera de la fuerza calibrada (por encima de 16x cae al 42 % en Paired ConCA y al 15,4 % a 64x).
- El `gamma` óptimo depende de los pares de calibración; el valor de 16x no está garantizado para otros atributos o escenas.
- La edición se aplica a partir del primer token en que difieren origen y objetivo, por lo que la precisión depende de la alineación entre prompts.
- El repositorio no declara idiomas soportados ni pipeline; esos datos dependen del modelo base Qwen3-0.6B.
- No se publica cuantización ni requisitos de hardware específicos; solo el tamaño total del repo (0,3 GB).
- El método se evaluó en un único modelo y una única capa (bloque 14 de 28); no hay evidencia en la información disponible sobre su transferencia a otros bloques o modelos.
- La licencia MIT cubre el repositorio, pero conviene revisar las condiciones del modelo base Qwen3-0.6B antes de uso comercial combinado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/airesearcherv67/paired-conca-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de código del paper (genérico, `paired_conca`): no disponible en la información proporcionada
- Paper "From Correlated Features to Causal Control: Learning Dictionaries from Paired Interventions" (submission anónima): no disponible en la información proporcionada
