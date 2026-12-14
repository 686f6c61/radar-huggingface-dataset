# ggufvault/gemma-4-E2B-GGUF

## Resumen

`ggufvault/gemma-4-E2B-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-E2B`, generada por el usuario ggufvault mediante `llama.cpp`. El modelo base pertenece a la familia Gemma 4 de Google y se distribuye con arquitectura `Gemma4ForConditionalGeneration`, lo que indica un modelo multimodal de tipo any-to-any (entrada y salida de imagen y texto). El repositorio ofrece cuatro cuantizaciones estaticas K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

La relevancia de esta publicacion es practica: empaqueta el modelo base en formato GGUF listo para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con tamanos de archivo de entre 4,09 GB y 4,96 GB. Esto permite desplegar un modelo de ~5,12B parametros en hardware de consumo, algo imposible con los pesos en BF16 originales.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 14 de diciembre de 2026. La model card es escueta: se limita a describir el proceso de cuantizacion, los ficheros disponibles y los comandos de ejecucion, sin aportar informacion sobre el entrenamiento, los datos del modelo base ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 5,12B (model card); 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Gemma4ForConditionalGeneration`, una clase de modelo condicional de la familia Gemma 4. Los tags del repositorio incluyen `image-text-to-text` y `any-to-any`, lo que sugiere capacidades multimodales de entrada y salida. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea Mixture of Experts.

En cuanto al entrenamiento, la model card no aporta ningun dato: no se especifica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o similares. Esta publicacion es exclusivamente una conversion a GGUF del modelo `google/gemma-4-E2B`; el autor de la cuantizacion no ha documentado el proceso de entrenamiento del modelo original.

La innovacion tecnica de este repositorio es la conversion estatica K-Quant mediante `llama.cpp`. Se menciona que las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) estan disponibles por separado en `ggufvault/gemma-4-E2B-i1-GGUF`. El formato de prompt documentado es el estandar de Gemma con etiquetas `start_of_turn` y `end_of_turn`.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con el template de Gemma.
- Procesamiento de imagen y texto (`image-text-to-text`) y modalidad any-to-any segun los tags del repositorio.
- Soporte de tool calling nativo cuando se ejecuta con `llama-server --jinja`, segun la model card.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`, lo que permite integrarlo en Open WebUI y LM Studio.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible.

## Casos de uso

- Asistente local en escritorio: con la cuantizacion Q4_K_M (4,09 GB) el modelo cabe en GPUs de consumo con 6-8 GB de VRAM, permitiendo un asistente conversacional offline mediante Ollama o LM Studio.
- Procesamiento de documentos con imagenes: gracias a su naturaleza image-text-to-text, puede emplearse para extraer y describir contenido de capturas, diagramas o formularios en un pipeline local.
- Prototipado de agentes con tool calling: el soporte de `--jinja` en `llama-server` habilita function calling para construir agentes que consulten APIs externas sin depender de servicios en la nube.
- Integracion en Open WebUI: el servidor compatible con OpenAI en `http://127.0.0.1:8080/v1` permite conectar el modelo como backend de una interfaz de chat self-hosted para equipos pequenos.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local con llama.cpp, los datos no salen del equipo, lo que encaja en escenarios sanitarios o juridicos con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles de cuantizacion (Q8_0 a Q4_K_M) con tamanos documentados, util para medir la degradacion de calidad frente al coste de memoria en un hardware concreto.
- Servidor de inferencia ligero con llama-swap: la configuracion YAML incluida permite gestionar el modelo junto a otros en un unico endpoint con carga bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card:
  - Q8_0: 4,96 GB de archivo, ~6,1 GB de RAM/VRAM.
  - Q6_K: 4,51 GB de archivo, ~5,5 GB de RAM/VRAM.
  - Q5_K_M: 4,29 GB de archivo, ~5,2 GB de RAM/VRAM.
  - Q4_K_M: 4,09 GB de archivo, ~5,0 GB de RAM/VRAM.
- La model card recomienda sumar 1-2 GB adicionales de headroom para la cache KV al elegir la cuantizacion.
- GPU de consumo: cabe en tarjetas con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070) usando Q4_K_M o Q5_K_M con offload completo. Con 6 GB (RTX 2060, GTX 1660 Super) conviene Q4_K_M y contexto reducido.
- GPU profesionales: A100, H100 o RTX 4090 no son necesarias para este tamano; permitirian Q8_0 con contexto amplio y multiples instancias.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/gemma-4-E2B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`, `llama-server`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles.
- Nota: el repositorio completo ocupa 17,9 GB, pero solo es necesario descargar el fichero de la cuantizacion elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el propio repositorio menciona la variante `ggufvault/gemma-4-E2B-i1-GGUF` con cuantizaciones iMatrix, que constituye una alternativa dentro del mismo ecosistema.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La model card no documenta el proceso de cuantizacion mas alla de indicar que se uso `llama.cpp` con K-Quants estaticas; no hay evaluacion de la perdida de calidad respecto al modelo base.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La longitud de contexto real no esta especificada; los ejemplos usan 8192 tokens, pero se desconoce el maximo del modelo base.
- Aunque la licencia declarada es Apache 2.0, conviene verificar los terminos del modelo base `google/gemma-4-E2B`, ya que las condiciones de la familia Gemma pueden incluir clausulas adicionales de uso aceptable.
- El soporte de tool calling depende de ejecutar `llama-server` con `--jinja`; sin esa bandera el comportamiento puede degradarse.
- Para produccion, la falta de benchmarks y de documentacion del modelo base hace recomendable una evaluacion propia antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
