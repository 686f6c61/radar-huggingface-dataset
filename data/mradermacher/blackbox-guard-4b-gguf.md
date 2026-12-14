# mradermacher/BLACKBOX-Guard-4B-GGUF

## Resumen

BLACKBOX-Guard-4B es un modelo de moderación de contenido y seguridad de 4.022.468.096 parámetros (aproximadamente 4,02 mil millones), desarrollado por blackboxai-org y publicado en Hugging Face. La ficha que nos ocupa corresponde a la versión cuantizada en GGUF elaborada por mradermacher, que facilita la ejecución local del modelo en hardware de consumo. El modelo está etiquetado como perteneciente a la familia qwen3, lo que indica que su arquitectura base es de tipo transformer derivada de Qwen3.

El modelo está diseñado específicamente para tareas de content moderation y safety, entrenado sobre conjuntos de datos de seguridad reconocidos como Aegis-AI-Content-Safety-Dataset-2.0, BeaverTails, toxic-chat, Nemotron-Safety-Guard-Dataset-v3 y PKU-SafeRLHF. Su relevancia actual radica en la necesidad creciente de filtros de seguridad desplegables localmente, con baja latencia y sin depender de APIs externas, para pipelines de moderación en producción.

La versión GGUF ofrece 12 niveles de cuantización, desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite desplegar el modelo desde portátiles con poca memoria hasta servidores con GPU dedicada, manteniendo un equilibrio configurable entre calidad y recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (esta ficha); el modelo base usa formato transformers/safetensors presumiblemente, no confirmado en la informacion disponible |

## Arquitectura y entrenamiento

El modelo se basa en la familia qwen3, lo que implica una arquitectura transformer estándar con mecanismos de atención. Los metadatos del Hub confirman 4.022.468.096 parámetros totales. No se dispone de información detallada sobre el número de capas, dimensiones de atención, tipo de atención (estándar o lineal) ni sobre si emplea mezcla de expertos; los tags no indican MoE, por lo que se asume un transformer denso.

En cuanto al entrenamiento, la model card lista los datasets utilizados: nvidia/Aegis-AI-Content-Safety-Dataset-2.0, PKU-Alignment/BeaverTails, lmsys/toxic-chat, nvidia/Nemotron-Safety-Guard-Dataset-v3 y PKU-Alignment/PKU-SafeRLHF. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning supervisado. La orientación a content-moderation y safety, junto con el tag guardbench, sugiere que el modelo fue ajustado específicamente para clasificar o detectar contenido dañino, aunque no se detalla el procedimiento.

## Capacidades

- Moderación de contenido y clasificación de seguridad: el modelo está orientado a detectar y evaluar contenido dañino, tóxico o inseguro en inglés, según los datasets de entrenamiento empleados.
- Generación de texto conversacional: el tag "conversational" indica soporte para interacción en formato de chat.
- Evaluación de contenido en inglés: el único idioma declarado es "en".
- Integración con pipelines de transformers y GGUF: compatible con la librería transformers y con el formato GGUF para inferencia local.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión, audio o modo de razonamiento con etiquetas think. No disponible.

## Casos de uso

- Filtrado de entrada en aplicaciones de chat: el modelo puede colocarse delante de un LLM generativo para clasificar los mensajes del usuario y bloquear o marcar contenido tóxico antes de que llegue al modelo principal, aprovechando su tamaño reducido (4 B) para baja latencia.
- Moderación de comentarios en plataformas UGC: integrado como servicio de clasificación por lotes o en tiempo real, el modelo evalúa comentarios y publicaciones en inglés y devuelve una etiqueta de seguridad, reduciendo la carga de revisión humana.
- Protección de sistemas de atención al cliente automatizada: como guardrail previo a respuestas automáticas, detecta intentos de manipulación, contenido abusivo o solicitudes inseguras y activa protocolos de escalado.
- Generación de datasets de seguridad etiquetados: el modelo puede usarse para preetiquetar grandes volúmenes de texto en inglés con categorías de toxicidad, acelerando la construcción de conjuntos de entrenamiento para otros modelos.
- Auditoría de contenido en pipelines de moderación existentes: desplegado en local con GGUF (por ejemplo, vía llama.cpp u Ollama), permite auditar y comparar decisiones de moderación sin enviar datos a servicios externos, útil por privacidad.
- Filtrado de salidas de modelos generativos: como segunda capa de seguridad, evalúa las respuestas generadas por un LLM antes de mostrarlas al usuario, detectando contenido dañino que el modelo principal haya podido producir.
- Evaluación comparativa en benchmarks de seguridad (guardbench): el tag guardbench sugiere su uso como modelo de referencia para medir la eficacia de guardrails en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K alrededor de 1,8 GB de pesos; Q4_K_M alrededor de 2,6 GB; Q8_0 alrededor de 4,4 GB; f16 alrededor de 8,2 GB. Añadir entre 0,5 y 1 GB adicional para el contexto KV cache según la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM puede ejecutar Q4_K_M con contexto moderado; RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 12 GB o superiores son adecuadas. Para f16 se recomienda una GPU de 12 GB o más (RTX 3060 12 GB, RTX 4070, A10, A100, H100).
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 6 GB o más usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. La librería declarada es transformers, por lo que también puede ejecutarse con el modelo base en formato original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo pertenece a la categoría de guard models de ~4 B parámetros; alternativas habituales de la misma categoría serían Llama Guard (Meta) o Nemotron Safety Guard (NVIDIA), pero no se dispone de datos verificados en esta ficha para establecer una comparación cuantitativa. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado únicamente en inglés, su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como modelo generativo orientado a moderación, puede producir clasificaciones erróneas o justificaciones incorrectas; no debe usarse como único mecanismo de seguridad sin revisión humana en casos críticos.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés ("en"); la longitud de contexto no está disponible, lo que impide planificar el truncado de entradas largas.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si permite uso comercial; es imprescindible verificar la licencia del modelo base (blackboxai-org/BLACKBOX-Guard-4B) antes de desplegarlo en producción.
- Caveats para producción: la versión GGUF es una cuantización estática; el autor indica que las cuantizaciones weighted/imatrix no estaban disponibles en el momento de la publicación. Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad de clasificación. El repositorio ocupa 36,4 GB en total por incluir todos los formatos, pero solo se descarga el archivo elegido.
- El modelo no está validado mediante benchmarks publicados en esta ficha, por lo que su eficacia real en entornos de producción debe medirse empíricamente.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/mradermacher/BLACKBOX-Guard-4B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B
- Página de descargas del autor: https://hf.tst.eu/model#BLACKBOX-Guard-4B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0, https://huggingface.co/datasets/PKU-Alignment/BeaverTails, https://huggingface.co/datasets/lmsys/toxic-chat, https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3, https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
