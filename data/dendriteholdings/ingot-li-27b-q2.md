# dendriteholdings/Ingot-LI-27B-Q2

## Resumen

Ingot-LI-27B-Q2 es un modelo de lenguaje de 26.900 millones de parámetros publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se le aproxima. El modelo parte de Prism ML Ternary Bonsai 2 27B y aplica un refinamiento de los pesos no ternarios por parte del minero, manteniendo los códigos ternarios originales, con el objetivo de acercar la distribución de salida a la del profesor Qwen3.8-27B.

La relevancia del modelo no reside en su rendimiento absoluto, sino en su naturaleza: es un ejercicio de destilación y cuantización extrema (1,75 y 2,125 bits por peso) evaluado por divergencia KL contra el profesor en BF16. La submission ganadora obtuvo un KL de 0,07579 frente al 0,07703 del rey anterior en la misma evaluación, una mejora marginal pero suficiente para el trono de la subred.

El modelo se distribuye exclusivamente en formato GGUF y requiere un fork específico de llama.cpp (DendriteLabs) que implementa la rotación de Hadamard y la actualización de estado de atención lineal propias de esta familia. No funciona con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y rotación de Hadamard (familia Ternary Bonsai 2); detalles completos no disponibles |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 a 1,75 bits por peso y PQ2_0 a 2,125 bits por peso (mismos pesos ternarios en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); MLX mencionado en la model card pero truncado |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-gguf |
| Tamano del repo | 13,2 GB |
| Tamano de ficheros | 5,95 GB (PTQ1_0) y 7,21 GB (PQ2_0) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Ternary Bonsai 2 27B de Prism ML, un transformer con atención lineal y rotación de Hadamard aplicada en el pipeline de cuantización. Los pesos se almacenan en formato ternario: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que cada peso decodifica a un valor discreto. El fichero PTQ1_0 es un reempaquetado sin pérdida del fichero PQ2_0 del minero en el formato de Prism, y el mismo reempaquetado aplicado al fichero original de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

El entrenamiento del minero consistió en reajustar los pesos no ternarios (aquellos que no forman parte de los códigos ternarios) para minimizar la divergencia KL entre la distribución del siguiente token del modelo y la del profesor Qwen3.8-27B en BF16. La evaluación se realiza por token de respuesta, promediando sobre los dominios ponderados por su presencia en las muestras. No se dispone de información sobre el volumen de datos de ajuste, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada de la familia Bonsai 2.
- Razonamiento y respuesta multi-turno, con soporte de plantilla Jinja (`--jinja`) en llama-server.
- Generación de código y matemáticas: capacidad esperable por herencia del profesor Qwen3.8-27B, aunque no se documenta explícitamente.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado.
- Visión: no integrada en el fichero de texto; puede añadirse el proyector multimodal de Ternary Bonsai 2 (`Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `BF16`), aunque fue entrenado para genesis y la calidad de imagen no está probada.
- Decodificación especulativa mediante el drafter DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2`), que acelera la generación aproximadamente 1,8x en greedy y 1,3-1,4x con sampling.

## Casos de uso

- Investigación en cuantización extrema: el modelo sirve como referencia para estudiar hasta qué punto una representación ternaria (1,75-2,125 bpw) preserva la distribución del profesor, con una métrica KL reproducible contra Qwen3.8-27B.
- Evaluación de subredes Bittensor: útil para replicar el pipeline de validación de Ingot, comparando submissions por KL y verificando la equivalencia byte a byte de los reempaquetados PTQ1_0.
- Despliegue en hardware con VRAM limitada: con 5,95 GB en PTQ1_0 cabe en GPUs de consumo de 8 GB o más, permitiendo servir un modelo de 27B en entornos donde un BF16 equivalente no cabría.
- Chat conversacional de un solo flujo en estaciones de trabajo: con el drafter DFlash 2 y el fork de Dendrite se obtienen velocidades de decodificación razonables (137-145 tok/s en RTX PRO 6000 Blackwell) para asistentes interactivos.
- Inferencia en Mac Studio: con el parche Metal del fork de Dendrite se alcanzan 56,4 tok/s en decodificación sobre M3 Ultra, adecuado para prototipado local en equipos Apple de gama alta.
- Base para ajuste fino posterior: al ser un modelo pequeño en disco y con licencia no especificada, puede servir de punto de partida para experimentos de destilación, siempre que se aclare la licencia antes de uso comercial.
- Reproducción de benchmarks de velocidad: los tamaños y el layout de todos los reyes q2 de Ingot son idénticos, por lo que los números de `llama-bench` publicados son reproducibles y útiles para comparar forks de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica de calidad es la divergencia KL contra el profesor:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), submission ganadora | 0,07579 |
| KL(profesor ‖ modelo), rey anterior | 0,07703 |

Rendimiento de velocidad medido con `llama-bench` (batch 1, `-ngl 99 -fa 1`):

| GPU | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| RTX PRO 6000 Blackwell (96 GB) | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell (96 GB) | PTQ1_0 | 145 | 3.865 |

| Build (Mac Studio M3 Ultra, 80-core GPU, 512 GB) | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| PrismML llama.cpp fork, stock | PQ2_0 | 44,5 | 432 |
| PrismML llama.cpp fork, stock | PTQ1_0 | 43,1 | 368 |
| Dendrite fork, parche Metal | PQ2_0 | 56,4 | 432 |
| Dendrite fork, parche Metal | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para PTQ1_0 y 7,2 GB para PQ2_0, más overhead de contexto y KV cache (no cuantificado en la información disponible).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) medida a 137-145 tok/s; RTX 5090 reportada por PrismML a 142 tok/s con PQ2_0.
- Cabe en GPU de consumo: sí, con 8 GB o más de VRAM para PTQ1_0; PQ2_0 requiere algo más de margen.
- Despliegue: exclusivamente mediante el fork de llama.cpp de DendriteLabs en el commit `40e2018`; llama.cpp estándar no ejecuta el modelo. El drafter DFlash 2 añade unos 6 GB de VRAM y requiere `--spec-type draft-dflash --spec-draft-n-max 5`.
- Latencia y throughput: ver tabla de benchmarks; en Mac el parche Metal del fork mejora la decodificación entre un 22 % y un 27 % respecto al fork stock.
- Apple Silicon: Mac Studio M3 Ultra con 512 GB ejecuta ambos ficheros vía Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LI-27B-Q2 | 26,9B | no disponible | Ternaria 1,75-2,125 bpw | no disponible | GGUF, fork Dendrite |
| prism-ml/Ternary-Bonsai-2-27B | 27B (aproximado) | no disponible | Ternaria PQ2_0/PTQ1_0 | no disponible | GGUF, fork PrismML |
| Qwen3.8-27B (profesor) | 27B (aproximado) | no disponible | BF16 | no disponible | no disponible en la informacion |

La comparación con alternativas de la misma categoría (modelos ternarios de ~27B) se limita a Bonsai 2, del que este modelo deriva, y al profesor Qwen3.8-27B, que actúa como referencia de calidad. No se dispone de datos de benchmarks comparativos adicionales.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin aclaración previa por parte del autor o del modelo base.
- Idiomas soportados no documentados: el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Riesgo de alucinación inherente a un modelo destilado por KL sobre distribución de siguiente token, sin datos de alineación posteriores.
- Sesgos desconocidos: no se documenta composición del dataset de ajuste ni evaluación de sesgos.
- Dependencia de un fork no estándar de llama.cpp en un commit concreto: la reproducibilidad a largo plazo depende de que ese fork y commit sigan disponibles.
- La integración de visión usa un proyector entrenado para genesis, no para estos pesos, y la calidad de imagen no está probada; Ingot solo evalúa el modelo de texto.
- El modelo ganó por un margen muy estrecho de KL (0,07579 frente a 0,07703): la ventaja sobre el rey anterior es marginal y puede no ser robusta fuera del conjunto de evaluación de Ingot.
- El reempaquetado PTQ1_0 decodifica más rápido en GPU pero más lento en Mac que PQ2_0; la elección de fichero depende del hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LI-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Modelo genesis de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
