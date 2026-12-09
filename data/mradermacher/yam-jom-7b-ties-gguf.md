# mradermacher/yam-jom-7B-ties-GGUF

## Resumen

yam-jom-7B-ties-GGUF es la versión cuantizada en formato GGUF del modelo mayacinka/yam-jom-7B-ties, un merge de modelos de 7B parámetros creado mediante mergekit (concretamente lazymergekit) a partir de eren23/ogno-monarch-jaskier-merge-7b-OH-PREF-DPO-v2 y yam-peleg/Experiment26-7B. La cuantización la ha realizado mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos comunitarios para su uso con llama.cpp y herramientas compatibles.

El modelo base es un merge de tipo "ties" (trim, elect sign, merge), una técnica de fusión de pesos que combina dos modelos fine-tuneados para intentar conservar las capacidades de ambos. Con 7.241.732.096 parámetros reales, se trata de un transformer denso de escala 7B orientado a generación de texto en inglés, con licencia Apache 2.0.

La relevancia de esta ficha es práctica: ofrece un punto de entrada para ejecutar un modelo de 7B fusionado en hardware de consumo mediante cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). El repo acumula 117 descargas y no tiene likes, lo que indica un modelo de nicho dentro del ecosistema de merges comunitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo fusionado con mergekit/lazymergekit, técnica ties) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Según los metadatos, se construyó con lazymergekit aplicando la técnica ties sobre dos modelos: eren23/ogno-monarch-jaskier-merge-7b-OH-PREF-DPO-v2 y yam-peleg/Experiment26-7B. La técnica ties (trim, elect sign, merge) recorta los pesos con baja magnitud, elige el signo dominante por parámetro y fusiona los tensores restantes, lo que suele reducir interferencias entre los modelos de origen respecto a un promedio simple.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo fusionado; los tags del modelo de origen (eren23/ogno-monarch-jaskier-merge-7b-OH-PREF-DPO-v2) sugieren que al menos uno de los componentes incorpora preferencias DPO, pero no se detalla en la información disponible. La arquitectura subyacente es un transformer decoder-only estándar de 7B, compatible con transformers y con llama.cpp a través de los GGUF publicados.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente con el idioma en, por lo que su uso previsto es la generación de texto en inglés.
- Razonamiento y conversación: al ser un merge de modelos fine-tuneados con DPO y preferencias, se espera capacidad de seguir instrucciones y mantener diálogos multi-turno, aunque no hay evaluación publicada que lo confirme.
- Código y matemáticas: no disponible; no se documentan capacidades específicas de programación o cálculo en la información proporcionada.
- Tool calling / function calling: no disponible; no se menciona soporte explícito.
- Agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, thinking mode): no disponible; no se documentan.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantización Q4_K_M (4,5 GB) el modelo cabe en GPUs de consumo de 8 GB y permite levantar un chatbot en inglés con llama.cpp u Ollama para pruebas de concepto sin coste de API.
- Evaluación de merges comunitarios: investigadores que estudian técnicas de fusión de pesos (ties, SLERP, DARE) pueden usar este GGUF como referencia práctica para comparar el comportamiento de un merge frente a sus modelos de origen.
- Generación de texto en pipelines offline: al ser un GGUF de 7B, se puede desplegar en entornos sin conexión o con requisitos de privacidad, ejecutando inferencia local sobre documentos en inglés.
- Fine-tuning ligero sobre la versión base: aunque el repo publica GGUF, el modelo base mayacinka/yam-jom-7B-ties en safetensors puede servir como punto de partida para LoRA en tareas específicas en inglés.
- Experimentación educativa con cuantizaciones: la disponibilidad de 12 niveles de cuantización permite estudiar el compromiso entre tamaño, velocidad y perplejidad en un mismo modelo.
- Benchmarking de infraestructura de inferencia: útil para medir throughput y latencia de llama.cpp, Ollama o vLLM (si soporta GGUF) en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,8 GB; Q3_K_M ~3,6 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. Añadir margen para el contexto KV cache (aproximadamente 1-2 GB adicionales según longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 solo si se busca throughput elevado con f16 o Q8_0.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 4 GB hasta Q8_0 en GPUs de 8-10 GB; f16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yam-jom-7B-ties-GGUF (este) | 7,24B | no disponible | Apache 2.0 | GGUF | Merge ties de dos fine-tunes de 7B, solo inglés |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32k | Apache 2.0 | safetensors, GGUF | Modelo base de referencia con contexto largo documentado |
| Zephyr-7B-beta | 7,24B | 32k | MIT | safetensors, GGUF | Fine-tune con DPO, benchmarks públicos |
| OpenHermes-2.5-Mistral-7B | 7,24B | 32k | Apache 2.0 | safetensors, GGUF | Fine-tune orientado a instrucciones, ampliamente evaluado |

La comparación con estos modelos es orientativa: el modelo de esta ficha es un merge comunitario sin benchmarks publicados, mientras que las alternativas cuentan con evaluaciones abiertas y contextos documentados. La ventaja del merge es potencialmente combinar estilos de dos fine-tunes; la desventaja es la ausencia de garantías medibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge de modelos entrenados con datos web en inglés, es probable que herede sesgos de esos corpus, pero no hay análisis publicado.
- Riesgo de alucinación: no evaluado; los merges de pesos pueden degradar la coherencia respecto a los modelos de origen si la fusión no está bien calibrada.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está documentada, por lo que no se debe asumir una ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos de origen (eren23/ogno-monarch-jaskier-merge-7b-OH-PREF-DPO-v2 y yam-peleg/Experiment26-7B) por si imponen condiciones adicionales.
- Caveat para producción: sin benchmarks ni evaluación de calidad, no se recomienda desplegar en producción sin una validación propia en la tarea objetivo; el número de descargas (117) y likes (0) indica adopción muy baja.
- Las cuantizaciones Q3_K_M y otras de baja calidad pueden degradar notablemente la perplejidad; el autor recomienda Q4_K_S o Q4_K_M para uso general y Q8_0 para máxima calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/yam-jom-7B-ties-GGUF
- Modelo base (safetensors): https://huggingface.co/mayacinka/yam-jom-7B-ties
- Modelo de origen 1: https://huggingface.co/eren23/ogno-monarch-jaskier-merge-7b-OH-PREF-DPO-v2
- Modelo de origen 2: https://huggingface.co/yam-peleg/Experiment26-7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#yam-jom-7B-ties-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
