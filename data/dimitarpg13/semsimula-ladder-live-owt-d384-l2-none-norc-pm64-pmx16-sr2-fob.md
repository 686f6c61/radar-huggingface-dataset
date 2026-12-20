# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula, un proyecto de "simulación semántica" que propone modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la arquitectura transformer. El modelo emplea un potencial de Poisson anisotrópico con 64 pozos de memoria (`pm64`) y se entrena como un flujo de gradiente de primer orden verdadero (FO-b), sin dinámica de segundo orden ni inercia.

La relevancia del modelo es experimental: forma parte de un estudio pre-registrado de ablación que compara pares de modelos entrenados con dinámica de primer y segundo orden bajo presupuestos de tokens idénticos (532,48 millones de tokens de OpenWebText). El resultado principal es que, con los pozos de memoria activados, la dinámica de primer orden iguala a la de segundo orden (perplejidad 54,02 frente a 54,63, una diferencia del −1,1 %), lo que sugiere que los pozos actúan como memoria de primer orden. Se trata de un modelo de 384 dimensiones de estado oculto y 2 capas, sin atención, con inferencia de memoria constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free); núcleo conservativo con potencial de Poisson anisotrópico y 64 pozos de memoria de modo Poisson; dinámica de primer orden (flujo de gradiente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "modelo de lenguaje conservativo" (conservative-language-model) basado en un potencial escalar y mecánica lagrangiana, con integración mediante BAOAB y formulación en espacio de Fock con registros de modo Poisson (parFLM). La variante `fob` indica que el entrenamiento se realizó como un flujo de gradiente de primer orden verdadero: los pozos y los modos rígidos se relajan de forma exacta, sin ninguna variable de velocidad. La configuración `d384-l2` corresponde a 384 dimensiones de estado oculto y 2 capas; `pm64` indica 64 pozos de memoria de modo Poisson y `pmx16` hace referencia al parámetro de mezcla de pozos. El modelo es explícitamente no transformer y sin atención, con inferencia de memoria constante.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto y calendario que el resto de la escalera Gen 3. El estudio está pre-registrado (documento `First_vs_Second_Order_Series.md`, sección 7) y compara pares de modelos de primer y segundo orden con todo lo demás idéntico. La perplejidad de validación asentada es 54,02 (media de las tres últimas evaluaciones: 53,95, 54,16 y 53,96), con un mejor valor de 52,18 en el paso 31.000. No se menciona en la información disponible el uso de RLHF, DPO ni datos de instrucción.

## Capacidades

- Generación de texto autoregresiva en inglés, entrenada sobre OpenWebText.
- Modelado de lenguaje de perplejidad competitiva dentro de su familia experimental (54,02 en validación a bloque 512).
- Inferencia con memoria constante gracias a la ausencia de atención y a la formulación de espacio de Fock.
- Capacidad de memoria a través de pozos de modo Poisson (64 pozos en esta variante), que actúan como memoria de primer orden según la hipótesis del estudio.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden (inercia, velocidad) aporta ventajas frente a un flujo de gradiente de primer orden cuando existen pozos de memoria. Se usaría reproduciendo el par FO-b-PMX / PMX con el mismo presupuesto de tokens.
- Estudio de mecanismos de memoria en modelos conservativos: los 64 pozos de modo Poisson permiten analizar cómo se almacena información sin atención, comparando con las variantes de 2 y 16 pozos (`pm2`, `pm16`) de la misma escalera.
- Evaluación de perplejidad en OpenWebText: el modelo se puede evaluar con el protocolo del autor (bloque de 512 tokens, media de las tres últimas evaluaciones) para replicar el resultado de 54,02 y verificar la hipótesis de sustitución de memoria.
- Experimentos de ablación pre-registrada: el modelo forma parte de un conjunto diseñado para contrastar predicciones registradas de antemano (FBX1 y FBX2), por lo que es adecuado para estudios de reproducibilidad y ciencia abierta.
- Despliegue en entornos con memoria limitada: al ser un modelo sin atención y de memoria constante en inferencia, es candidato para prototipos de generación de texto en dispositivos con recursos restringidos, aunque su calidad está lejos de modelos de producción.
- Docencia y divulgación sobre modelos basados en energía y mecánica lagrangiana: el modelo ilustra de forma concreta un LM conservativo entrenado con gradientes vivos, útil para explicar alternativas a la atención.

## Benchmarks y rendimiento

| Modelo | Corpus, tokens | Orden | Perplejidad validación (bloque 512) | Diferencia frente a segundo orden |
|---|---|---|---|---|
| **FO-b-PMX (este modelo)** | OpenWebText, 532,5M | Primero, con 64 pozos | **54,02** | **−1,1 %** |
| PMX (segundo orden) | OpenWebText, 532,5M | Segundo, con 64 pozos | 54,63 | referencia |
| FO-b-OWT | OpenWebText, 532,5M | Primero, sin pozos | 61,16 | +4,9 % |
| SR2 (segundo orden, sin pozos) | OpenWebText, 532,5M | Segundo, sin pozos | 58,32 | referencia |
| FO-b-PMX-K16 | OpenWebText, 532,5M | Primero, 16 pozos | 53,73 | −0,9 % |
| PMX-K16 | OpenWebText, 532,5M | Segundo, 16 pozos | 54,24 | referencia |
| FO-b-PM2-PMX16 | OpenWebText, 532,5M | Primero, 2 pozos | 53,81 | −1,6 % |
| PM2-PMX16 | OpenWebText, 532,5M | Segundo, 2 pozos | 54,71 | referencia |

Datos declarados por el autor del modelo en el `model-index` de la model card (perplejidad 54,02 en el split de validación de OpenWebText, no verificada). El mejor valor registrado durante el entrenamiento fue 52,18 en el paso 31.000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que los pesos en precisión estándar caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponibles. Por tamaño (0,3 GB de repo), cualquier GPU consumer (por ejemplo, RTX 3060 o superior) debería ser suficiente; no se especifican requisitos de A100, H100 ni similares.
- Cabe en GPU consumer: sí, por el tamaño del repositorio; no se detallan modelos concretos.
- Opciones de despliegue: el modelo usa la librería `pytorch` y no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no transformer y sin atención, es probable que no sea compatible con los runners estándar, aunque esto no se confirma en la información disponible.
- Latencia y throughput: no disponibles; la model card destaca inferencia de memoria constante como propiedad arquitectónica, sin cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad OWT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FO-b-PMX (este modelo) | Conservativa, primer orden, 64 pozos | no disponible | no disponible | 54,02 | CC-BY-4.0 | Hugging Face |
| PMX | Conservativa, segundo orden, 64 pozos | no disponible | no disponible | 54,63 | CC-BY-4.0 | Hugging Face |
| FO-b-OWT | Conservativa, primer orden, sin pozos | no disponible | no disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| SR2 | Conservativa, segundo orden, sin pozos | no disponible | no disponible | 58,32 | CC-BY-4.0 | Hugging Face |

La comparativa se limita a los pares de la misma escalera Gen 3 del autor, ya que no se dispone de datos de modelos externos comparables en la información proporcionada. No disponible para alternativas de otras familias.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está destinado a producción ni a uso comercial sin evaluación adicional, aunque la licencia CC-BY-4.0 permite uso comercial con atribución.
- Entrenado solo en inglés y sobre OpenWebText; no hay datos de rendimiento multilingüe.
- Perplejidad de validación de 54,02, muy por encima de modelos transformer de tamaño comparable; la calidad de generación no está evaluada con benchmarks estándar.
- Riesgo de alucinación no cuantificado; al no haber pasado por RLHF ni ajuste de instrucciones, no se espera un comportamiento fiable como asistente.
- El resultado de −1,1 % frente a su gemelo de segundo orden se describe como un empate dentro de la dispersión plausible entre semillas; las predicciones pre-registradas FBX1 y FBX2 se marcaron como falladas (MISS).
- La hipótesis de sustitución de memoria (los pozos reemplazan la ventaja de la dinámica de segundo orden) es una lectura propuesta por el autor, no un hecho establecido.
- No se especifican parámetros totales, longitud de contexto máxima, esquemas de cuantización ni compatibilidad con herramientas de despliegue estándar.
- El modelo tiene 0 "likes" y 846 descargas en el momento de la consulta; la adopción es mínima y no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2-fob
- Gemelo de segundo orden (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Documento pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
