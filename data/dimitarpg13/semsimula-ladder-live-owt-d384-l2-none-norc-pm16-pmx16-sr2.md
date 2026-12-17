# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la serie "Semantic Simulation" (generación 3) y, dentro de ella, al estudio escalonado (ladder) sobre OpenWebText. Se trata de un modelo de lenguaje "conservador" (fully-conservative, energy-based, physics-informed) que sustituye la atención por un potencial escalar y dinámicas lagrangianas integradas con el integrador BAOAB, con 16 pozos de modo Poisson (PMX-K16) en lugar de 64. La nomenclatura del identificador indica dimensión d=384, 2 capas (l2), sin normalización de capas residual (norc), y configuración de pozos pm16/pmx16.

Su relevancia es metodológica: forma parte de un experimento preregistrado que compara, emparejando presupuesto de tokens y lotes de entrenamiento, si el núcleo conservador necesita dinámica de segundo orden (velocidad e inercia) o si un gemelo de primer orden entrenado igual rinde mejor. En este caso, el gemelo de primer orden (`FO-b-PMX-K16`) obtiene 53,73 de perplejidad frente a 54,24 del modelo de segundo orden, una diferencia de −0,9 % medida de forma emparejada. El modelo se entrenó exactamente con 532 480 000 tokens (32 500 pasos × 32 × 512) sobre OpenWebText y declara una perplejidad de validación asentada de 54,24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo de lenguaje conservador basado en potencial escalar y mecánica lagrangiana (segundo orden, integrador BAOAB, pozos de modo Poisson PMX-K16) |
| Parametros totales | no disponible (el identificador indica d=384 y 2 capas; el tamaño del repo es de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (librería pytorch; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es una instancia de la familia "Semantic Simulation" (Gen 3), un enfoque no transformer y sin atención en el que el núcleo conservador se formula como un sistema físico: un potencial escalar V_θ con pozos de modo Poisson, dinámica de segundo orden (posición y velocidad) propagada capa a capa, integración exacta de los modos rígidos como un muelle amortiguado e integrador BAOAB. La configuración concreta de esta ficha usa 16 pozos de modo Poisson (PMX-K16) en lugar de los 64 de la variante PMX de referencia; según la model card, 16 pozos alcanzan la misma perplejidad que 64. El identificador indica d=384, 2 capas, sin "norc" y con "live gradients".

El entrenamiento es un experimento preregistrado de comparación primero-vs-segundo orden: se entrenan pares de modelos con todo idéntico salvo el orden de la dinámica, con presupuesto de tokens emparejado y las mismas semillas y lotes (la correlación entre cambios de evaluación paso a paso es de 0,999). Este modelo se entrenó sobre OpenWebText durante 532 480 000 tokens (32 500 pasos × 32 × 512), desde el paso 0 con semilla 0. No se especifican en la información disponible detalles sobre RLHF, DPO ni composición del dataset más allá de OpenWebText.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), evaluada mediante perplejidad sobre tokens de validación de OpenWebText.
- Modelo de investigación orientado a ablación de mecanismos y estudios escalonados (ladder study), no a despliegue de producto.
- Inferencia con memoria constante por construcción (attention-free, sin matriz de atención).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo "thinking".
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como punto de datos en un estudio preregistrado sobre si la dinámica de segundo orden aporta ventajas frente a la de primer orden con el mismo presupuesto de entrenamiento.
- Ablación de mecanismos (mechanism ablation): comparar la variante de 16 pozos Poisson con las de 64 y 2 pozos permite aislar el efecto del número de pozos sobre la perplejidad.
- Reproducción de experimentos de física informada en modelos de lenguaje: el código y la configuración permiten replicar el entrenamiento con el integrador BAOAB y el potencial anisotrópico gaussiano.
- Estudio de eficiencia de memoria en inferencia: al ser attention-free, puede emplearse para medir costes de memoria constante frente a transformers de tamaño comparable en contextos largos.
- Docencia y divulgación técnica: ilustra cómo formular un modelo de lenguaje como sistema lagrangiano conservador con geometría riemanniana y métrica de Jacobi.
- Evaluación comparativa de perplejidad bajo condiciones controladas: útil como referencia para validar metodologías de comparación emparejada (mismos lotes, misma semilla) en estudios de arquitectura.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada; media de las tres últimas evaluaciones de 500 pasos) | 54,24 |

Datos adicionales de la model card para este modelo: mejor perplejidad de 52,28 en el paso 31 000; las tres últimas evaluaciones fueron 54,17, 54,37 y 54,17. Comparación emparejada con su gemelo de primer orden `FO-b-PMX-K16`: 53,73 frente a 54,24 (−0,9 % a favor del primero, con precisión de medida de aproximadamente 0,1 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, aunque no se detalla el número de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,3 GB), pero no se confirma en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch, por lo que el despliegue requeriría código propio del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Orden | Pozos Poisson | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (PMX-K16) | Segundo | 16 | 54,24 | cc-by-4.0 | Hugging Face |
| FO-b-PMX-K16 (gemelo) | Primero | 16 | 53,73 | cc-by-4.0 | Hugging Face |
| PMX (64 pozos) | Segundo | 64 | 54,63 | cc-by-4.0 | Hugging Face |
| FO-b-PMX (64 pozos) | Primero | 64 | 54,02 | cc-by-4.0 | Hugging Face |
| PM2-PMX16 (2 pozos) | Segundo | 2 | 54,71 | cc-by-4.0 | Hugging Face |
| FO-b-PM2-PMX16 (2 pozos) | Primero | 2 | 53,81 | cc-by-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de propósito general en la información proporcionada; las alternativas listadas son variantes de la misma familia experimental.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final; la model card lo enmarca en un estudio de ablación preregistrado.
- Solo inglés: no se declara soporte multilingüe.
- Perplejidad elevada (54,24 en OpenWebText) en comparación con modelos de lenguaje modernos de escala similar; la calidad de generación no está evaluada con benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).
- No se documentan mitigaciones de sesgos, seguridad ni alucinación; al entrenarse sobre OpenWebText, hereda los sesgos y ruido del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni soporte asociados.
- El resultado del estudio es negativo para esta variante: su gemelo de primer orden rinde mejor (−0,9 %), por lo que no se recomienda como opción preferente ni siquiera dentro de la familia.
- No se especifican longitudes de contexto máximas ni procedimientos de cuantización; el despliegue requiere código propio.
- Los resultados de benchmarks están marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de primer orden (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante PMX de 64 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección primero vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (ladder OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper y notas: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
