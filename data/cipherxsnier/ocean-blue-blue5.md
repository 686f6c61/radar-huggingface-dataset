# cipherxsnier/ocean-blue-blue5

## Resumen

Ocean Blue: Blue-5 es un modelo de lenguaje de 7.615.616.512 parámetros (7,6 B) especializado en generación de código, desarrollado por el usuario cipherxsnier dentro del proyecto Ocean Blue. Se trata de un ajuste fino (fine-tuning) de la línea Qwen2.5-7B-Instruct, cuyo linaje directo es Blue-1 → Blue-2 → Blue-3 → Blue-4 → Blue-5, y se distribuye como un adaptador LoRA fusionado con la base, en formato safetensors y bajo licencia Apache-2.0. El modelo se entrena mediante un bucle de destilación (distillation) desde un profesor abierto, Qwen2.5-Coder-32B-Instruct, conservando únicamente las respuestas que superan una verificación automática de código, más una fase de autodestilación sobre los problemas que el profesor falla.

La propuesta diferencial del proyecto es el denominado bucle RSI (recursive self-improvement): el modelo se promociona a "campeón" solo si supera una puerta de evaluación congelada (gate8) frente al modelo anterior, usando un test de signos pareado sobre siete conjuntos de tareas fijos. Blue-5 se convirtió en campeón el 23 de noviembre de 2026 al superar a Blue-4 con un margen de 103 tareas resueltas frente a 1, y ha mantenido el título frente a tres retadores (Blue-6, Blue-7 y Blue-8). Es relevante ahora porque demuestra un ciclo de mejora iterativa verificable por código sobre una base de 7 B, con resultados que en algunos conjuntos superan a su profesor de 32 B.

El modelo está pensado para tareas de generación y razonamiento sobre código, con soporte conversacional multi-turno y capacidades de protocolo de herramientas (tool calling), aunque con debilidades claras en tareas de lectura de código (predecir la salida de un programa). No se dispone de información sobre la longitud de contexto efectiva ni sobre los idiomas soportados más allá de lo que hereda de la base Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (heredados de Qwen2.5, sin confirmación en la model card) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento parcialmente generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License |
| Formato de pesos | safetensors (transformers) |
| Modelo base | cipherxsnier/ocean-blue-blue4 (a su vez linaje Qwen2.5-7B-Instruct) |
| Tamano del repo | 15,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Descargas | 715 |
| Fecha de creacion | 2026-11-23 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura es la de un transformer decoder-only estándar de la familia Qwen2.5, con 7,6 B de parámetros y sin componentes MoE ni mecanismos de atención lineal o híbridos documentados. El modelo no se entrena desde cero: es el quinto eslabón de una cadena de ajustes finos sobre Qwen2.5-7B-Instruct, donde cada generación parte del modelo anterior. El entrenamiento combina dos fases: destilación desde un profesor abierto (Qwen2.5-Coder-32B-Instruct) con filtrado por verificación automática de código, de modo que solo se conservan las respuestas que pasan las pruebas; y autodestilación sobre los problemas en los que el profesor falla, lo que permite al alumno de 7 B cubrir huecos que el profesor de 32 B no resuelve.

El proceso de selección es la innovación metodológica central: la puerta gate8 agrupa siete conjuntos congelados de evaluación, exige un margen de test de signos pareado de al menos 3 con p ≤ 0,10 y rechaza cualquier modelo que empeore más allá de una tolerancia en cualquier conjunto individual. Blue-5 superó esta puerta frente a Blue-4 con 104 tareas resueltas que el anterior fallaba frente a 1 en sentido contrario (margen 103, p = 0,0). No se documentan datos sobre número de tokens de entrenamiento, composición exacta del dataset, ni uso de RLHF o DPO; la model card indica que el profesor Claude Opus actuó como coach del proceso (post-mortems y decisiones de política) pero nunca generó ejemplos de entrenamiento, y que el código propietario usado en generaciones posteriores se somete a un proceso de scrubbing de secretos antes del entrenamiento.

## Capacidades

- Generación de código en tareas de escritura (write): el modelo resuelve tareas de implementación de funciones con una tasa de acierto del 100 % en los conjuntos Code Bench v1 y v2 (100 tareas de escritura cada uno).
- Razonamiento sobre código y verificación: capacidad de producir soluciones que pasan pruebas automáticas, con HumanEval del 81,1 % y MBPP del 62,8 %.
- Generación de texto conversacional multi-turno, heredada de la base Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling: la model card reporta un resultado del 28,1 % (27/96) en el conjunto "Senses tool protocol", lo que indica capacidad presente pero limitada.
- Razonamiento científico básico: 64,0 % en un conjunto de 100 preguntas de elementos, fórmulas, estequiometría, cuántica y física.
- Capacidades de "lectura" de código (predecir la salida de un programa): presentes pero muy débiles, con tasas del 1-4 % en los conjuntos Code Bench.
- Capacidades multilingües: no documentadas en la model card; se asumen las de la base Qwen2.5 sin confirmación.
- No se documentan capacidades de visión, audio, ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Generación de código en producción: el modelo está optimizado para tareas de escritura de código con verificación automática, lo que lo hace adecuado para pipelines de generación de funciones y tests donde cada salida se valida con ejecución real antes de integrarse.
- Asistente de programación en IDE: con 7,6 B de parámetros y formato safetensors compatible con transformers, puede desplegarse como servicio de autocompletado o generación de parches en un editor, con latencia manejable en una GPU de gama alta de consumo.
- Destilación y mejora iterativa de modelos: el propio proyecto demuestra el uso del modelo como alumno en un bucle RSI; un equipo puede replicar el esquema usando Blue-5 como base y un profesor mayor para generar datos filtrados por pruebas.
- Evaluación automática de código generado: sus capacidades de escritura (100 % en tareas write de Code Bench) permiten usarlo como generador de soluciones candidatas que luego se filtran por ejecución, dentro de un sistema de verificación.
- Razonamiento científico y técnico acotado: con un 64 % en el conjunto de ciencias, puede emplearse para responder preguntas de física y química de nivel básico en herramientas educativas, siempre con revisión humana.
- Agentes con tool calling en flujos simples: aunque el 28,1 % en el protocolo de herramientas limita su fiabilidad, puede integrarse en agentes de un solo paso donde la llamada a herramienta se valide antes de ejecutarse.
- Experimentación e investigación en bucles de automejora: su historial documentado de promociones y rechazos (Blue-6, Blue-7, Blue-8) lo convierte en un caso de estudio reproducible para investigar selección de modelos por puertas de evaluación congeladas.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-25 con el arnés verificado del autor (graduación estándar de HumanEval = prompt + completion, imports conservados; Code Bench v2 es un conjunto nuevo de 200 tareas con sha `fee7058683c973be`). La columna del profesor corresponde al mismo arnés y misma fecha.

| Test | Blue-5 (este modelo) | Profesor Qwen2.5-Coder-32B |
|---|---|---|
| HumanEval (164) | 81,1 % (133/164) | 89,6 % (147/164) |
| MBPP test (500) | 62,8 % (314/500) | 78,0 % (390/500) |
| Code Bench v2 (200: 100 read, 100 write) | 50,5 % (write 100 %, read 1 %) | 45,5 % (write 91 %, read 0 %) |
| Code Bench v1 (200) | 52,0 % (write 100 %, read 4 %) | 45,5 % |
| Ocean Blue Bench v1 (300: ledger, trace, order, confab, update) | 54,7 % (164/300) | 38,3 % (115/300) |
| Science (100: elementos, fórmulas, estequiometría, cuántica, física) | 64,0 % | 86,0 % |
| Senses tool protocol (96) | 28,1 % (27/96) | no evaluado |

Blue-5 supera a su profesor de 32 B en Ocean Blue Bench v1 y en ambos conjuntos de código (el profesor no sigue el formato exacto de lectura), pero queda por detrás en HumanEval, MBPP y ciencia. Las tareas de lectura de código son la debilidad abierta de todo el linaje (1-4 %). La model card advierte que versiones anteriores mostraban un HumanEval del 68,9 % debido a un bug del evaluador que eliminaba las líneas de import del prompt; los números de la tabla sustituyen a aquellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un transformer de 7,6 B en fp16, se necesitan aproximadamente 15-16 GB de VRAM solo para pesos; en cuantizaciones de 8 bits o 4 bits el requisito baja, pero el autor no publica variantes cuantizadas ni cifras oficiales.
- GPU recomendadas: no documentadas por el autor. Por tamaño, un modelo de 7,6 B en fp16 encaja en A100 40 GB, H100 80 GB, L40S y RTX 6000 Ada; en consumer, una RTX 4090 (24 GB) puede alojarlo en fp16 con margen ajustado, y GPUs de 16 GB requerirían cuantización.
- ¿Cabe en consumer GPU?: sí, previsiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 16 GB con cuantización, aunque no hay confirmación oficial ni ficheros GGUF publicados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI más allá de los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ocean Blue: Blue-5 | 7,6 B | no disponible | 81,1 % | 62,8 % | Apache-2.0 | Hugging Face (715 descargas) |
| Qwen2.5-Coder-32B-Instruct (profesor) | 32 B | no disponible | 89,6 % | 78,0 % | Qwen License | Hugging Face |
| Qwen2.5-7B-Instruct (base del linaje) | 7,6 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparación directa con el profesor de 32 B es la más significativa: Blue-5 pierde en HumanEval (-8,5 puntos) y MBPP (-15,2 puntos), pero gana en Ocean Blue Bench v1 (+16,4 puntos) y en los conjuntos Code Bench (+5,0 y +6,5 puntos). No se dispone de datos de benchmarks del Qwen2.5-7B-Instruct base en la información proporcionada, por lo que no puede cuantificarse la mejora atribuible al ajuste fino de Ocean Blue.

## Limitaciones y advertencias

- Debilidad severa en tareas de lectura de código: tasas del 1-4 % en los conjuntos Code Bench, lo que lo inhabilita para predecir salidas de programas o razonar sobre ejecución sin ejecución real.
- Tool calling limitado: 28,1 % en el protocolo de herramientas, insuficiente para agentes autónomos fiables sin validación externa.
- Riesgo de alucinación: no se documentan tasas específicas, pero el conjunto Ocean Blue Bench v1 incluye una categoría "confab" y el modelo solo acierta el 54,7 % global en ese bench.
- Idiomas soportados no documentados: no hay confirmación de rendimiento multilingüe más allá de lo heredado de Qwen2.5.
- Longitud de contexto no documentada: no puede planificarse su uso en escenarios de contexto largo sin verificación previa.
- Restricciones de licencia: los pesos son Apache-2.0, pero parte de los datos de entrenamiento fueron generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License, lo que puede imponer condiciones adicionales al uso comercial de los datos derivados; el autor lo indica con la etiqueta "Built with Qwen".
- Ausencia de cuantizaciones publicadas: no hay GGUF ni variantes de 4/8 bits oficiales, lo que limita el despliegue en hardware modesto.
- Proyecto con muy baja adopción: 715 descargas y 0 likes en el momento de la consulta, sin revisión independiente de los benchmarks; los resultados proceden del arnés del propio autor.
- Historial de bugs en la evaluación: la model card reconoce un bug previo del evaluador que inflaba o desviaba resultados de HumanEval, lo que aconseja reproducir las métricas antes de confiar en ellas en producción.
- Enlaces promocionales en la model card (prueba de modelo y piloto de pago) que no constituyen validación técnica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue5
- Modelo base (Blue-4): https://huggingface.co/cipherxsnier/ocean-blue-blue4
- Prueba de modelo gratuita del autor: https://aioceanblue.com/agentproof/prove/
- Piloto de pago del autor: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
