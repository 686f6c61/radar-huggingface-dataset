# mradermacher/Shadow-Core-1.7B-GGUF

## Resumen

Shadow-Core-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Shadow-Core-1.7B, desarrollado originalmente por shadowtalkai y cuantizado por mradermacher. Se trata de un modelo de lenguaje conversacional de 1.728.801.600 parametros (aproximadamente 1,7 mil millones) orientado a tareas de generacion de texto en ingles, con un enfoque declarado en los metadatos del Hub como "conversational".

El modelo base esta pensado para ejecutarse en entornos con recursos limitados, y esta version GGUF facilita su despliegue en herramientas de inferencia local como llama.cpp u Ollama, con cuantizaciones que van desde Q2_K (0,9 GB) hasta f16 (3,6 GB). Es relevante para desarrolladores que necesitan un modelo pequeno y desplegable en hardware de consumo, aunque la informacion publicada sobre arquitectura, entrenamiento y rendimiento es muy escasa.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card de la cuantizacion; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 1.728.801.600 parametros segun metadatos del Hub) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base shadowtalkai/Shadow-Core-1.7B en la informacion disponible. Los metadatos del Hub indican que se trata de un modelo de 1.728.801.600 parametros, compatible con la libreria transformers, y los tags lo describen como "conversational". No consta que sea un modelo MoE ni se detallan innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o datos de instruccion. Esta version concreta es una cuantizacion estatica en GGUF generada por mradermacher a partir del modelo base; la model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion y que podrian solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto conversacional en ingles, segun la clasificacion "conversational" de los metadatos.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No consta vision, audio, modo de razonamiento ni otras capacidades especiales.
- Al ser un modelo de 1,7B parametros, su capacidad de razonamiento y codigo es presumiblemente limitada, aunque no hay datos publicados que lo confirmen.

## Casos de uso

- Chatbot conversacional en ingles para aplicaciones ligeras: el modelo puede gestionar conversaciones de caracter general en ingles con un consumo de memoria de 0,9-1,9 GB segun la cuantizacion, lo que permite desplegarlo en portatiles o servidores modestos.
- Prototipado rapido de asistentes: al ser un modelo pequeno en GGUF, se puede integrar en entornos de desarrollo con llama.cpp u Ollama para validar flujos conversacionales antes de migrar a modelos mayores.
- Inferencia en el borde (edge) o en dispositivos con poca memoria: las cuantizaciones Q2_K (0,9 GB) y Q3_K_S (1,0 GB) permiten ejecutar el modelo en equipos con 2-4 GB de RAM o VRAM.
- Generacion de texto en aplicaciones de bajo coste: adecuado para tareas de completado o respuesta en ingles donde el coste por inferencia y la latencia importan mas que la calidad maxima.
- Filtrado o clasificacion de texto en ingles: un modelo conversacional de 1,7B puede usarse para tareas sencillas de etiquetado o resumen breve, aunque sin datos de benchmarks que confirmen su rendimiento.
- Educacion y experimentacion: util para estudiar el efecto de distintas cuantizaciones GGUF (Q2_K frente a Q8_0) sobre la calidad de salida en un modelo pequeno, dado el amplio rango de cuantizaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB. A estos valores hay que sumar la memoria para el contexto y el overhead del runtime.
- GPU recomendadas: no hay datos especificos publicados; por tamano, el modelo cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) en cuantizaciones Q4_K_M o superiores.
- Cabe en GPU de consumo: si, en todas las cuantizaciones listadas; incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. Los tags del Hub incluyen "endpoints_compatible".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Shadow-Core-1.7B-GGUF | 1,73B | no disponible | no disponible | GGUF | Cuantizacion de shadowtalkai/Shadow-Core-1.7B; solo ingles |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Multilingue, con versiones GGUF de terceros |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Multilingue, ampliamente soportado |

La comparativa se ofrece como referencia de categoria (modelos de ~1-2B parametros desplegables en hardware de consumo); los datos de Qwen2.5 y Llama-3.2 provienen de documentacion publica y no de la informacion proporcionada para este modelo. No hay datos de rendimiento de Shadow-Core-1.7B que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay informacion sobre el dataset de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: propio de modelos de 1,7B parametros; sin benchmarks publicados no se puede cuantificar.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial. Debe consultarse el repositorio del modelo base antes de usarlo en produccion.
- La model card de la cuantizacion no incluye instrucciones de uso especificas para este modelo, solo referencias genericas a READMEs de terceros (TheBloke).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia publica de validacion por la comunidad.
- Las cuantizaciones Q2_K y Q3_K_M se marcan en la propia model card como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- No hay informacion sobre el proceso de cuantizacion (si se uso imatrix o cuantizacion ponderada); la model card indica que no estaban disponibles.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Shadow-Core-1.7B-GGUF
- Modelo base: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Shadow-Core-1.7B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa responsable de la cuantizacion (nethype GmbH): https://www.nethype.de/
