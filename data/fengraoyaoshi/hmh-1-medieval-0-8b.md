# fengraoyaoshi/HMH-1-Medieval-0.8B

## Resumen

HMH-1-Medieval-0.8B es un modelo de generacion de texto de 0,8 mil millones de parametros publicado por el usuario fengraoyaoshi en Hugging Face. Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-0.8B-Base, especializado en tematica medieval y roleplay conversacional. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con endpoints de inferencia.

El modelo esta orientado a generacion de texto conversacional con un estilo tematico concreto (medieval), lo que lo hace util para proyectos de narrativa interactiva, juegos de rol por texto y personajes con voz historica. Al estar construido sobre la arquitectura Qwen3.5, hereda las capacidades del modelo base en cuanto a generacion de texto y conversacion multi-turno, aunque la informacion publicada sobre el ajuste es muy limitada.

La relevancia de este modelo radica en su tamano reducido (0,8B), que permite ejecutarlo en hardware de consumo, y en su especializacion tematica, que puede resultar atractiva para desarrolladores que necesitan un modelo ligero con un tono narrativo concreto sin recurrir a modelos de mayor tamano. La licencia declarada en los tags es Apache 2.0, aunque el campo de licencia de la ficha aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 0,8B (aproximadamente 800 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otras no publicadas) |
| Idiomas soportados | zh, en (segun tags); no disponibles en la ficha |
| Licencia | Apache 2.0 (segun tags); campo de licencia no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 en su variante de texto (qwen3_5_text), un transformer decoder-only de 0,8 mil millones de parametros. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) sobre el modelo base Qwen/Qwen3.5-0.8B-Base, segun indican los tags del repositorio. Esto implica que el modelo conserva la estructura y los pesos del base y anade adaptadores de bajo rango entrenados para la tematica medieval y el roleplay.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se documentan innovaciones tecnicas especificas del ajuste. La informacion publicada se limita a los metadatos del repositorio, sin model card detallada ni paper asociado.

## Capacidades

- Generacion de texto conversacional en estilo medieval y roleplay.
- Conversacion multi-turno (capacidad heredada del modelo base Qwen3.5).
- Soporte multilingue limitado a chino (zh) e ingles (en) segun los tags.
- Capacidad de generacion de texto general, aunque el ajuste LoRA puede sesgar el estilo hacia el registro medieval.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- El modelo es text-only.

## Casos de uso

- Narrativa interactiva y juegos de rol por texto: el modelo puede encarnar personajes con registro medieval y mantener conversaciones multi-turno, gracias a su ajuste especifico en roleplay y a la ventana de contexto heredada del base.
- Generacion de dialogos para videojuegos: util para prototipar NPC con voz historica en un entorno de desarrollo ligero, ya que el modelo cabe en GPU de consumo.
- Chatbots tematicos para eventos o experiencias educativas: permite crear asistentes con ambientacion medieval para ferias, museos o actividades escolares sin depender de APIs externas.
- Escritura creativa asistida: ayuda a redactar relatos, cartas o documentos con estilo medieval, aprovechando el sesgo estilistico del ajuste.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 0,8B, permite iterar en local con transformers y desplegar en endpoints compatibles.
- Generacion de contenido para mods o proyectos de rol online: puede integrarse en pipelines de generacion de texto para comunidades de roleplay que necesiten un modelo ligero y autoalojado.
- Filtrado o generacion de respuestas en entornos con recursos limitados: adecuado para aplicaciones edge o entornos sin GPU dedicada, siempre que se cuantice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16 (0,8B parametros), alrededor de 0,8-1 GB en cuantizacion de 8 bits y menos de 1 GB en cuantizaciones de 4 bits, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien cabe en GPUs integradas o CPU con llama.cpp si se convierte a GGUF.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI son viables si se generan los formatos correspondientes, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HMH-1-Medieval-0.8B | 0,8B | no disponible | Apache 2.0 (segun tags) | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | no disponible | Hugging Face |
| Modelos de roleplay de 0,5-1B (genericos) | 0,5-1B | variable | variable | Hugging Face |

La comparativa directa con alternativas de roleplay de tamano similar no esta documentada en la informacion disponible. El principal punto de comparacion es el modelo base Qwen3.5-0.8B, del que hereda arquitectura y capacidades generales, con la diferencia del ajuste LoRA tematico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste tematico medieval, puede reproducir estereotipos historicos o de genero propios del registro.
- Riesgo de alucinacion: presente, como en cualquier modelo de 0,8B; la capacidad de razonamiento y factualidad es limitada por el tamano.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; el soporte de castellano no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: los tags indican Apache 2.0, pero el campo de licencia de la ficha aparece como no disponible; conviene verificar antes de uso comercial.
- Caveats para produccion: no hay model card detallada, ni benchmarks, ni cuantizaciones oficiales; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad. Se recomienda evaluacion propia antes de desplegar.
- El ajuste LoRA puede degradar capacidades generales del base fuera del dominio medieval.

## Enlaces

- Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-1-Medieval-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
