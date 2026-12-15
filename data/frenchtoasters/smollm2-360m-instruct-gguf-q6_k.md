# frenchtoasters/SmolLM2-360M-Instruct-GGUF-Q6_K

## Resumen

SmolLM2-360M-Instruct-GGUF-Q6_K es una cuantizacion en formato GGUF (Q6_K) del modelo SmolLM2-360M-Instruct desarrollado por HuggingFaceTB. Se trata de un espejo publicado por el usuario frenchtoasters de la conversion ya existente de unsloth, redistribuido para que el paquete de taller `paw-smollm2-360m` disponga de una fuente estable y sin restricciones de acceso del modelo base.

El modelo subyacente es un transformer decoder-only de 361.821.120 parametros, disenado para tareas conversacionales y de generacion de texto en entornos con recursos muy limitados. Al estar cuantizado en Q6_K, el archivo pesa aproximadamente 367 MB (0,4 GB el repositorio completo), lo que permite ejecutarlo en CPU o en GPUs de gama baja con llama.cpp.

Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para prototipado rapido, aplicaciones embebidas y experimentacion educativa, aunque su tamano reducido limita severamente sus capacidades frente a modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de la familia SmolLM2 de HuggingFaceTB. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO en la fase de instruccion.

La version distribuida en este repositorio es una cuantizacion Q6_K realizada originalmente por unsloth y replicada por frenchtoasters. La cuantizacion Q6_K reduce los pesos a 6 bits por parametro con un esquema de cuantizacion de bloques, manteniendo una calidad cercana al modelo en precision completa mientras reduce el tamano del archivo a unos 367 MB. El SHA-256 del archivo es `228455ecf8de8093ec793c5f458b995e68d90d1a6b4864441f026719312d08ed`.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno (modelo etiquetado como `conversational`).
- Instrucciones basicas de chat, gracias a la variante Instruct del modelo base.
- Ejecucion en llama.cpp y entornos compatibles con GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada; por el tamano del modelo (360M) es previsible que sean muy limitadas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de chatbots ligeros: el modelo puede gestionar conversaciones basicas en entornos de desarrollo donde no se dispone de GPU, gracias a su tamano de 367 MB en Q6_K y su compatibilidad con llama.cpp en CPU.
- Aplicaciones embebidas y edge computing: al caber en menos de 0,5 GB de memoria, es adecuado para dispositivos con recursos restringidos donde se necesita generacion de texto local sin conexion.
- Educacion y talleres: el repositorio se publica explicitamente para el paquete de taller `paw-smollm2-360m`, por lo que sirve como material didactico para ensenar cuantizacion GGUF e inferencia local.
- Pruebas de integracion de pipelines llama.cpp: util como modelo de humo (smoke test) para validar que un entorno de despliegue con llama.cpp, Ollama o similar funciona correctamente antes de cargar modelos mayores.
- Generacion de texto auxiliar de bajo coste: tareas como autocompletado simple, reformulacion de frases cortas o clasificacion textual basica en las que no se requiere alta precision.
- Experimentacion con tecnicas de cuantizacion: permite comparar la calidad de Q6_K frente a otras cuantizaciones del mismo modelo base en un caso de estudio reproducible (hash y tamano documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en Q6_K (el archivo pesa 367 MB; hay que anadir el overhead de contexto y buffers de llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF. No se menciona soporte especifico de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-GGUF-Q6_K (este) | 361,8M | no disponible | Apache 2.0 | GGUF Q6_K | Espejo de cuantizacion de unsloth |
| SmolLM2-360M-Instruct (base) | 361,8M | no disponible | Apache 2.0 | safetensors | Modelo original de HuggingFaceTB |
| SmolLM2-135M-Instruct | 135M (aprox.) | no disponible | Apache 2.0 | safetensors/GGUF | Version mas pequena de la misma familia |
| Qwen2.5-0.5B-Instruct | 0,5B (aprox.) | no disponible | Apache 2.0 | safetensors/GGUF | Alternativa de tamano similar de Alibaba |

Nota: los datos de contexto y rendimiento de los modelos comparados no estaban en la informacion proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- Tamano muy reducido (361,8M parametros): es previsible una calidad limitada en razonamiento, codigo, matematicas y tareas complejas, con mayor riesgo de alucinacion que modelos de mayor escala.
- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de seguridad; deben asumirse los sesgos tipicos de modelos entrenados con datos web.
- Longitud de contexto no documentada en la informacion proporcionada; conviene verificarla en la model card del modelo base antes de usarlo en produccion.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el usuario debe cumplir las condiciones de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026-12-15; es un espejo de terceros, no una publicacion oficial de HuggingFaceTB. Para uso en produccion se recomienda verificar el hash SHA-256 y considerar el repositorio original de unsloth o el modelo base.
- Al ser una cuantizacion Q6_K, puede haber una ligera degradacion de calidad respecto al modelo en precision completa, aunque Q6_K suele preservar muy bien el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frenchtoasters/SmolLM2-360M-Instruct-GGUF-Q6_K
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
