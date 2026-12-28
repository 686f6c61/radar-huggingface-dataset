# dihazkawsar/Ember-1-Preview

## Resumen

Ember-1-Preview es un modelo de lenguaje de tipo base (pretrained, sin ajuste conversacional) desarrollado por MD Hasnat Ibn Kawsar Dihaz, un autor individual ubicado en Bangladés, y publicado en Hugging Face bajo el identificador `dihazkawsar/Ember-1-Preview`. Se trata de un modelo pequeno (SLM, *small language model*) entrenado desde cero con pesos aleatorios sobre 1.000.079.360 tokens, con una longitud de contexto de 2.048 tokens y una arquitectura inspirada en DeepSeek-V4.1-Flash de tipo Mixture-of-Experts (MoE) con tablas Engram.

El modelo cuenta con un backbone de 437,89 M de parametros en precision BF16, mientras que los metadatos del Hub reportan 504.079.388 parametros de pesos completos (incluyendo probablemente tablas y embeddings adicionales). El entrenamiento se completo en 3.815 pasos sobre una unica GPU H100 durante 3,53 horas, alcanzando una perdida de validacion final de 3,0033. Es relevante ahora por su caracter de modelo completamente abierto y entrenado desde cero, util como punto de partida limpio para *continual pretraining* o SFT propio, y como ejemplo reproducible de arquitectura MoE de escala reducida con licencia MIT.

Su proposito principal es la generacion de texto por *next-token completion*, no el dialogo conversacional: el propio autor indica explicitamente que no es un asistente de chat. Existen variantes derivadas del mismo proyecto, como `Ember-1` (ajustada para chat con 256K de contexto), `Ember-2` (multimodal con vision) y compilaciones GGUF publicadas en `Ember-1-Preview-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) tipo DeepSeek-V4.1-Flash con tablas Engram (`deepseek_v41`) |
| Parametros totales | 437,89 M (backbone BF16); 504.079.388 segun metadatos del Hub |
| Parametros activos | no disponible (el autor no desglosa el numero de expertos activos por token) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 en el checkpoint original; versiones GGUF en repo separado (`Ember-1-Preview-GGUF`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, con codigo personalizado (`trust_remote_code=True`, `custom_code`) |

## Arquitectura y entrenamiento

Ember-1-Preview emplea una arquitectura MoE inspirada en DeepSeek-V4.1-Flash, con tablas Engram (un mecanismo de memoria o embedding asociativo heredado de las etiquetas `engram` y `deepseek-v41`). El backbone opera en BF16 con 437,89 M de parametros. Se entrena desde inicializacion aleatoria (*from-scratch*) sobre 1.000.079.360 tokens distribuidos en 3.815 pasos, en una unica H100 durante 3,53 horas, con un loss de validacion final de 3,0033.

La mezcla de datos de pretraining combina cinco corpus publicos: `HuggingFaceFW/fineweb-edu` (texto web educativo), `OpenCoder-LLM/opc-fineweb-code-corpus` y `codeparrot/codeparrot-clean` (codigo), `HuggingFaceTB/finemath` (matematicas) y `HuggingFaceTB/smollm-corpus` (texto general de calidad filtrada). No se documentan fases de RLHF, DPO ni ajuste instruccional en esta version, al ser un checkpoint base puro. El modelo requiere cargar modulos con `trust_remote_code=True`, lo que implica ejecutar codigo del autor.

## Capacidades

- Generacion de texto autoregresiva por completado de siguiente token (proximo token).
- Razonamiento basico y modelado de lenguaje en ingles, limitado por el tamano (437,89 M) y por el volumen de entrenamiento (1.000 M de tokens).
- Generacion y continuacion de codigo, gracias a la inclusion de los corpus de codigo abierto.
- Resolucion de problemas matematicos sencillos, con datos de `finemath`.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No incluye modo conversacional ni etiquetas *think*; es una base para fine-tuning posterior.
- No soporta por si mismo *tool calling*, agentes ni razonamiento multi-paso (requeriria SFT).
- No es multimodal: la variante con vision es `Ember-2`.

## Casos de uso

- Continual pretraining en dominio especializado: el autor lo presenta como base limpia para reanudar el entrenamiento sobre corpus propios con contexto de 2.048 tokens.
- SFT para tareas concretas: punto de partida para *instruction tuning* en tareas de clasificacion, resumen o generacion controlada en ingles.
- Generacion de codigo en aprendizaje de bajo presupuesto: util como banco de pruebas educativo de modelos MoE con corpus de codigo incluidos.
- Interpretacion y evaluacion de arquitecturas MoE con Engram: referencia reproducible para investigar el efecto de tablas Engram en modelos pequenos.
- Ejecucion local en hardware modesto: adecuado para demos en portatiles o GPUs de consumo tras cuantizar a GGUF.
- Prototipado en entornos con requisitos estrictos de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion sin restricciones de atribucion compleja.
- Research sobre datos de entrenamiento: permite comparar el impacto de las cinco fuentes (web educativa, codigo, matematicas) a escala pequena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento reportado es el loss de validacion final de 3,0033 tras 3.815 pasos y 1.000.079.360 tokens.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1 GB para los pesos (504 M de parametros) mas memoria de activaciones; con contexto de 2.048 tokens cabe holgadamente en 2-3 GB.
- VRAM estimada cuantizado a GGUF (8 bits o 4 bits): entre 0,5 y 0,8 GB, segun la cuantizacion.
- GPU recomendadas: se entrenó en 1x H100; para inferencia es suficiente cualquier GPU consumer moderna (RTX 3060, 4060, 4090) e incluso CPU con llama.cpp.
- Cabe en GPU de consumo sin problemas; tambien en Apple Silicon via Metal/MLX.
- Opciones de despliegue: llama.cpp/Ollama mediante `Ember-1-Preview-GGUF`, `transformers` con `trust_remote_code=True` para BF16, y posible despliegue con vLLM si se adapta el codigo personalizado (no verificado).
- Latencia y throughput: no disponibles; al ser un modelo de ~0,5 B de parametros se espera generacion en tiempo real en GPU consumer (dato no documentado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ember-1-Preview | 437,89 M backbone (504 M Hub) | 2.048 | en | MIT | MoE DeepSeek-V4.1-Flash con Engram, base pretrained |
| SmolLM2-360M | 360 M | 2.048 | en | Apache 2.0 | Referencia comunitaria; arquitectura transformer densa; datos SmolLM-corpus |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | Transformer denso, contexto mucho mayor |
| DeepSeek-V4.1-Flash (arquitectura base) | no disponible | no disponible | no disponible | no disponible | El modelo se inspira en esta arquitectura, pero no hay datos publicos en la info disponible |

Comparativa cualitativa: Ember-1-Preview es el mas pequeno en backbone y el de menor contexto (2.048 tokens) frente a alternativas como Qwen2.5-0.5B (32K de contexto) y SmolLM2-360M, pero comparte licencia MIT con maxima permisividad; su diferenciador es el uso de MoE con Engram en lugar de arquitectura densa.

## Limitaciones y advertencias

- Es un modelo base (pretrained), NO un asistente conversacional: no responde de forma instruccional ni con formato chat.
- Entrenado solo con 1.000 M de tokens, lo que supone un riesgo alto de alucinaciones y baja cobertura factual.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporte de ingles; no esta verificado para otros idiomas.
- Requiere `trust_remote_code=True`: ejecuta codigo del autor al cargar el modelo, con implicaciones de seguridad.
- Arquitectura custom (`deepseek_v41`) puede tener soporte limitado en librerias de despliegue estandar (vLLM, TGI) sin adaptaciones.
- Sin datos de benchmarks publicos, sesgos o evaluaciones de seguridad; el comportamiento real esta poco caracterizado.
- Licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la procedencia de los datos (fineweb-edu, codeparrot, etc.) para cumplimiento de copyright en produccion.

## Enlaces

- Hugging Face del modelo base: https://huggingface.co/dihazkawsar/Ember-1-Preview
- Version de chat (256K): https://huggingface.co/dihazkawsar/Ember-1
- Version multimodal (vision + DFlash2): https://huggingface.co/dihazkawsar/Ember-2
- Builds GGUF: https://huggingface.co/dihazkawsar/Ember-1-Preview-GGUF
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder opc-fineweb-code-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
