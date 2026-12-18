# Belluxx/base-models-lib

## Resumen

`Belluxx/base-models-lib` es un repositorio agregador publicado por el usuario Belluxx que reúne versiones cuantizadas en formato GGUF de decenas de modelos base (pre-entrenados, no instruidos) de distintos fabricantes. El objetivo declarado es cubrir un nicho poco atendido: los modelos base en GGUF son escasos porque la demanda fuera de investigación es baja, de modo que este repositorio centraliza las conversiones más populares en dos cuantizaciones, bf16 y Q8_0.

No se trata de un modelo único con una arquitectura propia, sino de una biblioteca de artefactos. El metadato principal del Hub apunta a `01-ai/Yi-1.5-34B` como modelo base de referencia, con 34.388.917.248 parámetros, pero la lista de modelos base del repositorio abarca más de cien referencias que van desde modelos de 270M hasta modelos MoE de 35B con 3B activos. Todas las conversiones se generaron con la misma versión de llama.cpp (commit `4f96610`) y se organizan en una jerarquía `company/family/generation/Model/`.

Su relevancia actual es práctica: permite a desarrolladores e investigadores descargar modelos base en GGUF sin tener que convertirlos ellos mismos, con licencias originales incluidas en cada carpeta y compatibilidad con endpoints. El tamaño del repositorio, 4.820,1 GB, refleja que se trata de un archivo acumulativo y no de un único checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Variable según el modelo incluido (transformer denso y MoE; también híbridos SSM/Mamba y RWKV en la lista de base models) |
| Parámetros totales | 34.388.917.248 en el metadato principal (Yi-1.5-34B); el repositorio contiene modelos desde 270M hasta 36B |
| Parámetros activos | No disponible (depende del modelo; hay MoE como Qwen3-30B-A3B o ERNIE-4.5-21B-A3B) |
| Longitud de contexto | Variable por modelo; en la tabla del README se observan valores de 2K y 4K para los modelos listados |
| Tipos de cuantización | bf16 y Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | per-model (cada carpeta incluye la licencia del modelo original; el tag del Hub es `license:other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: su función es la conversión y el empaquetado. Cada artefacto GGUF se obtiene a partir del checkpoint original del modelo base correspondiente mediante llama.cpp en la versión `4f96610`, y se ofrece en dos precisiones: bf16 (prácticamente sin pérdida respecto al original) y Q8_0 (cuantización de 8 bits, con reducción de tamaño de aproximadamente la mitad).

La colección cubre familias muy diversas: transformers densos (Llama, Qwen, Gemma, Mistral, Yi, OLMo, Falcon, Granite, InternLM, GLM), arquitecturas MoE (DeepSeek-V2-Lite, DeepSeek-Coder-V2-Lite, Qwen3-30B-A3B, Moonlight-16B-A3B, ERNIE-4.5-21B-A3B, Nemotron Nano), híbridos SSM/Mamba (Falcon-Mamba-7B, Falcon-H1) y RWKV v6. Al ser modelos base, no han pasado por fases de ajuste por instrucciones, RLHF ni DPO: son checkpoints de pre-entrenamiento, lo que los hace adecuados para fine-tuning y experimentación, no para uso conversacional directo.

## Capacidades

- Generación de texto autoregresiva a partir de un prompt, sin formato de chat ni plantilla de instrucciones.
- Punto de partida para fine-tuning supervisado, DPO/RLHF y adaptación de dominio.
- Modelos de código incluidos (Qwen2.5-Coder en 7B, 14B y 32B; DeepSeek-Coder-V2-Lite-Base) con capacidad de completado de código.
- Modelos matemáticos y de razonamiento base (Qwen3-Base, OLMo-2, Gemma-3-pt) útiles como base para razonamiento tras ajuste.
- Modelos multilingües en la colección (Qwen, Gemma, Yi, Mistral), aunque el repositorio no declara un listado de idiomas soportados.
- Modelos MoE con activación dispersa (por ejemplo, 30B totales con 3B activos) para inferencia más económica.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No incluye, por definición, soporte de tool calling, modo thinking ni capacidades de agente: son modelos base sin post-entrenamiento.

## Casos de uso

- Fine-tuning de dominio: descargar el GGUF bf16 de un modelo como Yi-1.5-9B o Qwen2.5-7B y usarlo como referencia de calidad o para validar que la conversión GGUF no degrada el checkpoint antes de entrenar una versión propia.
- Investigación en cuantización: comparar bf16 frente a Q8_0 sobre el mismo modelo base para medir el impacto de la cuantización en perplejidad y en generación, con la ventaja de que ambas versiones se generaron con el mismo commit de llama.cpp.
- Evaluación comparativa de familias: disponer de decenas de modelos base en un formato homogéneo (GGUF) facilita ejecutar el mismo benchmark o pipeline de evaluación sobre Llama, Qwen, Gemma, OLMo, Mistral y Falcon sin conversiones previas.
- Despliegue en local con llama.cpp u Ollama: los GGUF Q8_0 de modelos de 1B a 9B caben en GPU de consumo y permiten experimentar con generación de texto en estaciones de trabajo sin infraestructura de servidor.
- Reproducibilidad de experimentos: al fijar la versión de llama.cpp y ofrecer bf16 y Q8_0, el repositorio sirve como referencia estable para reproducir resultados de papers que usan modelos base.
- Base para modelos de código: los GGUF de Qwen2.5-Coder-Base permiten prototipar autocompletado de código en local antes de invertir en un fine-tuning específico.
- Estudio de arquitecturas alternativas: los modelos híbridos (Falcon-H1, Falcon-Mamba) y RWKV v6 incluidos permiten comparar mecanismos de atención lineal y SSM frente a transformers densos en el mismo formato de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo elegido. Como referencia, en la tabla del README: Yi-1.5-34B ocupa 68,8 GB en bf16 y 36,5 GB en Q8_0; Yi-1.5-9B, 17,7 GB en bf16 y 9,4 GB en Q8_0; OLMo-2-0425-1B, 3,0 GB en bf16 y 1,6 GB en Q8_0.
- GPU recomendadas: modelos de 30B o más en Q8_0 requieren GPU de 40-80 GB (A100 40/80 GB, H100). Los modelos de 7B a 14B en Q8_0 caben en RTX 4090 (24 GB) o A6000.
- Cabe en GPU de consumo: sí, para modelos de hasta aproximadamente 13B en Q8_0 (14,6 GB para OLMo-2-1124-13B) y hasta 9B en bf16 en tarjetas de 24 GB. Los modelos de 1B a 3B caben en GPU de 8-12 GB.
- Opciones de despliegue: llama.cpp (formato nativo, misma versión usada para la conversión), Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con los endpoints del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | Belluxx/base-models-lib | Repositorio GGUF individual (p. ej. Qwen2.5-7B-GGUF) | Checkpoint original en safetensors |
|---|---|---|---|
| Contenido | Decenas de modelos base en un solo repo | Un único modelo | Un único modelo |
| Cuantizaciones | bf16 y Q8_0 | Habitualmente Q2 a Q8 y F16 | bf16/fp16 sin cuantizar |
| Modelos base (no instruct) | Sí, es el propósito del repo | Variable, a menudo solo instruct | Sí |
| Tamaño del repo | 4.820,1 GB | Decenas de GB | Decenas de GB |
| Licencia | per-model, incluida por carpeta | La del modelo original | La del modelo original |
| Mantenimiento | Conversión homogénea con llama.cpp `4f96610` | Variable según el autor | Oficial del fabricante |

## Limitaciones y advertencias

- Son modelos base sin ajuste por instrucciones: no siguen instrucciones ni plantillas de chat de forma fiable; requieren fine-tuning o prompting few-shot.
- El repositorio es un agregador de terceros: la calidad y la vigencia de cada conversión dependen del commit de llama.cpp fijado, y no hay garantía de actualización cuando los modelos originales cambian.
- Licencia `per-model`: los términos varían por carpeta y deben revisarse individualmente antes de cualquier uso comercial; algunas familias originales tienen restricciones.
- El metadato principal del Hub (34.388.917.248 parámetros, base `01-ai/Yi-1.5-34B`) no representa al conjunto del repositorio, lo que puede inducir a error en herramientas que lean solo esos campos.
- El tamaño de 4.820,1 GB implica descargas muy pesadas; no es práctico clonar el repositorio completo y conviene descargar archivos individuales.
- No se declaran idiomas soportados ni resultados de benchmarks, por lo que la evaluación de calidad debe hacerse por modelo y de forma independiente.
- Riesgo de alucinación y sesgos: heredados del modelo base concreto; al no haber post-entrenamiento, no hay mitigaciones adicionales.
- La longitud de contexto observada en la tabla del README es de 2K a 4K para los modelos listados, muy inferior a la de modelos más recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Belluxx/base-models-lib
- Licencia y README del repositorio: https://huggingface.co/Belluxx/base-models-lib/blob/main/README.md
- Modelo base de referencia: https://huggingface.co/01-ai/Yi-1.5-34B
- Yi-1.5-9B: https://huggingface.co/01-ai/Yi-1.5-9B
- OLMo-2-0325-32B: https://huggingface.co/allenai/OLMo-2-0325-32B
- Qwen2.5-Coder-32B: https://huggingface.co/Qwen/Qwen2.5-Coder-32B
- Qwen3-30B-A3B-Base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- DeepSeek-Coder-V2-Lite-Base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Base
- Falcon-H1-34B-Base: https://huggingface.co/tiiuae/Falcon-H1-34B-Base
- llama.cpp (herramienta de conversión): https://github.com/ggml-org/llama.cpp
