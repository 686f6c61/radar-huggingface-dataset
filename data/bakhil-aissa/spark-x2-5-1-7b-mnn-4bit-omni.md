# bakhil-aissa/Spark-X2.5-1.7B-mnn-4bit-omni

## Resumen

Spark-X2.5-1.7B-mnn-4bit-omni es una exportación cuantizada del modelo base XHToken/Spark-X2.5-1.7B, publicada por el usuario bakhil-aissa. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales al formato MNN (Alibaba) con cuantización INT4, pensada para inferencia en CPU y dispositivos de borde (on-device). El modelo base es un transformer decoder-only de aproximadamente 1.700 millones de parámetros con arquitectura denominada Spark2_5ForCausalLM.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un LLM de 1,7B en hardware sin GPU, con un paquete de aproximadamente 1 GB en disco y un grafo optimizado con bloques fusionados. El modelo incorpora atención con ventana deslizante de 512 tokens combinada con capas de atención completa cada cuatro capas, lo que acota el coste de la caché KV en las capas deslizantes.

El repositorio contiene únicamente los pesos convertidos; los detalles de entrenamiento, evaluación, usos previstos y licencia remiten a la model card del modelo base. El autor declara explícitamente que no se han publicado resultados de benchmarks para esta exportación y que la cuantización a 4 bits introduce regresiones de calidad, especialmente en salidas largas y precisas (código, aritmética, formatos estrictos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (decoder-only, transformer con atención deslizante) |
| Parametros totales | ~1,7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor nominal; atención deslizante de 512 tokens con capa de atención completa cada 4 capas |
| Tipos de cuantizacion | INT4 en pesos del transformer (bloque de 64), INT8 en LM head, INT8 en embeddings |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se remite a la licencia del modelo base XHToken/Spark-X2.5-1.7B) |
| Formato de pesos | MNN (`llm.mnn` + `llm.mnn.weight`), más `config.json`, `llm_config.json`, `tokenizer.mtok`, `export_args.json`, `llm.mnn.json` |

Datos adicionales de arquitectura: 28 capas, hidden size 2048, 8 cabezas de consulta y 2 cabezas KV (GQA), dimensión de cabeza 256, activación GELU, vocabulario de 131.072 tokens y embeddings de entrada/salida compartidos (tied). El repositorio ocupa 2,6 GB, aunque el paquete MNN empaquetado es de aproximadamente 1 GB en disco.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con atención por grupos (GQA) de 8 cabezas de consulta y 2 cabezas KV, dimensión de cabeza 256 y 28 capas. La innovación arquitectónica destacable es el patrón de atención híbrido: la mayoría de capas usan atención con ventana deslizante de 512 tokens, mientras que cada cuarta capa aplica atención completa. Esto mantiene la caché KV de las capas deslizantes acotada a 512 tokens, de modo que el consumo de memoria crece más lentamente con la longitud de contexto que en un modelo de atención completa del mismo tamaño. Además, incorpora una puerta de atención sigmoide por cabeza sobre la salida de atención.

La exportación se realizó con la herramienta `llmexport` de MNN, usando cuantización INT4 con tamaño de bloque 64 para los pesos del transformer, INT8 para el LM head y los embeddings, datos de calibración `pileval`, grafo con bloques fusionados (`--transformer_fuse`) y el flag `--omni`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta exportación remite a la del modelo base y no incluye esos datos.

## Capacidades

- Generación de texto autoregresiva en modo decoder-only.
- Generación de código: el ejemplo de uso de la model card solicita código Python para descargar imágenes de una página HTML.
- Razonamiento y respuestas conversacionales de un solo turno mediante la API `model.response()` de MNN.
- Inferencia en CPU y en dispositivos móviles mediante las apps de demostración de MNN LLM.
- Soporte de plantilla de prompt configurable a través de `llm_config.json` (incluye plantilla de prompt, disposición de atención y sampler).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible. El flag `--omni` aparece en el comando de exportación, pero la model card no documenta capacidades multimodales.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistente de código en el portátil del desarrollador: el paquete de ~1 GB y la inferencia en CPU permiten ejecutar el modelo localmente con MNN para autocompletar fragmentos, explicar funciones o generar scripts sencillos, sin depender de la nube y con la ventaja de que el ejemplo de la model card ya apunta a generación de código Python.
- Prototipado de aplicaciones móviles: al ser compatible con las apps de demostración de MNN LLM, sirve para validar flujos de chat en Android o iOS antes de invertir en infraestructura GPU, apuntando la app al directorio que contiene `config.json`.
- Procesamiento por lotes en servidores sin GPU: con `llm_demo` compilado con `-DMNN_BUILD_LLM=ON`, se puede integrar en pipelines de generación de texto sobre CPU, útil para tareas de resumen o clasificación de baja criticidad donde no hay aceleradores disponibles.
- Educación y experimentación con cuantización: el repositorio incluye `export_args.json` y `llm.mnn.json`, lo que permite estudiar cómo afecta INT4 con bloque 64 frente a INT8 en LM head y embeddings, y reproducir la exportación con `llmexport`.
- Chat de bajo consumo en portátiles de gama baja: el autor recomienda 2-4 hilos en CPUs de portátil de baja potencia, lo que encaja en escenarios de asistencia textual offline con requisitos mínimos de hardware.
- Evaluación comparativa de calidad tras cuantización: dado que el autor advierte de regresiones en código, aritmética y formatos estrictos, el modelo sirve como banco de pruebas para medir la degradación de un 1,7B en INT4 frente a los pesos originales en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan números de benchmark y que debe compararse con el modelo original en las tareas propias del usuario.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; el modelo está diseñado para CPU. El paquete en disco es de ~1 GB y el repositorio completo de 2,6 GB.
- GPU recomendadas: no disponibles; la exportación está orientada a CPU y dispositivos de borde.
- ¿Cabe en GPU de consumo? No se documenta soporte GPU para este formato MNN; el objetivo declarado es CPU/on-device.
- Opciones de despliegue: runtime MNN en Python (`pip install MNN`, `llm.create("config.json")`), binario `llm_demo` en C++ compilado con `-DMNN_BUILD_LLM=ON`, y apps móviles de demostración de MNN LLM.
- Configuración de hilos: el autor recomienda fijar el número de hilos al de núcleos físicos; en CPUs de portátil de baja potencia, 2-4 hilos suele ser lo mejor.
- Latencia y throughput: no disponibles. El autor señala que el vocabulario de 131k tokens hace que el LM head sea una parte notable del coste por token, motivo por el que se mantiene en 8 bits en lugar de bajarlo más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-1.7B-mnn-4bit-omni (esta ficha) | ~1,7B | Ventana deslizante 512 + atención completa cada 4 capas | MNN INT4, CPU | no disponible | Exportación cuantizada, sin benchmarks publicados |
| XHToken/Spark-X2.5-1.7B (base) | ~1,7B | Igual que la exportación | Pesos originales (formato no especificado) | no disponible | Mayor calidad que la versión INT4; referencia para comparar |
| Alternativas de ~1,7B en formato GGUF para CPU | no disponible | no disponible | GGUF / llama.cpp | variable | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización INT4 reduce la calidad frente a los pesos originales; el autor espera regresiones pequeñas, más visibles en salidas largas y precisas como código, aritmética y formatos estrictos. Hay que validar en la carga de trabajo propia antes de depender del modelo.
- El comportamiento, las características de seguridad y los sesgos se heredan del modelo base; no se documentan sesgos específicos en esta exportación.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable como en cualquier LLM de 1,7B.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe equilibrado.
- Longitud de contexto: no se declara un valor nominal; la ventana deslizante de 512 tokens en la mayoría de capas limita la atención efectiva, aunque las capas completas cada cuatro permiten cierta propagación de información a mayor distancia.
- Licencia: no disponible en esta ficha; los pesos derivan de XHToken/Spark-X2.5-1.7B y se aplican la licencia y los términos originales. Es obligatorio leer la model card del modelo base antes de usar o redistribuir la exportación.
- El repositorio solo contiene pesos convertidos; no incluye datos de entrenamiento ni evaluación, por lo que la trazabilidad técnica depende enteramente del modelo base.
- El flag `--omni` en la exportación no va acompañado de documentación sobre capacidades multimodales; no debe asumirse que el modelo procesa imagen o audio.

## Enlaces

- Repositorio de la exportación: https://huggingface.co/bakhil-aissa/Spark-X2.5-1.7B-mnn-4bit-omni
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Runtime MNN: https://github.com/alibaba/MNN
