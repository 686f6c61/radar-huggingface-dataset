# mradermacher/Goofyix-1.1-Roast-GGUF

## Resumen

Goofyix-1.1-Roast es un modelo de lenguaje conversacional afinado mediante LoRA sobre una base de la familia Qwen 3.5, orientado a la generacion de respuestas con tono humoristico y burlon ("roast"). El modelo original lo desarrolla Convergent-ch y esta version concreta es una cuantizacion estatica en formato GGUF publicada por mradermacher, un conocido distribuidor de cuantizaciones para el ecosistema llama.cpp.

Con aproximadamente 752 millones de parametros totales, se trata de un modelo de escala pequena disenado para ejecucion en hardware modesto, incluido CPU. Su proposito no es el razonamiento general ni la generacion de codigo, sino un caso de uso de entretenimiento: producir respuestas ingeniosas y punzantes en conversaciones en ingles.

La relevancia de esta ficha radica en su valor como ejemplo de fine-tuning especializado y de distribucion en multiples niveles de cuantizacion (desde Q2_K hasta f16), lo que permite desplegarlo en entornos con recursos muy limitados. La informacion disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es escasa, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, segun tags del autor); detalles no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Convergent-ch/Goofyix-1.1-Roast, un fine-tune mediante LoRA sobre una base etiquetada como "qwen3.5". Los tags indican que se trata de un ajuste orientado a conversacion con tono de "roast" y caracter "goofy" (gracioso). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta version publicada por mradermacher es una conversion a GGUF del modelo base, con cuantizaciones estaticas generadas mediante llama.cpp. El autor indica que las cuantizaciones ponderadas con imatrix no estan disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional en ingles con tono humoristico y burlon.
- Respuestas de "roast" orientadas a entretenimiento, no a asistencia seria.
- Conversacion multi-turno (pipeline declarado como conversational).
- Capacidad de razonamiento general, codigo y matematicas: no documentada; probablemente limitada por el tamano y la especializacion del fine-tune.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.

## Casos de uso

- Entretenimiento conversacional: integrar el modelo en un bot de chat cuyo objetivo sea responder con ingenio y mordacidad; su fine-tune especifico lo hace adecuado frente a modelos generalistas para este nicho.
- Generacion de contenido para redes sociales: producir respuestas ingeniosas y comentarios punzantes para publicaciones, con revision humana posterior.
- Prototipado de aplicaciones de chat en local: su tamano (menos de 1 GB en Q4) permite iterar rapidamente en portatiles sin GPU dedicada.
- Educacion sobre fine-tuning: sirve como ejemplo practico de adaptacion LoRA sobre una base pequena y de su distribucion en GGUF para estudiar el proceso.
- Pruebas de pipelines llama.cpp / Ollama: util para validar flujos de inferencia, carga de cuantizaciones y plantillas de chat en entornos de desarrollo.
- Filtro de creatividad en juegos o demos: generar dialogos con personalidad agresiva o comica para personajes no jugadores en prototipos.
- Evaluacion de seguridad y moderacion: emplearlo como caso controlado para probar sistemas de filtrado de lenguaje ofensivo, dado su sesgo hacia respuestas mordaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB en cuantizaciones Q2 a Q8; en torno a 1,6 GB en f16 (mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia en hardware consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Goofyix-1.1-Roast (este) | ~752 M | no disponible | Apache 2.0 | GGUF / safetensors | Fine-tune de roast sobre Qwen 3.5 |
| Qwen2.5-0.5B-Instruct | ~494 M | 32 K (segun version) | Apache 2.0 | safetensors, GGUF | Base generalista pequena; no especializada en roast |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 K (segun version) | Apache 2.0 | safetensors, GGUF | Mayor capacidad general, mas recursos |
| TinyLlama-1.1B-Chat | ~1,1 B | 2 K | Apache 2.0 | safetensors, GGUF | Base conversacional pequena; sin especializacion |

Los datos de contexto y rendimiento de los modelos comparables deben verificarse en sus fichas oficiales; la comparacion se ofrece como referencia de categoria y no como evaluacion medida.

## Limitaciones y advertencias

- Especializacion estrecha: el fine-tune esta orientado a "roast"; su rendimiento en tareas serias (codigo, matematicas, razonamiento) no esta documentado y probablemente sea limitado.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de lenguaje ofensivo: el proposito del modelo implica respuestas mordaces; no es adecuado para atencion al cliente ni entornos donde se espere neutralidad.
- Alucinacion: al ser un modelo pequeno y especializado, la probabilidad de generar afirmaciones incorrectas es alta; no debe usarse como fuente de informacion.
- Sesgos: no se documentan evaluaciones de sesgo; los fine-tunes de este tipo pueden amplificar estereotipos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del contenido generado y de su adecuacion legal.
- Contexto: no se especifica la longitud de contexto; no debe asumirse una ventana amplia.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Goofyix-1.1-Roast-GGUF
- Modelo base: https://huggingface.co/Convergent-ch/Goofyix-1.1-Roast
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Goofyix-1.1-Roast-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
