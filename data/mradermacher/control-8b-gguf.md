# mradermacher/Control-8B-GGUF

## Resumen

Control-8B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Control-8B, publicado por el usuario mradermacher a partir de los pesos originales de Delta-Vector/Control-8B. Se trata de un modelo de lenguaje conversacional de 8.030 millones de parámetros orientado a chat, afinado sobre dos conjuntos de datos ShareGPT: NewEden/OpenCAI-ShareGPT y NewEden/Roleplay-Logs-Sharegpt-Ngram-cleaned.

La relevancia de esta ficha radica en que facilita el despliegue local del modelo original en hardware de consumo mediante cuantizaciones que van de 3,3 GB (Q2_K) a 16,2 GB (f16), incluyendo variantes IQ y K-quant de llama.cpp. El modelo está etiquetado únicamente para inglés y se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos cerrados.

Los metadatos del Hub confirman 8.030.261.312 parámetros totales, un repositorio de 71,8 GB (con todas las variantes de cuantización) y 620 descargas en el momento de la consulta. No se dispone de información sobre arquitectura interna, longitud de contexto ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer conversacional; detalles internos no publicados en la información disponible) |
| Parametros totales | 8.030.261.312 (aproximadamente 8,03 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | en (inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en formato transformers en Delta-Vector/Control-8B |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza conversacional y su librería declarada (transformers). El modelo cuenta con 8.030 millones de parámetros totales y no se indica que emplee arquitectura MoE ni mecanismos alternativos como SSM o híbridos, por lo que se asume un transformer denso estándar, aunque este extremo no está confirmado en la documentación.

En cuanto al entrenamiento, la model card del repositorio cuantizado únicamente referencia los datasets utilizados en el ajuste del modelo base: NewEden/OpenCAI-ShareGPT y NewEden/Roleplay-Logs-Sharegpt-Ngram-cleaned, ambos en formato ShareGPT y orientados a conversación y roleplay. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con énfasis en diálogo multi-turno por su entrenamiento sobre datasets ShareGPT.
- Roleplay y personificación, dado el peso del dataset NewEden/Roleplay-Logs-Sharegpt-Ngram-cleaned en el ajuste.
- Instrucciones conversacionales de propósito general derivadas de OpenCAI-ShareGPT.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Capacidades de visión, audio o modo de razonamiento explícito (thinking): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local de un chatbot en inglés en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, ofreciendo un asistente conversacional sin dependencia de la nube.
- Prototipado de personajes y roleplay interactivo: el ajuste sobre logs de roleplay lo hace adecuado para aplicaciones de ficción interactiva o videojuegos narrativos donde se requiere mantener una persona consistente en diálogo multi-turno.
- Evaluación e investigación de modelos conversacionales de 8B: investigadores que necesitan comparar el comportamiento de un modelo afinado sobre ShareGPT frente a otros de tamaño similar pueden cargar las variantes GGUF en entornos con recursos limitados.
- Integración en pipelines de generación de diálogo sintético: el modelo puede emplearse para producir conversaciones de entrenamiento o datos de instrucción en inglés, aprovechando su formato de chat.
- Experimentación con cuantizaciones IQ frente a K-quants: la disponibilidad de IQ4_XS junto a Q4_K_S y Q4_K_M permite medir el impacto de distintos esquemas de cuantización en perplejidad y calidad de respuesta en un mismo modelo.
- Asistentes internos en entornos aislados (air-gapped): al ser un GGUF ejecutable con llama.cpp, puede desplegarse en servidores sin acceso a internet, útil en organizaciones que no pueden enviar datos a APIs externas, siempre que se cumpla la AGPL-3.0.
- Fine-tuning posterior sobre el modelo base: quienes necesiten adaptar el modelo a un dominio concreto pueden partir de Delta-Vector/Control-8B en formato transformers y cuantizar después con las recetas de mradermacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio cuantizado no incluye métricas de MMLU, HumanEval, GSM8K ni de otro tipo, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 3,3 GB, apto para GPUs de 6 GB con contexto corto.
  - Q3_K_S / Q3_K_M / Q3_K_L: 3,8-4,4 GB.
  - IQ4_XS: 4,6 GB.
  - Q4_K_S / Q4_K_M: 4,8-5,0 GB, recomendados por el autor por velocidad y calidad.
  - Q5_K_S / Q5_K_M: 5,7-5,8 GB.
  - Q6_K: 6,7 GB.
  - Q8_0: 8,6 GB.
  - f16: 16,2 GB (el autor lo califica de "overkill").
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB usando cuantizaciones Q4 a Q8. Para f16 se recomienda una GPU de 24 GB o superior (RTX 4090, A5000, A100 40 GB, H100). No hay datos específicos de rendimiento en A100/H100 en la información disponible.
- Cabe en consumer GPU: sí, desde cuantizaciones Q2_K en GPUs de 6 GB hasta Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF como LM Studio o koboldcpp. El modelo base en formato transformers puede servirse con vLLM o TGI, aunque la información disponible no confirma compatibilidad explícita ni configuraciones probadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales frente a alternativas de tamaño comparable (8B) y licencia permisiva o copyleft.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Control-8B-GGUF (este modelo) | 8,03B | no disponible | AGPL-3.0 | Sí (múltiples cuants) | Inglés; ajustado sobre ShareGPT y roleplay |
| Llama 3 8B (Meta) | 8B | 8K | Llama 3 Community License | Sí | Multilingüe; benchmarks públicos abundantes |
| Mistral 7B (Mistral AI) | 7,3B | 32K | Apache 2.0 | Sí | Multilingüe; ecosistema amplio |
| Qwen2 7B (Alibaba) | 7,6B | 128K | Apache 2.0 | Sí | Multilingüe; buen rendimiento en código |

La comparativa de rendimiento real no está disponible porque la documentación de Control-8B no publica benchmarks. La principal desventaja estructural frente a estas alternativas es la licencia AGPL-3.0 (frente a Apache 2.0 o licencias comunitarias) y el soporte exclusivo de inglés.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre datasets ShareGPT y de roleplay, es probable que herede sesgos de esas fuentes, pero no se han publicado análisis al respecto.
- Riesgo de alucinación: no evaluado en la documentación disponible; como todo modelo de 8B sin benchmarks publicados, debe validarse en el caso de uso concreto antes de producción.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible, lo que impide garantizar diálogos largos o documentos extensos.
- Limitaciones de idioma: el modelo está etiquetado solo para inglés; no hay evidencia de calidad en castellano u otros idiomas.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte. El uso comercial es posible, pero cualquier obra derivada o servicio en red que incorpore el modelo debe distribuirse bajo los mismos términos, lo que puede ser incompatible con productos propietarios. Conviene revisar las implicaciones legales antes de integrarlo en un servicio ofrecido a terceros.
- Caveat de producción: al ser una cuantización de terceros (mradermacher), el comportamiento puede diferir ligeramente del modelo base en formato transformers; para máxima fidelidad se recomienda Q8_0 o f16, con el coste de memoria asociado.
- Repositorio de 71,8 GB: descargar el repositorio completo consume espacio significativo; conviene bajar solo el archivo GGUF de la cuantización elegida.
- No se documenta soporte de tool calling ni funciones de agente; no asumir estas capacidades sin pruebas.

## Enlaces

- Modelo en Hugging Face (cuantizado GGUF): https://huggingface.co/mradermacher/Control-8B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Delta-Vector/Control-8B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Control-8B-i1-GGUF
- Página de resumen y descarga del autor: https://hf.tst.eu/model#Control-8B-GGUF
- Dataset OpenCAI-ShareGPT: https://huggingface.co/datasets/NewEden/OpenCAI-ShareGPT
- Dataset Roleplay-Logs-Sharegpt-Ngram-cleaned: https://huggingface.co/datasets/NewEden/Roleplay-Logs-Sharegpt-Ngram-cleaned
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por tipo de cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa patrocinadora del cuantizador: https://www.nethype.de/
- Perfil de nicoboss (agradecimientos por infraestructura): https://huggingface.co/nicoboss
