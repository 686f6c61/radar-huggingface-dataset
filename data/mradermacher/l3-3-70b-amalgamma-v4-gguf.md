# mradermacher/L3.3-70B-Amalgamma-V4-GGUF

## Resumen

L3.3-70B-Amalgamma-V4-GGUF es la versión cuantizada en formato GGUF del modelo L3.3-70B-Amalgamma-V4, un merge de modelos de la familia Llama 3.3 publicado por el usuario Darkhn-Graveyard y cuantizado por mradermacher. Se trata de un modelo denso de aproximadamente 70.553 millones de parámetros (70,5B) construido mediante la herramienta mergekit, lo que indica que su origen es una fusión de pesos de otros modelos ya entrenados y no un entrenamiento desde cero. El resultado es un modelo conversacional orientado al inglés.

La relevancia de esta ficha es doble: por un lado, documenta un modelo derivado (merge) del que apenas existe información pública verificable más allá de su linaje declarado; por otro, ofrece la lista completa de cuantizaciones GGUF estáticas generadas, que van desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB en dos partes), lo que permite desplegarlo en hardware muy diverso mediante llama.cpp u Ollama.

El repositorio tiene un tamaño total de 481,3 GB (suma de todas las cuantizaciones), está etiquetado como compatible con endpoints y declarado únicamente para inglés. No se dispone de información sobre licencia, pipeline, datos de entrenamiento ni benchmarks en la información proporcionada, por lo que numerosos campos de esta ficha se marcan explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (merge de modelos Llama 3.3, generado con mergekit) |
| Parametros totales | 70.553.706.560 (aprox. 70,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base es de la familia Llama 3.3, pero no se confirma en la información) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (cuantizaciones estáticas; sin imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (los pesos originales del modelo base no se detallan; el repo solo contiene GGUF) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos generado con mergekit, según las etiquetas del repositorio. Esto implica que no se ha entrenado desde cero: su conocimiento procede de la combinación de los modelos donantes que el autor original (Darkhn-Graveyard) fusionó para producir L3.3-70B-Amalgamma-V4. El nombre y el número de parámetros (70,5B) son coherentes con la arquitectura de Llama 3.3 70B, un transformer denso con atención estándar, pero la información proporcionada no confirma ni los detalles exactos de la fusión (método, pesos por capa, modelos donantes) ni los datos de entrenamiento originales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF, DPO o ajuste fino conversacional. La model card del cuantizador no aporta estos datos y se limita a describir el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). Tampoco se han generado cuantizaciones con imatrix (weighted quants), lo que suele implicar una ligera pérdida de calidad frente a las versiones imatrix en los tamaños pequeños.

## Capacidades

- Generación de texto conversacional en inglés (el repositorio declara únicamente el idioma "en").
- Razonamiento general y respuesta a instrucciones, heredado de los modelos base de la familia Llama 3.3.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas o no declaradas; solo se lista inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta endpoints_compatible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con la cuantización Q4_K_M (42,6 GB) o IQ4_XS (38,4 GB) puede ejecutarse en configuraciones con 48 GB de VRAM o mediante offloading parcial a CPU en equipos con 32-64 GB de RAM, usando llama.cpp u Ollama.
- Asistente conversacional en inglés autoalojado: el modelo está etiquetado como conversacional y en inglés, por lo que encaja en chatbots internos o asistentes de documentación donde no se requiere multilingüismo y se prefiere no depender de APIs externas.
- Prototipado e investigación de merges: al ser un derivado de mergekit, resulta útil para estudiar el comportamiento de modelos fusionados y comparar su calidad frente a los modelos donantes en tareas de generación abierta.
- Generación de texto por lotes en servidores con CPU: la cuantización Q2_K (26,5 GB) permite ejecución en CPU con suficiente RAM, adecuada para tareas de clasificación, resumen o generación de borradores donde la latencia no es crítica.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantización, lo que permite medir el impacto de la compresión en perplejidad y calidad para un mismo modelo base.
- Filtrado y anotación de datos en inglés: con Q8_0 (75,1 GB) o Q6_K (58,0 GB) se obtiene la máxima calidad disponible en GGUF para tareas de etiquetado o curación de corpus en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K 26,5 GB; Q3_K_S 31,0 GB; Q3_K_M 34,4 GB; Q3_K_L 37,2 GB; IQ4_XS 38,4 GB; Q4_K_S 40,4 GB; Q4_K_M 42,6 GB; Q5_K_S 48,8 GB; Q5_K_M 50,0 GB; Q6_K 58,0 GB; Q8_0 75,1 GB.
- GPU recomendadas: para Q8_0 y Q6_K, A100 80 GB o H100; para Q4_K_M y Q5_K_M, A100 40/80 GB o dos RTX 4090; para Q2_K y Q3_K_S, una RTX 4090 (24 GB) no basta para cargar todo en VRAM y requiere offloading a CPU o dos GPU de 24 GB.
- ¿Cabe en GPU de consumo? No de forma completa en una sola GPU de 24 GB; sí con offloading parcial o repartiendo capas entre varias GPU (por ejemplo, 2x RTX 4090 para Q4_K_M).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L3.3-70B-Amalgamma-V4-GGUF (este) | 70,5B | no disponible | no disponible | GGUF | Merge de Llama 3.3, solo inglés, cuantizaciones estáticas |
| Llama 3.3 70B Instruct | 70,6B | 128K (según documentación pública de Meta) | Llama 3.3 Community License | safetensors, GGUF | Modelo original de Meta, multilingüe |
| Modelos merge de 70B en GGUF | ~70B | variable | variable | GGUF | Depende del autor del merge; calidad no verificada |

La comparación con el modelo original de Meta se basa en datos públicos generales de la familia Llama 3.3; no se dispone de benchmarks del merge que permitan comparar rendimiento real. Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el modelo base es un merge de Llama 3.3, cuya licencia comunitaria impone restricciones adicionales que deben verificarse antes de producción.
- Solo inglés declarado: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Origen incierto: al ser un merge de mergekit sin documentación de los modelos donantes ni del método de fusión, la calidad y los sesgos heredados no son trazables.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; no hay evaluaciones publicadas que lo cuantifiquen.
- Cuantizaciones estáticas sin imatrix: las variantes de menor tamaño (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- Contexto no confirmado: aunque la familia Llama 3.3 soporta ventanas largas, no se confirma en la información que este merge preserve esa longitud.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no apto para producción sin una evaluación propia previa.
- Repositorio con muy poca tracción (2 descargas, 0 likes): no hay validación comunitaria del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/L3.3-70B-Amalgamma-V4-GGUF
- Modelo base: https://huggingface.co/Darkhn-Graveyard/L3.3-70B-Amalgamma-V4
- Página de descargas del cuantizador: https://hf.tst.eu/model#L3.3-70B-Amalgamma-V4-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
