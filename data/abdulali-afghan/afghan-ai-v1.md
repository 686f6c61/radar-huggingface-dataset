# abdulali-afghan/Afghan-AI-v1

## Resumen

Afghan AI v1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario Abdul Ali Afghan (`abdulali-afghan`) en Hugging Face. El modelo se presenta como una iniciativa etica y humanitaria orientada a llevar la inteligencia artificial a comunidades con recursos limitados, con especial atencion al idioma pastun (پښتو) y al ingles. Se trata de un modelo de 3.000 millones de parametros construido sobre la arquitectura Qwen2 y entrenado con las librerias Unsloth y TRL.

El repositorio ocupa aproximadamente 0,1 GB, lo que indica que los pesos se han publicado probablemente en cuantizacion de 4 bits (coherente con el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`). La ficha del modelo combina texto en pastun e ingles y declara una licencia Apache 2.0. El modelo fue creado y actualizado el 26 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni "likes".

Su relevancia radica en dos aspectos: por un lado, es un ejemplo de ajuste fino accesible sobre un modelo abierto de 3B que puede ejecutarse en hardware de consumo; por otro, y de forma mas importante, la documentacion disponible es muy escasa: no se detalla el dataset de entrenamiento, el procedimiento de ajuste ni ninguna evaluacion, lo que limita seriamente su evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2, ajuste fino de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` |
| Parametros totales | 3.000 millones (heredados de Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del modelo; el base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | Cuantizacion de 4 bits (BNB) en el modelo base; no se detallan formatos adicionales publicados |
| Idiomas soportados | Ingles declarado en metadatos; pastun mencionado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-3B-Instruct, un transformer decoder-only de aproximadamente 3.000 millones de parametros que originalmente emplea grouped-query attention (GQA) y RoPE, con un vocabulario de aproximadamente 151.000 tokens. El ajuste se realizo, segun las etiquetas del repositorio, con las librerias Unsloth (optimizacion del entrenamiento) y TRL (Transformers Reinforcement Learning), partiendo de una version cuantizada en 4 bits del modelo instructivo base.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card no incluye detalles tecnicos del procedimiento de ajuste ni del regimen de hiperparametros. Tampoco se documenta ningun mecanismo de inferencia diferenciado (decodificacion especulativa, attention lineal, etc.) mas alla de la arquitectura heredada de Qwen2.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con el pastun declarado como idioma objetivo principal.
- Razonamiento, matemáticas y generacion de codigo, heredados del modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling, capacidad nativa del modelo base Qwen2.5-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones con formato de chat.
- No se documenta capacidades de vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Atencion al cliente en pastun e ingles: el modelo puede gestionar conversaciones basicas en pastun gracias al ajuste fino declarado, aunque no se ha publicado ninguna evaluacion que verifique su calidad real en este idioma.
- Generacion de texto en contextos humanitarios: redaccion de comunicados, traduccion basica entre pastun e ingles y asistencia a organizaciones que trabajan en comunidades con recursos limitados.
- Ejecucion local en hardware de consumo: al tratarse de un modelo de 3B en 4 bits, puede desplegarse en portatiles con GPU modesta o incluso en CPU, lo cual encaja con la vision de acceso universal declarada por el autor.
- Prototipado rapido de asistentes conversacionales: util como base para desarrolladores que desean experimentar con un modelo ligero ajustado a un dominio concreto.
- Investigacion sobre ajuste fino de bajo coste: ejemplo reproducible de como entrenar con Unsloth y TRL sobre un modelo cuantizado en 4 bits.
- Educacion y acceso a la IA en zonas con conectividad limitada: el modelo cabe en dispositivos modestos y puede distribuirse como archivo safetensors pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB en cuantizacion de 4 bits; entre 6 y 8 GB en precisiones superiores (fp16) con contexto reducido.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; una RTX 3060, RTX 4060 o RTX 4090 son suficientes y sobradas; A100 o H100 solo serian necesarias para despliegue a gran escala.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090 y tambien en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp u Ollama si se convierte a GGUF; Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Afghan AI v1 (este modelo) | 3B | no disponible | Apache 2.0 | Hugging Face, sin descargas registradas |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Modelo base de referencia, muy popular |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama Community License | Hugging Face con aceptacion de licencia |
| Phi-3-mini (3,8B) | 3,8B | 128.000 tokens | MIT | Hugging Face |

La comparativa se realiza sobre atributos objetivos; no hay datos de rendimiento para Afghan AI v1 que permitan evaluarlo frente a sus alternativas. El modelo base Qwen2.5-3B-Instruct presenta la misma arquitectura y un contexto mucho mayor documentado.

## Limitaciones y advertencias

- Escasa documentacion: la model card no detalla dataset, procedimiento de entrenamiento ni evaluacion, por lo que no es posible verificar la calidad del ajuste ni la mejora real en pastun.
- Sesgos conocidos: no documentados; cualquier sesgo del modelo base Qwen2.5-3B-Instruct se hereda con seguridad.
- Riesgo de alulcinacion: el modelo base Qwen2.5-3B tiene una tasa de alucinacion apreciable en tareas complejas; el ajuste no corrige este comportamiento.
- Limitaciones de contexto y lenguaje: aunque la ficha declara pastun, los metadatos solo listan ingles; no hay evaluaciones que confirmen competencia en pastun.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct suma condiciones propias de Qwen (Apache 2.0 en este caso), por lo que conviene revisar ambas.
- Advertencia para produccion: con 0 descargas registradas y sin evaluaciones, no se recomienda su uso en entornos productivos sin validacion exhaustiva previa.
- El modelo ocupa 0,1 GB en el repositorio: conviene verificar que los pesos completos esten efectivamente publicados y no solo los archivos de configuracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdulali-afghan/Afghan-AI-v1
- Modelo base Qwen2.5-3B-Instruct: disponible en Hugging Face bajo `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
