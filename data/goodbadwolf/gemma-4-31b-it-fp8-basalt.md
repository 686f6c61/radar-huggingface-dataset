# goodbadwolf/Gemma-4-31B-it-FP8.Basalt

## Resumen

Gemma-4-31B-it-FP8.Basalt es un empaquetado cuantizado del modelo instruction-tuned Google Gemma 4 31B IT, preparado por el usuario goodbadwolf para su uso con Basalt, un motor de inferencia local. El pack mantiene las proyecciones feed-forward en FP8 en lugar de NVFP4, sacrificando unos 9,1 GB de espacio en disco a cambio de una mayor fidelidad respecto al modelo BF16 original de Google.

El fichero único de 35,23 GB incluye tokenizador, plantilla de chat, proyector de visión y el asistente de Google para decodificación especulativa. Está pensado para ejecutar el modelo en GPUs Blackwell (RTX PRO 6000) con KV cache en FP16 y un contexto declarado de hasta 262.144 tokens, aunque con prompts muy largos la latencia de lectura puede ser de minutos.

Es relevante porque ofrece una alternativa a los packs NVFP4 publicados oficialmente para Basalt, con una divergencia KL media de 0,0053 frente a 0,0319 y una tasa de coincidencia del token superior del 98,44 % frente al 96,34 %. La licencia del pack es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 31B IT de Google), con proyector de visión |
| Parametros totales | 31B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 en proyecciones feed-forward; atencion en FP8; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario .basalt (fichero único de 35,23 GB) para Basalt 0.10.0 |

## Arquitectura y entrenamiento

El modelo base es Google Gemma 4 31B IT, un transformer instruction-tuned con soporte de entrada de imagen mediante proyector de visión. El pack ha sido convertido con Basalt 0.10.0 omitiendo la opción `--mlp-nvfp4` para conservar las proyecciones feed-forward en FP8; la atención también se almacena en FP8. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO del modelo base en la documentación proporcionada.

El pack incluye además el asistente de Google (google/gemma-4-31B-it-assistant) para decodificación especulativa, lo que acelera la generación al reutilizar predicciones de un modelo borrador más pequeño. La conversión preserva la fidelidad al BF16 de Google con una divergencia KL media de 0,0053 y una coincidencia del 98,44 % en el token superior, medidas sobre la suite de calidad de Basalt de 410 conversaciones.

## Capacidades

- Generación de texto y razonamiento en modo instruction-tuned.
- Entrada multimodal de imagen mediante proyector de visión incluido en el pack; el autor confirma pruebas con entrada de texto e imagen.
- Soporte de decodificación especulativa usando el asistente de Google incluido.
- Modo thinking del modelo (las pruebas del autor se realizaron con thinking desactivado).
- Plantilla de chat y tokenizador incluidos en el pack.
- No se dispone de información sobre tool calling, function calling ni capacidades de agentes en la documentación proporcionada.
- Idiomas soportados no disponibles.

## Casos de uso

- Inferencia local en estación de trabajo Blackwell: el pack está medido en RTX PRO 6000 Workstation y Max-Q, con 59,7 y 50,8 tokens/s respectivamente con prompts de ~61.800 tokens; adecuado para desarrolladores que quieran ejecutar el 31B en local sin servidores externos.
- Análisis de documentos e imágenes: al incorporar proyector de visión y contexto de 262.144 tokens, se pueden pasar capturas, diagramas o documentos escaneados junto con texto largo.
- Procesamiento de prompts muy largos: soporta hasta 223.096 tokens de entrada medidos en Max-Q a 27,2 tokens/s, útil para resúmenes de repositorios, transcripciones o expedientes extensos, asumiendo latencias de primer token de varios minutos.
- Servicio local compatible con API OpenAI: el comando `basalt serve` expone `/v1/chat/completions`, lo que permite integrarlo en aplicaciones existentes que ya hablan el protocolo de OpenAI.
- Evaluación de fidelidad frente a cuantizaciones más agresivas: útil para pipelines que necesiten alta coincidencia con el modelo BF16 de Google (98,44 % top-token) y puedan aceptar el coste extra de 9,1 GB frente a NVFP4.
- Aceleración con decodificación especulativa: al incluir el asistente de Google, sirve para escenarios de generación larga donde el throughput importa más que la huella en disco.
- Desarrollo y pruebas de Basalt: como pack de referencia para validar Basalt 0.10.0 con un modelo de 31B y precisión FP8 en MLP.

## Benchmarks y rendimiento

| Medición | FP8 MLP (este pack) | NVFP4 MLP + FP8 atencion (pack Basalt) |
|---|---:|---:|
| Tamaño de fichero | 35,23 GB | 26,13 GB |
| Divergencia KL media | 0,0053 | 0,0319 |
| Coincidencia token superior | 98,44 % | 96,34 % |

Mediciones de rendimiento en Blackwell (prompt cache vacío, thinking off, KV FP16, mediana de tres ejecuciones):

| GPU | Tokens de prompt | TTFT | Generación |
|---|---:|---:|---:|
| RTX PRO 6000 Workstation Edition, 600 W | 61.796 | 16,9 s | 59,7 tok/s |
| RTX PRO 6000 Max-Q, 300 W | 61.797 | 23,8 s | 50,8 tok/s |
| RTX PRO 6000 Max-Q, 300 W | 223.096 | 209,1 s | 27,2 tok/s |

## Requisitos de hardware

- VRAM estimada: el pack pesa 35,23 GB en disco; la KV cache en FP16 y los buffers de Basalt requieren VRAM adicional, no cuantificada en la documentación. Una GPU con 48 GB o más es el escenario razonable dado el tamaño del pack y las pruebas en RTX PRO 6000.
- GPU recomendadas: RTX PRO 6000 Blackwell (tanto la versión Workstation de 600 W como la Max-Q de 300 W). No hay medidas publicadas para A100, H100 ni otras GPUs.
- Consumidor: no hay información que confirme que el pack quepa en GPUs de consumo.
- Despliegue: Basalt 0.10.0 (`bin/basalt serve`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario `.basalt`.
- Throughput: 59,7 tok/s en Workstation 600 W y 50,8 tok/s en Max-Q 300 W con prompts de ~61.800 tokens; 27,2 tok/s con 223.096 tokens.
- Latencia de primer token: 16,9 s a 23,8 s con ~61.800 tokens de prompt; 209,1 s con 223.096 tokens.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño fichero | Fuente | Rendimiento fidelidad | Licencia |
|---|---|---:|---|---|---|
| Gemma-4-31B-it-FP8.Basalt (este) | .basalt (FP8 MLP) | 35,23 GB | goodbadwolf | KL 0,0053; 98,44 % top-token | Apache 2.0 |
| Gemma-4-Basalt (NVFP4) | .basalt (NVFP4 MLP) | 26,13 GB | jesdga | KL 0,0319; 96,34 % top-token | no disponible en la información |
| google/gemma-4-31B-it (BF16 original) | safetensors | no disponible | Google | referencia | no disponible en la información |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes; actualizado el mismo día de creación, por lo que no hay validación externa de la comunidad.
- La cuantización FP8 introduce divergencia frente al BF16 de referencia (KL media 0,0053), aunque menor que el pack NVFP4.
- Prompts largos conllevan latencias de primer token de minutos (209,1 s medidos con 223.096 tokens), lo que puede hacer inviable el uso interactivo con contextos cercanos al máximo.
- Solo se ha validado en GPUs Blackwell RTX PRO 6000; no hay resultados para otras generaciones.
- Requiere Basalt 0.10.0 y formato propietario `.basalt`, sin soporte declarado en ecosistemas como GGUF o safetensors estándar.
- Idiomas soportados, sesgos y composición del modelo base no se detallan en la información disponible.
- La licencia del pack es Apache 2.0, pero conviene verificar la licencia y términos del modelo base Google Gemma 4 31B IT antes de uso comercial.
- El pack incluye un asistente de Google para decodificación especulativa; su licencia y términos dependen del modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/goodbadwolf/Gemma-4-31B-it-FP8.Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Método de comparación y precisión (Basalt): https://github.com/jesdga95/basalt/blob/f5c69f9bd/docs/precision/gemma4.md#against-the-reference
- Pack NVFP4 de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Asistente de Google para decodificación especulativa: https://huggingface.co/google/gemma-4-31B-it-assistant/tree/627c5ec1458b9086b841a91e0512fd31fd2fbbf1
