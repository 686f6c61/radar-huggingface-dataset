# fjotur/Ornith-1.5-35B-A3B-integer

## Resumen

Ornith-1.5-35B-A3B-integer es una conversión a aritmética entera del modelo ornith-ai/Ornith-1.5-35B-A3B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. La conversión la publica el usuario fjotur y está pensada para ejecutarse con Fjotur, un motor que agrupa varias máquinas para servir un mismo modelo y que calcula con números enteros, de modo que produce el mismo texto en cualquier dispositivo medido hasta la fecha.

El modelo no se ha obtenido de los pesos originales en precisión completa, sino del archivo cuantizado Ornith-1.5-35B-Q4_K_M.gguf publicado por ornith-ai: los bloques ya cuantizados se conservan tal cual y el resto se convierte a enteros mediante la conversión de referencia de Fjotur. Los valores que entran en las sumas grandes son de 8 bits, escalados por tramos de 32 columnas. El repositorio ocupa 22,4 GB y contiene un único archivo NumPy `.npz` de 20,8 GiB sin contenido ejecutable.

Su relevancia es acotada pero específica: sirve para despliegues reproducibles y deterministas sobre hardware heterogéneo dentro del ecosistema Fjotur, no como sustituto general del modelo original. La ficha se centra en lo que documenta la model card; el resto de datos técnicos del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura del identificador; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 131.072 posiciones (tabla de posiciones del modelo) |
| Tipos de cuantizacion | Conversion a enteros: valores de 8 bits escalados por tramos de 32 columnas (`values.run`); bloques heredados del GGUF Q4_K_M sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (archivo unico `ornith-ai--Ornith-1.5-35B-A3B.npz`, 20,8 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, segun la nomenclatura del identificador `Ornith-1.5-35B-A3B`. La model card de esta conversión no detalla el número de capas, la dimensión oculta, el número de expertos ni el esquema de enrutamiento, por lo que esos datos figuran como no disponibles. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta publicación es el propio proceso de conversión. Se parte del archivo `Ornith-1.5-35B-Q4_K_M.gguf` (commit `12393612fd4f`, sha256 `42739874cc2ccfdb8523b23fbe52e29b2a7555c8176737ca9ca0b5d59859d41f`): los pesos que ese GGUF guarda en bloques se trasladan bloque a bloque, conservando los valores pequeños tal cual y convirtiendo sus escalas a enteros, sin recuantizar; los pesos que permanecen en coma flotante y el resto del modelo se pasan a enteros con la conversión de referencia de Fjotur (`reference/` en el repositorio de Fjotur). Los valores que alimentan las sumas grandes son de 8 bits, escalados por tramos de 32 columnas, y esa configuración queda registrada en el archivo. El resultado es un `.npz` sin contenido ejecutable, con sha256 `a3dde94d7c0bae402046c3e573cdc2cebe9f9beff115ae66ab9271904656d078`.

La fidelidad respecto al original se midió sobre 8 conversaciones escritas en el formato de chat del modelo, comparando ambos modelos posición a posición: coinciden en el token más probable en 1.536 de 1.722 posiciones (89,2%) y en 1.233 de 1.332 posiciones de la última respuesta (92,6%), con una divergencia media de 0,0777 nats entre distribuciones. Esas conversaciones tienen menos de 310 tokens cada una, por lo que el comportamiento más allá de esa longitud no está medido.

## Capacidades

- Generación de texto autoregresiva en el formato de chat propio del modelo base.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base, no verificadas ni documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.
- Determinismo entre dispositivos: los motores de Fjotur calculan solo con enteros y, según la model card, producen el mismo texto para la misma petición en todos los tipos de dispositivo medidos hasta la fecha.
- Ejecución distribuida: el modelo está preparado para que Fjotur lo reparta entre varias máquinas propias.

## Casos de uso

- Despliegue reproducible en flotas heterogéneas: al calcular solo con enteros, el modelo produce la misma salida en GPUs, CPUs y aceleradores distintos, lo que resulta adecuado para auditorías, pruebas de regresión y entornos donde la salida debe ser idéntica entre máquinas.
- Servicio agregado entre varias máquinas: Fjotur agrupa equipos propios para ejecutar un único modelo de 35B parámetros; encaja en laboratorios o pequeñas organizaciones con varias estaciones de trabajo y sin un nodo grande dedicado.
- Evaluación comparativa de cuantizaciones: la model card publica la coincidencia token a token frente al original (89,2% global, 92,6% en respuestas finales) y la divergencia de 0,0777 nats, lo que permite usarlo como referencia para medir el impacto de la cuantización entera en tareas concretas.
- Pipelines de generación con contexto largo: la tabla de posiciones alcanza 131.072 posiciones, útil para resumir documentos extensos o mantener conversaciones largas; conviene validar el comportamiento más allá de 310 tokens, que es el máximo medido.
- Inferencia con requisitos de memoria ajustados: el archivo de 20,8 GiB es sustancialmente menor que los pesos en precisión completa, lo que facilita ejecutar un MoE de 35B con 3B activos en entornos con VRAM limitada.
- Integración en flujos de trabajo con verificación de integridad: Fjotur descarga el archivo fijado a un commit y a un sha256 conocido, lo que permite encadenar la descarga a controles de integridad en entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son la comparación de fidelidad frente al modelo original sobre 8 conversaciones:

| Metrica | Valor |
|---|---|
| Posiciones totales medidas | 1.722 |
| Coincidencia en token mas probable (global) | 1.536 / 1.722 (89,2%) |
| Coincidencia en token mas probable (ultima respuesta) | 1.233 / 1.332 (92,6%) |
| Divergencia media entre distribuciones | 0,0777 nats |
| Longitud de las conversaciones medidas | menos de 310 tokens cada una |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 20,8 GiB; con los búferes de ejecución y la caché KV, el requisito real será superior, aunque la información disponible no detalla el cálculo exacto.
- GPU recomendadas: no disponible. La model card no especifica modelos de GPU; el motor Fjotur se describe como capaz de repartir el modelo entre varias máquinas.
- Cabe en GPU de consumo: no disponible. Con 20,8 GiB de pesos, no cabe en GPUs de 16 GB o menos sin reparto; en tarjetas de 24 GB (por ejemplo, RTX 4090) el margen sería muy reducido dado el espacio adicional para caché KV.
- Opciones de despliegue: Fjotur (motor previsto, que descarga el archivo fijado a commit y sha256). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es un `.npz` propio y no GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-integer (esta ficha) | 35B totales / 3B activos | 131.072 posiciones | `.npz` entero | MIT | Conversion para Fjotur; coincidencia del 89,2% con el original en token mas probable |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales / 3B activos | 131.072 posiciones | safetensors (16 particiones) | MIT | Modelo original en coma flotante |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF | 35B totales / 3B activos | 131.072 posiciones | GGUF (Q4_K_M) | MIT | Cuantizacion GGUF del original; fuente de esta conversion |

Los tres modelos comparten arquitectura, tamaño, contexto y licencia. La diferencia está en el formato y en el ecosistema de ejecución: los dos primeros se sirven con motores convencionales, mientras que esta conversión está destinada a Fjotur y a la ejecución entera determinista.

## Limitaciones y advertencias

- La conversión a enteros no reproduce exactamente al modelo original: para el mismo prompt no siempre elige los mismos tokens, con una coincidencia del 89,2% en token más probable en las conversaciones medidas.
- La fidelidad solo se ha medido en 8 conversaciones de menos de 310 tokens; el comportamiento en contextos más largos, hasta 131.072 posiciones, no está verificado.
- La licencia MIT se aplica según la declaración de la model card de ornith-ai; ni el modelo original ni el GGUF incluyen archivo LICENSE ni nombran titular de derechos, por lo que el titular que figura aquí (ornith-ai) es una interpretación del autor de la conversión.
- El archivo está en un formato `.npz` específico de Fjotur; no es directamente utilizable con las herramientas habituales de inferencia (vLLM, llama.cpp, Ollama, TGI) y requiere el motor Fjotur.
- Al proceder de un GGUF Q4_K_M, la conversión arrastra la pérdida de precisión de esa cuantización, que no se ha cuantificado por separado.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no disponibles en la información proporcionada.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) que permitan evaluar el rendimiento en tareas concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la validación por la comunidad es inexistente.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/fjotur/Ornith-1.5-35B-A3B-integer
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Commit del modelo base usado: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/tree/10fbf86fed7ecee4a061f8b499a618f46001cac1
- GGUF de origen: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Commit del GGUF usado: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF/tree/12393612fd4f730ff5aadc23e9b8f9648aa49ceb
- Motor Fjotur: https://github.com/fjotur/fjotur
