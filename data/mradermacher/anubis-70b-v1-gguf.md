# mradermacher/Anubis-70B-v1-GGUF

## Resumen

Anubis-70B-v1-GGUF es la versión cuantizada en formato GGUF del modelo Anubis-70B-v1, desarrollado originalmente por TheDrummer y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje conversacional de tipo transformer con 70.553.706.560 parámetros (aproximadamente 70,5 mil millones), orientado a tareas de generación de texto y diálogo en inglés. La ficha se centra en la distribución cuantizada, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base fue publicado por TheDrummer y esta versión GGUF ofrece múltiples niveles de cuantización (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB), lo que facilita su despliegue en diferentes configuraciones de VRAM y RAM. La relevancia actual radica en que permite ejecutar un modelo de 70B parámetros en equipos locales mediante cuantización agresiva, aunque con las contrapartidas de calidad asociadas.

No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni el contexto máximo en la información proporcionada, por lo que estos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles) |
| Parámetros totales | 70.553.706.560 (~70,5B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Other (no especificada en detalle) |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors presumiblemente |
| Modelo base | TheDrummer/Anubis-70B-v1 |
| Tamaño del repositorio | 481,3 GB |
| Librería | transformers |
| Pipeline | No disponible |
| Etiquetas | transformers, gguf, en, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer de aproximadamente 70,5 mil millones de parámetros. No se especifican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras variantes de ajuste fino. El modelo está etiquetado como "conversational", lo que sugiere un ajuste orientado a diálogo, pero no se aportan detalles técnicos sobre dicho proceso.

La versión GGUF ha sido generada por mradermacher mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrece además una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Anubis-70B-v1-i1-GGUF, que según la model card suele ofrecer mejor calidad que las cuantizaciones estáticas de tamaño similar. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" y el idioma declarado.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integración con infraestructuras de inferencia compatibles con GGUF.

## Casos de uso

- Ejecución local de un modelo de 70B en equipos con GPU de consumo: mediante cuantizaciones como Q4_K_M (42,6 GB) o Q3_K_M (34,4 GB) se puede desplegar el modelo en configuraciones con 24-48 GB de VRAM o mediante offloading a RAM, usando llama.cpp.
- Asistente conversacional en inglés autoalojado: el modelo está etiquetado como conversacional y puede integrarse en interfaces de chat locales (por ejemplo, con Ollama o llama.cpp server) para uso personal o interno sin depender de APIs externas.
- Experimentación e investigación en cuantización: el repositorio ofrece 11 variantes de cuantización con tamaños desde 26,5 GB hasta 75,1 GB, lo que permite estudiar el impacto de la cuantización en la calidad de salida y el rendimiento.
- Prototipado de aplicaciones de generación de texto en entornos con recursos limitados: las cuantizaciones Q2_K y Q3_K_S permiten probar el modelo en hardware más modesto antes de escalar a versiones de mayor precisión.
- Integración en pipelines compatibles con endpoints GGUF: la etiqueta "endpoints_compatible" facilita su uso en servicios de inferencia que aceptan este formato, como servidores compatibles con la API de OpenAI a través de llama.cpp.
- Evaluación comparativa de cuantizaciones: el gráfico de perplejidad referenciado en la model card (quantpplgraph) y las notas de calidad por tipo de cuantización permiten seleccionar el equilibrio adecuado entre tamaño y fidelidad para cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: 26,5 GB
  - Q3_K_S: 31,0 GB
  - Q3_K_M: 34,4 GB
  - Q3_K_L: 37,2 GB
  - IQ4_XS: 38,4 GB
  - Q4_K_S: 40,4 GB
  - Q4_K_M: 42,6 GB
  - Q5_K_S: 48,8 GB
  - Q5_K_M: 50,0 GB
  - Q6_K: 58,0 GB (dos partes)
  - Q8_0: 75,1 GB (dos partes)
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, las cuantizaciones Q4 y superiores requieren GPUs profesionales (A100 80GB, H100) o configuraciones multi-GPU; las cuantizaciones Q2-Q3 podrían ejecutarse en GPUs de consumo de gama alta (RTX 4090 24GB) solo con offloading parcial a RAM.
- Cabe en GPU de consumo: únicamente con offloading a RAM del sistema o en configuraciones multi-GPU; ninguna cuantización cabe íntegramente en una RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles (etiqueta "endpoints_compatible"). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre benchmarks ni comparativas oficiales en la documentación proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de modelos densos de ~70B parámetros en inglés, comparable en tamaño a otros modelos de 70B, pero no se aportan datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Anubis-70B-v1-GGUF | ~70,5B | No disponible | Other | GGUF | No disponible |
| Alternativas de ~70B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado principalmente en inglés, es probable que presente sesgos propios de los datos de entrenamiento en ese idioma.
- Riesgo de alucinación: no evaluado en la documentación; como todo modelo generativo de este tamaño, existe riesgo de generar información incorrecta, especialmente en dominios especializados.
- Limitaciones de contexto e idioma: el modelo solo declara soporte para inglés; la longitud de contexto no está especificada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia es "other", sin detalle de términos; es imprescindible revisar la licencia del modelo base (TheDrummer/Anubis-70B-v1) antes de cualquier uso comercial.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; la model card advierte explícitamente que Q3_K_M es de "lower quality". Para producción se recomienda Q4_K_M o superior, lo que exige hardware de gama alta o multi-GPU.
- El repositorio ocupa 481,3 GB, lo que implica requisitos de almacenamiento considerables si se descargan todas las variantes.
- No se dispone de información sobre el pipeline de inferencia ni sobre el contexto máximo, lo que limita la planificación de despliegues.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Anubis-70B-v1-GGUF
- Modelo base: https://huggingface.co/TheDrummer/Anubis-70B-v1
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Anubis-70B-v1-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Anubis-70B-v1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
