# mradermacher/CherryPit-1.3-2B-GGUF

## Resumen

CherryPit-1.3-2B-GGUF es la version cuantizada en formato GGUF del modelo CherryPit-1.3-2B, un modelo de lenguaje de pequeno tamano (2.516.756.480 parametros, aproximadamente 2,5 mil millones) desarrollado por DRUPEs y publicado originalmente como DRUPEs/CherryPit-1.2-2B. Esta version concreta la ha generado mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y esta pensada para inferencia en dispositivos locales y entornos con recursos limitados ("on-device").

El modelo se presenta como un merge (fusion de pesos) orientado a tareas de codigo, desarrollo web, matematicas, razonamiento y tool calling. La etiqueta "minicpm" en sus tags sugiere que la arquitectura subyacente deriva de la familia MiniCPM, aunque la model card no detalla explicitamente la arquitectura base. Su licencia Apache 2.0 lo hace atractivo para uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece un modelo compacto, cuantizado en multiples niveles (desde Q2_K de 1,1 GB hasta f16 de 5,1 GB), lo que permite desplegarlo en hardware de consumo. Sin embargo, la informacion publica disponible es muy limitada: no hay datos de contexto, benchmarks ni detalles de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los tags sugieren base MiniCPM, sin confirmar) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | ingles (segun el campo `language` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original probablemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo base DRUPEs/CherryPit-1.2-2B es un merge de pesos, segun el tag "merge", y los tags incluyen "minicpm", lo que apunta a que la arquitectura subyacente podria derivar de la familia MiniCPM, pero no hay confirmacion explicita. El numero de parametros (2,5 B) encaja con un transformer decoder-only de pequeno tamano.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. La model card de esta version GGUF es meramente una ficha de cuantizacion generada por mradermacher, que remite al modelo original para detalles. Las cuantizaciones son "static quants" (sin imatrix ni weighted quants), segun indica el propio autor.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Generacion de codigo y asistencia en desarrollo web (tags "code", "coding", "web-development").
- Razonamiento matematico (tags "math", "reasoning").
- Tool calling / function calling (tag "tool-calling").
- Orientado a inferencia en dispositivo ("on-device") y modelos de lenguaje pequenos ("small-language-model").
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede autocompletar y generar fragmentos de codigo en un IDE o editor, ejecutandose en una GPU de consumo gracias a sus cuantizaciones de 1,6-2,2 GB (Q4_K_S a Q6_K).
- Desarrollo web asistido: generacion de HTML, CSS y JavaScript para prototipado rapido, aprovechando la orientacion del modelo a "web-development".
- Tool calling en agentes ligeros: su soporte de function calling permite integrarlo en pipelines de automatizacion donde el modelo decide que herramienta invocar, con bajo coste de inferencia.
- Razonamiento matematico basico: resolucion de problemas aritmeticos y algebraicos sencillos en entornos educativos o de calculo asistido, siempre con verificacion humana.
- Chatbot de atencion al cliente en edge: despliegue en dispositivos con recursos limitados (Raspberry Pi, mini-PC, moviles de gama alta) para conversaciones multi-turno en ingles.
- Prototipado rapido de aplicaciones LLM: al ser un modelo de 2,5 B con licencia Apache 2.0, sirve para validar pipelines de RAG o agentes antes de escalar a modelos mayores.
- Inferencia offline y privacidad: al ejecutarse localmente con llama.cpp u Ollama, permite procesar datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,1 GB
  - Q4_K_M: ~1,7 GB
  - Q6_K: ~2,2 GB
  - Q8_0: ~2,8 GB
  - f16: ~5,1 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060/4060 o superiores para Q8_0 con contexto amplio; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (GTX 1060 6 GB, RTX 3050, RTX 4060, etc.) e incluso en CPU con llama.cpp para cuantizaciones Q4 y menores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por el tamano se espera alta velocidad en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CherryPit-1.3-2B-GGUF | ~2,5 B | no disponible | Apache 2.0 | GGUF | Merge orientado a codigo y tool calling |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K (tipico) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, benchmarks publicos |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | safetensors, GGUF | Modelo pequeno generalista de Hugging Face |
| MiniCPM-2B | ~2,4 B | 4 K (tipico) | Apache 2.0 | safetensors, GGUF | Base probable de este merge |

Nota: los datos de contexto y rendimiento de los modelos comparables son orientativos y no se han verificado contra la informacion proporcionada en esta ficha; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay model card detallada del modelo original en la informacion proporcionada, lo que dificulta evaluar su calidad real.
- Solo ingles: el campo `language` de la model card indica unicamente ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: al ser un modelo de 2,5 B, la tasa de alucinacion en tareas de razonamiento complejo o conocimiento factual sera previsiblemente alta.
- Cuantizaciones estaticas: el autor indica que no hay weighted/imatrix quants, por lo que las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento.
- Es un merge: los merges de pesos pueden heredar sesgos y comportamientos erraticos de los modelos originales sin un fine-tuning posterior que los corrija.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base original (DRUPEs/CherryPit-1.2-2B) mantiene la misma licencia y no impone restricciones adicionales.
- Sin benchmarks: no se puede comparar objetivamente su rendimiento con alternativas; se recomienda evaluacion propia antes de produccion.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que limita el diseno de aplicaciones con ventanas largas.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/CherryPit-1.3-2B-GGUF
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Pagina de descargas del autor: https://hf.tst.eu/model#CherryPit-1.3-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
