# MagmaStudios/VERO-Mini-V4-Expanded

## Resumen

VERO-Mini-V4-Expanded es un modelo de lenguaje de tipo decoder-only derivado de Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino supervisado con datos de instruccion propios, seguido de la fusion del adaptador LoRA en los pesos completos. Lo desarrolla Angelo Fontela en Magma Studios y esta orientado especificamente al castellano, con enfasis en conversacion, programacion, matematicas, generacion de JSON estructurado y comportamiento de grounding con resultados de busqueda web inyectados en el prompt (Tavily).

El modelo conserva la arquitectura transformer de Qwen2.5 con 3.085.938.688 parametros (aproximadamente 3,09B) y se distribuye como modelo completo en formato SafeTensors dividido en cuatro shards, no como adaptador. Su relevancia radica en ser una alternativa ligera y de licencia Apache 2.0 para despliegues en castellano donde no es viable ejecutar modelos de mayor tamano, con soporte nativo de tool calling heredado de la base y un comportamiento explicito de no invencion de fuentes cuando no se le proporcionan resultados de busqueda.

Se trata de una release experimental: el autor mantiene VERO-Mini-V3 como modelo de respaldo y advierte que no dispone de acceso a internet en tiempo de inferencia. La longitud de contexto, los idiomas exactos y los detalles del dataset de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (aprox. 3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos SafeTensors en precision original) |
| Idiomas soportados | no disponible (orientado a castellano segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (cuatro shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar y mecanismos de RoPE para codificacion posicional. Sobre esta base se aplico un ajuste fino con datos de instruccion propios de VERO que cubren preguntas generales, programacion, matematicas, JSON estructurado, planes temporales exactos y comportamiento de grounding con Tavily. El resultado se fusiono en los pesos completos (lora-merged), de modo que el repositorio contiene el modelo entero y no un adaptador separable.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El tag `qwen2.5` y la referencia a la base indican compatibilidad con la tokenizer y la configuracion de Qwen2.5, lo que permite reutilizar las herramientas del ecosistema (transformers, TGI, vLLM) sin adaptaciones. El comportamiento Tavily es una convencion de aplicacion: el modelo espera recibir resultados de busqueda verificados en el prompt y debe limitarse a ellos, declarando la imposibilidad de verificar informacion actual cuando no se le suministran.

## Capacidades

- Generacion de texto conversacional multi-turno en castellano.
- Razonamiento y resolucion de problemas de matematicas.
- Generacion de codigo y asistencia a la programacion.
- Produccion de JSON estructurado y planes temporales exactos.
- Grounding con resultados de busqueda web inyectados (Tavily): cita solo los resultados proporcionados y evita inventar fuentes.
- Tool calling / function calling heredado de Qwen2.5-3B-Instruct (no confirmado explicitamente en la model card para este ajuste).
- Capacidades multilingues: no disponibles; el ajuste esta orientado al castellano.
- Modo de razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en castellano: el modelo puede mantener conversaciones multi-turno con un tono controlado y, cuando la aplicacion inyecta resultados de Tavily, responder sobre informacion actual sin inventar fuentes. Su tamano de 3B permite desplegarlo en una sola GPU consumer.
- Asistente de programacion en IDE: genera fragmentos de codigo y explicaciones, y puede integrarse en pipelines de CI/CD mediante tool calling para consultar APIs o ejecutar comandos, aprovechando la herencia de Qwen2.5-3B-Instruct.
- Generacion de JSON estructurado para integraciones: el entrenamiento incluye salidas JSON, lo que lo hace util para extraer datos de texto libre o rellenar formularios en backends que exigen esquemas estrictos.
- Planificacion temporal: la model card menciona planes temporales exactos, adecuado para asistentes de agenda que deban producir horarios o secuencias de tareas con marcas de tiempo.
- Resolucion de problemas matematicos en entornos educativos: el ajuste incluye datos de matematicas, apropiado para tutoria automatizada donde el coste por consulta es critico.
- Busqueda aumentada con grounding controlado: en aplicaciones RAG donde el recuperador externo ya filtra las fuentes, el modelo se limita a sintetizar los resultados inyectados y a declarar la falta de verificacion cuando no los hay, reduciendo el riesgo de alucinacion de fuentes.
- Prototipado rapido en castellano: al ser un modelo completo de 3B con licencia Apache 2.0, sirve para validar productos conversacionales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,1 GB para pesos, con margen para cache; en 4 bits, alrededor de 1,6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y serving de baja concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), vLLM (compatible con arquitectura Qwen2), llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del backend y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VERO-Mini-V4-Expanded | 3,09B | no disponible | Apache 2.0 | Hugging Face (146 descargas) | Ajuste en castellano con grounding Tavily |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun la base) | Apache 2.0 | Hugging Face, ampliamente extendido | Base del modelo; multilingue general |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun la base) | Apache 2.0 | Hugging Face | Alternativa mas ligera para hardware limitado |
| MagmaStudios/VERO-Mini-V3 | no disponible | no disponible | no disponible | Hugging Face | Version anterior, mantenida como respaldo |

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explicitamente como release experimental y mantiene V3 como respaldo, lo que sugiere inestabilidad potencial en produccion.
- Alucinacion: aunque el comportamiento Tavily instruye a no inventar fuentes, el modelo no tiene acceso a internet y puede generar afirmaciones incorrectas cuando no se le suministran resultados verificados.
- Sesgos: no documentados en la informacion disponible; al derivar de Qwen2.5-3B-Instruct y de un dataset de instruccion propio no auditado, pueden persistir sesgos de la base y del ajuste.
- Contexto: la longitud de contexto no esta documentada; no se debe asumir la de Qwen2.5-3B-Instruct sin verificacion empirica.
- Idiomas: el ajuste esta orientado al castellano; el rendimiento en otros idiomas no esta evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un modelo experimental sin benchmarks publicados, conviene validar el comportamiento antes de integrarlo en productos.
- Trazabilidad: no se documentan datos de entrenamiento, numero de tokens ni proceso de alineacion, lo que dificulta la evaluacion de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Mini-V4-Expanded
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo de respaldo VERO-Mini-V3: https://huggingface.co/MagmaStudios/VERO-Mini-V3
- Tavily (herramienta de busqueda web referenciada): https://tavily.com
