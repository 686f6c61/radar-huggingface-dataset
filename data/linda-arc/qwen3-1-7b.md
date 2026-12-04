# linda-arc/Qwen3-1.7B

## Resumen

Qwen3-1.7B es un modelo de lenguaje causal denso de la familia Qwen3, desarrollado por Alibaba Qwen. Este repositorio concreto (`linda-arc/Qwen3-1.7B`) es una copia o re-subida del modelo oficial `Qwen/Qwen3-1.7B`, construido sobre el checkpoint base `Qwen/Qwen3-1.7B-Base`. Con 1.700 millones de parametros nominales (2.031.739.904 reales segun safetensors, incluyendo embeddings) y 1.400 millones sin contar embeddings, esta disenado para despliegue eficiente en hardware modesto sin renunciar a razonamiento.

Su caracteristica diferencial dentro de la familia Qwen3 es el soporte de conmutacion entre modo de razonamiento (thinking) y modo directo (non-thinking) en un mismo modelo, mediante el flag `enable_thinking` en la plantilla de chat. Esto permite usar el mismo checkpoint para tareas que requieren cadenas de razonamiento largas (matematicas, codigo, logica) y para dialogos generales de baja latencia.

El modelo ofrece 32.768 tokens de contexto, arquitectura transformer con Grouped Query Attention (16 cabezas Q, 8 KV) y 28 capas. Es relevante para desarrolladores que necesitan un modelo pequeno, con licencia Apache 2.0, capacidades de agentes y tool calling, y soporte declarado de mas de 100 idiomas, todo desplegable en una unica GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA con 16 cabezas Q y 8 KV, 28 capas |
| Parametros totales | 1,7B nominales (2.031.739.904 reales con embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No especificados en la model card; formatos GGUF, MLX y otros disponibles via ecosistema (llama.cpp, Ollama, LM Studio) |
| Idiomas soportados | 100+ idiomas y dialectos (segun la model card de la familia); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB); GGUF y otros via conversiones de la comunidad |

## Arquitectura y entrenamiento

Qwen3-1.7B es un transformer causal denso con 28 capas y atencion de consultas agrupadas (GQA), con 16 cabezas para consultas y 8 para claves/valores, lo que reduce el coste de memoria de la cache KV frente a atencion multi-cabeza completa. El modelo paso por dos etapas: preentrenamiento sobre el checkpoint `Qwen3-1.7B-Base` y posterior post-entrenamiento (instruccion y alineacion) para dar lugar al modelo conversacional.

La familia Qwen3 incorpora entrenamiento orientado a razonamiento y alineacion con preferencias humanas, con enfasis declarado en matematicas, generacion de codigo, seguimiento de instrucciones, dialogo multi-turno y capacidades de agente. La innovacion tecnica central es la coexistencia de modo thinking y non-thinking en un unico conjunto de pesos, seleccionable en tiempo de inferencia mediante `enable_thinking`. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset para este tamano concreto.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno.
- Razonamiento en modo thinking (matematicas, logica, codigo) y respuestas directas en modo non-thinking.
- Generacion y comprension de codigo.
- Tool calling / function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso con integracion de herramientas externas.
- Seguimiento de instrucciones multilingue y traduccion en mas de 100 idiomas y dialectos.
- Escritura creativa y role-playing.
- Conmutacion en tiempo de inferencia entre razonamiento profundo y respuesta rapida mediante `enable_thinking`.
- No dispone de vision ni audio (modelo exclusivamente de texto).

## Casos de uso

- Asistente de atencion al cliente: con 32.768 tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso, usando modo non-thinking para respuestas rapidas y modo thinking para resolver incidencias complejas.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling permite integrarlo como agente que consulta repositorios, ejecuta tests y propone parches dentro de un flujo automatizado.
- Razonamiento matematico asistido: activando thinking mode, el modelo genera cadenas de razonamiento para resolver problemas paso a paso, util en herramientas educativas o de verificacion.
- Despliegue en el borde o en portatiles: con 1,7B parametros y cuantizacion de 4 bits cabe en GPUs de consumo y en CPU via llama.cpp u Ollama, habilitando asistentes locales sin conexion.
- Traduccion y atencion multilingue: el soporte declarado de mas de 100 idiomas lo hace apto para sistemas de traduccion o moderacion de contenido en entornos multilingues.
- Agente de automatizacion de tareas: en modo thinking puede planificar secuencias de llamadas a APIs y ejecutarlas, adecuado para orquestacion de flujos internos.
- Prototipado rapido de aplicaciones LLM: al ser pequeno y con licencia Apache 2.0, sirve para validar ideas y pipelines antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,4-4 GB solo para pesos, mas cache KV para 32.768 tokens de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1-1,5 GB para pesos.
- GPU recomendadas: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090; en entornos de servidor, A100, H100 o L40S para alto throughput.
- Cabe en GPU de consumo: si, incluidas GPUs con 6-8 GB de VRAM en cuantizacion de 4-8 bits.
- Opciones de despliegue: vLLM (>=0.8.5), SGLang (>=0.4.6.post1), llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers, text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B (este) | 1,7B | 32.768 | Apache 2.0 | Modo thinking/non-thinking conmutable, tool calling, 100+ idiomas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 (tipico) | Apache 2.0 | Generacion anterior; sin modo thinking nativo |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Contexto mayor pero licencia con restricciones de uso |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Gemma Terms of Use | Contexto menor y licencia no Apache |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de este tamano; conviene verificar salidas en dominios factuales.
- La model card advierte de posibles repeticiones infinitas si no se ajustan los parametros de muestreo; recomienda `presence_penalty=1.5` y, en thinking mode, `Temperature=0.6`, `TopP=0.95`, `TopK=20`, `MinP=0`.
- Sesgos conocidos: no documentados en la informacion disponible, pero previsibles por el corpus de entrenamiento; requiere evaluacion propia antes de produccion.
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.
- El modo thinking incrementa notablemente el numero de tokens generados y por tanto la latencia y el coste; no apto para respuestas en tiempo real estricto salvo usando non-thinking.
- Este repositorio concreto (`linda-arc/Qwen3-1.7B`) es una re-subida sin descargas ni likes; para produccion se recomienda usar el repositorio oficial `Qwen/Qwen3-1.7B`.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE enlazado para condiciones exactas.
- Cobertura idiomatica declarada de 100+ idiomas pero sin evaluacion por idioma disponible; el rendimiento en idiomas minoritarios puede degradarse.

## Enlaces

- Repositorio Hugging Face (este): https://huggingface.co/linda-arc/Qwen3-1.7B
- Modelo oficial Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat demo: https://chat.qwen.ai/
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Paper de referencia (arXiv): https://arxiv.org/abs/2505.09388
