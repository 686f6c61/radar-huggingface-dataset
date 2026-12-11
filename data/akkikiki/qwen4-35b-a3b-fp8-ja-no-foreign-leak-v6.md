# akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6

## Resumen

Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 es una edicion de pesos del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicada por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning, sino de una modificacion cerrada (closed-form) y sin entrenamiento de dos tensores concretos del checkpoint: la capa de salida (`lm_head`, rango 4) y la proyeccion de salida de atencion de la capa 37 (`model.language_model.layers.37.linear_attn.out_proj`, rango 2), ambos ubicados en el shard 32. El objetivo es corregir un problema observado en la generacion en japones: la fuga de chino, ingles y otras lenguas dentro de respuestas que deberian ser exclusivamente japonesas.

El modelo base es un MoE multimodal de tipo image-text-to-text con 56.823.261.843 parametros totales segun los safetensors del repositorio, y la variante FP8 almacena los dos tensores editados en BF16 dentro de `modules_to_not_convert`, por lo que la edicion se aplica sin tocar las escalas de cuantizacion. La relevancia actual reside en que demuestra una tecnica de edicion de pesos (steering) aplicable a modelos ya cuantizados, con metricas medibles de reduccion de fuga linguistica, y en que recomienda un muestreo concreto (Top-nσ, n = 1.0) que mejora adicionalmente los resultados.

La ficha se basa exclusivamente en la model card y los metadatos publicados; muchos datos tecnicos del modelo base (composicion del dataset, benchmarks estandar) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tag `qwen4_moe`; incluye atencion lineal en determinadas capas (`linear_attn`) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint base); los tensores editados se mantienen en BF16 dentro de `modules_to_not_convert` |
| Idiomas soportados | ja, zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, con al menos una capa que emplea atencion lineal (`layers.37.linear_attn.out_proj`). El checkpoint esta cuantizado en FP8, y los dos tensores editados se almacenan en BF16 sin tensores de escala, de modo que la edicion se escribe byte a byte sobre el mismo contenido BF16 que en la version no cuantizada.

No se realizo ningun fine-tuning. La modificacion es una edicion de pesos cerrada y sin entrenamiento basada en LCMV (Linearly Constrained Minimum Variance) aplicada a `lm_head` (rango 4) y a la proyeccion de salida de atencion de la capa 37 (rango 2). La version v6 amplia la puerta de bloqueo de ingles de `lm_head` respecto a v5, anadiendo 25.830 tokens en mayusculas que no son acronimos, tokens con prefijos de simbolo (`_word`, `.word`, `-word`, `/word`, `(word`), tokens camelCase y 9 tokens de glifo roto `U+FFFD` al conjunto A. El modelo carga y ejecuta la decodificacion especulativa MTP de forma identica al modelo base.

## Capacidades

- Generacion de texto y razonamiento en japones, chino e ingles.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo de razonamiento con etiquetas think (la model card reporta 100,0% de etiquetas think cerradas y 100,0% de respuestas finalizadas en su evaluacion).
- Decodificacion especulativa MTP compatible con el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a ja, zh, en segun los metadatos, con el objetivo especifico de reducir fugas entre ellas en generacion japonesa.

## Casos de uso

- Generacion de contenido en japones para publicacion: el modelo reduce la fuga de chino y de palabras sueltas en ingles, lo que lo hace adecuado para redactar articulos o documentacion que deben ser integramente en japones sin revision linguistica posterior intensiva.
- Atencion al cliente en japones: al limitar la aparicion de terminos en otras lenguas dentro de respuestas multi-turno, reduce el riesgo de respuestas incoherentes o mezcladas en un chatbot de soporte orientado al mercado japones.
- Localizacion y traduccion asistida: util como generador de borradores en japones donde la presencia de caracteres chinos no japoneses (fuera de JIS X 0213) es un defecto critico, por ejemplo en subtitulado o textos legales.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para extraer y describir contenido de imagenes con salida en japones controlada.
- Investigacion en edicion de pesos y steering: sirve como referencia reproducible de una tecnica closed-form aplicada a un modelo cuantizado en FP8, con metricas de fuga linguistica comparables entre versiones v1 a v6.
- Evaluacion de estrategias de muestreo: la model card documenta el uso de Top-nσ (n = 1.0) con `presence_penalty = 0`, lo que permite comparar configuraciones de decodificacion sobre un mismo checkpoint.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluacion interna del autor en BF16, con temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8 y hasta 10.240 tokens nuevos. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Metrica (v6, BF16) | Base (BF16) | v6 | Top-nσ (n = 1.0, pp = 0) |
|---|---|---|---|
| Fuga de chino (4-set, T = 0,8) | no disponible | 8,1% (non-JIS 0,2%) | 5,2% (non-JIS 0,0%) |
| Ingles suelto (4-set, T = 0,8) | no disponible | 9,1% | 5,7% |
| Tasa de texto corrupto (4-set, T = 0,8) | no disponible | 55,8% | 46,5% |
| Fluidez en japones (1-5, T = 0,8) | no disponible | 3,75 | 3,87 |
| `pfgen-bench` (30 ensayos, T = 1,0, no-think) | no disponible | 0,7105 (±0,0236) | 0,7525 (±0,0173) |

Datos adicionales de la model card sobre la mejora respecto a v5: el ingles suelto agregado pasa de 18,2% a 9,2%, en el conjunto `enja` de 21,4% a 6,9% y en `jaq` de 12,0% a 8,5%; el hangul baja a 0,0% y las fugas de otras lenguas a 1,3%. La tabla comparativa completa con las versiones v1 a v5 aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- El repositorio ocupa 60,2 GB en safetensors, por lo que la inferencia en FP8 requiere del orden de esa cifra de memoria, mas overhead de activaciones y cache KV.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) en su configuracion completa; requeriria GPUs profesionales de gran memoria (A100 80 GB, H100 80 GB) o despliegue multi-GPU.
- Opciones de despliegue: transformers (libreria declarada), con soporte de decodificacion especulativa MTP; otros runners (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 (este) | 56.823.261.843 | no disponible | apache-2.0 | Edicion de pesos para reducir fuga linguistica en japones |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56.823.261.843 | no disponible | apache-2.0 | Checkpoint original sin edicion; presenta fuga de chino e ingles en japones |
| akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6 (BF16) | no disponible | no disponible | apache-2.0 | Version BF16 de la misma edicion |
| Versiones v1 a v5 del mismo autor | no disponible | no disponible | apache-2.0 | Iteraciones previas con peores metricas de fuga segun la model card |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo en BF16; el checkpoint FP8 aplica las mismas ediciones BF16 a los dos tensores en `modules_to_not_convert`, por lo que las metricas pueden no trasladarse exactamente al checkpoint cuantizado.
- La tasa de texto corrupto reportada es alta (55,8% con muestreo estandar, 46,5% con Top-nσ), lo que indica problemas de calidad de generacion incluso tras la edicion.
- La edicion se limita a dos tensores; no corrige sesgos ni alucinaciones del modelo base, que no se documentan en la informacion disponible.
- El soporte linguistico declarado es ja, zh, en; el uso en otras lenguas no esta garantizado.
- La recomendacion de muestreo (Top-nσ con n = 1.0 y `presence_penalty = 0`) es relevante: valores altos de `presence_penalty` aumentan la fuga linguistica segun la model card.
- La licencia apache-2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en los metadatos.
- El modelo tiene un numero muy bajo de descargas (48) y un solo like, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 de esta edicion: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6
- Version v5 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5
- Version v5 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5
- Version v4 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Version v4 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Version v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Paper de Top-nσ sampling: https://arxiv.org/abs/2411.07641
- Repositorio de Top-nσ sampling: https://github.com/Tomorrowdawn/top_nsigma
