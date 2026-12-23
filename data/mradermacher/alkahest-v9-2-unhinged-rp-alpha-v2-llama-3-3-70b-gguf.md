# mradermacher/Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B-GGUF

## Resumen

Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B-GGUF es la version cuantizada en formato GGUF del modelo Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B, un merge de modelos de 70.554.230.848 parametros (~70,6B) construido sobre la base de Llama 3.3 70B y orientado a roleplay conversacional sin restricciones ("unhinged RP"). El modelo original lo publica el usuario Darkhn-Graveyard y las cuantizaciones las genera mradermacher mediante herramientas de mergekit y conversion a GGUF.

La relevancia de esta ficha radica en que ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB) para poder ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o LM Studio, algo imposible con los pesos completos en precision original. El repositorio ocupa 481,3 GB e incluye todos los ficheros GGUF, con 118 descargas y 0 likes en el momento de la consulta.

Se trata de un modelo especializado en generacion de texto conversacional en ingles, sin datos publicados sobre benchmarks, licencia ni contexto maximo en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama 3.3 70B, fusionado con mergekit) |
| Parametros totales | 70.554.230.848 (~70,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo principal); el modelo base usa safetensors en transformers |
| Tamano del repo | 481,3 GB |
| Modelo base | Darkhn-Graveyard/Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un merge de modelos derivado de Llama 3.3 70B, creado con mergekit (etiquetas `mergekit` y `merge` en el repositorio). No se dispone de informacion sobre la composicion exacta del merge, los modelos fuente combinados ni los metodos de fusion empleados (SLERP, TIES, DARE, etc.). Tampoco se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o fine-tuning adicional.

La cuantizacion la realiza mradermacher con su pipeline habitual de conversion a GGUF, ofreciendo cuantizaciones estaticas en este repositorio y cuantizaciones ponderadas con imatrix en el repositorio `mradermacher/Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B-i1-GGUF`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y personajes sin restricciones ("unhinged RP").
- Conversaciones multi-turno con memoria de contexto (longitud concreta no disponible).
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible` en las etiquetas).
- Capacidad de seguir instrucciones y mantener personajes en escenarios de ficcion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.

## Casos de uso

- Roleplay conversacional: el modelo esta disenado especificamente para mantener personajes y narrativas interactivas sin las restricciones tipicas de los modelos alineados, lo que lo hace adecuado para plataformas de ficcion interactiva y juegos de texto.
- Generacion creativa de ficcion: puede emplearse para redactar escenas, dialogos y continuaciones narrativas con tono adulto o sin censura, aprovechando su orientacion "unhinged".
- Simulacion de personajes en entornos de investigacion: util para estudiar el comportamiento de modelos sin alineacion estricta en tareas de evaluacion de seguridad y sesgos.
- Chatbots de entretenimiento: integrable via endpoints compatibles con la API de OpenAI en aplicaciones de ocio conversacional.
- Prototipado de asistentes narrativos: su tamano de 70B y las cuantizaciones Q4_K_M (42,6 GB) permiten desplegarlo en servidores con una o dos GPU para experimentar con narrativa generativa.
- Analisis de estilos narrativos: puede usarse para generar corpus sinteticos de dialogo con estilos concretos y estudiar su calidad o coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~26,5 GB; Q3_K_S ~31 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,1 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB. A estas cifras hay que sumar el overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M o superiores se recomienda al menos 48 GB de VRAM (A6000, A100 80GB, H100, o configuraciones multi-GPU como 2x RTX 4090). Para Q2_K o Q3_K_S puede caber en una RTX 4090 de 24 GB con offload parcial a CPU.
- No cabe completo en GPU de consumo de 24 GB salvo con cuantizaciones muy agresivas y offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponibles. Dependeran fuertemente de la cuantizacion, el hardware y el offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B (este) | ~70,6B | no disponible | no disponible | GGUF en HF |
| Llama 3.3 70B Instruct (Meta) | 70B | 128K | Llama 3.3 Community License | Safetensors y GGUF |
| Otros merges RP de 70B (p. ej. variantes de Llama 3.3) | ~70B | variable | variable | GGUF en HF |

No se dispone de datos de rendimiento para comparar numericamente con alternativas. La comparativa se limita a parametros y disponibilidad; no hay informacion sobre contexto ni licencia del modelo evaluado.

## Limitaciones y advertencias

- El modelo esta orientado a roleplay "unhinged", lo que implica que probablemente no aplica filtros de seguridad estrictos; puede generar contenido adulto, ofensivo o inapropiado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base (Llama 3.3) y del merge original antes de usar en produccion.
- Al ser un merge no documentado, no se conocen los modelos fuente ni posibles sesgos heredados.
- El repositorio ocupa 481,3 GB; descargar todos los quants no es practico, conviene seleccionar solo el fichero necesario.
- Los quants Q6_K y Q8_0 estan divididos en dos partes (`.part1of2` y `.part2of2`), lo que requiere concatenarlos antes de usarlos.
- No se documenta longitud de contexto; no asumir 128K aunque el base sea Llama 3.3 70B sin confirmacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B-GGUF
- Modelo base: https://huggingface.co/Darkhn-Graveyard/Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B
- Quants imatrix: https://huggingface.co/mradermacher/Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Alkahest-V9.2-Unhinged-RP-Alpha-V2-Llama-3.3-70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
