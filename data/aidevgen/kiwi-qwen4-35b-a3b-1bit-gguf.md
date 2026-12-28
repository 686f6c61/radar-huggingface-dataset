# aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF

## Resumen

Kiwi-Qwen4-35B-A3B-1bit-GGUF es una cuantizacion GGUF experimental de 1 bit en los expertos del modelo MoE Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. El objetivo es reducir el peso en disco y en memoria de un modelo de 35B parametros totales con 3B activos a unos 21 GB (frente a los ~34 GB de la variante Mango del mismo autor), permitiendo inferencia local en equipos con poca RAM mediante llama.cpp y el motor aidevgen.

El autor la clasifica explicitamente como EXPERIMENTAL: es algo mas rapida que Mango en CPU, pero pierde precision de forma notable (aproximadamente 3 veces la divergencia respecto al modelo original). Solo la variante Ternberry tiene un tamano de descarga menor. La recomendacion del autor es clara: elegir Kiwi cuando la memoria sea la restriccion y Mango cuando importe la calidad.

El repo ocupa 22,7 GB e incluye un drafter head MTP separado (mtphead-Qwen4-35B-A3B_Q4_K.gguf, 1,58 GB) para decodificacion especulativa. La licencia es aidevgen-community-license-1.0, no estandar, y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (metadatos del Hub: 1.875.743.488 parametros de pesos completos) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 8192 tokens en la configuracion de ejemplo (`-c 8192`); no disponible el maximo nativo del modelo base |
| Tipos de cuantizacion | 1 bit en expertos, precision mixta; drafter head en Q4_K |
| Idiomas soportados | en (ingles) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos. Kiwi aplica cuantizacion de 1 bit a los expertos con precision mixta (build interno `iq1s_A_mixB`), lo que reduce el archivo a unos 21 GB frente a los ~34 GB de Mango. No hay informacion disponible sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica principal de esta ficha es el uso de decodificacion especulativa mediante un drafter head MTP publicado aparte (`mtphead-Qwen4-35B-A3B_Q4_K.gguf`, 1,58 GB), que se activa con `--mtp-override` en el motor aidevgen v1.2.1 o superior. El modelo verifica cada token draftado. El autor advierte de un problema conocido ya corregido: el nombre antiguo del archivo (`mtp-Qwen4-35B-A3B-Q4_K.gguf`) colisionaba con el autodescubrimiento de sidecars de llama.cpp y podia provocar cierres al arrancar en perfiles CPU por defecto.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, degradados por la cuantizacion de 1 bit.
- Soporte de formato de chat mediante `--jinja` en llama.cpp.
- Decodificacion especulativa con drafter head MTP para acelerar la generacion.
- Inferencia en CPU, GPU o modo hibrido (perfiles `--where cpu`, `gpu`, `hybrid`).
- Ejecucion con memoria parcial: el modelo no necesita caber completo en RAM; la memoria disponible determina la velocidad, no la viabilidad.
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en PC de baja RAM: el objetivo declarado es ejecutar un MoE de 35B en equipos que no pueden cargar los ~34 GB de Mango, aceptando menor fidelidad a cambio de caber en memoria.
- Asistentes conversacionales offline en ingles: con `-c 8192` y el formato de chat jinja, puede gestionar conversaciones multi-turno sin conexion en portatiles con 16-32 GB de RAM.
- Prototipado rapido de aplicaciones LLM: util para desarrolladores que quieren probar flujos conversacionales en local antes de migrar a una cuantizacion de mayor calidad o a un despliegue en servidor.
- Experimentacion con decodificacion especulativa: el drafter head MTP permite medir ganancias de rendimiento con `--mtp-override` en distintos perfiles de CPU y GPU.
- Despliegue en entornos con restricciones de almacenamiento: los ~21 GB de peso (frente a ~34 GB) facilitan la distribucion del modelo en discos pequenos o redes limitadas.
- Investigacion sobre cuantizacion extrema de MoE: la comparacion Kiwi/Mango/Ternberry del mismo autor sirve para estudiar el compromiso entre memoria y divergencia respecto al modelo original.
- Servidor HTTP local compatible con la API de llama.cpp (`--port 8080`, `--cors-origins localhost`): integrable en herramientas que consumen endpoints compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta datos cualitativos: aproximadamente 3 veces la divergencia de Mango respecto al modelo original, y una velocidad algo mayor que Mango en CPU.

## Requisitos de hardware

- Tamano de pesos: unos 21 GB en disco (repo completo: 22,7 GB), mas 1,58 GB del drafter head opcional.
- VRAM/RAM: no disponible una cifra exacta de VRAM; el modelo puede ejecutarse con memoria parcial, segun el autor.
- CPU: funciona en CPU con `-ngl 0 -dev none`; el perfil de ejemplo usa `-t 8 -tb 12`.
- GPU: no disponible una lista de GPU recomendadas; el motor aidevgen soporta NVIDIA y otras tarjetas en modo hibrido o completo.
- Consumer GPU: no disponible confirmacion de encaje en tarjetas concretas; con 21 GB de pesos no cabe completo en GPU de 24 GB sin dejar margen para contexto y KV cache, aunque el modo hibrido o la memoria parcial lo permiten.
- Despliegue: llama.cpp (`llama-server`) y el motor aidevgen v1.2.6 (recomendado; requiere v1.2.4 o superior para `--dld-profile exact_fast`). No se menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles cifras concretas; el autor indica que las versiones desde v1.2.3 son mas rapidas en NVIDIA que v1.2.2 y que v1.2.4 anadio una aceleracion para uso solo en procesador.
- Memoria de chat: desde v1.2.5, salvo el perfil `exact`, la memoria de chat es de 4 bits, lo que puede alterar la redaccion de las respuestas (`--chat-bits 16` o `-ctk f16 -ctv f16` la devuelven a 16 bits).

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Precisión relativa | Contexto | Licencia |
|---|---|---|---|---|---|
| Kiwi-Qwen4-35B-A3B-1bit | ~21 GB | 1 bit en expertos, mixta | ~3x la divergencia de Mango | 8192 en config de ejemplo | aidevgen-community-license-1.0 |
| Mango-Qwen4-35B-A3B | ~34 GB | no disponible | Referencia de calidad del autor | no disponible | no disponible |
| Ternberry-Qwen4-35B-A3B-Ternary | menos de ~21 GB | ternaria | no disponible | no disponible | no disponible |

Los tres modelos derivan de Qwen/Qwen4-35B-A3B (35B totales, 3B activos, MoE). Kiwi es el punto intermedio: mas pequeno que Mango pero mas fiel que Ternberry no esta confirmado; el autor solo indica que Ternberry es una descarga mas pequena y que Kiwi sacrifica precision frente a Mango.

## Limitaciones y advertencias

- Estado experimental declarado por el autor; no apta para produccion sin evaluacion previa.
- Perdida de precision notable: aproximadamente 3 veces la divergencia de Mango respecto al modelo original, con 1 bit en los expertos.
- Solo ingles; no se declaran capacidades multilingues.
- Licencia propia no estandar (aidevgen-community-license-1.0): revisar el archivo LICENSE antes de cualquier uso comercial.
- La memoria de chat de 4 bits por defecto desde v1.2.5 puede cambiar la redaccion de las respuestas; usar `--chat-bits 16` o KV en f16 para acercarse al perfil `exact`.
- Requiere versiones concretas del motor: v1.2.1+ para `--mtp-override`, v1.2.4+ para `--dld-profile exact_fast`; las builds antiguas rechazan argumentos o fallan al arrancar.
- Problema historico de nombres de archivo: el drafter head se renombro a `mtphead-Qwen4-35B-A3B_Q4_K.gguf`; las builds v1.2.3 y anteriores esperan el nombre antiguo y pueden descargar solo el helper en lugar del modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Las cifras del autor se midieron antes de v1.2.5; el rendimiento actual puede variar.
- Contexto de ejemplo limitado a 8192 tokens; no se documenta el maximo nativo.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Ternberry: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
