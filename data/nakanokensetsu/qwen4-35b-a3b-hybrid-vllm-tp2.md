# nakanokensetsu/Qwen4-35B-A3B-hybrid-vllm-tp2

## Resumen

Qwen4-35B-A3B-hybrid-vllm-tp2 es un empaquetado listo para servir del modelo Qwen4-35B-A3B, publicado por el usuario nakanokensetsu. No se trata de un modelo entrenado desde cero, sino de una combinacion de dos cuantizaciones publicas del mismo modelo base: los expertos enrutados (256 expertos por capa en 40 capas) provienen de la cuantizacion trellis de trymirai/Qwen4-35B-A3B-S, mientras que el resto de tensores (atencion, GDN, expertos compartidos, hyper-connections y vision) proceden de la cuantizacion INT8 W8A16 de halofx. El objetivo es claro: hacer que un MoE de gran tamano quepa y funcione en dos GPU de consumo de 12 GB cada una.

La relevancia de esta ficha radica en su enfoque de ingenieria de despliegue. El autor anade una tabla de n-gram por capa (PLE) en int4 para offload a SSD, embeddings en BF16 con las filas frecuentes en GPU y una cabeza MTP opcional en 4 bits para decodificacion especulativa. Todo ello requiere plugins especificos de vLLM (qwen4_s y qsa_oscar) y configuracion de tensor parallel con expert parallel. El autor reporta unas cifras de rendimiento concretas sobre 2x RTX 5070 de 12 GB en WSL2.

Es importante senalar que el propio autor documento un problema de calidad: en respuestas largas en japones, aproximadamente 8 de cada 10 contenian palabras en ingles o caracteres de estilo chino mezclados, un comportamiento que atribuye al modelo base y no a la cuantizacion. Por ello, el autor volvio su produccion a otro modelo (Bonsai 2.5 27B). Esta ficha describe el artefacto tal como se publico, con sus cifras y sus caveats.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion, GDN, expertos compartidos y hyper-connections; incluye vision y cabeza MTP |
| Parametros totales | 2.369.137.299 (dato real de safetensors del repo; el nombre del modelo indica 35B-A3B del base, no disponible el desglose exacto) |
| Parametros activos | No disponible (el nombre del base sugiere A3B, pero no se confirma en la informacion) |
| Longitud de contexto | 131.072 tokens (contexto medido en el despliegue del autor) |
| Tipos de cuantizacion | Expertos enrutados en trellis (2-5 bits); resto de tensores en INT8 W8A16 GPTQ (grupo 128); tabla n-gram PLE en int4; cabeza MTP en 4 bits; embeddings en BF16 |
| Idiomas soportados | No disponible (el autor reporta problemas de mezcla de idiomas en japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (trellis-*.safetensors, dense-*.safetensors, mtp-experts-w4.safetensors) mas ficheros auxiliares ngram-int4.rows y embed_ssd/ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa a lo largo de 40 capas, e incorpora componentes adicionales como atencion, GDN, expertos compartidos, hyper-connections y un modulo de vision. Esta publicacion no entrena ni afina el modelo: combina dos cuantizaciones existentes sin recuantizar los pesos (salvo los expertos MTP opcionales). Los expertos enrutados se toman de la cuantizacion trellis de trymirai, y el resto de tensores de la cuantizacion INT8 W8A16 de halofx.

La innovacion tecnica de este empaquetado esta en el despliegue. Se anade una tabla de n-gram por capa (PLE) en int4, reempaquetada como registros de 66 bytes para el offload a SSD de vLLM, que se lee de disco en cada paso. Los embeddings se sirven en BF16 con las filas frecuentes en GPU y el resto en SSD. La cabeza MTP en 4 bits permite decodificacion especulativa, aunque viene desactivada por defecto. El serving requiere los plugins qwen4_s y qsa_oscar, vLLM 0.34.0, tensor parallel de 2 con expert parallel y la opcion de engram con disk_offload. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Procesamiento de vision: el empaquetado incluye los tensores del modulo de vision en la parte INT8.
- Decodificacion especulativa: la cabeza MTP en 4 bits esta disponible pero desactivada por defecto.
- Contexto largo: soporta hasta 131.072 tokens en el despliegue medido, con un pool de KV de aproximadamente 312K tokens.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor documenta problemas de mezcla de idiomas en japones.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE grande en hardware de consumo: el empaquetado permite servir un modelo de la familia Qwen4-35B-A3B en dos GPU de 12 GB mediante tensor parallel y offload a SSD, un escenario antes reservado a GPU de datacenter.
- Inferencia con contexto largo en local: con 131.072 tokens de contexto y un pool de KV de aproximadamente 312K tokens, es adecuado para procesar documentos extensos o conversaciones multi-turno largas en una estacion de trabajo.
- Experimentacion e investigacion: util para investigadores que quieran estudiar el comportamiento de un MoE cuantizado de forma hibrida (trellis + INT8) sin disponer de un clúster.
- Servicio de alto throughput en pequeno cluster: las cifras del autor (unos 516 tok/s con 8 peticiones y 734 tok/s con 16) lo hacen viable para prototipos de servicio con varias peticiones concurrentes.
- Evaluacion de tecnicas de offload: la tabla PLE en SSD y los embeddings con filas frecuentes en GPU sirven como referencia para probar estrategias de offload en vLLM.
- Pruebas de decodificacion especulativa: la cabeza MTP en 4 bits permite experimentar con speculative decoding sobre el modelo base.
- Generacion de codigo en produccion: no disponible en la informacion proporcionada; no se confirma soporte de tool calling ni integracion en pipelines.

## Benchmarks y rendimiento

El autor reporta cifras de rendimiento del despliegue, no benchmarks de calidad. Medido sobre 2x RTX 5070 de 12 GB (WSL2, PCIe x4 en la segunda tarjeta), contexto de 131.072 tokens y pool de KV de aproximadamente 312K tokens:

| Metrica | Valor |
|---|---|
| Decode, 1 peticion | ~123 tok/s |
| Decode, 8 peticiones (total) | ~516 tok/s |
| Decode, 16 peticiones (total) | ~734 tok/s |
| Time to first token, prompt de ~10K tokens con 4 peticiones decodificando | ~2,7 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el despliegue medido usa 2x 12 GB (24 GB en total) con offload a SSD de la tabla PLE (9,9 GB) y parte de los embeddings.
- GPU recomendadas: el autor valida 2x RTX 5070 de 12 GB; por el diseno de tensor parallel, cabria esperar compatibilidad con otras parejas de GPU de 12 GB o superiores, aunque no se confirma en la informacion.
- Cabe en consumer GPU: si, en dos GPU de consumo de 12 GB con offload a SSD.
- Opciones de despliegue: vLLM 0.34.0 con los plugins qwen4_s y qsa_oscar, tensor parallel de 2, expert parallel y engram con disk_offload. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~123 tok/s con una peticion; ~516 tok/s con 8; ~734 tok/s con 16; TTFT de ~2,7 s en el escenario descrito.
- Almacenamiento: el repo ocupa 28,3 GB y el despliegue lee de disco la tabla n-gram de 9,9 GB en cada paso, por lo que se recomienda SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hybrid-vllm-tp2 (este) | 2.369.137.299 en safetensors (base 35B-A3B) | 131.072 tokens | ~123 tok/s (1 peticion), ~734 tok/s (16) en 2x RTX 5070 | Apache-2.0 | Hugging Face, requiere plugins de vLLM |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| trymirai/Qwen4-35B-A3B-S (expertos trellis) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ (INT8) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Ternary Bonsai 2.5 27B (referencia del autor) | No disponible | No disponible | ~92 tok/s (1 peticion) segun el autor | No disponible | No disponible |

Los tres primeros son el modelo base y las dos cuantizaciones de origen; no se dispone de sus especificaciones completas en la informacion proporcionada. La comparacion con Bonsai 2.5 27B se limita a la tasa de mezcla de idiomas y al throughput reportados por el autor.

## Limitaciones y advertencias

- Mezcla de idiomas: en el 52 de 64 respuestas largas en japones aparecieron palabras en ingles o caracteres de estilo chino; el autor lo atribuye al modelo base, no a la cuantizacion, y se reproduce tambien con el modelo en BF16.
- Dependencia de plugins: requiere los plugins qwen4_s y qsa_oscar y una version concreta de vLLM (0.34.0); no es un artefacto plug-and-play con llama.cpp, Ollama o TGI.
- Offload a disco: la tabla n-gram de 9,9 GB se lee de disco en cada paso, lo que exige SSD y penaliza en almacenamiento lento.
- Contexto y rendimiento: las cifras de throughput y TTFT corresponden a un hardware concreto (2x RTX 5070, WSL2, PCIe x4); no deben extrapolarse sin validacion.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Uso comercial: la licencia es Apache-2.0, pero el autor remite a las licencias de las fuentes (Qwen, Mirai, halofx); conviene verificar cada una antes de un uso en produccion.
- El autor movio su produccion a otro modelo (Bonsai 2.5 27B) por el problema de mezcla de idiomas, lo que es una senal de cautela para despliegues en japones.
- Los pesos no se recuantizaron salvo los expertos MTP opcionales; cualquier problema de la cuantizacion de origen se hereda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakanokensetsu/Qwen4-35B-A3B-hybrid-vllm-tp2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion trellis de expertos: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Cuantizacion INT8 W8A16: https://huggingface.co/halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ
- Repositorio de plugins y serving: https://github.com/Nakanokensetsu/qwen4-35b-a3b-wsl-tp2
- Articulo tecnico (japones) sobre el despliegue: https://qiita.com/nakanokensetsu/items/afcb96a28d9b9cae0e8b
- Articulo tecnico (japones) sobre la mezcla de idiomas: https://qiita.com/nakanokensetsu/items/fbfbefcd8e31c884c606
- Discusion sobre mezcla de idiomas en el modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/45
- Issue sobre mezcla de idiomas en el repositorio de Qwen4: https://github.com/QwenLM/Qwen4/issues/15
