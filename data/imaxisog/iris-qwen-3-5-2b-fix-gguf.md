# ImAXISOG/iris-qwen-3.5-2b-fix-gguf

## Resumen

Iris Fix es un adaptador LoRA en formato GGUF de 143 MB diseñado para mejorar las capacidades de corrección ortográfica, gramatical y de puntuación del modelo Iris Fast, un modelo derivado de Qwen 3.5 2B entrenado por ImAXISOG. No es un modelo independiente: funciona exclusivamente como complemento de `iris-qwen-3.5-2b-v0.8-Q4_K_S.gguf` dentro de la aplicación Iris (versión 0.17.0 o superior en Windows), donde se descarga y aplica de forma automática.

El adaptador está orientado a tareas de escritura y corrección en inglés y hindi/hinglish, con la premisa de preservar el tono y las palabras originales del usuario y de no modificar textos ya correctos. Se distribuye en cuantización Q8_0 compatible con llama.cpp mediante `--lora`, y se ofrece una variante MLX para macOS. Su relevancia radica en que demuestra un patrón de distribución de mejoras especializadas vía adaptadores cuantizados, reduciendo el coste de despliegue en dispositivos locales.

Al estar entrenado sobre Iris Fast (derivado de Qwen 3.5 2B, arquitectura transformer de 2B parámetros), hereda las características de contexto, idiomas y licencia Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base: Qwen 3.5 2B vía Iris Fast) |
| Parámetros totales | No disponible (adaptador LoRA; rango 128, almacenado en 8 bits) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (adaptador); modelo base en Q4_K_S |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish (mencionado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp); variante MLX para macOS |

## Arquitectura y entrenamiento

El adaptador se entrenó con LoRA de rango 128 sobre Iris Fast (que a su vez deriva de Qwen 3.5 2B de Alibaba, licencia Apache 2.0) y posteriormente se almacenó en 8 bits para su uso con llama.cpp. Los archivos originales de Fast permanecen sin cambios: el adaptador se aplica en tiempo de carga mediante `--lora`.

Los datos de entrenamiento consistieron en pares de mensajes correctos junto con versiones de esos mismos mensajes con errores introducidos, además de mensajes en hindi y hinglish con sus equivalentes en inglés. Estos datos se generaron con modelos de IA y programas, y no se han publicado. No se especifica el número de tokens de entrenamiento ni si se emplearon técnicas de alineación como RLHF o DPO. El autor indica que no se utiliza contenido escrito por usuarios de Iris en el entrenamiento, ya que la comprobación se realiza localmente.

## Capacidades

- Corrección ortográfica, gramatical y de puntuación en inglés, hindi y hinglish.
- Preservación del tono y de las palabras originales del usuario.
- Detección incremental de errores: los textos correctos se dejan tal cual.
- Integración como adaptador LoRA en llama.cpp (`--lora`) y aplicación automática dentro de Iris 0.17.0+ en Windows.
- Variante MLX para macOS.
- No es un modelo de propósito general: solo modifica el comportamiento de Iris Fast en la función Fix.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- **Corrección de textos en editores integrados con Iris:** el adaptador mejora la tasa de detección de errores ortográficos y gramaticales en la función Fix de Iris, manteniendo el tono del autor, útil en herramientas de escritura local.
- **Revisión de correos y mensajes en inglés:** aplicación del adaptador sobre Iris Fast para revisar mensajes cortos antes de enviarlos, con correcciones que respetan las palabras originales del usuario.
- **Procesamiento de mensajes en hindi y hinglish:** soporte para variantes mixtas hindi-inglés, aunque el autor recomienda el modelo Best quality (iris-gemma-4-e4b-it-gguf) para mayor calidad en estos idiomas.
- **Flujos de escritura en dispositivo:** al ejecutarse con llama.cpp en local, permite corregir texto sin enviar datos a servidores externos, adecuado para entornos con requisitos de privacidad.
- **Integración en pipelines personalizados con llama.cpp:** al ser un LoRA GGUF estándar, puede cargarse con `--lora` en scripts propios usando la línea base `iris-qwen-3.5-2b-v0.8-Q4_K_S.gguf`.
- **Prototipado de adaptadores especializados:** sirve como referencia de un LoRA Q8_0 de bajo peso (143 MB) aplicado sobre un modelo de 2B, útil para experimentar con mejoras incrementales sobre modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 143 MB en disco (Q8_0) y se suma al modelo base `iris-qwen-3.5-2b-v0.8-Q4_K_S.gguf`.
- El repositorio tiene un tamaño de 0.1 GB.
- Al estar basado en un modelo de 2B parámetros en Q4_K_S, se espera que sea ejecutable en GPUs de consumo modernas y en CPU con llama.cpp; el autor no publica cifras concretas de VRAM.
- Despliegue: llama.cpp (probado con `b12110` mediante `--lora`) dentro de Iris 0.17.0+ en Windows; variante MLX para macOS.
- Latencia: el autor indica que los textos con muchos errores pueden tardar un poco más, porque se corrige una mayor parte del texto.
- No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Función | Disponibilidad |
|---|---|---|---|---|---|
| Iris Fix (este adaptador) | LoRA sobre 2B (rango 128) | No disponible | Apache 2.0 | Corrección gramatical/ortográfica sobre Iris Fast | GGUF (llama.cpp) y MLX |
| Iris Fast (base) | 2B (Qwen 3.5 2B) | No disponible | Apache 2.0 | Modelo base de Iris, sin el adaptador Fix | GGUF Q4_K_S |
| Iris Best quality (iris-gemma-4-e4b-it-gguf) | No disponible | No disponible | No disponible | Alternativa de mayor calidad, recomendada para hindi/hinglish | GGUF |

## Limitaciones y advertencias

- Sigue cometiendo errores: puede no detectar algún fallo o modificar texto que ya era correcto.
- Solo funciona con el modelo base concreto `iris-qwen-3.5-2b-v0.8-Q4_K_S.gguf` (SHA-256 `84937207d9ef6bbd7b2efeb156a41bf693f163e5e08720c089cce30b93a09871`). Cargarlo sobre otro modelo de tamaño similar produce salida incoherente.
- No está diseñado para versiones antiguas de Iris, que no lo detectan.
- La calidad en hindi y hinglish es inferior a la del modelo Iris Best quality.
- Solo se ha probado dentro de Iris con llama.cpp `b12110` y los prompts específicos de la función Fix; no se garantiza su comportamiento en otros programas.
- El adaptador no tiene utilidad si falta el modelo Fast o si el archivo está dañado; en ese caso Iris usa Fast sin el complemento.
- Licencia Apache 2.0: permitida para uso comercial, pero derivada de Qwen 3.5 2B de Alibaba, por lo que conviene conservar las atribuciones requeridas por la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-fix-gguf
- Modelo base (Iris Fast GGUF): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Variante MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-fix-mlx
- Modelo Iris Best quality: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Aplicación Iris: https://iris.imabhishek.fyi/
- Qwen 3.5 2B (base original): https://huggingface.co/Qwen/Qwen3.5-2B
