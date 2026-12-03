# moomooai/moollm-1.0-air-fim-sql

## Resumen

MooLLM-1.0-Air-FIM-SQL es un modelo experimental de autocompletado de codigo SQL basado en la tarea fill-in-the-middle (FIM), desarrollado por moomooai. Se trata de un ajuste fino del modelo base moomooai/moollm-1.0-air, una arquitectura pura Mamba2 (State Space Model, sin capas de atencion) con tan solo 6,76 millones de parametros. El modelo se ha especializado en insertar fragmentos de codigo SQL entre un prefijo y un sufijo dados, siguiendo la plantilla Prefix-Suffix-Middle (PSM).

Su relevancia radica en que demuestra la viabilidad de modelos ultra-ligeros (por debajo de 10M de parametros) para tareas de autocompletado en entornos locales, con integracion directa en editores como Helix mediante lsp-ai y llama.cpp. Esta pensado como una prueba de concepto para investigar las leyes de escala de modelos Mamba2 en tareas FIM y para validar pipelines de autocompletado en IDE con latencias muy bajas (mas de 500 tokens por segundo en CPU).

El modelo se distribuye con licencia MIT, soporta unicamente ingles y codigo, y su ventana de contexto es de 512 tokens. No esta pensado para uso en produccion ni para tareas generales de generacion de texto, sino como banco de pruebas para investigacion en modelos SSM de muy bajo parametraje aplicados a code completion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (State Space Model puro, sin capas de atencion) |
| Parametros totales | 6.762.664 (6,76M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (exportado para llama.cpp); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles y codigo (SQL) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba2 pura, es decir, un State Space Model estructurado sin mecanismos de atencion. Cuenta con un vocabulario de 8.208 tokens (BPE base de 8.192 mas tokens especiales FIM y padding, con `add_prefix_space: false`). Los tokens especiales son `<|fim_prefix|>` (id 8192), `<|fim_suffix|>` (id 8193), `<|fim_middle|>` (id 8194) y `<|endoftext|>` como EOS.

El ajuste fino se realizo sobre el subconjunto `sql` del dataset bigcode/starcoderdata, aproximadamente 53 millones de tokens. El entrenamiento se llevo a cabo desde cero en Rust usando el framework cowllm (Burn con backend Vulkan) sobre una unica GPU AMD Radeon RX 6600 de 8 GB. La plantilla de inferencia es la estandar PSM: `<|fim_prefix|>{prefix}<|fim_suffix|>{suffix}<|fim_middle|>{middle}<|endoftext|>`. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Autocompletado de codigo SQL mediante fill-in-the-middle con plantilla PSM.
- Insercion de fragmentos entre un prefijo y un sufijo, orientado a definiciones estructuradas como `CREATE TABLE`.
- Generacion de texto limitada al dominio SQL y a contextos cortos (512 tokens).
- Exportacion a GGUF para su uso con llama.cpp y llama-server.
- Integracion como servidor de autocompletado en linea via API compatible con OpenAI (`/v1/completions`).
- Soporte de integracion en IDE (Helix) mediante lsp-ai para autocompletado en tiempo real.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni modo thinking.

## Casos de uso

- Autocompletado en linea en editores SQL: el modelo se integra en Helix mediante lsp-ai y llama-server para sugerir fragmentos de codigo mientras se escribe, aprovechando su baja latencia y su ventana de 512 tokens para contextos de definicion de tablas.
- Investigacion en leyes de escala de modelos SSM: sirve como banco de pruebas para estudiar como se comportan modelos Mamba2 de menos de 10M de parametros en tareas FIM, comparando con variantes de mayor tamano.
- Validacion de pipelines FIM de extremo a extremo: permite probar la tokenizacion FIM, la exportacion a GGUF y el despliegue local en un flujo completo sin depender de infraestructura cloud.
- Prototipado de asistentes de codigo locales: util para desarrollar y depurar integraciones de autocompletado en entornos sin conexion o con requisitos de privacidad, ya que corre en CPU.
- Pruebas de integracion de lsp-ai: sirve para validar la configuracion de servidores LSP con modelos locales y endpoints compatibles con OpenAI en editores como Helix.
- Docencia y experimentacion con arquitecturas SSM: adecuado para demostrar el funcionamiento interno de Mamba2 y de la tarea FIM en entornos academicos con hardware modesto.
- Generacion de esqueletos de esquemas SQL: puede completar definiciones de tablas con columnas y restricciones cuando el contexto estructurado es suficientemente largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion GGUF; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entreno en una AMD Radeon RX 6600 de 8 GB, por lo que esa GPU o superiores (RTX 3060, RTX 4090, A100, H100) son mas que suficientes.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server), con endpoint compatible con OpenAI en `/v1/completions`; integracion con lsp-ai para editores; transformers para carga directa de safetensors.
- Latencia y throughput estimados: mas de 500 tokens por segundo en CPU segun la model card.
- Parametros de generacion recomendados: `max_tokens` entre 32 y 40, `temperature` 0,2, `repeat_penalty` 1,15 y `top_p` 0,9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MooLLM-1.0-Air-FIM-SQL | 6,76M | 512 | Mamba2 (SSM) | MIT | Hugging Face |
| MooLLM-1.0-Air (base) | no disponible | no disponible | Mamba2 (SSM) | MIT | Hugging Face |
| Alternativas FIM de codigo de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la informacion proporcionada. El unico pariente identificable es el modelo base moomooai/moollm-1.0-air, del que este es un ajuste fino especializado en SQL.

## Limitaciones y advertencias

- Techo de parametros: con solo 6,76M de parametros, el modelo funciona mejor con contextos SQL estructurados de varias lineas y tiene dificultades para inferir nombres de tablas o columnas arbitrarios en prompts muy cortos.
- Longitud de generacion: conviene mantener `max_tokens` bajo (32-40) con `repeat_penalty` de 1,15; generaciones mas largas pueden entrar en bucles de tokens repetidos.
- Artefactos del dataset: el ajuste fino se realizo sobre fragmentos crudos de starcoderdata/sql, que incluyen volcados de bases de datos, lo que puede introducir ruido en las completaciones.
- Contexto limitado a 512 tokens, insuficiente para archivos SQL extensos o conversaciones multi-turno.
- Solo soporta ingles y codigo; no hay capacidades multilingues naturales.
- Estado experimental: es una prueba de concepto de investigacion, no un modelo listo para produccion.
- Riesgo de alucinacion en nombres de tablas, columnas y tipos de datos cuando el contexto es ambiguo.
- Licencia MIT permite uso comercial, pero el estado experimental y las limitaciones tecnicas desaconsejan su uso en produccion sin validacion adicional.
- No dispone de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moomooai/moollm-1.0-air-fim-sql
- Modelo base: https://huggingface.co/moomooai/moollm-1.0-air
- Dataset de ajuste fino: https://huggingface.co/datasets/bigcode/starcoderdata
- Editor Helix: https://helix-editor.com
- lsp-ai: https://github.com/lsp-ai/lsp-ai
- llama.cpp: no disponible en la informacion proporcionada como enlace directo
