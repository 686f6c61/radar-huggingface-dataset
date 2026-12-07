# minas2025/LFM3-1.7B-OPUS55-FRONTEND-CODER-heretic-GGUF

## Resumen

LFM3-1.7B-OPUS55-FRONTEND-CODER-heretic-GGUF es una distribucion en formato GGUF de un ajuste fino del modelo LiquidAI/LFM3-1.7B, orientado a generacion de codigo y, en particular, a desarrollo frontend. El autor del repositorio es el usuario minas2025, que publica una coleccion de cuantizaciones de un checkpoint previamente procesado con la tecnica denominada "Heretic" (un procedimiento de ablacion que elimina comportamientos de rechazo o censura en modelos alineados). El modelo base lo desarrolla Liquid AI.

El modelo resuelve el problema de disponer de un asistente de codigo ligero (1.728.801.600 parametros, es decir, unos 1.700 millones) que pueda ejecutarse en hardware modesto mediante llama.cpp. Su interes practico radica en la combinacion de tres factores: tamano reducido, un ajuste especifico para tareas de frontend (HTML, CSS, Tailwind, JavaScript) y una bateria amplia de cuantizaciones que van desde F32 hasta formatos ternarios (TQ1_0, TQ2_0) e importance-matrix (IQ1_S a IQ4_XS).

La relevancia es limitada pero concreta: no es un modelo puntero en benchmarks, sino una pieza de infraestructura para desarrolladores que necesitan un generador de codigo local, sin dependencia de API, que quepa en GPUs de consumo. El repositorio ocupa 73,2 GB en total por acumular decenas de variantes de cuantizacion del mismo checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S, Q2_0, Q1_0, IQ4_XS, IQ4_NL, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, TQ1_0, TQ2_0 |
| Idiomas soportados | en (ingles) |
| Licencia | other (se rige por la licencia del modelo base y de los datos de entrenamiento) |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en el GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la informacion proporcionada. La model card del repositorio unicamente identifica el checkpoint como un ajuste fino de ese modelo base, procesado posteriormente con "Heretic ARA" antes de la conversion a GGUF. El procedimiento Heretic se aplico sobre los pesos en FP16 y, a partir de ese FP16 procesado, se regeneraron tanto la version FP16 como todas las cuantizaciones.

El ajuste fino esta orientado a codigo y frontend, segun indican el nombre del checkpoint y la etiqueta `frontend`. No se especifican en la model card el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica explicitamente que el modelo no ha recibido ajuste de seguridad ("not safety-tuned") y que el proceso Heretic se ejecuto en una unica prueba sobre CPU con la puntuacion desactivada. Las cuantizaciones de tipo IQ emplean matrices de importancia (imatrix), segun la etiqueta del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat embebida en el GGUF.
- Generacion de codigo orientada a frontend: el nombre del checkpoint y la consulta de ejemplo de la model card ("Build a responsive navbar in Tailwind") apuntan a HTML, CSS, Tailwind y JavaScript.
- Ejecucion local mediante llama.cpp, sin dependencia de servicios externos.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servir el modelo a traves de interfaces compatibles con la API de OpenAI.
- No consta soporte de tool calling ni de function calling en la informacion disponible.
- No consta soporte de agentes ni de razonamiento multi-paso explicito.
- No consta capacidad de vision, audio ni modo de razonamiento extendido.
- Multilingue: limitado a ingles segun el campo `language` de la model card.

## Casos de uso

- Prototipado rapido de interfaces: el modelo puede generar estructuras de navbar, formularios y componentes Tailwind a partir de una descripcion en lenguaje natural, lo que acelera el arranque de maquetas en equipos pequenos.
- Autocompletado de codigo en el editor: al ejecutarse con llama.cpp en local, puede integrarse en plugins de editor para sugerencias de fragmentos HTML/CSS sin enviar codigo a terceros.
- Generacion de snippets en pipelines de documentacion: util para producir ejemplos de componentes en guias internas o en la documentacion de un design system.
- Asistente de codigo offline en entornos restringidos: al no requerir conexion, encaja en equipos con requisitos de confidencialidad donde no se permite usar APIs externas.
- Servicio ligero compatible con la API de OpenAI: mediante la etiqueta `endpoints_compatible` puede desplegarse como backend de pruebas para aplicaciones que ya consumen esa interfaz.
- Experimentacion con cuantizaciones extremas: el repositorio incluye formatos IQ1, IQ2 y ternarios, lo que permite estudiar la degradacion de calidad de un modelo de 1.7B en regimenes de muy baja precision.
- Base para ajustes finos posteriores: al ser un checkpoint pequeno y con licencia permisiva segun el modelo base, sirve como punto de partida para fine-tunes especificos de dominio frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card advierte que el modelo "no es lider en benchmarks" ("not a benchmark leader"), sin aportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M (unos 1.0-1.1 GB para 1.7B parametros a 4 bits), en torno a 1.8-2 GB en Q8_0 y unos 3.5 GB en F16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; las cuantizaciones IQ1/IQ2 y ternarias permiten incluso ejecucion en CPU con poca RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI gracias a la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera una generacion muy rapida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-OPUS55-FRONTEND-CODER-heretic (este) | 1.728.801.600 | no disponible | other | GGUF en Hugging Face | Ajuste frontend, sin safety tuning |
| LiquidAI/LFM3-1.7B | 1.728.801.600 | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| Qwen2.5-Coder-1.5B | 1.500 millones aprox. | no disponible en esta ficha | Apache 2.0 (segun su model card) | Hugging Face, GGUF | Alternativa de codigo de tamano similar |
| DeepSeek-Coder-1.3B | 1.300 millones aprox. | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Alternativa de codigo de tamano similar |

Los datos de los modelos alternativos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards antes de usarse en produccion.

## Limitaciones y advertencias

- Tamano reducido: con 1.7B parametros, el modelo no compite en benchmarks con modelos de mayor escala; la propia model card lo reconoce.
- Alucinacion de APIs: la model card advierte que puede inventar APIs y producir codigo invalido.
- Sin ajuste de seguridad: el proceso Heretic elimina comportamientos de rechazo, por lo que el modelo puede generar contenido que un modelo alineado rechazaria. No debe exponerse directamente a usuarios finales sin filtros.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Licencia: "other", sujeta a la licencia del modelo base y de los datos de entrenamiento; la model card no concede derechos adicionales. Es imprescindible revisar la licencia de LiquidAI/LFM3-1.7B antes de uso comercial.
- Proceso Heretic ejecutado en una unica prueba sobre CPU con puntuacion desactivada, lo que reduce la confianza en la calidad del procesamiento.
- Contexto: no se documenta la longitud de ventana, lo que impide planificar tareas de contexto largo.
- Repositorio de 73,2 GB: la descarga completa es costosa; conviene descargar solo el archivo de cuantizacion necesario.
- Sin datos de benchmarks publicados, la evaluacion de calidad debe hacerse mediante pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minas2025/LFM3-1.7B-OPUS55-FRONTEND-CODER-heretic-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio referenciado en la model card (mismo ID): https://huggingface.co/minas2025/LFM3-1.7B-OPUS55-FRONTEND-CODER-heretic-GGUF
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este checkpoint.
