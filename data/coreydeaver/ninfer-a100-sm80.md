# coreydeaver/ninfer-a100-sm80

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un paquete de despliegue: un binario precompilado de `ninfer-serve` para GPU NVIDIA A100 (`sm_80`) con CUDA 13.0, junto con scripts de un clic para levantar el motor de inferencia NInfer en Google Colab. El objetivo es evitar la compilación CUDA de aproximadamente 70 minutos y pasar a servir un modelo en unos 5 minutos, expuesto como API compatible con OpenAI y protegido con autenticación Bearer mediante Cloudflare Tunnel.

El modelo servido por defecto es `SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3`, una variante del Qwen4-35B-A3B (arquitectura MoE con 35 mil millones de parámetros totales y 3 mil millones activos, según la nomenclatura del identificador) cuantizada en formato propietario `.ninfer` con mezcla de cuantizaciones (UD-IQ4_XS, Q5_K, Q8_0) y una tabla Engram auxiliar de 11,52 GB residente en RAM. El contexto configurado es de 393.216 tokens (384K) con caché KV en INT8.

La relevancia del artefacto es operativa: empaqueta un motor de inferencia con decodificación especulativa MTP, expertos MoE residentes en dispositivo y CUDA Graph, y lo hace desplegable en hardware de alquiler por horas (A100 de 40 GB en Colab) con un rendimiento medido de 220–230 tok/s en decodificación. Está pensado para desarrolladores que quieren evaluar el modelo sin montar infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B), servido con motor NInfer |
| Parametros totales | 35B (según identificador del modelo) |
| Parametros activos | 3B (según identificador del modelo) |
| Longitud de contexto | 393.216 tokens (384K), caché KV INT8 |
| Tipos de cuantizacion | Mezcla propietaria `.ninfer`: UD-IQ4_XS, Q5_K, Q8_0, IQ4_NL (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (repo de despliegue y modelo referenciado) |
| Formato de pesos | `.ninfer` (propietario), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio distribuye un binario de inferencia, no pesos entrenados. El motor NInfer (proyecto `spk-c/ninfer-all-rtx4090`, Apache-2.0) implementa decodificación especulativa MTP con `--draft-tokens 2` y `--draft-min-p 0.9`, expertos MoE residentes en dispositivo, CUDA Graph para reducir overhead de lanzamiento y salida estructurada. La caché de conversación en host está configurada a 56 GiB (`--host-cache-mib 57344`) y la concurrencia máxima es 1.

El modelo subyacente es una variante "uncensored" afinada por SPK1337 sobre Qwen4-35B-A3B, con cuantización mixta por capas y una tabla Engram separada de 11,52 GB que se mantiene en RAM. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO. El binario fue compilado con `-DCMAKE_CUDA_ARCHITECTURES=80` sobre CUDA 13.0 en Colab, e incluye metadatos de build (`GIT_COMMIT.txt`, `CUDA_VERSION.txt`, `NINFER_VERSION.txt`, `LDD.txt`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno a través de API compatible con OpenAI (`/v1/models`, `/chat/completions`).
- Ventana de contexto efectiva de 384K tokens, adecuada para documentos largos y conversaciones extensas.
- Decodificación especulativa MTP con tasa de aceptación medida del ~80%, lo que explica el throughput de 220–230 tok/s.
- Salida estructurada (structured output) soportada por el motor.
- Soporte de visión indicado en el nombre del archivo de pesos (`...-Vision.ninfer`); no se detalla la resolución ni el formato de entrada.
- Autenticación Bearer y CORS gestionados por el servidor.
- Concurrencia limitada a 1 petición simultánea en la configuración por defecto.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Evaluación rápida de Qwen4-35B-A3B: un investigador puede levantar el endpoint en ~5 minutos en Colab A100 y probar el modelo sin compilar CUDA ni gestionar pesos manualmente.
- Prototipado de aplicaciones con API compatible OpenAI: el endpoint expuesto por Cloudflare Tunnel permite apuntar SDKs existentes (`openai` Python, LangChain) cambiando solo la base URL y la clave.
- Procesamiento de documentos largos: los 384K tokens de contexto permiten analizar contratos, informes o bases de código extensas en una sola llamada.
- Demostraciones y demos públicas: el túnel de Cloudflare con token nombrado permite una URL fija para compartir un endpoint temporal con un equipo.
- Pruebas de throughput en A100: con 220–230 tok/s medidos, sirve para validar latencia de extremo a extremo antes de migrar a infraestructura dedicada.
- Generación de texto sin filtros ("uncensored"): útil para investigación sobre comportamiento del modelo en dominios sensibles, con las advertencias legales correspondientes.
- Integración en pipelines de CI que necesiten un LLM temporal: `deploy.sh` y `stop.sh` permiten arrancar y liberar la VM de forma programática.

## Benchmarks y rendimiento

| Metrica | Valor medido en Colab A100 40GB |
|---|---|
| VRAM utilizada | ~27,2 GiB / 40 GiB |
| Velocidad de decodificación | ~220–230 tok/s |
| Tasa de aceptación MTP | ~80% |
| Tiempo de despliegue | ~5 minutos (frente a ~70 min de compilación) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA A100 con arquitectura `sm_80`; el binario está compilado específicamente para esta arquitectura y no funcionará en GPUs de otras generaciones sin recompilar.
- VRAM: ~27,2 GiB en la configuración por defecto, por lo que encaja en A100 de 40 GB; no cabe en GPUs de consumo de 24 GB con esta configuración.
- RAM del host: la tabla Engram requiere 11,52 GB residentes en RAM, además de la caché de conversación configurable (56 GiB por defecto).
- Despliegue: Google Colab con CLI (`google-colab-cli`), Cloudflare Tunnel (`cloudflared`) y el script `deploy.sh`.
- Alternativas de despliegue: el binario es específico de NInfer; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 220–230 tok/s en decodificación con concurrencia 1 en A100 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (via NInfer) | 35B totales / 3B activos | 384K | Apache-2.0 | `.ninfer` | NInfer en A100 |
| Qwen2.5-32B | 32B densos | 128K | Apache-2.0 | safetensors, GGUF | vLLM, llama.cpp, TGI |
| Mixtral 8x7B | 46B totales / 12B activos | 32K | Apache-2.0 | safetensors, GGUF | vLLM, llama.cpp, TGI |

La comparativa es orientativa: no se dispone de benchmarks de calidad del modelo servido que permitan una comparación rigurosa con alternativas. La ventaja principal de este paquete es el tiempo de puesta en marcha y el throughput medido, no la calidad del modelo, que no está documentada en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado, sino un binario y scripts; la licencia Apache-2.0 se aplica al artefacto de despliegue, no necesariamente a los pesos servidos.
- El binario está compilado solo para `sm_80` (A100) con CUDA 13.0; no es portable a otras GPUs sin recompilación.
- La variante "uncensored" puede generar contenido sin filtros; el uso comercial y la publicación de salidas requieren revisión legal y de políticas de contenido.
- Concurrencia máxima de 1 en la configuración por defecto: no apto para servir a múltiples usuarios simultáneos sin reconfigurar.
- El túnel gratuito `trycloudflare.com` puede devolver errores 429; se recomienda token de túnel nombrado para producción.
- Las sesiones de Colab A100 consumen unidades de cómputo mientras están activas; es necesario ejecutar `stop.sh` para evitar facturación.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación del modelo subyacente.
- El formato `.ninfer` es propietario y no es interoperable con el ecosistema estándar (safetensors, GGUF).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coreydeaver/ninfer-a100-sm80
- Modelo servido: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Motor de inferencia: https://github.com/spk-c/ninfer-all-rtx4090
- README en chino: https://huggingface.co/coreydeaver/ninfer-a100-sm80/blob/main/README.zh-CN.md
