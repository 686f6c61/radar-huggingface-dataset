# lavendercomputing/Muse-Glimmer-1.5-30B-Ternary-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Ternary-GGUF es una cuantización no oficial del modelo base meta-models/Muse-Glimmer-1.5-30B (27.854.794.240 parámetros) publicada por lavendercomputing. El autor convierte las 416 proyecciones del decodificador a pesos ternarios mediante el esquema PTQ1_0: trits en una base de Hadamard con signo por bloques, con una escala FP16 por cada 128 pesos. El archivo resultante ocupa exactamente 7.025.880.416 bytes (6,54 GiB) y se distribuye en formato GGUF para llama.cpp.

El modelo está pensado para inferencia en local con requisitos de memoria muy reducidos frente al modelo de precisión completa. La cuantización combina rotación por bloques en base de Hadamard (bloque de 512, semilla 1234), inicialización de trits y escalas por mínimos cuadrados alternos con actualizaciones straight-through, y una destilación end-to-end que ajusta escalas y layer norms minimizando la KL forward frente al profesor de precisión completa.

Es relevante ahora porque reduce un modelo de 27,85 mil millones de parámetros a 6,54 GiB de pesos, lo que permite ejecutarlo con `-ngl 99` en GPUs de consumo, aunque exige un runtime específico con soporte de PTQ1_0 y de los metadatos Hadamard del modelo. La licencia es Apache 2.0, con la política de uso aguas arriba del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador con decodificador; 416 proyecciones del decodificador cuantizadas a ternario en base de Hadamard (el resto de tensores conserva su formato no ternario) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la evaluación usa prefijos de 512 tokens) |
| Tipos de cuantizacion | PTQ1_0: pesos ternarios con una escala FP16 por cada 128 pesos; tensores no ternarios en formatos del contenedor IQ2_M de bartowski |
| Idiomas soportados | No disponible (la card no declara idiomas; el conjunto de destilación incluye inglés y mezclas de chat, matemáticas y código) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo original) |
| Formato de pesos | GGUF (6,54 GiB; 7.025.880.416 bytes) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta Superintelligence Labs. Esta publicación no entrena un modelo desde cero: parte de los pesos de precisión completa y aplica una cuantización post-entrenamiento con base rotada. En primer lugar, las 416 proyecciones del decodificador se rotan en una base de Hadamard con signo fija (tamaño de bloque 512, semilla de rotación 1234); los trits y las escalas de grupo se inicializan por mínimos cuadrados alternos y se ajustan con actualizaciones straight-through para reproducir las salidas por bloque del profesor de precisión completa.

Después se ejecuta una destilación end-to-end con los trits congelados: se ajustan las escalas de grupo y las layer norms para minimizar la KL forward frente al profesor Glimmer sobre prefijos de tokens idénticos. La pasada final utilizó 256 pasos de optimizador con cuatro filas de 2.048 tokens por paso: 768 filas nuevas de la mezcla general y 256 filas de artículos de Wikipedia en inglés. Las tasas de aprendizaje máximas fueron 2,5e-4 multiplicadas por la escala media de cada proyección para las escalas y 2,5e-5 para las normas. La mezcla general procede de UltraChat 200k, OpenR1-Math-220k (soluciones verificadas), GitHub Code Clean (archivos con licencia permisiva) y English C4; la prosa adicional de Wikipedia se filtró contra validación y test de WikiText-103.

La exportación empaqueta las proyecciones ternarias en PTQ1_0 reutilizando el contenedor del GGUF IQ2_M de bartowski (Muse-Glimmer-1.5-30B-GGUF) y conservando los formatos de los tensores no ternarios. No hay proyecto de visión ni modelo borrador especulativo en esta versión.

## Capacidades

- Generación de texto conversacional en formato GGUF (pipeline text-generation).
- Razonamiento matemático y resolución de problemas heredados del modelo base y de OpenR1-Math-220k usado en la destilación.
- Generación de código, con ajuste sobre GitHub Code Clean en la mezcla de destilación.
- Prosa general y enciclopédica, reforzada con artículos de Wikipedia en inglés.
- Inferencia compatible con la interfaz de endpoints y con llama.cpp (`llama-cli`, con `-ngl 99`).
- Fidelidad de siguiente token medida frente al profesor: 85,45 % de top-1 en la validación mixta.
- No incluye visión, audio ni modelo borrador especulativo.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: los 6,54 GiB de pesos permiten cargar el modelo con `-ngl 99` en GPUs de 12-16 GB si se suma el KV-cache y el runtime; sirve para asistencia de texto en local sin depender de la nube.
- Servicio de chat multi-turno con API compatible con endpoints: el modelo acepta el formato conversacional y puede exponerse como servicio de generación de texto para uso interno.
- Prototipado de asistentes de código: el ajuste sobre GitHub Code Clean y el formato GGUF lo hacen apto para autocompletado y explicación de código en entornos de desarrollo personales.
- Asistencia en resolución de problemas matemáticos: la destilación sobre OpenR1-Math-220k con soluciones verificadas lo orienta a ejercicios con solución razonada, siempre que se valide la salida.
- Evaluación de técnicas de cuantización ternaria: es un caso de estudio reproducible con métricas publicadas (KL forward, top-1 y perplejidad) y scripts de parcheo incluidos, útil para investigadores que comparan esquemas de cuantización.
- Generación de contenido enciclopédico y resúmenes en inglés: el ajuste sobre Wikipedia y C4 lo hace adecuado para tareas de redacción y resumen con texto factual en ese idioma.
- Inferencia en V100 con la ruta fusionada opcional: con el parche de Volta y `GGML_CUDA_FWHT_FUSION=1` se habilita el camino de decodificación fusionada probado en ese hardware.

## Benchmarks y rendimiento

Evaluación del GGUF publicado en una V100 con prefijos de 512 tokens y stride 4. KL y top-1 se miden frente al profesor Glimmer de precisión completa sobre prefijos idénticos.

| Panel | Filas | KL forward ↓ | Top-1 del profesor ↑ | Perplejidad ↓ |
|---|---:|---:|---:|---:|
| Validación mixta | 8 | 0,1914 | 85,45 % | 5,2570 |
| Validación WikiText-103 | 8 | 0,6257 | 70,90 % | 13,4272 |
| Holdout nuevo de Wikipedia en inglés | 32 | 0,5124 | 73,32 % | 10,3515 |

Estos resultados miden la fidelidad de siguiente token frente al profesor, no el éxito end-to-end en programación ni en uso de herramientas. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 6,54 GiB; hay que añadir el KV-cache y el runtime. Con contexto de 512 tokens, el tamaño de los pesos deja margen en GPUs de 12 GB o superiores.
- GPU recomendadas: V100 (runtime evaluado), H100, A100 o cualquier GPU CUDA con soporte de los kernels del fork de llama.cpp.
- GPU de consumo: sí, en tarjetas con al menos 8-12 GB de memoria efectiva según longitud de contexto y batch.
- Despliegue: solo con un runtime que soporte PTQ1_0 y los metadatos Hadamard de Muse Glimmer; el runtime evaluado es el fork de PrismML de llama.cpp en el commit `38ae4abd37dece6f67bb98e1a7fca0bf1778461d`, con los parches `muse-glimmer-hadamard.patch` y, opcionalmente en V100, `volta-fwht-mmvq.patch`. No se probó llama.cpp de serie.
- Latencia y throughput: no disponibles; la evaluación se hizo con prefijos de 512 tokens y stride 4 en V100, sin cifras de tokens por segundo publicadas.
- El tamaño del archivo no incluye memoria de runtime ni KV-cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-Ternary-GGUF (esta ficha) | 27,85 mil millones (trits en 416 proyecciones) | No disponible | KL 0,1914 / top-1 85,45 % / ppl 5,2570 en validación mixta | Apache 2.0 | GGUF, requiere fork de llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | 27,85 mil millones | No disponible | Referencia de precisión completa | Apache 2.0 | Pesos completos del modelo original |
| Muse-Glimmer-1.5-30B-GGUF (bartowski, IQ2_M) | 27,85 mil millones | No disponible | No disponible | Apache 2.0 | GGUF, base del contenedor usada aquí |

No se dispone de datos de benchmarks de terceros para comparar con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: el autor no es Meta ni el equipo del modelo base; los pesos derivan de Meta Superintelligence Labs y aplican la Apache 2.0 más el USAGE_POLICY.md del modelo original, que debe revisarse antes de uso comercial.
- La evaluación mide fidelidad de siguiente token, no rendimiento end-to-end en código, matemáticas o uso de herramientas.
- La perplejidad en WikiText-103 (13,4272) y en el holdout de Wikipedia (10,3515) es notablemente peor que en la validación mixta (5,2570): la cuantización ternaria degrada más la prosa que los dominios de chat y código.
- Requiere un fork específico de llama.cpp con parches; llama.cpp estándar no se probó con esta exportación.
- No hay datos de idiomas soportados; la destilación se apoyó en inglés y mezclas mayoritariamente anglosajonas, así que el rendimiento en castellano no está verificado.
- No incluye proyector de visión ni modelo borrador especulativo.
- Riesgo de alucinación heredado del modelo base y agravado por la cuantización en tareas de conocimiento factual; conviene validar salidas en producción.
- No se publican sesgos conocidos del modelo base ni del proceso de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Muse-Glimmer-1.5-30B-Ternary-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Contenedor GGUF de bartowski: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Fork de llama.cpp de PrismML, commit evaluado: https://github.com/PrismML-Eng/llama.cpp/commit/38ae4abd37dece6f67bb98e1a7fca0bf1778461d
- Repositorio de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset GitHub Code Clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset English C4: https://huggingface.co/datasets/allenai/c4
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
