# midagedev/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash GGUF es una cuantización no oficial de `tencent/Hy4.1-flash`, un modelo multimodal (image-text-to-text) de arquitectura MoE con 218.938.353.741 parámetros totales, publicada por el usuario `midagedev` con su cuantizador bloomery a partir de los pesos de 16 bits del modelo original (commit `e08355106a4203e212bc512c809912a28d2509ff`). El pipeline es image-text-to-text, con proyector multimodal `mmproj-Hy4.1-flash-BF16.gguf` derivado de los pesos de 16 bits de Tencent.

El objetivo declarado es caber en una única DGX Spark: en lugar de mantener atención y expert compartido a 8 bits como la mayoría de publicaciones, el autor los almacena a 4-5 bits elegidos parte por parte según la pérdida medida, reduciendo la lectura por token de 10,4 GB a 7,5 GB. El repositorio ocupa 153,6 GB y está pensado para escenarios limitados por ancho de banda de memoria.

La relevancia es acotada: es un proyecto comunitario, con 0 descargas y 0 likes en el momento de la consulta, que requiere versiones concretas de software (bloomery 0.4.15 o superior, aún no publicada el 2026-12-25, o un build parcheado de llama.cpp de Tencent) y que hereda la licencia Tencent Hy License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención, expert compartido, proyecciones latentes y tabla n-gram; multimodal image-text-to-text |
| Parametros totales | 218.938.353.741 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor evalúa ventanas de 4.096 tokens y una prueba con prompt de 9K tokens) |
| Tipos de cuantizacion | Q4_K (expertos gate/up/down y gate de atención), Q5_K (query/output de atención, expert compartido, proyecciones latentes), Q8_0 (key/value, index keys, embedding de token), Q6_K (cabeza de salida), F8_E4M3 (tabla n-gram); proyector mmproj en BF16 |
| Idiomas soportados | en, ko, zh |
| Licencia | tencent-hy-1.0 (Tencent Hy License 1.0) |
| Formato de pesos | GGUF (sharded, 4 partes) más `mmproj-Hy4.1-flash-BF16.gguf` e `Hy4.1-flash.imatrix.gguf` |

## Arquitectura y entrenamiento

El modelo base, `tencent/Hy4.1-flash`, es un MoE de 218,9 mil millones de parámetros con componentes diferenciados: expertos (gate, up, down), expert compartido, proyecciones latentes, keys/values de atención, index keys, gate de atención, embedding de tokens, cabeza de salida y una tabla n-gram. Esta cuantización reproduce esa estructura con tipos por parte: Q4_K para expertos y gate de atención, Q5_K para query/output de atención, expert compartido y proyecciones latentes, Q8_0 para key/value, index keys y embedding, Q6_K para la cabeza de salida y F8_E4M3 para la tabla n-gram (tomada sin cambios de `AngelSlim/Hy4.1-flash-GGUF`).

La calibración se hizo con una matriz de importancia (`imatrix`) generada a partir de 40 fragmentos de 4.096 tokens de texto en formato chat (inglés, coreano y código), con activaciones recogidas sobre el Q4_K_M de la comunidad en la plantilla de chat del modelo; aproximadamente un tercio del texto es coreano. El proyector multimodal se construye desde los pesos BF16 originales de Tencent. Los tokens de imagen se ejecutan en posiciones de secuencia planas, como en llama.cpp, y no en las posiciones de rejilla usadas durante el entrenamiento. El autor indica que el draft DFly2.1 no está incluido en estos archivos: es el último archivo del checkpoint de Tencent con su `config.json`. No hay datos disponibles sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Generación de código (evaluada en la calibración y en las pruebas de calidad).
- Razonamiento con modo thinking activable y desactivable (el autor probó ambos).
- Tool calling / function calling (una de las nueve pruebas del autor fue una llamada a herramienta).
- Procesamiento de prompts largos: probado con un prompt de 9K tokens y evaluado en ventanas de 4.096 tokens.
- Capacidad multimodal image-text-to-text mediante el proyector BF16: en la comprobación del autor, 14 de 16 preguntas sobre imágenes fueron correctas.
- Uso con múltiples turnos en formato chat, sujeta a la plantilla de chat del modelo base.
- Decodificación especulativa no incluida en estos archivos (requiere el draft DFly2.1 del checkpoint de Tencent).

## Casos de uso

- Despliegue en una única DGX Spark: el perfil de 7,5 GB de lectura por token está diseñado precisamente para máquinas cuyo límite es el ancho de banda de memoria, por lo que es el escenario natural de uso.
- Asistente de código sobre hardware de gama工作站: integrable en pipelines de desarrollo mediante llamada a herramientas; la cuantización conserva 95,5 % de coincidencia en primera elección de token en código (KL 0,019), suficiente para autocompletado y generación asistida.
- Chat multilingüe inglés-coreano: el set de calibración dedica cerca de un tercio a coreano y la métrica en ese idioma es la mejor del conjunto (KL 0,030, 95,7 % de coincidencia), lo que lo hace adecuado para atención en coreano.
- Preguntas sobre documentos e imágenes: el proyector BF16 permite entrada imagen-texto; con 14/16 aciertos en la prueba del autor, sirve para lectura de tablas y figuras simples, con margen de error en cifras.
- Procesamiento de contexto largo en local: con prompts de 4K a 9K tokens funcionando, es utilizable para resumen y extracción sobre textos extensos dentro de la ventana del modelo base.
- Prototipado de agentes con razonamiento: el modo thinking activable permite alternar entre respuestas rápidas y razonamiento multi-paso en la misma máquina sin reentrenamiento.
- Evaluación comparativa de cuantizaciones: la matriz de importancia incluida y las métricas publicadas (KL, coincidencia en primera elección) permiten reproducir el análisis de compromiso calidad-memoria en un laboratorio.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente a una referencia casi original (pesos densos y cabeza en 16 bits, expertos en Q5_K y Q8_0) y frente al Q4_K_M de la comunidad (`Xylolabs/Hy4.1-flash-GGUF`), sobre 12 textos de 512 tokens en formato chat:

| Texto | Este archivo, KL | Q4_K_M comunidad, KL | Este archivo, primera elección igual | Q4_K_M comunidad, primera elección igual |
|---|---:|---:|---:|---:|
| Total | 0,0336 ± 0,0022 | 0,0178 ± 0,0011 | 94,7 % | 96,4 % |
| Inglés | 0,052 | 0,026 | 92,8 % | 94,9 % |
| Coreano | 0,030 | 0,018 | 95,7 % | 97,1 % |
| Código | 0,019 | 0,010 | 95,5 % | 97,4 % |

En texto largo (tres ventanas de 4.096 tokens, evaluando tras los primeros 2.048): KL total 0,041 ± 0,002, primera elección igual 94,1 %; inglés 0,061, coreano 0,030, código 0,031.

Perfil de memoria y tamaño:

| Metrica | Este archivo | Q4_K_M convencional |
|---|---:|---:|
| Lectura por token | 7,5 GB | 10,4 GB |
| En memoria | 89 GB | 98 GB |
| En disco | 152 GB | 133-168 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: aproximadamente 89 GB en memoria para el modelo principal; el repositorio completo ocupa 153,6 GB en disco, más el proyector `mmproj-Hy4.1-flash-BF16.gguf`.
- GPU recomendada: NVIDIA DGX Spark, que es el objetivo declarado; el autor indica que sirve cualquier tarjeta NVIDIA con memoria de host suficiente.
- GPU de consumo: no disponible; no consta que quepa en tarjetas de consumo como RTX 4090 (24 GB de VRAM).
- Almacenamiento: el autor recomienda SSD, porque la tabla n-gram se lee de disco durante la ejecución del prompt.
- Software de despliegue: bloomery 0.4.15 o superior (no publicada a fecha 2026-12-25; las versiones anteriores rechazan el archivo) con `bloomery-serve --model hy4 --mmproj`; o el build de llama.cpp de Tencent para Hy4 en DGX Spark (commit `2cbca38` con el parche `hy4-flash-spark.patch`), en modo solo texto. llama.cpp de mainline no fue probado.
- Descarga: `hf download midagedev/Hy4.1-flash-GGUF --local-dir Hy4.1-flash`.
- Latencia y throughput: no disponibles en cifras; el autor enmarca el rendimiento en el ancho de banda de lectura de pesos (7,5 GB por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL frente a referencia) | Licencia | Diseno |
|---|---|---|---|---|---|
| midagedev/Hy4.1-flash-GGUF (este) | 218,9 B (MoE) | no disponible | 0,0336 total; 94,7 % primera elección; 7,5 GB leidos por token | Tencent Hy License 1.0 | Optimizado para DGX Spark, atención a 4-5 bits |
| Xylolabs/Hy4.1-flash-GGUF (Q4_K_M) | 218,9 B (MoE) | no disponible | 0,0178 total; 96,4 % primera elección; 10,4 GB leidos por token | Tencent Hy License 1.0 | Cuantización comunitaria estándar |
| AngelSlim/Hy4.1-flash-GGUF | 218,9 B (MoE) | no disponible | no disponible | Tencent Hy License 1.0 | Publicación de Tencent; fuente de la tabla n-gram |
| tencent/Hy4.1-flash (original) | 218,9 B (MoE) | no disponible | referencia | Tencent Hy License 1.0 | Pesos de 16 bits, incluye draft DFly2.1 |

La diferencia principal entre este archivo y el Q4_K_M comunitario es un intercambio explícito: aproximadamente el doble de pérdida (KL) a cambio de un 28 % menos de bytes leídos por token.

## Limitaciones y advertencias

- Es un proyecto comunitario no afiliado ni respaldado por Tencent; la model card indica 0 descargas y 0 likes en el momento de la consulta.
- Licencia Tencent Hy License 1.0: si se modifican los archivos (aquí los pesos están cuantizados), aplica la Sección 10, que exige una licencia separada de Tencent a empresas que revendan acceso al modelo con ingresos anuales superiores a 50 millones de dólares o con más de 100 millones de usuarios mensuales.
- Requiere software no disponible de forma general: bloomery 0.4.15 no estaba publicada a fecha 2026-12-25 y las versiones anteriores rechazan el archivo; la alternativa con llama.cpp es un parche específico de Tencent en modo solo texto.
- El soporte de imágenes solo se verificó en bloomery; los tokens de imagen se procesan en posiciones planas de secuencia, no en la rejilla de entrenamiento, y la prueba del autor registra un error de lectura de cifras (412 leído como 4122), repetido por el Q4_K_M comunitario.
- Calidad inferior al Q4_K_M comunitario: aproximadamente el doble de KL y menor coincidencia en primera elección de token (94,7 % frente a 96,4 %), con mayor deterioro en inglés (KL 0,052 frente a 0,026).
- La evaluación de calidad utilizó respuestas del propio Q4_K_M comunitario en formato chat y la tabla n-gram de ese archivo, lo que puede favorecerlo ligeramente; las cifras no aislan la pérdida debida al tipo de tabla n-gram.
- No se han publicado resultados de benchmarks estándar ni datos de sesgos; el riesgo de alucinación no está cuantificado más allá de las métricas de divergencia KL.
- La decodificación especulativa (draft DFly2.1) no está incluida y requiere descargar el archivo correspondiente del checkpoint original de Tencent.
- La tabla n-gram se lee de disco durante el prompt: sin SSD el rendimiento puede degradarse.
- No hay datos sobre longitud de contexto máxima del modelo base ni sobre parámetros activos.

## Enlaces

- Hugging Face: https://huggingface.co/midagedev/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Q4_K_M comunitario: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Publicación de Tencent en GGUF: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Instrucciones para DGX Spark (solo texto): https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF/blob/main/README_SPARK-4Bit.md
- Cuantizador bloomery: https://github.com/midagedev/bloomery
- Documento de calidad (referenciado en la model card): `quality.md` dentro del repositorio de Hugging Face
- Licencia (referenciada en la model card): `LICENSE` dentro del repositorio de Hugging Face
