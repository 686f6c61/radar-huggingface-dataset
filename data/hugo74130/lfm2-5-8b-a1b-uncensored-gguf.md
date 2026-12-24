# hugo74130/LFM2.5-8B-A1B-UNCENSORED-GGUF

## Resumen

LFM2.5-8B-A1B-UNCENSORED-GGUF es un repositorio de cuantizaciones GGUF del modelo LiquidAI/LFM2.5-8B-A1B, publicado por el usuario hugo74130. Se trata de una mezcla de expertos (MoE) de 8B de parametros totales y aproximadamente 1B de parametros activos, segun la nomenclatura del modelo base. El autor aplica una matriz de importancia (imatrix) calculada sobre datos de chat, codigo y llamadas a herramientas, y comprime principalmente los expertos enrutados mientras mantiene en alta precision la atencion, el experto compartido, los embeddings y la salida.

El interes practico de este repositorio es doble: por un lado, ofrece una version cuantizada a unos 4,9 GB que permite ejecutar un MoE de 8B en GPU de consumo con llama.cpp; por otro lado, se comercializa como variante "uncensored", es decir, con el ajuste de seguridad del modelo base presumiblemente relajado o eliminado. El autor no documenta el metodo exacto de esa modificacion, lo que es una caveat importante para uso en produccion.

La cuantizacion se distribuye en dos variantes: Custom-MIFP4V2 y Custom-MIFP4V2-GPTQ, ambas con 4,25 bits por peso en expertos y 4,61 bits por peso totales, con una divergencia KL de 0,0479 y 0,0433 respectivamente frente al GGUF de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun tags del repo y nomenclatura del modelo base |
| Parametros totales | 8B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | ~1B (segun nombre "A1B" del modelo base; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | GGUF Custom-MIFP4V2 (IQ4_XS) y Custom-MIFP4V2-GPTQ (IQ4_XS), 4,25 bits/peso en expertos y 4,61 bits/peso totales |
| Idiomas soportados | No disponible |
| Licencia | other (heredada de LiquidAI/LFM2.5-8B-A1B) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-8B-A1B, una arquitectura de mezcla de expertos con 8B de parametros totales y aproximadamente 1B activos por token. La model card de este repositorio no detalla la arquitectura interna del modelo base ni los datos de su entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original de LiquidAI.

Lo que si documenta el autor de esta cuantizacion es el proceso de compresion: se calcula una matriz de importancia (imatrix) sobre datos de chat, codigo y tool-calling, y se aplica compresion agresiva a los expertos enrutados (4,25 bits/peso) mientras se preservan en alta precision las capas de atencion, el experto compartido, los embeddings y la cabeza de salida. No se elimina ningun experto. La variante GPTQ anade una correccion posterior que mejora ligeramente la fidelidad: KLD de 0,0433 frente a 0,0479, y 91,9% de coincidencia en el token top frente a 91,4%. La KLD se mide con `llama-perplexity --kl-divergence` sobre textos no usados para construir la imatrix.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento y generacion de codigo, segun el tipo de datos usado para la imatrix (chat, codigo y tool-call).
- Soporte de llamadas a herramientas (tool calling / function calling), inferido del uso de datos de tool-call en la imatrix y del tag `endpoints_compatible`.
- Ejecucion como MoE con un subconjunto reducido de expertos activos por token, lo que reduce el coste computacional frente a un denso de 8B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": el autor declara haber relajado o eliminado el ajuste de seguridad del modelo base, sin documentar el metodo.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con unos 4,9 GB de pesos en GGUF IQ4_XS, el modelo cabe en una GPU de consumo de 8 GB o mas y permite mantener conversaciones multi-turno con una ventana configurable (el ejemplo del autor usa 16.384 tokens).
- Generacion de codigo asistida en IDE con llama.cpp o llama-server: el modelo se expone como endpoint compatible con la API de OpenAI (`endpoints_compatible`) y puede integrarse en extensiones de editor que envien prompts de codigo y reciban completados.
- Agentes con tool calling en entornos de bajos recursos: al soportar llamadas a herramientas y caber en hardware modesto, es adecuado para prototipos de agentes que consultan APIs o bases de datos locales sin depender de la nube.
- Procesamiento por lotes en CPU o GPU hibrida: llama.cpp puede mantener parte de los expertos en RAM si la VRAM es insuficiente, lo que permite ejecutar el modelo en servidores sin GPU dedicada para tareas de generacion no interactivas.
- Investigacion sobre cuantizacion de MoE: el repositorio documenta KLD, bits por peso y coincidencia de token top, lo que lo convierte en un caso de estudio reproducible para evaluar tecnicas de imatrix y GPTQ aplicadas a expertos enrutados.
- Despliegue en entornos con requisitos de contenido permisivo: la variante "uncensored" puede interesar a proyectos de ficcion, roleplay o generacion creativa donde los filtros del modelo base resultan restrictivos, siempre que el operador asuma la responsabilidad legal y etica del contenido generado.
- Servidor de inferencia ligero con llama-server: el comando documentado (`llama-server -m ... -c 16384`) levanta un servidor HTTP listo para integrarse en aplicaciones web o pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente al GGUF de referencia:

| Variante | Bits/peso expertos | Bits/peso total | Tamano | KLD (menor = mejor) | Coincidencia token top |
|---|---:|---:|---:|---:|---:|
| Custom-MIFP4V2 | 4,25 | 4,61 | 4,9 GB | 0,0479 | 91,4% |
| Custom-MIFP4V2-GPTQ | 4,25 | 4,61 | 4,9 GB | 0,0433 | 91,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan unos 4,89 GB en disco; con overhead de contexto (16.384 tokens) y buffers de llama.cpp, se puede estimar un rango de 6 a 8 GB de VRAM para carga completa en GPU.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). En GPUs de 24 GB o mas el modelo cabe holgadamente con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con la cuantizacion IQ4_XS. En GPUs con menos VRAM, llama.cpp puede mantener parte de los expertos en RAM del sistema.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). vLLM y TGI no estan documentados para este archivo.
- Nota critica: los archivos miFP4 requieren una version parcheada de llama.cpp, segun advierte el autor; sin ese parche la carga puede fallar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-UNCENSORED-GGUF (este) | 8B totales / ~1B activos | No disponible (ejemplo con 16.384) | other | GGUF, 4,9 GB | Cuantizacion comunitaria con imatrix y variante uncensored |
| LiquidAI/LFM2.5-8B-A1B (original) | 8B totales / ~1B activos | No disponible | other | Pesos originales en HF | Modelo base oficial; incluye ajuste de seguridad |
| Otros MoE de ~8B en GGUF (p. ej. variantes Qwen o Mixtral pequenos) | ~7-8B | Variable | Variable | GGUF | No se dispone de datos comparativos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La variante "uncensored" implica que el ajuste de seguridad del modelo base ha sido modificado o eliminado; el autor no documenta el metodo, por lo que el comportamiento en temas sensibles es impredecible y no apto para productos orientados al publico general sin filtros adicionales.
- La licencia es "other" y se hereda del modelo base; no se detallan los terminos concretos, por lo que es obligatorio revisar la licencia de LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial.
- Los archivos miFP4 requieren una build parcheada de llama.cpp; con versiones estandar el modelo puede no cargar o hacerlo de forma incorrecta.
- La cuantizacion a 4,25 bits/peso en expertos introduce perdida de fidelidad: solo el 91,4-91,9% de los tokens top coinciden con el modelo de referencia, lo que puede degradar tareas sensibles a precision (matematicas, codigo complejo).
- Los recuentos de parametros (8B totales, 1B activos) provienen del nombre del modelo base y no han sido verificados; no deben usarse para calcular VRAM sin medir.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en menos de dos minutos, lo que sugiere que no ha sido validado por la comunidad.
- El contexto maximo real del modelo base no esta documentado en esta ficha; el valor 16.384 del ejemplo de ejecucion es una eleccion del autor, no necesariamente el limite arquitectonico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hugo74130/LFM2.5-8B-A1B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
