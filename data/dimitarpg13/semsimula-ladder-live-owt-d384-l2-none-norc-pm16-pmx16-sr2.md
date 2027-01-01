# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13`, dentro de la serie de estudios jerárquicos (ladder study) denominada Semantic Simulation Generación 3. No es un transformer: carece de bloque de atención y formula la generación de texto como la evolución de un sistema físico con un potencial escalar y dinámica lagrangiana de segundo orden, integrada numéricamente con un esquema BAOAB (variante de dinámica molecular) y un potencial gaussiano anisotrópico con 16 pozos en modo Poisson (PMX-K16).

El modelo tiene una dimensión de representación d=384 y 2 capas, con presupuesto de tokens emparejado: 532,5 millones de tokens de OpenWebText. Su objetivo principal no es la producción, sino la ablación de mecanismos: comparar si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si una variante de primer orden entrenada de forma idéntica obtiene resultados equivalentes.

El resultado declarado es una perplejidad de validación de 54,24 en bloques de 512 tokens, ligeramente peor (−0,9 %) que su gemelo de primer orden (53,73). Es relevante ahora porque forma parte de un conjunto de experimentos pre-registrados y emparejados que exploran alternativas no-transformer a los modelos de lenguaje, con seguimiento a 2,13 mil millones de tokens donde el orden de la comparación se invierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar, dinamica lagrangiana de segundo orden, integrador BAOAB y 16 pozos en modo Poisson (PMX-K16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,3 GB); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como un "conservative language model" de segundo orden: en lugar de autoatención y capas feed-forward convencionales, la evolución del estado se rige por un potencial escalar V_θ y dinámica lagrangiana. Los pozos del potencial en modo Poisson (16 en esta variante, frente a 64 en la variante PMX original) y los modos rígidos de V_θ se integran exactamente como un muelle amortiguado, y la velocidad se propaga de capa a capa. La integración temporal usa el esquema BAOAB, habitual en dinámica molecular. Las etiquetas del repositorio mencionan además geometría riemanniana, geodésicas riemannianas, métrica de Jacobi, espacio de Fock y registros de modo Poisson, y describen el diseño como totalmente conservativo ("fully-conservative").

El entrenamiento se realizó sobre OpenWebText con un presupuesto de 532,5 millones de tokens, emparejado con el resto de modelos del estudio, con gradientes "en vivo" (live-gradients) y sin bucle de RLHF ni DPO declarado. El estudio es pre-registrado y de tipo ladder, con ablaciones de mecanismo: cada par entrena un modelo de segundo orden y su gemelo de primer orden (FO-b) con todo lo demás idéntico. El autor reporta que 16 pozos rinden como 64 (54,24 frente a 54,63 de perplejidad) y que, con cuatro veces más tokens (2,13 mil millones), el orden se invierte y el modelo de segundo orden queda 5,5 % por delante de su gemelo (43,34 frente a 45,73).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación orientado a ablaciones de mecanismo, no a uso general.
- Evaluado en perplejidad de validación sobre OpenWebText en bloques de 512 tokens.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- Sin visión, audio ni modo de razonamiento extendido declarados.
- Capacidad especial: integración de dinámica de segundo orden con propagación de velocidad entre capas y pozos de modo Poisson.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado frente a su gemelo de primer orden (FO-b-PMX-K16) para aislar el efecto del orden de la dinámica con el mismo presupuesto de tokens.
- Reproducción de estudios pre-registrados: forma parte de una colección con pares emparejados, útil para replicar la tabla de resultados y verificar la robustez de la conclusión a distintos tamaños de corpus.
- Ablación del número de pozos: comparar PMX-K16 (16 pozos) con la variante de 64 pozos y con la de 2 pozos (PM2-PMX16) para estudiar el efecto de la capacidad del potencial.
- Experimentos de dinámica molecular aplicada al lenguaje: el uso de BAOAB y potenciales gaussianos anisotrópicos lo hace adecuado como banco de pruebas de integradores y formulaciones lagrangianas.
- Estudio de escalado de tokens: el autor publica una variante entrenada con 2,13 mil millones de tokens (PMX-K16-2B) para analizar cómo cambia el veredicto primer orden frente a segundo orden con más datos.
- Formación y docencia: el repositorio es pequeño (0,3 GB) y la configuración es explícita, por lo que puede usarse como ejemplo didáctico de modelo de lenguaje fuera de la familia transformer.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad, bloque 512, estabilizada (media de las ultimas tres evaluaciones de 500 pasos) | 54,24 |

Comparativa declarada por el autor dentro del mismo estudio (perplejidad de validación, 532,5M tokens de OpenWebText salvo indicación):

| Variante | Segundo orden | Primer orden | Diferencia del primero frente al segundo |
|---|---:|---:|---:|
| OpenWebText, sin pozos (SR2) | 58,32 | 61,16 | +4,9 % |
| OpenWebText, 64 pozos (PMX) | 54,63 | 54,02 | −1,1 % |
| OpenWebText, 16 pozos (PMX-K16, este modelo) | 54,24 | 53,73 | −0,9 % |
| OpenWebText, 2 pozos (PM2-PMX16) | 54,71 | 53,81 | −1,6 % |
| TinyStories, 315M tokens (primer orden FO-a) | 5,16 | 5,13 | −0,6 % |
| TinyStories, 315M tokens, 2 pozos | 4,99 | 4,96 | −0,5 % |
| Python code, 315M tokens, 2 pozos | 5,71 | no disponible | no disponible |

El autor indica que la diferencia entre pares se mide emparejada con una precisión de aproximadamente 0,1 %. Con 2,13 mil millones de tokens, el modelo equivalente de segundo orden (PMX-K16-2B) alcanza 43,34 frente a 45,73 de su gemelo de primer orden (5,5 % de ventaja para el segundo orden). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 0,3 GB, pero el número de parámetros no se declara.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio sugiere que sí, pero no se especifica el formato de pesos ni el requisito de memoria en ejecución.
- Opciones de despliegue: PyTorch como librería declarada; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El integrador BAOAB y la dinámica lagrangiana implican una implementación personalizada.
- Latencia y throughput: no disponibles; al requerir integración numérica por pasos, no se pueden extrapolar de modelos transformer de tamaño similar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad OpenWebText | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| semsimula PMX-K16 (este modelo) | no disponible | no disponible (evaluado a 512) | 54,24 | CC-BY-4.0 | Hugging Face, 899 descargas |
| semsimula PMX (64 pozos) | no disponible | no disponible (evaluado a 512) | 54,63 | CC-BY-4.0 | Hugging Face |
| semsimula PM2-PMX16 (2 pozos) | no disponible | no disponible (evaluado a 512) | 54,71 | CC-BY-4.0 | Hugging Face |
| semsimula SR2 (sin pozos) | no disponible | no disponible (evaluado a 512) | 58,32 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 (gemelo de primer orden) | no disponible | no disponible (evaluado a 512) | 53,73 | CC-BY-4.0 | Hugging Face |
| PMX-K16-2B (2,13B tokens) | no disponible | no disponible | 43,34 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación con fines de ablación; no está pensado para aplicaciones en producción.
- Solo soporta inglés.
- Ventana de contexto no declarada; las evaluaciones se realizaron en bloques de 512 tokens.
- Riesgo de alucinación: no evaluado; no hay métricas de fidelidad ni de generación de código o matemáticas.
- Sesgos: no se documentan análisis de sesgo; el corpus de entrenamiento es OpenWebText.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un modelo de investigación no se garantiza su idoneidad.
- El resultado de perplejidad está marcado como `verified: false` en el `model-index`.
- El veredicto del estudio (segundo orden frente a primero) cambia según el presupuesto de tokens: esta variante pierde 0,9 % a 532,5M tokens pero gana 5,5 % a 2,13B tokens; el autor indica que la causa de esa inversión no está establecida.
- No hay datos de parámetros, cuantización ni formato de pesos estándar, lo que dificulta la integración con herramientas habituales de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de primer orden (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante de 2,13B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- Gemelo de primer orden de 2,13B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob-2b
- Variante PMX con 64 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante PM2 con 2 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Coleccion primero frente a segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3 (CFC, BAOAB, gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
