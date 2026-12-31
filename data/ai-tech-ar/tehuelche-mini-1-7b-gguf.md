# AI-Tech-AR/Tehuelche-mini-1.7B-GGUF

## Resumen

Tehuelche-mini 1.7B es un modelo de lenguaje ajustado para consulta de documentos en español mediante RAG (retrieval-augmented generation). Lo desarrolla AI-Tech (Argentina) dentro de su ecosistema AR.T.L.A.S., y la versión publicada en este repositorio corresponde a los pesos cuantizados en formato GGUF. El modelo se obtiene a partir de Qwen3-1.7B mediante un ajuste LoRA (rango 32) fusionado en los pesos, por lo que hereda la arquitectura transformer solo-decodificador de 28 capas y 1.700 millones de parámetros del modelo base.

Su propuesta es específica: responder únicamente con lo que dicen los fragmentos recuperados, citar de qué fragmento procede cada dato y señalar explícitamente cuándo la respuesta no aparece en la evidencia. Con solo 1.700 millones de parámetros y archivos GGUF de alrededor de 1,1 GB en Q4_K_M, el modelo está pensado para ejecutarse en ordenadores portátiles y entornos de bajos recursos, un segmento donde las alternativas RAG suelen exigir hardware muy superior.

La relevancia en el momento de publicación es doble: por un lado, cubre el hueco de modelos de citación fiable en español con licencia CC-BY-SA-4.0 y uso comercial permitido; por otro, su carácter compacto y su integración con llama.cpp y Ollama lo hacen desplegable sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo-decodificador (base Qwen3-1.7B, 28 capas) |
| Parametros totales | 1.700 M (dato de la model card; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aprox. 1,1 GB) y Q8_0 |
| Idiomas soportados | Español (es) |
| Licencia | CC-BY-SA-4.0 (base Qwen3-1.7B bajo Apache-2.0) |
| Formato de pesos | GGUF (repositorio de cuantizacion); safetensors en el repositorio base AI-Tech-AR/Tehuelche-mini-1.7B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer de solo decodificador de 28 capas y 1.700 millones de parámetros distribuido por Alibaba bajo Apache-2.0. Sobre ese base se aplica un ajuste LoRA de rango 32 en las capas de atención y MLP, posteriormente fusionado en los pesos finales, de forma que la inferencia no presenta sobrecoste ni módulos adicionales.

Los datos de ajuste comprenden 22.293 conversaciones: preguntas sobre documentos con SQAC (12.000 ejemplos) y RAG_Multilingual (624 ejemplos filtrados en español), preguntas sobre documentos institucionales ficticios generados para el entrenamiento (7.000), conversación general (2.500, con Aya Dataset y OASST2) e identidad. El razonamiento viene desactivado por defecto; se activa cuando el mensaje incluye la etiqueta `/think` o el parámetro `enable_thinking=true`. El modelo maneja cuatro formatos de AR.T.L.A.S.: Nexus (`[Fragmento n]`), agentes, AR.T.L.A.S. RAG (`[n]`) y RAG como proveedor de Nexus.

## Capacidades

- Generación de texto en español orientada a preguntas sobre documentos recuperados.
- Citación por fragmento: indica de qué fragmento extrae cada dato y avisa cuando la información no está en el contexto.
- Modo de razonamiento opcional mediante `/think` o `enable_thinking=true`; por defecto responde de forma rápida sin razonamiento.
- Soporte de cuatro formatos de integración RAG: Nexus (`[Fragmento n]`), agentes, AR.T.L.A.S. RAG (`[n]`) y RAG como proveedor de Nexus.
- Conversación general e identidad, entrenadas con un subconjunto de 2.500 conversaciones.
- Ejecución local mediante llama.cpp, Ollama y Transformers.
- No se indica soporte de tool calling, visión, audio ni capacidades agenticas multipaso más allá de los formatos de agentes mencionados.

## Casos de uso

- Atención al cliente sobre manuales y bases de conocimiento internas: el modelo responde citando el fragmento exacto, lo que permite auditar la respuesta contra la fuente antes de mostrarla al usuario.
- Asistentes documentales en administraciones públicas: con datos de SQAC y licencia CC-BY-SA-4.0, encaja en entornos donde la trazabilidad de la fuente es un requisito legal.
- Búsqueda semántica con generación aumentada en intranets corporativas: se integra en pipelines existentes con el formato `[n]`, que ya devuelve citas numeradas listas para enlazar al documento.
- Prototipado rápido de un asistente RAG en un portátil: el archivo Q4_K_M de unos 1,1 GB permite crear una demo completa sin GPU dedicada, iterando sobre el prompt y la estrategia de recuperación.
- Análisis de documentación técnica y normativa en español: el modelo prioriza la extracción citada sobre el recuerdo, reduciendo afirmaciones sin respaldo cuando la información es extensa.
- Sistemas de soporte a agentes con referencias verificables: el formato de agentes de AR.T.L.A.S. permite encadenar la respuesta con la consulta al fragmento original para generar un informe reproducible.
- Filtrado y verificación de respuestas: como el modelo señala cuándo la respuesta no está en la evidencia, sirve como primera capa de control para marcar consultas que requieren revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no existe una prueba evaluada y que los documentos institucionales utilizados proceden de un conjunto reservado ficticio, no empleado en el entrenamiento; el detalle se remite a un archivo `prueba.md` del repositorio base.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB para Q4_K_M con overhead adicional de contexto; Q8_0 requiere entre 1,8 y 2 GB aproximadamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM resulta suficiente; también es viable en hardware muy modesto y en CPU.
- Cabe en GPU de consumo: sí, en GPUs de gama de entrada y en portátiles con memoria integrada, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (con `Modelfile`), los formatos de AR.T.L.A.S. RAG y Nexus, y Transformers con el repositorio base.
- Latencia y throughput: no disponible; la model card no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tehuelche-mini 1.7B | 1.700 M | No disponible | RAG con citacion en español | CC-BY-SA-4.0 | Hugging Face (GGUF y safetensors), Ollama |
| Qwen3-1.7B (base) | 1.700 M | No disponible | Generacion general multilingue | Apache-2.0 | Hugging Face, amplia comunidad |
| Llama 3.2 1B | No disponible en esta ficha | No disponible | Generacion general | Llama License | Hugging Face, Ollama |
| Gemma 2 2B | No disponible en esta ficha | No disponible | Generacion general | Gemma Terms | Hugging Face, Ollama |

La diferencia clave frente a los modelos generales de tamaño similar es la especialización: Tehuelche-mini añade formato de citas y comportamiento de abstención, a cambio de abandonar el multilingue y heredar la cláusula de compartir igual de CC-BY-SA-4.0.

## Limitaciones y advertencias

- Es un modelo pequeño: rinde mejor buscando y citando información en los documentos aportados que razonando o respondiendo de memoria. La propia model card recomienda verificar las respuestas importantes en el documento citado.
- Riesgo de alucinación inherente a un modelo de 1.700 M; el modo sin razonamiento por defecto reduce latencia pero también puede aumentar imprecisiones.
- Sesgos conocidos: no disponibles; al entrenarse con SQAC y RAG_Multilingual, y con documentos institucionales ficticios, el dominio de entrada está sesgado hacia esos formatos.
- Limitación de idioma: la model card declara únicamente español; el comportamiento fuera del español no está documentado.
- Licencia CC-BY-SA-4.0: permite uso comercial y redistribución, pero exige citar autoría (AI-Tech · AR.T.L.A.S.) y fuentes, y las versiones modificadas distribuidas deben compartirse con la misma licencia.
- El modelo base Qwen3-1.7B está bajo Apache-2.0; el archivo `LICENSE-Qwen3` acompaña a la distribución y sus condiciones también aplican.
- No hay benchmarks públicos verificables, por lo que las estimaciones de calidad en producción deben obtenerse con pruebas propias.
- La ventana de contexto no está documentada; conviene no asumir ventanas largas sin verificarlo.
- El repositorio de cuantizacion concreto (GGUF) registra 0 descargas y 0 likes en el momento de la publicación, por lo que no existe validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AI-Tech-AR/Tehuelche-mini-1.7B-GGUF
- Repositorio base en Transformers: https://huggingface.co/AI-Tech-AR/Tehuelche-mini-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Web de AI-Tech: https://ai-tech.ar
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PEFT: https://github.com/huggingface/peft
- Dataset SQAC: https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC
- Dataset RAG_Multilingual: https://huggingface.co/datasets/projecte-aina/RAG_Multilingual
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
