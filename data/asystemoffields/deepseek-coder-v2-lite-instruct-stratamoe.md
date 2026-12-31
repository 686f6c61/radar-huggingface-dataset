# Asystemoffields/DeepSeek-Coder-V2-Lite-Instruct-StrataMoE

## Resumen

DeepSeek-Coder-V2-Lite-Instruct-StrataMoE es un empaquetado cuantizado en formato GGUF del modelo DeepSeek-Coder-V2-Lite-Instruct, desarrollado por DeepSeek-AI y redistribuido por el usuario Asystemoffields bajo el runtime StrataMoE. El modelo base es un MoE disperso de 15,71B parámetros totales y 2,4B activos, con 27 capas (una densa y 26 MoE), 64 expertos enrutados con top-6 más 2 expertos compartidos, Multi-head Latent Attention (MLA) y una ventana de contexto de 128K, orientado a generación de código en 338 lenguajes de programación.

La aportación de este repositorio no es el modelo en sí, sino el formato de empaquetado: un par de ficheros (un "spine" GGUF de 0,78 GiB con cabecera, tokenizer, embeddings, atención, expertos compartidos y routers; y un contenedor `.v2.stmoe` de 8,87 GiB con los 26×64 expertos enrutados) que permite ejecutar el modelo en un portátil con 8 GB de RAM sin GPU discreta, sin duplicación de pesos y con reconstrucción declarada como bit-exacta de Q4_K, Q5_0 y Q8_0.

Es relevante ahora porque propone una alternativa a las cuantizaciones GGUF convencionales para modelos MoE, donde la mayor parte de los parámetros son expertos raramente activados y no necesitan residir permanentemente en memoria. El proyecto depende de un runtime propio (`stratamoe`) que parchea llama.cpp, por lo que no es un GGUF estándar cargable por herramientas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con Multi-head Latent Attention (MLA); 27 capas (1 densa + 26 MoE), 64 expertos enrutados top-6 + 2 expertos compartidos |
| Parametros totales | 15,71B (modelo base) |
| Parametros activos | 2,4B |
| Longitud de contexto | 128K (modelo base); ejemplos de ejecución con 8192 tokens |
| Tipos de cuantizacion | Q4_K (52 tensores gate/up en bitplanes MSB-Q4_K de 2,5/3,5/4,5 bpw), Q5_0 (14 tensores), Q8_0 (12 tensores); perfiles adaptive, exact y bitaudit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | DeepSeek (licencia personalizada; enlace a la licencia en el repo base) |
| Formato de pesos | GGUF (spine, 0,78 GiB) + contenedor StrataMoE v3 `.v2.stmoe` (8,87 GiB); 10,36 GB totales |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-Coder-V2-Lite-Instruct: un transformer de mezcla de expertos con Multi-head Latent Attention (MLA), que comprime las claves y valores en un espacio latente para reducir el coste de memoria del KV cache. Consta de 27 capas, con la capa 0 densa y 26 capas MoE, cada una con 64 expertos enrutados (top-6) más 2 expertos compartidos. Esta configuración da 15,71B parámetros totales y 2,4B activos por token. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o SFT) no están disponibles en la información proporcionada para este repositorio.

El componente diferencial es StrataMoE, un runtime que modificó llama.cpp para soportar el contenedor v3. El spine GGUF (799 MiB en RAM) aloja atención, embeddings, expertos compartidos y routers, mientras que los expertos enrutados se leen desde `.v2.stmoe` mediante `io_uring` y una caché de bitplanes de 21,5% de expertos fijada en memoria. El preset `exact` ofrece reconstrucción bit-exacta a 4,00 bpw; `adaptive` usa 3,29b de media con 0 expertos omitidos; `bitaudit` aplica certificación por margen de logits para top-1, declarando 95,7% de tokens certificados sin pérdida en una única pasada sobre prompts reales de código.

## Capacidades

- Generación de texto y de código en 338 lenguajes de programación.
- Razonamiento y resolución de problemas de programación, con modo instruct.
- Conversación multi-turno con ventana de contexto de hasta 128K tokens en el modelo base.
- Capacidad multilingüe limitada a inglés y chino.
- Soporte para despliegue como API compatible con OpenAI (`stratamoe serve`) con interfaz web integrada.
- Modos de ejecución con distintos compromisos de exactitud: `exact` (bit-exacto), `adaptive` (0 expertos omitidos) y `bitaudit` (certificación por margen de logits).
- No se documenta en la información disponible soporte de tool calling, uso como agente, visión ni audio.

## Casos de uso

- Asistencia de código en portátiles sin GPU: el spine de 0,78 GiB más los expertos en streaming permiten ejecutar un MoE de 15,71B en 8 GB de RAM, útil para desarrolladores que trabajan en equipos modestos o entornos sin acelerador.
- Automatización de tareas de desarrollo en local con API compatible con OpenAI: `stratamoe serve` expone un endpoint HTTP con interfaz web, integrable en scripts o plugins de IDE sin enviar código a servicios externos.
- Prototipado rápido de completado y explicación de código en repositorios con ficheros largos: la ventana de 128K del modelo base permite incluir contexto extenso, limitado en la práctica por el presupuesto de RAM y contexto configurado (por ejemplo, 8192 tokens).
- Evaluación de técnicas de cuantización en MoE: el perfil `bitaudit` con certificación de margen de logits sirve como caso de estudio reproducible para investigar cuánto peso de expertos raramente activados puede residir fuera de RAM sin degradar el top-1.
- Enseñanza y demostraciones de arquitecturas MoE: la separación entre spine y expertos enrutados ilustra de forma tangible qué parámetros se activan por token (2,4B de 15,71B) y por qué la arquitectura MoE es barata en inferencia pero cara en memoria total.
- Despliegue con restricciones de privacidad: al ejecutarse íntegramente en local con llama.cpp parcheado, es adecuado para entornos donde el código no puede salir a un servicio en la nube, siempre que se acepten las limitaciones de licencia.

## Benchmarks y rendimiento

Métricas medidas por el autor en un Dell Inspiron 14 7435 2-in-1 (AMD Ryzen 5 7530U, 6c/12t, AVX2, 8 GiB LPDDR4X, sin GPU discreta, NVMe Gen3 x4; `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`):

| Modo | Prefill `pp128` | Decode `tg64` | bpw medio | Hit de caché | Lectura NVMe por token | RAM libre |
|---|---:|---:|---:|---:|---:|---:|
| `adaptive` | 17,37 ± 0,80 t/s | 5,97 ± 0,50 t/s | 3,29b | 56,9% (21,5% cacheado) | 260,7 MiB | 2.417 MiB |
| `exact` | 17,36 ± 0,47 t/s | 4,76 ± 0,31 t/s | 4,00b | 50,5% (16,6% cacheado) | 384,2 MiB | 2.856 MiB |
| `bitaudit` | 17,21 ± 0,81 t/s | 3,34 ± 0,01 t/s (bench aleatorio) / 3,7+ t/s (código real) | 2,85b (código) | 63,2% (21,5% cacheado) | 257,0 MiB | 2.439 MiB |

En `llama-cli` con `--preset bitaudit --temp 0 --seed 1` sobre una función de balanceo de árbol binario de 160 tokens: 7,4 t/s prefill y 3,7 t/s decode, con `Audit=7/161` (95,7% de tokens certificados sin pérdida en una pasada). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/GPU: no requiere GPU; el autor reporta ejecución en un equipo con 8 GB de RAM sin GPU discreta.
- Memoria del sistema: con 7,03 GiB usables, el spine ocupa 799 MiB, la caché de bitplanes ~2,3 GiB y quedan ~2.417 MiB libres para el sistema operativo, con 0 MiB de crecimiento de swap.
- GPU recomendadas: no disponibles (el paquete está orientado a CPU x86_64 con AVX2).
- Cabe en hardware consumer modesto: verificado en Ryzen 5 7530U con LPDDR4X; no hay datos para otras plataformas.
- Despliegue: exclusivamente mediante el runtime StrataMoE, que compila una versión parcheada de llama.cpp en unos 2 minutos; el spine no es cargable por llama.cpp estándar sin `CPU_STRATAMOE`. No se documentan opciones con vLLM, TGI ni Ollama.
- Latencia y throughput: 17,37 t/s prefill y 5,97 t/s decode en modo `adaptive`; 4,76 t/s decode en `exact`; 3,34-3,7 t/s en `bitaudit`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| DeepSeek-Coder-V2-Lite-Instruct-StrataMoE (este) | 15,71B | 2,4B | 128K (base) | DeepSeek | GGUF spine + `.v2.stmoe`, runtime StrataMoE |
| DeepSeek-Coder-V2-Lite-Instruct (base) | 15,71B | 2,4B | 128K | DeepSeek | Safetensors |
| DeepSeek-Coder-V2-Lite-Instruct-GGUF (bartowski) | 15,71B | 2,4B | 128K | DeepSeek | GGUF estándar, Q4_K_M |
| DeepSeek-Coder-V2-Instruct (versión grande) | 236B | 21B | 128K | DeepSeek | Safetensors; requiere mucha más memoria |

La diferencia práctica frente al GGUF estándar de bartowski es el runtime: el paquete de StrataMoE necesita ~8 GB de RAM con los expertos en streaming, mientras un GGUF Q4_K_M convencional de 10,36 GB debe cargarse completo en memoria. No hay datos comparativos de calidad en la información disponible.

## Limitaciones y advertencias

- El spine GGUF no es cargable por llama.cpp estándar: requiere el parche `CPU_STRATAMOE` del proyecto stratamoe, lo que ata el despliegue a ese runtime.
- El runtime se documenta para Linux x86_64 con AVX2; no se indica soporte para Windows, macOS ni ARM.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización `adaptive` usa 3,29 bpw de media y la `bitaudit` 2,85 bpw, por debajo del `exact` bit-exacto (4,00 bpw); las certificaciones son de top-1 por token, no garantía de equivalencia de distribución completa.
- No hay benchmarks de calidad del modelo (MMLU, HumanEval, etc.) en la información disponible, por lo que la pérdida real de rendimiento frente al base no está cuantificada.
- Riesgo de alucinación inherente al modelo base; sin documentación adicional en esta ficha.
- La licencia es la licencia DeepSeek (no Apache 2.0 ni MIT) y se remite al enlace del repositorio base; conviene revisar sus condiciones antes de uso comercial.
- Valoraciones perfectas (0 descargas, 0 likes) y fecha de creación 2026-12-31: el repositorio es muy reciente y sin adopción verificada por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asystemoffields/DeepSeek-Coder-V2-Lite-Instruct-StrataMoE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Licencia DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct/blob/main/LICENSE
- Fuente de pesos GGUF: https://huggingface.co/bartowski/DeepSeek-Coder-V2-Lite-Instruct-GGUF
- Runtime y código fuente: https://github.com/asystemoffields/stratamoe
