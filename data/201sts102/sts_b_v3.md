# 201STS102/STS_B_V3

## Resumen

STS_B_V3 es un modelo de lenguaje de tipo texto, derivado del checkpoint `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, publicado por el usuario 201STS102. Se trata de un ajuste fino realizado en local y liberado automaticamente tras superar un examen fijo del proyecto, con pesos completos fusionados y una cuantizacion GGUF Q4_K_M lista para su uso en PocketPal y llama.cpp.

El modelo emplea una arquitectura Qwen3.5 de tipo Mixture of Experts (MoE) con aproximadamente 755 millones de parametros totales, de los cuales alrededor de 0,6 mil millones estarian activos por token segun la nomenclatura del modelo base. Esta orientado a tareas verificables de corta duracion: aritmetica, manejo de unidades, formato, instrucciones y conocimiento basico, ademas de conversacion breve en espanol e ingles.

Su relevancia es practica: se distribuye bajo licencia Apache 2.0, ocupa 2,1 GB en el repositorio y ofrece una variante GGUF cuantizada pensada para ejecucion en dispositivos moviles o equipos sin GPU dedicada, lo que lo hace accesible para prototipado rapido y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen3.5 MoE, segun modelo base) |
| Parametros totales | 755.465.024 |
| Parametros activos | ~0,6B (segun nomenclatura A0.6B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (disponible en el repo); pesos completos en safetensors |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un transformer de tipo Mixture of Experts con unos 755 millones de parametros totales y aproximadamente 0,6 mil millones activos por token. La familia Qwen3.5 emplea atencion estandar y capas de expertos dispersos, lo que permite mantener un coste de inferencia cercano al de un modelo denso de ~0,6B pese al mayor numero total de parametros.

El ajuste fino se realizo en local y el modelo se publico automaticamente tras superar el examen fijo del proyecto (73,33 %) y el examen de parafrasis (65,0 %). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El repo incluye pesos completos fusionados y una cuantizacion GGUF Q4_K_M.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, orientada a turnos breves.
- Aritmetica basica y operaciones con simbolos (puntuacion del 73,9 % en aritmetica y 91,7 % en simbolos en el examen del proyecto).
- Manejo de unidades (70,0 % en la categoria de unidades).
- Conocimiento basico (100,0 % en la categoria de conocimiento del examen fijo).
- Cumplimiento de formato (100,0 % en formato).
- Seguimiento de instrucciones sencillas (61,1 % en instrucciones).
- Razonamiento logico limitado (33,3 % en logica).
- Plantilla de chat compatible con `apply_chat_template` de transformers.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional breve en espanol: el modelo puede gestionar intercambios de pocos turnos con la plantilla de chat de transformers, adecuado para demos y prototipos de interfaz conversacional.
- Calculo aritmetico y conversion de unidades en el borde: con un 73,9 % en aritmetica y un 70,0 % en unidades, sirve para tareas acotadas de calculo simple en aplicaciones moviles via GGUF Q4_K_M.
- Formateo estructurado de respuestas: el 100,0 % en la categoria de formato lo hace util para generar salidas con estructura fija (listas, campos, plantillas) en pipelines ligeros.
- Clasificacion y parafraseo de textos cortos: el 65,0 % en el examen de parafrasis permite usarlo como componente de reescritura o normalizacion de frases en espanol.
- Despliegue en PocketPal AI: el repo incluye `STS_B_V3-Q4_K_M.gguf`, pensado para ejecutarse en dispositivos moviles sin GPU dedicada, ideal para pruebas de campo sin infraestructura.
- Filtrado y validacion de conocimiento basico: el 100,0 % en conocimiento en el examen del proyecto lo hace apto para responder preguntas factuales sencillas en un dominio controlado.
- Prototipado de agentes conversacionales de bajo coste: al ser Apache 2.0 y de 0,8B, puede integrarse en entornos de desarrollo sin restricciones de licencia para validar flujos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados del examen fijo del proyecto (no son benchmarks estandar como MMLU o HumanEval):

| Categoria | Puntuacion |
|---|---|
| Examen fijo global | 73,33 % |
| Examen de parafrasis | 65,0 % |
| Aritmetica | 73,9 % |
| Conocimiento | 100,0 % |
| Formato | 100,0 % |
| Instrucciones | 61,1 % |
| Logica | 33,3 % |
| Simbolos | 91,7 % |
| Unidades | 70,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en FP16/BF16 para los 755M de parametros; en torno a 0,5-0,7 GB con GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien cabe en Apple Silicon y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en dispositivos moviles via PocketPal.
- Opciones de despliegue: transformers, llama.cpp, PocketPal AI; no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_B_V3 | 755M totales, ~0,6B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen3.5-0.8B-MoE-A0.6B (modelo base) | ~0,8B totales, ~0,6B activos | No disponible | No disponible | Hugging Face |
| STS_B_V2 (version anterior) | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente sobre otros modelos comparables de la misma categoria para establecer una comparativa detallada.

## Limitaciones y advertencias

- Modelo pequeno (755M parametros totales) orientado a tareas verificables y conversacion breve; no es un asistente general.
- Razonamiento logico debil: 33,3 % en la categoria de logica del examen del proyecto.
- Seguimiento de instrucciones limitado: 61,1 % en la categoria de instrucciones.
- Riesgo de alucinacion en preguntas factuales fuera del dominio de entrenamiento, pese al 100,0 % en conocimiento del examen fijo.
- Contexto maximo no documentado; no se recomienda su uso en tareas que requieran ventanas largas.
- Soporte multilingue limitado a espanol e ingles.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica sin garantias ni soporte del autor.
- El ajuste fino se realizo en local y se publico automaticamente; no hay informacion sobre el dataset ni el proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_B_V3
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
