# ggufvault/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B-GGUF es la versión cuantizada en formato GGUF del modelo IFM/K2-Horizon-7B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje denso de 9.000 millones de parámetros (etiquetado como "7B" en el nombre comercial) orientado a generación de texto conversacional en inglés, con una ventana de contexto declarada de 524.288 tokens. La cuantización estática K-Quant se ha generado con llama.cpp y se distribuye en tres variantes: Q8_0, Q6_K y Q5_K_M.

El modelo es relevante porque permite ejecutar localmente un modelo de casi 9B con contexto muy largo en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, sin depender de APIs externas. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines propios. La arquitectura declarada es `K2HorizonForCausalLM` (tipo `k2_horizon`), con `custom_code`, lo que implica que requiere código personalizado para cargarse en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (k2_horizon), transformer denso con custom_code |
| Parametros totales | 8.999.178.240 (~9,00B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | GGUF estático K-Quant: Q8_0, Q6_K, Q5_K_M (y Q4_K_M mencionado en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe el modelo base en safetensors en IFM/K2-Horizon-7B) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es IFM/K2-Horizon-7B, con arquitectura `K2HorizonForCausalLM` de tipo `k2_horizon` y código personalizado (`custom_code`). Es un transformer denso de 9,00B de parámetros, no MoE. No se detalla en la información disponible el número de capas, dimensión oculta, cabezas de atención ni si emplea alguna variante de atención lineal o decodificación especulativa.

Los datasets declarados en los metadatos son IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data, lo que sugiere un pipeline de preentrenamiento seguido de una fase de midtraining. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones técnicas concretas más allá de la etiqueta `conversational` y el soporte de tool calling nativo mediante `--jinja` en llama-server.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Ventana de contexto de 524.288 tokens, adecuada para documentos largos y conversaciones extensas.
- Tool calling / function calling nativo cuando se ejecuta con `--jinja` en llama-server (según la model card).
- Capacidad de razonamiento y generación de código inferida de la etiqueta `conversational` y de las notas de la model card sobre "reasoning & coding retention" en Q6_K; no se detallan benchmarks que lo confirmen.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 512K tokens) en inglés, ejecutándose íntegramente en hardware local mediante Ollama o llama.cpp, lo que evita enviar datos a APIs externas.
- Análisis de documentos extensos: gracias a la ventana de 524.288 tokens, es posible introducir contratos, informes o bases de código completas y hacer preguntas sobre ellas sin trocear el contenido.
- Generación de código en entornos con restricciones de privacidad: la variante Q6_K conserva, según la model card, "near-perfect reasoning & coding retention", y puede integrarse en editores o pipelines locales vía llama-server con API compatible con OpenAI.
- Automatización de agentes con tool calling: usando `llama-server --jinja`, el modelo puede invocar funciones y encadenar pasos en flujos agénticos locales.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q5_K_M (7,10 GB) y Q6_K (7,89 GB) caben en RAM de sistema y permiten inferencia híbrida CPU/GPU.
- Prototipado de chatbots en Open WebUI o LM Studio: la integración con conexiones OpenAI-compatible permite montar una interfaz conversacional en minutos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles de cuantización para medir el equilibrio entre calidad y huella de memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card:
  - Q8_0 (9,57 GB): ~11,7 GB de headroom.
  - Q6_K (7,89 GB): ~9,6 GB de headroom.
  - Q5_K_M (7,10 GB): ~8,7 GB de headroom.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño, Q5_K_M y Q6_K caben en GPUs de consumo con 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) con offload completo; Q8_0 requiere 12-16 GB.
- Cabe en GPU de consumo: sí, en las variantes Q5_K_M y Q6_K con GPUs de 12 GB o superiores; Q8_0 en GPUs de 16 GB o más.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-GGUF | ~9,00B | 524.288 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M) | Modelo denso en inglés, custom_code |
| IFM/K2-Horizon-7B | ~9,00B | 524.288 | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/K2-Horizon-7B-i1-GGUF | ~9,00B | 524.288 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variante iQuant del mismo modelo |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte multilingüe.
- Arquitectura con `custom_code`: requiere código personalizado para cargarse en transformers, lo que puede complicar la integración fuera de llama.cpp/Ollama.
- El nombre comercial "7B" no coincide con el recuento real de parámetros (~9,00B), lo que puede llevar a errores al estimar requisitos de memoria.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos comparables no está verificado.
- Riesgo de alucinación no cuantificado en la información disponible.
- La cuantización Q8_0 requiere ~11,7 GB de headroom, lo que puede exceder GPUs de consumo de 12 GB si se añade caché KV para contextos largos.
- La model card menciona Q4_K_M en el texto pero no aparece en la tabla de archivos disponibles; conviene verificar antes de descargar.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo base y el código personalizado deben revisarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Variante iQuant: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
