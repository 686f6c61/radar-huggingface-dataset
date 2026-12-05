# here-be-dragons-ai/Kolibri-1.1-MLX-3bit

## Resumen

Kolibri-1.1 MLX 3-bit es una cuantización mixta de 3 y 6 bits, en formato MLX, del modelo Kolibri-1.1 de Aleph Alpha. Se trata de un modelo de mezcla de expertos (MoE) de 75.112.665.344 parámetros totales, con 3.400 millones de parámetros activos por token (75B-A3.4B), orientado a razonamiento y generación de texto en alemán e inglés. Esta conversión es una aportación de la comunidad (here-be-dragons-ai) y no una publicación oficial de Aleph Alpha.

El interés de esta ficha reside en que permite ejecutar un modelo de 75B en un Mac con Apple Silicon y 48 GB de memoria unificada, algo impensable con los pesos en bf16 o incluso en FP8 de bloque. El repositorio ocupa 33,9 GB (31,6 GiB de pesos en disco) y emplea 3,61 bits por peso de media: los expertos enrutados (72,5B de los 75,1B parámetros) se cuantizan a 3 bits afines con grupo de 64, mientras que atención, experto compartido, MLP denso de las capas 0 y 1, embedding y LM head se mantienen a 6 bits afines. El router MoE permanece en bf16 y `expert_bias` en fp32.

La relevancia actual es doble: por un lado, demuestra que es viable servir un MoE de razonamiento de gran tamaño en hardware de consumo con memoria unificada; por otro, incluye código de modelo propio (`kolibri1_1.py`, 624 líneas) que mlx-vlm importa y ejecuta al cargar, sin interruptor `trust_remote_code` ni confirmación. Esto exige auditar el fichero antes de usarlo, como con cualquier build que distribuya código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa cada cinco capas, K/V compartidas y MLP denso en capas 0 y 1 (tipo `kolibri1_1`) |
| Parametros totales | 75.112.665.344 (75,1B) |
| Parametros activos | 3,4B (75B-A3.4B) |
| Longitud de contexto | No disponible de forma explícita; la atención dispersa se describe hasta más de 16.384 tokens (con indexadores de bloque más allá de esa cifra) |
| Tipos de cuantizacion | Mixta 3/6 bits afín, grupo 64; media de 3,61 bits por peso; router en bf16 y `expert_bias` en fp32 |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con código de modelo propio en Python |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 75,1B parámetros totales y 3,4B activos. La arquitectura `kolibri1_1` incorpora atención dispersa en cada quinta capa: cada consulta atiende a los primeros 8 tokens, a los últimos 128 y a las 2.048 claves con mayor puntuación. Más allá de 16.384 tokens, cuatro capas indexadoras reducen primero la selección a los 1.024 mejores bloques de 16 claves. Seis de las diez capas dispersas comparten claves y valores con una capa anterior (shared K/V). Las claves y valores de las capas dispersas se redondean a NVFP4, igual que en el entrenamiento, y las capas 0 y 1 usan un MLP denso en lugar de MoE.

Esta build es una conversión comunitaria: los pesos FP8 de bloque del release original se dequantizaron a bf16 y se cuantizaron una sola vez, sin formato intermedio. El código incluido es un port de la implementación de llama.cpp de Aleph Alpha (PR ggml-org/llama.cpp#32891) y de su plugin de vLLM (`aleph-alpha-inference` 2.0.0). Hay una desviación respecto al entrenamiento, igual que en llama.cpp: la clave de un bloque es la media redondeada de las claves redondeadas, mientras que en entrenamiento se promedian las no redondeadas; solo afecta más allá de 16.384 tokens. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en alemán e inglés, con modo de pensamiento controlable mediante `reasoning_effort` (`none`, `low`, `medium`, `high`) o `enable_thinking`.
- Razonamiento multi-paso con separación entre el contenido de pensamiento (devuelto en el campo `reasoning`) y la respuesta final (`content`).
- Tool calling / function calling a través del campo estándar `tools`, combinable con razonamiento.
- Capacidades de agente: el modo de razonamiento y el soporte de herramientas permiten cadenas de varios pasos.
- Multilingüismo limitado a alemán e inglés.
- No se documentan capacidades de visión, audio ni otras modalidades; es una build solo de texto (el processor que devuelve `load()` es el tokenizador).
- Servido compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Razonamiento soberano en local para datos sensibles: un despacho jurídico o una administración pública alemana puede ejecutar el modelo en un Mac Studio con 48 GB sin enviar datos a la nube, aprovechando el soporte nativo de alemán y la licencia Apache 2.0.
- Asistente de atención al cliente en alemán e inglés: conversaciones multi-turno con contexto largo gracias a la atención dispersa, que mantiene coste de atención contenido más allá de 16.384 tokens.
- Generación de código y tareas de ingeniería en pipelines locales: el tool calling y el modo de razonamiento permiten integrarlo en flujos de CI/CD o en asistentes de terminal que invocan herramientas.
- Agentes autónomos de investigación documental: el modo `reasoning_effort=high` y el soporte de herramientas permiten descomponer consultas, invocar búsquedas y sintetizar respuestas en alemán.
- Prototipado y evaluación en Apple Silicon: investigadores que quieran medir el comportamiento de un MoE de 75B sin acceso a clústeres GPU pueden usar esta build como banco de pruebas, sabiendo que los benchmarks oficiales no aplican.
- Despliegue de un servidor OpenAI-compatible en una estación de trabajo: `python -m mlx_vlm.server` expone el modelo en el puerto 8080 para integrarlo con clientes existentes.
- Traducción y redacción técnica de-alemán/inglés en local para equipos que no pueden usar servicios en la nube por política de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible. La model card indica explícitamente que los resultados de evaluación publicados por Aleph Alpha se midieron sobre el modelo sin cuantizar servido con vLLM y no aplican a esta build. Las mediciones de calidad incluidas solo cubren Wikipedia y comparan contra el release FP8, sin cifras reproducidas aquí.

En cuanto a rendimiento de ejecución, la model card reporta mediciones en un M5 Pro con 48 GB, `iogpu.wired_limit_mb=40960`, mlx 0.32.4 y mlx-vlm 0.8.0, con una sola ejecución por prueba y sin cifras de tokens por segundo en el extracto disponible.

## Requisitos de hardware

- RAM: 48 GB como mínimo, con nada más grande ejecutándose en paralelo. Los pesos ocupan 31,6 GiB y el límite por defecto de GPU en macOS (dos tercios de 48 GB, 32 GiB) no deja espacio para el contexto; es necesario `sudo sysctl -w iogpu.wired_limit_mb=40960` hasta el siguiente reinicio.
- GPU: Apple Silicon con memoria unificada de 48 GB o más (medido en M5 Pro). No aplica a GPU NVIDIA o AMD.
- No cabe en GPU de consumo con VRAM discreta convencional; el requisito es memoria unificada de Apple.
- Despliegue: mlx-vlm 0.8.0 o superior (probado con 0.8.0 y 0.8.1 de PyPI, mlx 0.32.4). mlx-lm no puede cargar esta build porque el código del modelo se apoya en módulos de mlx-vlm. Servidor OpenAI-compatible con `python -m mlx_vlm.server`.
- Al cargar, mlx-vlm registra una línea `ERROR - Model type kolibri1_1 not supported` que es esperada: busca un procesador de imagen para este tipo de modelo, no lo encuentra y continúa sin él.
- El script `start-mlx_kolibri11.sh` del repositorio del autor configura la caché de prefijos y los ajustes de memoria para 48 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1.1 MLX 3-bit (esta build) | 75,1B | 3,4B | No disponible explícitamente; atención dispersa más allá de 16.384 | Apache 2.0 | Hugging Face, MLX |
| Aleph-Alpha/Kolibri-1.1 (original) | 75,1B | 3,4B | No disponible | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de esta build que permitan una comparación cuantitativa con alternativas. La comparación más directa es con el modelo original sin cuantizar, que requiere hardware muy superior (vLLM sobre GPU) y cuyos resultados de evaluación no son trasladables a esta conversión.

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial; Aleph Alpha no la respalda ni ha validado sus resultados.
- Los benchmarks publicados del modelo original no aplican a esta build cuantizada; la pérdida de calidad por la cuantización mixta 3/6 bits no está cuantificada en la información disponible.
- El repositorio incluye código de modelo (`kolibri1_1.py`) que mlx-vlm importa y ejecuta al cargar, sin interruptor `trust_remote_code` ni confirmación. Es imprescindible auditar el fichero antes de usarlo.
- Desviación respecto al entrenamiento en el cálculo de claves de bloque (media de claves redondeadas frente a no redondeadas), que solo afecta más allá de 16.384 tokens y cuya corrección no está completamente verificada según la propia model card.
- Idiomas limitados a alemán e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de sesgo en la información disponible.
- Requiere ajustar el límite de memoria de GPU en macOS (`iogpu.wired_limit_mb`) y no deja margen para otras cargas grandes; el contexto disponible con 48 GB es limitado.
- Sin el campo `reasoning_effort` o `enable_thinking`, el modelo no activa el razonamiento; el servidor ignora estos campos si se pasan dentro de `chat_template_kwargs` (comprobado en 0.8.1).
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las condiciones de la licencia del modelo base y a la guía de uso responsable de Aleph Alpha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/here-be-dragons-ai/Kolibri-1.1-MLX-3bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guía de uso responsable del modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1/blob/main/RESPONSIBLE_USE.md
- Blog de Aleph Alpha sobre Kolibri 1.1: https://aleph-alpha.com/en/blog/kolibri-1-1/
- Repositorio local-sovereign-mlx (código fuente del port, MIT-0): https://github.com/here-be-dragons-ai/local-sovereign-mlx
- Código del modelo en el repositorio: https://github.com/here-be-dragons-ai/local-sovereign-mlx/tree/main/kolibri1_1
- Script de arranque: https://github.com/here-be-dragons-ai/local-sovereign-mlx/blob/main/start-mlx_kolibri11.sh
- Datos de calidad y tiempos: https://github.com/here-be-dragons-ai/local-sovereign-mlx/tree/main/docs/kolibri11-quality
- PR de llama.cpp con la implementación de referencia: https://github.com/ggml-org/llama.cpp/pull/32891
