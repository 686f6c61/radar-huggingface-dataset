# N0VALabs/N0VAQS-4

## Resumen

N0VAQS-4 es un ajuste fino experimental de tipo QLoRA sobre Qwen3-4B, desarrollado por N0VA Labs y publicado en Hugging Face. El modelo se distribuye unicamente en formato GGUF cuantizado a Q4_K_M, pensado para inferencia local con llama.cpp. Con 4.022.468.096 parametros (aproximadamente 4B), hereda la arquitectura transformer densa de la familia Qwen3, aunque el autor no detalla en la model card las caracteristicas completas de la arquitectura base.

El modelo se presenta como un asistente conversacional de texto con capacidades declaradas de conversacion general, asistencia de escritura, asistencia a programacion y respuesta a preguntas. El entrenamiento consistio en 2 epocas y 468 pasos con LoRA de rango 16 y alpha 32, un volumen muy reducido que sugiere un ajuste de estilo o comportamiento mas que una especializacion profunda.

Su relevancia actual es limitada y de nicho: se trata de un lanzamiento experimental con 228 descargas y 2 likes en el momento de la consulta, sin benchmarks publicados ni verificacion independiente. Resulta util como ejemplo de pipeline de ajuste fino y cuantizacion para despliegue local en hardware modesto, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-4B; detalles no disponibles en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de la model card usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | No disponible; se incluye el fichero `QWEN3-4B-LICENSE` de la licencia upstream y se advierte que la licencia del dataset de ajuste requiere verificacion aparte |
| Formato de pesos | GGUF (repo de 2,5 GB); etiquetado tambien como `transformers`, aunque no se detalla la presencia de safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4B parametros. Sobre esa base se aplico un ajuste fino QLoRA con rango 16, alpha 32, 2 epocas y 468 pasos de entrenamiento. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la tasa de aprendizaje u otros hiperparametros. Tampoco se documenta ninguna innovacion tecnica propia: el valor del lanzamiento esta en el pipeline de cuantizacion a Q4_K_M y su empaquetado para llama.cpp.

La model card menciona el flag `--reasoning off` en el comando de ejemplo, lo que sugiere que el modelo base incorpora modo de razonamiento con etiquetas think y que el ajuste o la configuracion recomendada lo desactiva para uso conversacional. No se aporta informacion sobre si el ajuste elimino o preservo esa capacidad.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a asistencia general.
- Asistencia de escritura: redaccion, reescritura y explicaciones.
- Asistencia a programacion, segun declara el autor, sin benchmarks que lo respalden.
- Explicaciones y respuesta a preguntas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso verificado.
- No se documentan capacidades multilingues explicitas.
- No se documentan capacidades de vision ni audio (modalidad texto unicamente).

## Casos de uso

- Prototipado local de asistentes conversacionales: con 4B parametros en Q4_K_M, el modelo cabe en equipos de consumo y permite iterar rapidamente sobre prompts y flujos de chat sin coste de API.
- Evaluacion de pipelines de ajuste fino: sirve como referencia practica de un flujo QLoRA sobre Qwen3-4B seguido de conversion a GGUF y cuantizacion Q4_K_M, replicable por equipos que quieran montar su propio proceso.
- Asistencia de escritura en herramientas de escritorio: integrable en editores o utilidades locales mediante llama.cpp, con contexto de trabajo de 2048 tokens segun el ejemplo del autor.
- Respuesta a preguntas sobre documentacion interna: para volumenes de contexto moderados, puede desplegarse en una maquina de desarrollo y alimentarse con fragmentos recuperados por un sistema RAG externo.
- Generacion de codigo de apoyo en entornos con requisitos de privacidad: al ejecutarse en local, evita enviar codigo a servicios externos, aunque la calidad en programacion no esta verificada.
- Base para experimentacion academica: util como punto de partida para comparar el efecto de ajustes QLoRA breves (468 pasos) frente al modelo base en tareas conversacionales.
- Chatbot de bajo coste en hardware integrado: con 2,5 GB de pesos, es viable en GPUs de gama media o incluso en CPU con llama.cpp, para demos y entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se han realizado pruebas interactivas iniciales y que no se han completado evaluaciones independientes exhaustivas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB con Q4_K_M, incluyendo overhead de contexto y cache KV para ventanas de 2048 tokens.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; una RTX 3060, RTX 4060 o superiores son suficientes. En A100 o H100 el modelo queda enormemente infrautilizado, aunque puede ejecutarse para servir multiples instancias.
- Cabe en GPU de consumo: si, en practicamente toda la gama actual con 6 GB o mas; tambien es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (soporte nativo del formato publicado); Ollama y otros runners compatibles con GGUF; vLLM y TGI no estan confirmados para este fichero GGUF concreto y requeririan pesos en safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| N0VAQS-4 | ~4B | No disponible (ejemplo con 2048) | GGUF Q4_K_M | No disponible (upstream Qwen3-4B incluida) | Ajuste QLoRA experimental, sin benchmarks |
| Qwen3-4B (base) | ~4B | No disponible en esta ficha | Multiples (safetensors, GGUF) | Licencia Apache 2.0 segun el proyecto Qwen (verificar en el repo oficial) | Modelo upstream, con benchmarks publicados por el autor original |
| Llama 3.2 3B | ~3B | 128K segun documentacion del autor | Multiples | Licencia comunitaria Llama | Alternativa de tamano similar con ecosistema amplio |
| Phi-3.5-mini | ~3,8B | 128K segun documentacion del autor | Multiples | Licencia MIT | Enfocado a razonamiento y codigo, con evaluaciones publicadas |

La comparativa se limita a parametros y disponibilidad: para N0VAQS-4 no existen datos de rendimiento publicados que permitan una comparacion cuantitativa justa con estos modelos.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte que las respuestas pueden ser inexactas, incompletas o repetitivas.
- Ausencia total de benchmarks publicados; no hay evidencia cuantitativa de calidad frente al modelo base.
- Riesgo elevado de alucinacion no caracterizado, al no haberse realizado evaluaciones de fidelidad.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste ni procesos de alineacion.
- Idiomas soportados no declarados; el comportamiento fuera del ingles o del chino (idiomas principales de Qwen3) es incierto.
- Licencia no disponible de forma explicita: se incluye la licencia upstream de Qwen3-4B, pero el autor advierte que los permisos del dataset de ajuste y su redistribucion requieren verificacion separada. No debe asumirse uso comercial sin revisar ambos aspectos.
- Contexto practico limitado en el ejemplo del autor (2048 tokens); no se confirma la ventana nativa del modelo base ni si el ajuste la preserva.
- Volumen de entrenamiento muy reducido (468 pasos), lo que limita la profundidad del ajuste y hace probable que el comportamiento sea cercano al del modelo base con cambios de estilo.
- No se documenta soporte de tool calling ni de agentes, lo que descarta su uso en pipelines que dependan de esas capacidades sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/N0VALabs/N0VAQS-4
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales del autor.
