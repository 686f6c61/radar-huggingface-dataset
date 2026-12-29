# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2

## Resumen
NemoChonk-Flash-422B-A24B-Preview-DT-Q2 es una cuantización comunitaria del checkpoint Mistral 5 Flash Preview en su variante Native, publicada por el usuario HCHs. Se trata de un modelo de mezcla de expertos (MoE) con 422.000 millones de parámetros totales y unos 24.000 millones de parámetros activos por token, del que esta versión reduce exclusivamente los pesos W1 y W2 de las 18.432 FFN enrutadas principales a un formato de 2 bits denominado Q2 (basado en MXFP4), manteniendo intactos el núcleo compartido, la atención, el enrutamiento, el codificador de visión y los 512 expertos MTP de borrador.

El objetivo de la release es hacer viable la inferencia de un modelo de esta escala en equipos con memoria y ancho de banda limitados: los pesos principales enrutados ocupan 2,369 bits por peso incluyendo metadatos, y los tres ficheros del repositorio suman 162,89 GB. La release se publica el 28 de diciembre de 2026 y está pensada para ejecutarse con el motor doit sobre entornos ROCm con HIP RTC, en lugar de los stacks habituales de vLLM o llama.cpp.

Su relevancia radica en que combina decodificación especulativa (MTP) con expertos de borrador en MXFP4 original, cachés KV configurables en BF16, FP8 y FP4, y visión bajo demanda, todo distribuido bajo la licencia Mistral 5 Ecosystem Open-Weight License. Al ser una cuantización Q2 agresiva y experimental, el autor advierte explícitamente de que la calidad puede degradarse frente al modelo Native.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos compartidos, enrutamiento y MTP (según descripción del autor) |
| Parametros totales | 422B nominales (nombre del modelo); repo de 162,9 GB |
| Parametros activos | 24B nominales (A24B en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 en W1/W2 de las 18.432 FFN enrutadas principales; expertos compartidos, atención y visión en precisión nativa; 512 expertos MTP en MXFP4 original |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" con license_name explícito) |
| Formato de pesos | Ficheros propietarios del motor doit (.dt): flash-core.dt, flash-experts.dt y flash-vision.dt |

## Arquitectura y entrenamiento
El modelo parte del checkpoint Mistral 5 Flash Preview y de la release Native verificada de HCHs. Se trata de un MoE de 422B parámetros totales y 24B activos con 18.432 FFN enrutadas principales, expertos compartidos, atención, enrutamiento y un módulo MTP (multi-token prediction) para decodificación especulativa. La cuantización Q2 almacena un bit de signo por peso más un selector de vector de magnitudes de cuatro elementos: W1 usa identificadores de vector de 7 bits y W2 de 3 bits, y las escalas E8M0 originales se comprimen sin pérdida en un flujo de códigos de 2 bits con excepciones. Los pesos enrutados principales ocupan 2,369 bits por peso incluyendo metadatos.

No se realizó ningún fine-tuning. El núcleo (expertos compartidos, atención, enrutamiento, pesos comunes de MTP y tokenizador) y el codificador de visión con adaptador son byte a byte idénticos a la release Native. Los 512 expertos MTP conservan sus bytes MXFP4 originales y sirven como borrador en la decodificación especulativa, mientras que el modelo principal opera en Q2. Las cachés KV de principal y MTP admiten BF16, FP8 E4M3FN y FP4 E2M1, con BF16 por defecto.

## Capacidades
- Generación de texto autoregresiva con razonamiento de varios pasos, como corresponde a un modelo MoE de gran escala.
- Decodificación especulativa mediante MTP con 512 expertos de borrador en MXFP4 (MTP3 validado en pruebas de humo).
- Procesamiento de visión mediante el codificador de visión y el adaptador cargados bajo demanda (flash-vision.dt).
- Cachés KV independientes y configurables en BF16, FP8 E4M3FN y FP4 E2M1 para ajustar memoria y precisión.
- Inferencia en sistema con tráfico de SSD relevante cuando la memoria no permite alojar todo el modelo.
- No se declaran capacidades de tool calling, function calling ni agentes en la información disponible.

## Casos de uso
- Despliegue de investigación en estaciones de trabajo con 64 GiB de memoria y mucha SSD: el formato Q2 (162,89 GB totales) permite explorar un modelo MoE de 422B a coste de almacenamiento y ancho de banda, con tráfico intensivo de disco asumido por el propio autor.
- Experimentación con decodificación especulativa sobre ROCm: los expertos MTP en MXFP4 se pueden estudiar frente al modelo principal en Q2 para medir la tasa de aceptación y la latencia resultante.
- Evaluación de salvaguardas y reproducibilidad: los checksums y el diagnóstico de next-token permiten comprobar la integridad de cada registro de experto y cuantificar la deriva frente al modelo Native.
- Investigación en cuantización extrema de MoE: la combinación de IDs W1 de 7 bits y W2 de 3 bits con escalas E8M0 comprimidas sin pérdida sirve como caso de estudio para técnicas de compresión por vectores de magnitudes.
- Pruebas de pipelines multimodales experimentales: la carga bajo demanda del codificador de visión permite validar generación condicionada por imagen sin cargar todos los ficheros al arranque.
- Punto de partida para licencias comerciales: la distribución bajo la licencia Mistral 5 Ecosystem Open-Weight License permite estudiar los términos y condiciones de uso comercial antes de pasar a producción.
- Benchmarking interno de motores de inferencia: al distribuirse con el servidor doit (puerto 8080 con panel de monitorización y API con ID `doit-flash-q2`), sirve para comparar el rendimiento de doit frente a otros motores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica diagnósticos de calidad frente a la release Native:

| Diagnóstico | Resultado |
|---|---|
| Acuerdo medio de siguiente token vs. Native | 86,76 % |
| Divergencia KL media vs. Native | 0,10137 nats |
| Pruebas de humo de generación | superadas (aritmética y ciudades inglesas con MTP3 sobre Windows Radeon 8060S) |
| Integridad de expertos y borradores | digests de todos los expertos verificados; borradores coinciden con Native; flujo de escalas verificable por SHA-256 |

Los propios diagnósticos se describen como sintéticos y de contexto corto, por lo que no establecen paridad de calidad general, de contexto largo ni de precisión de visión.

## Requisitos de hardware
- Memoria total: los tres ficheros `.dt` suman 162,89 GB; el flujo de ejecución del autor menciona sistemas de 64 GiB con tráfico intensivo de SSD, lo que implica descompresión o carga parcial desde disco.
- VRAM: no se proporcionan cifras de VRAM por cuantización; la única referencia del autor es un sistema de 64 GiB (previsiblemente memoria unificada o GPU con memoria compartida) y una prueba en Windows Radeon 8060S.
- GPU recomendadas: no disponible. El entorno de ejecución declarado es ROCm con HIP RTC, lo que orienta el uso a GPUs AMD (se ha probado en Radeon 8060S).
- Cabe en GPU de consumo: no se confirma; el autor validó generación corta sobre una Radeon 8060S con carga desde SSD. No se mencionan RTX 4090, A100 ni H100.
- Opciones de despliegue: motor doit (https://github.com/hanchangha1127/doit), servidor incluido `server.py` con API con ID `doit-flash-q2`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se indica que la inferencia está considerada experimental y con intenso tráfico de SSD en sistemas de 64 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2 | 422B totales, 24B activos | no disponible | Q2 (2,369 bits/peso) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato doit |
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native | 422B totales, 24B activos | no disponible | Nativa (con expertos MTP MXFP4) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, referencia sin pérdida |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (commit 5941d164) | 422B totales, 24B activos | no disponible | Checkpoint original | Licencia original de Mistral | Hugging Face, upstream |

La alternativa directa a esta release es la versión Native del mismo autor y el checkpoint original de Mistral: la Q2 reduce el espacio a 162,89 GB a cambio de un acuerdo del 86,76 % en el diagnóstico de siguiente token, mientras que las dos versiones de referencia no presentan esa degradación. No se han identificado en la información proporcionada otros modelos comparables de 422B-A24B.

## Limitaciones y advertencias
- La cuantización es con pérdida: el autor advierte de salidas incorrectas o repetitivas y recomienda conservar la release Native para recuperación sin pérdidas.
- El acuerdo medio de 86,76 % y la KL de 0,10137 nats se han medido con diagnósticos sintéticos cortos; no garantizan paridad de calidad general, contexto largo ni visión.
- La inferencia de texto está marcada como experimental y con intenso tráfico de SSD en equipos de 64 GiB.
- Solo se documenta ejecución en ROCm con HIP RTC a través del motor doit; no hay soporte declarado en infraestructuras CUDA ni en formatos estándar como GGUF o safetensors.
- Los idiomas soportados no están declarados en la model card.
- La longitud de contexto no está indicada en la documentación disponible.
- No se mencionan sesgos conocidos concretos; al derivar de un checkpoint comunitario sin fine-tuning, hereda los sesgos del modelo original, que no se detallan.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse antes de producción; el autor indica que no existe afiliación con Mistral y que el derivado se distribuye bajo los mismos términos.
- El repositorio no presenta descargas ni valoraciones, y la única validación de generación documentada se realizó en Windows sobre Radeon 8060S con prompts cortos.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Modelo padre Native: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Motor doit: https://github.com/hanchangha1127/doit
- Guía de configuración (agent.md): https://github.com/hanchangha1127/doit/blob/main/agent.md
- Formato de cuantización (quant.md): https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Dependencias de doit (commit): https://github.com/hanchangha1127/doit/tree/be1b3b15e584027394ca2acb666b730d84ca7db6
- Ficheros de la release: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/tree/main
- Fichero flash-core.dt: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/resolve/main/flash-core.dt
- Fichero flash-experts.dt: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/resolve/main/flash-experts.dt
- Fichero flash-vision.dt: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/resolve/main/flash-vision.dt
- Checksums: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/blob/main/flash-q2-v2.json
- Pruebas de humo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/blob/main/flash-q2-v2-smoke.json
- Diagnóstico de calidad de cuantización: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/blob/main/flash-quant-quality-v2.json
- Licencia: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2/blob/main/LICENSE.md
