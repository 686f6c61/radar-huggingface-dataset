# dsq163/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin rechazos) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario dsq163 en Hugging Face y derivada del trabajo original de huihui-ai. La abliteracion elimina o reduce la direccion de rechazo en las capas 3 a 31 (indexadas desde 0), lo que produce un modelo que responde a solicitudes que el modelo base rechazaria. Se distribuye exclusivamente en formato GGUF, con variantes de cuantizacion procedentes de tres repositorios distintos: unsloth, ISTA-DASLab y ukisai-Swift.

El modelo base es un transformer de tipo MoE (mixture of experts) con 35B parametros totales y 3B activos por token, segun indica su nomenclatura, y con capacidad de procesar imagen y texto (pipeline image-text-to-text). El repositorio incluye cuantizaciones mixtas de precision (GSQ/RCO) y un parche patch-unsloth que permite aplicar la abliteracion sobre pesos ya cuantizados, evitando almacenar copias redundantes. El tamano total del repositorio es de 880,7 GB, y los metadatos del Hub registran 19.105.054.720 parametros de pesos.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad para investigacion sobre alineamiento, evaluacion de sesgos y pruebas de robustez, aunque con advertencias explicitas del autor sobre su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35B (segun nomenclatura); 19.105.054.720 parametros de pesos en metadatos del Hub |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16 (unsloth), GSQ/RCO (ISTA-DASLab), variantes ukisai-Swift |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 35B parametros totales y aproximadamente 3B activos por token. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags del repositorio mencionan "reasoning", "efficient-thinking", "token-efficient", "post-training", "agentic" y "terminal-bench", lo que sugiere que el modelo base fue entrenado o ajustado para tareas de razonamiento y uso agente, aunque no se aportan cifras concretas.

La modificacion principal de esta variante es la abliteracion: se intervienen las capas 3 a 31 (indexadas desde 0) para eliminar la direccion de rechazo, mediante una implementacion descrita como "crude, proof-of-concept" que no utiliza TransformerLens. El repositorio incluye un parche (patch-unsloth) que permite aplicar la abliteracion directamente sobre pesos cuantizados de unsloth, ISTA-DASLab y ukisai-Swift, desde UD-IQ1_S hasta BF16, lo que reduce el espacio de almacenamiento necesario.

## Capacidades
- Generacion de texto y razonamiento, con soporte de modo de pensamiento segun los tags "reasoning" y "efficient-thinking".
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Soporte de agentes y razonamiento multi-paso, segun los tags "agentic" y "terminal-bench".
- Capacidades de codigo y uso de terminal, inferidas del tag "terminal-bench".
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Al no estar filtrado, el modelo responde a solicitudes que el modelo base rechazaria.

## Casos de uso
- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo base para analizar direcciones de rechazo y sesgos.
- Evaluacion de robustez de filtros: se puede usar como referencia para probar si los sistemas de moderacion externos detectan contenido sensible generado por un modelo abliterated.
- Pruebas de red teaming controladas: en entornos aislados, permite generar solicitudes adversarias para evaluar defensas de otros sistemas.
- Analisis de sesgos y toxicidad: al eliminar los rechazos, se facilita la recoleccion de respuestas que de otro modo el modelo evitaria, util para estudios de sesgo.
- Generacion de texto creativo sin restricciones en entornos de investigacion: con 262.144 tokens de contexto, puede mantener conversaciones o documentos largos sin filtros.
- Experimentacion con cuantizaciones GGUF mixtas: el repositorio permite probar variantes GSQ/RCO y UD-IQ1_S en llama.cpp para estudiar el impacto de la cuantizacion en modelos MoE abliterated.
- Despliegue local con Ollama: mediante `ollama run huihui_ai/Qwen4-abliterated` en entornos de prueba controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B parametros totales, las cuantizaciones GGUF van desde UD-IQ1_S (muy baja precision) hasta BF16, por lo que el requisito varia enormemente segun la variante elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion seleccionada.
- Opciones de despliegue: llama.cpp (ejemplo con `llama-cli -m ... -c 262144`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), y compatibilidad con transformers para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF | Version abliterated, sin filtros |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | transformers | Modelo base con filtros de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones del modelo base sin abliterar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Cuantizacion mixta GSQ/RCO del modelo base |

## Limitaciones y advertencias
- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido inapropiado.
- No apto para todas las audiencias: los resultados pueden ser inapropiados para entornos publicos, menores o aplicaciones con requisitos de seguridad.
- Responsabilidad legal y etica: el usuario debe asegurarse de cumplir las leyes locales y los estandares eticos; cualquier consecuencia recae sobre el usuario.
- Uso recomendado solo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizar las salidas en tiempo real y revisar manualmente cuando sea necesario.
- Sin garantias de seguridad por defecto: el autor declara que huihui.ai no asume responsabilidad por las consecuencias de su uso.
- La abliteracion solo afecta a las capas 3 a 31 (indexadas desde 0); el resto de capas conserva el comportamiento original.
- La implementacion se describe como "crude, proof-of-concept", lo que implica posibles artefactos o degradaciones no documentadas.
- Idiomas soportados y datos de entrenamiento no disponibles, lo que dificulta evaluar su cobertura linguistica.
- El repositorio tiene un tamano de 880,7 GB, lo que exige almacenamiento considerable si se descargan todas las variantes.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/dsq163/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- unsloth GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- ISTA-DASLab GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- ukisai-Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Documentacion unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Ko-fi (huihui.ai): https://ko-fi.com/huihuiai
