# changh95/Raon-1-mini-p150

## Resumen

Raon-1-mini-p150 es un paquete de despliegue para servir el modelo Raon-1-mini de KRAFTON AI sobre una única tarjeta Tenstorrent Blackhole p150. No se trata de un modelo nuevo ni de pesos reentrenados: es un port de terceros, no afiliado ni respaldado por KRAFTON, que empaqueta los pesos originales sin modificar (descargados del repositorio del autor en el commit `cbb5887d`) junto con un binario C++20 precompilado llamado `tt-lab-raon`, que se ejecuta en modo bare-metal sobre las 120 tiles Tensix utilizables de la tarjeta, sin Python, PyTorch, tt-metal, Docker ni compilación en tiempo de ejecución.

El modelo subyacente, Raon-1-mini, es un Mixture-of-Experts híbrido de 28.800 millones de parámetros totales con 4.300 millones activos por token, entrenado desde cero por KRAFTON AI con capacidades destacadas en coreano, multilingüe, razonamiento y tool calling agéntico. Su arquitectura combina 18 capas de atención lineal Raon Delta Attention (RDA) con 7 capas de NoPE Gated Multi-head Latent Attention (MLA) en una estructura de 25 capas, sobre un residual de hiperconexiones con restricciones de variedad Raon-mHC de 4 flujos. El contexto nativo es de 262.144 tokens.

La relevancia de este paquete es de infraestructura: demuestra que un modelo MoE de casi 29.000 millones de parámetros puede servirse íntegramente en una sola tarjeta aceleradora no convencional (Blackhole p150) con el contexto nativo completo, caché KV BF16 exacta de MLA absorbida (1,97 GiB a 256K), decodificación restringida por gramática JSON Schema 2020-12 y decodificación especulativa opcional DFlash2 en dispositivo. Está pensado para investigación, prototipado y uso local u offline, no para producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 25 capas (18 RDA de atención lineal + 7 NoPE Gated MLA), residual Raon-mHC de 4 flujos, capa 0 con MLP denso SiTU-GLU (12.032), capas 1-24 con MoE de 128 expertos top-6 sigmoide + 1 experto compartido (1.088) |
| Parametros totales | 28.800 millones (28,8B) |
| Parametros activos | 4.300 millones (4,3B) por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Perfiles de pesos en dispositivo: `default` ALL-BFP8 (27,91 GiB) y `fast` (15,96 GiB); pesos upstream en BF16; caché KV BF16 exacta |
| Idiomas soportados | Coreano y multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint upstream (30,5 GiB) más imágenes de pesos preconvertidas para dispositivo en `changh95/Raon-1-mini-p150-images`; bundle tt-model-manager v6 con binario `bin/tt-lab-raon` y código fuente en `extra_code/tt_lab_raon/` |

## Arquitectura y entrenamiento

El modelo base Raon-1-mini fue entrenado desde cero por KRAFTON AI. Su arquitectura es un transformer híbrido que alterna 18 capas de Raon Delta Attention (RDA), una atención lineal, con 7 capas de NoPE Gated Multi-head Latent Attention (MLA), distribuidas en 25 capas totales. La capa 0 contiene un MLP denso SiTU-GLU de dimensión 12.032; las capas 1 a 24 emplean un MoE de 128 expertos con enrutamiento top-6 sigmoide más un experto compartido de dimensión 1.088. El residual usa hiperconexiones Raon-mHC de 4 flujos con restricciones de variedad. Incorpora vectores de dirección de 5 capas para seis niveles de `reasoning_effort` configurables por petición.

El paquete p150 no modifica los pesos: los descarga del repositorio del autor y los sirve mediante `tt-lab-raon`, un programa C++20 bare-metal con firmware RISC-V BRISC/TRISC embebido para Blackhole. Incluye un Prefill Engine v2, caché de prefijo en dispositivo con reconocimiento de esfuerzo (34-64 ranuras de instantáneas RDA en dispositivo más hasta 6 GiB de instantáneas en host), decodificación restringida por gramática JSON Schema 2020-12 y decodificación especulativa opcional DFlash2 en dispositivo (modelo `KRAFTON/Raon-1-mini-dflash2`, 1,26 GiB adicionales). Los detalles de composición del dataset de entrenamiento, número de tokens y proceso de RLHF/DPO no están disponibles en la información proporcionada; se remite a la model card original de KRAFTON.

## Capacidades

- Generación de texto y chat en coreano y otros idiomas (multilingüe).
- Razonamiento con control dinámico de `reasoning_effort` en seis niveles por petición, mediante vectores de dirección de 5 capas.
- Tool calling y function calling agéntico.
- Generación estructurada con decodificación restringida por gramática JSON Schema 2020-12.
- Análisis de documentos largos gracias al contexto nativo de 262.144 tokens.
- Decodificación especulativa opcional DFlash2 en dispositivo para acelerar la generación.
- Compatibilidad con clientes OpenAI y Anthropic (API compatible en `http://127.0.0.1:20000`).
- Caché de prefijo en dispositivo con reconocimiento de esfuerzo para conversaciones multi-turno y prompts repetidos.

## Casos de uso

- Chat multilingüe local y offline: el modelo atiende conversaciones en coreano y otros idiomas desde cualquier cliente compatible con OpenAI o Anthropic, sin dependencia de servicios en la nube, adecuado para entornos con requisitos de privacidad.
- Análisis de documentos largos: con 262.144 tokens de contexto nativo y caché KV BF16 exacta de 1,97 GiB a 256K, puede procesar contratos, informes o bases de código extensas en una sola pasada.
- Agentes con tool calling: el soporte de function calling y razonamiento multi-paso permite construir agentes que invocan APIs externas, con control de esfuerzo de razonamiento por petición para equilibrar latencia y profundidad.
- Generación de JSON estructurado: la decodificación restringida por JSON Schema 2020-12 garantiza salidas conformes a esquema, útil para extracción de datos, rellenado de formularios y pipelines de integración.
- Investigación en aceleradores no convencionales: sirve como banco de pruebas para estudiar el rendimiento de modelos MoE de 28,8B en una sola tarjeta Tenstorrent Blackhole p150 con firmware bare-metal.
- Prototipado y evaluación de modelos: investigadores pueden desplegar el modelo en local para comparar calidad de razonamiento, coreano y tool calling frente a alternativas, con perfiles `default` y `fast` según el equilibrio memoria/velocidad deseado.
- Asistentes de razonamiento con latencia controlada: los seis niveles de `reasoning_effort` permiten ajustar el coste computacional por consulta, desde respuestas rápidas hasta cadenas de razonamiento profundas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; se remite a la model card original de KRAFTON/Raon-1-mini. Los únicos datos de rendimiento proporcionados son de serving en la tarjeta p150:

| Metrica | Valor |
|---|---|
| Throughput de prefill (HTTP en frío, 8K) | 1.630-1.913 tok/s |
| Throughput de prefill (motor, 8K) | 1.858-2.167 tok/s |
| Caché KV BF16 MLA absorbida a 256K | 1,97 GiB |
| Ranuras de instantáneas RDA en dispositivo | 34-64 |
| Instantáneas de prefijo en host | hasta 6 GiB |
| Tiempo de arranque en frío (`fast`, 15,96 GiB) | ~43 s |
| Tiempo de arranque en frío (`default`, 27,91 GiB) | ~74 s |
| Tiempo de arranque con caché de página caliente | ~22-38 s |

## Requisitos de hardware

- Una tarjeta Tenstorrent Blackhole p150 con driver tt-kmd 2.10 o superior (abre `/dev/tenstorrent/0` por defecto).
- Linux x86-64 con AVX2 y glibc 2.35 o superior (Ubuntu 22.04 o posterior).
- Una hugepage libre de 1 GiB por servidor, que el servidor fija como búfer DMA; `run.sh` no arranca sin ella.
- Memoria de host: 16 GB mínimo, 32 GB recomendado. Solo se mantienen en host los embeddings de tokens, normas y escalares, instantáneas opcionales de prefijo (hasta 6 GiB) y un índice de gramática perezoso de 8,25 MiB; las imágenes de pesos (15,96-27,91 GiB) se transmiten a la GDDR6 del dispositivo y se expulsan de la caché de página del host.
- Disco: checkpoint upstream (30,5 GiB) más imágenes del perfil servido (`default` 27,91 GiB, `fast` 15,96 GiB; 43,87 GiB con ambos perfiles), más 1,26 GiB opcionales con `--dflash`. Aproximadamente 59 GiB para `default` y 47 GiB para `fast`.
- No aplica VRAM de GPU convencional: el modelo se ejecuta en la memoria GDDR6 de la tarjeta Blackhole p150, no en una GPU NVIDIA o AMD. No cabe en GPU de consumo porque no es su plataforma objetivo.
- Opciones de despliegue: `tt-model pull/serve/check/stop` (tt-model-manager v6) o directamente `bash install.sh` y `bash run.sh --port 20000`. No se soportan vLLM, llama.cpp, Ollama ni TGI en esta plataforma.
- Latencia y throughput: prefill de 1.630-2.167 tok/s a 8K según perfil y modo; no se proporcionan datos de latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Raon-1-mini-p150 (este paquete) | 28,8B | 4,3B | 262.144 | Apache 2.0 | 1x Tenstorrent Blackhole p150 |
| KRAFTON/Raon-1-mini (upstream) | 28,8B | 4,3B | 262.144 | Apache 2.0 | GPU convencional (segun model card original) |
| Modelos MoE de tamano similar (p. ej. familia Qwen MoE, Mixtral) | no disponible | no disponible | no disponible | no disponible | GPU convencional |

No se dispone de datos de benchmarks que permitan una comparación de rendimiento con alternativas; la comparativa se limita a parámetros, contexto, licencia y plataforma. Los modelos MoE de código abierto de tamaño comparable se ejecutan habitualmente en GPU NVIDIA, mientras que este paquete está atado al hardware Tenstorrent.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por KRAFTON; los pesos son los originales sin modificar, pero el rendimiento y la corrección del serving dependen del binario `tt-lab-raon`, no del autor original.
- Requiere hardware específico (Tenstorrent Blackhole p150) y driver tt-kmd 2.10 o superior; no es desplegable en GPU convencional ni en CPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB (los pesos se descargan de repositorios externos), lo que limita la evidencia de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles; la model card original de KRAFTON debería consultarse para detalles sobre composición del dataset y sesgos.
- Idiomas soportados: solo se confirma coreano y multilingüe de forma genérica; no hay lista concreta de idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue exige hardware propietario y el binario precompilado se distribuye tal cual, sin garantías.
- El arranque en frío requiere descargar unos 59 GiB (perfil `default`) y verificar `SHA256SUMS`; la primera puesta en marcha es lenta.
- La decodificación especulativa DFlash2 es opcional y añade 1,26 GiB de descarga; su impacto real en latencia no se cuantifica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/Raon-1-mini-p150
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Modelo de decodificación especulativa: https://huggingface.co/KRAFTON/Raon-1-mini-dflash2
- Imágenes de pesos para dispositivo: https://huggingface.co/changh95/Raon-1-mini-p150-images
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Guía de operador (SERVING.md): https://huggingface.co/changh95/Raon-1-mini-p150/blob/main/SERVING.md
