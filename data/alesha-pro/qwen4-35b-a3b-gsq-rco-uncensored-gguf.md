# alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario alesha-pro. Se trata de una variante cuantizada con el esquema GSQ-RCO (indicado por el autor como 3,25 bits por peso y aproximadamente 14,03 GB para el archivo principal IQ3_XXS) que ademas incorpora, a traves del motor Tundra, un vector de control precalculado para eliminar la direccion de rechazo en tiempo de ejecucion (abliteration sin modificar los pesos) y decodificacion especulativa con un drafter DFlash 2.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 35B parametros totales y 3B parametros activos, y el autor afirma que permite mantener 10.240 de 10.240 expertos residentes en una unica RTX 3090 con ventana completa de 256K y KV en int8. Su relevancia practica es alta para inferencia local en tarjetas consumer de 24 GB: combina un MoE de 35B con cuantizacion agresiva, decodificacion especulativa y un modo "sin censura" activable por linea de comandos sin tocar los pesos.

El repositorio es un "turnkey pack" que incluye no solo los pesos GGUF, sino tambien una tabla n-gram compacta, el proyector de vision en F16 para CPU, el drafter DFlash 2 prepaquetado, un perfil de expertos y el vector de control. La licencia es Apache-2.0, aunque conviene matizar las implicaciones de la variante abliterated para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) basada en transformer, 40 capas segun el perfil de expertos `expert-profile-40x256.bin` |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | 256K tokens (262.144) con KV en int8; el perfil por defecto arranca en 8K |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS, ~3,25 bits por peso, ~14,03 GB; tambien n-gram IQ4_NL, proyector mmproj F16 y drafter DFlash 2 en q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sharded en dos ficheros -00001-of-00002 y -00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 40 capas y 35B parametros totales con 3B activos por token. La variante publicada es una cuantizacion en GGUF generada con el esquema GSQ-RCO, descrita por el autor como 3,25 bits por peso (archivo IQ3_XXS de aproximadamente 14,03 GB). El repositorio anade artefactos complementarios: una tabla n-gram IQ4_NL de 11 GB usada para decodificacion especulativa o asistencia, un proyector multimodal `mmproj-F16.gguf` que el autor indica ejecuta vision en CPU sin VRAM, un drafter DFlash 2 (`dflash2-q4_0-sel4.pack`) y un perfil de residencia de expertos.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (volume de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion destacable respecto al modelo original es el motor de inferencia Tundra v0.1.0 (orientado a Ampere, con binarios para Linux y Windows) y la tecnica de abliteration en tiempo de ejecucion: el vector de control `qwen4-35b-a3b-cvec-nht.gguf` se aplica proyectando fuera del flujo residual la direccion de rechazo (`x ← x − (x·d)d`) en las capas 1 a 39, sin modificar los pesos. Adicionalmente, el motor soporta decodificacion especulativa con el drafter DFlash 2 y mantiene el 100% de los expertos residentes en GPU dentro del presupuesto de una RTX 3090.

## Capacidades

- Generacion de texto autoregresiva con ventana de hasta 256K tokens (KV cache en int8).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; el autor cita compatibilidad nativa con harnesses de codigo como Claude Code, OpenCode, Cursor y Cline).
- Modo "uncensored" opcional mediante vector de control (`--cvec`) que elimina la direccion de rechazo en capas 1-39 sin alterar los pesos GGUF.
- Capacidades multimodales (vision) mediante el proyector `mmproj-F16.gguf`, ejecutado en CPU con 0 MiB de VRAM segun el autor.
- Inferencia de baja latencia gracias a decodificacion especulativa con drafter DFlash 2.
- Compatibilidad con API compatible con OpenAI (`/v1/chat/completions`) y clientes como OpenWebUI o SillyTavern.
- No se documentan en la informacion disponible detalles sobre tool calling nativo, modo thinking o soporte de audio.

## Casos de uso

- Asistentes de codigo locales en equipos de 24 GB: integrar el endpoint `/v1` en Cursor, Cline, Claude Code u OpenCode como sustituto local de API, aprovechando el MoE de 3B activos para throughput alto en una RTX 3090.
- Analisis de documentos extensos: procesar contratos, informes tecnicos o repositorios completos en una sola pasada gracias a los 256K tokens de contexto con KV int8.
- Generacion de codigo en pipelines automatizados: servir el modelo con Tundra como backend compatible con OpenAI para scripts de refactorizacion, documentacion o generacion de tests en CI/CD.
- Investigacion sobre alineacion y seguridad: estudiar los efectos del abliteration con vectores de control sin modificar pesos, comparando el modo estandar y el modo `--cvec` bajo el mismo checkpoint.
- Prototipado de agentes conversacionales: desplegar un chat multipropostio (OpenWebUI, SillyTavern) en local con voz de vision en CPU como entrada de capturas o imagenes.
- Evaluacion de cuantizaciones extremas: usar el paquete IQ3_XXS (14 GB) como referencia para comparar calidad frente a cuantizaciones Q4_K_XL mas pesadas (el autor afirma superioridad frente a UD-Q4_K_XL de 23 GB, sin datos publicados verificables).
- Entornos con privacidad estricta: procesar datos sensibles en un Windows 10/11 o Linux local sin enviar prompts a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de throughput del motor Tundra:

| Metrica | Valor reportado |
|---|---|
| Throughput en 2x RTX 3090 | 1.026 tok/s en modo batch |
| Tamano del pack IQ3_XXS | 14,03 GB (~3,25 bits/weight) |
| Comparativa cualitativa | "Supera a UD-Q4_K_XL de 23 GB usando 14 GB" (afirmacion del autor, sin datos) |

## Requisitos de hardware

- VRAM estimada: ~14 GB para los pesos IQ3_XXS; KV cache adicional para 256K en int8 segun el perfil del motor (el autor afirma que cabe con contexto completo en 24 GB).
- GPU recomendadas: RTX 3090 (sm_86, requisito del motor Tundra); el motor esta orientado a Ampere (RTX 30, A6000). No se documenta soporte para Hopper o Ada en el README.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB con el cuantizado IQ3_XXS segun el autor.
- Opciones de despliegue: motor Tundra v0.1.0 (Linux x86_64 y Windows 10/11 x64, binarios precompilados, CUDA 12.8). No se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 1.026 tok/s en batch con 2x RTX 3090; no se reporta TTFT ni throughput en single stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales / 3B activos (MoE) | 256K | Apache-2.0 | GGUF (IQ3_XXS) | Hugging Face (alesha-pro) |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible en la informacion | no disponible en la informacion | safetensors / GGUF | Hugging Face (Qwen) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | no disponible en la informacion | GGUF | Hugging Face (ISTA-DASLab) |
| UD-Q4_K_XL (referencia citada por el autor) | no disponible | no disponible | no disponible | GGUF Q4_K_XL | no disponible |

No se dispone de benchmarks publicados que permitan comparar cuantitativamente el rendimiento de esta variante frente a los modelos de la tabla.

## Limitaciones y advertencias

- Sin benchmarks verificables: las afirmaciones de calidad del autor ("supera a UD-Q4_K_XL de 23 GB") no estan respaldadas por datos reproducibles en la informacion disponible.
- Cuantizacion agresiva (3,25 bpw): es previsible perdida de calidad frente al modelo base en tareas de razonamiento y codigo, aunque no se cuantifica en la documentacion.
- Abliteration como cambio de comportamiento: el modo `--cvec` elimina la direccion de rechazo, lo que puede incrementar respuestas daninas o no filtradas; no es apropiado en aplicaciones de cara al publico sin moderacion adicional.
- Dependencia de un motor propietario/de autor unico (Tundra v0.1.0): sin soporte para llama.cpp, vLLM u Ollama documentado, lo que limita la portabilidad y el mantenimiento.
- Restriccion de hardware: el motor requiere `sm_86` (Ampere); no se documenta compatibilidad con GPUs Hopper (H100) o Ada (RTX 40xx).
- Idiomas soportados no especificados: no se confirma el soporte de castellano ni de otros idiomas.
- Contexto real a 256K: el perfil arranca en 8K; activar 262.144 tokens requiere flags adicionales y el comportamiento a esa longitud no esta validado con benchmarks publicados.
- Licencia: Apache-2.0 cubre los artefactos, pero el modelo base Qwen4 y el esquema GSQ-RCO pueden tener condiciones adicionales no enumeradas en la informacion disponible; conviene revisar la model card del autor original antes de uso comercial.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM a partir de otros tamanos; la unica cifra concreta es el tamano del archivo IQ3_XXS (14,03 GB).

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Motor Tundra: https://github.com/alesha-pro/Tundra
- Release Tundra v0.1.0: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card; no se proporciona URL directa)
- Repo base cuantizado: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (referenciado; no se proporciona URL directa)
- Papers citados como tags: arXiv:2604.18556 y arXiv:2605.00649 (enlaces no verificados en la informacion disponible)
