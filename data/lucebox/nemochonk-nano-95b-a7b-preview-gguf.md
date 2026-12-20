# Lucebox/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.192.439.439 parametros totales y 7B parametros activos por token (de ahi el sufijo A7B). Este repositorio, publicado por Lucebox, contiene la conversion a GGUF y la cuantizacion MXFP4 de los expertos enrutados, junto con el proyector de vision Pixtral en Q8_0 y un drafter de prediccion multi-token (MTP) para decodificacion especulativa.

El modelo es multimodal (pipeline image-text-to-text) y esta pensado para despliegue en entornos con memoria limitada: la cuantizacion MXFP4 reduce el peso del archivo principal a unos 53,4 GB, lo que permite ejecutar un modelo de 95B en configuraciones de dos GPU o en hardware de consumo de gama alta. Los archivos son copias byte a byte de la conversion oficial de ggml-org en la revision `f3fb9c7ea5b4f026692ac12c81666e7692a6ed2b`.

Su relevancia actual radica en que combina un modelo MoE grande con cuantizacion nativa sin perdida (MXFP4 para expertos, Q8_0 para capas densas, atencion y LM head), vision integrada y decodificacion especulativa mediante MTP, todo bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con proyector de vision Pixtral y capa drafter MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (segun el sufijo A7B del nombre) |
| Longitud de contexto | no disponible (las mediciones de rendimiento se hicieron con 16K de contexto) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q8_0 (capas densas, atencion y LM head), Q8_0 para el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (archivo principal, drafter MTP y mmproj de vision) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 95.192.439.439 parametros totales y 7B activos por token. La cuantizacion aplicada es mixta: los expertos enrutados se almacenan en MXFP4 nativo (sin perdida segun la model card) y las capas densas, la atencion y el LM head en Q8_0. Incluye un proyector de vision Pixtral cuantizado en Q8_0 (1.827.190.752 bytes) y una capa drafter de prediccion multi-token (MTP) de 3.530.462.432 bytes para decodificacion especulativa, identificada como `blk.40` en el reparto entre GPUs.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de cuantizacion MXFP4 nativa con decodificacion especulativa MTP (profundidad 2 en las mediciones) y un reparto dual-GPU que separa capas densas, cache KV y el drafter en una GPU mientras los expertos enrutados restantes se ejecutan en paralelo en otra.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y matematicas: se reportan mediciones de decodificacion especificas para cargas de math y reasoning.
- Generacion de codigo: se reporta rendimiento de decodificacion para cargas de codigo.
- Vision: soporte image-text-to-text mediante el proyector Pixtral Q8_0 (codificacion de imagen en 51 ms).
- Decodificacion especulativa con drafter MTP integrado (profundidad 2).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagenes y texto (pipeline image-text-to-text) y puede mantener conversaciones multi-turno con contexto de hasta 16K tokens en las configuraciones medidas, lo que lo hace adecuado para atencion al cliente con adjuntos de imagen.
- Generacion de codigo asistida: con 121,5 tok/s en decodificacion de cargas de codigo (greedy + MTP), es viable para autocompletado y generacion de funciones en entornos de desarrollo.
- Resolucion de problemas matematicos: alcanza 132,6 tok/s en decodificacion de cargas de math, adecuado para tutoria y verificacion de calculos.
- Analisis de documentos con imagenes: el proyector Pixtral Q8_0 codifica imagenes en 51 ms, permitiendo extraccion de informacion de capturas, diagramas o documentos escaneados.
- Despliegue self-hosted en hardware de consumo de gama alta: la cuantizacion MXFP4 (53,4 GB) permite ejecutar un MoE de 95B en dos GPU con 21,1 GiB / 31,8 GiB de reparto, dejando ~10,7 GiB libres.
- Servicio multiusuario: con 125,4 tok/s agregados para 2 usuarios concurrentes, es apto para endpoints de inferencia con carga moderada.
- Razonamiento en produccion: 125,9 tok/s en cargas de reasoning con decodificacion especulativa, util para pipelines de analisis y clasificacion compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan mediciones de rendimiento del motor Lucebox (Radeon AI PRO R9700 + Ryzen AI MAX+ Strix Halo, 16K de contexto, drafter MTP con profundidad 2):

| Carga de trabajo | Velocidad |
|---|---|
| Decodificacion, math (greedy + MTP) | 132,6 tok/s |
| Decodificacion, reasoning (greedy + MTP) | 125,9 tok/s |
| Decodificacion, code (greedy + MTP) | 121,5 tok/s |
| Decodificacion, muestreo de model card (temp=1.0, min_p=0.005 + MTP) | 89,3 tok/s |
| Decodificacion, 2 usuarios concurrentes (agregado) | 125,4 tok/s |
| Prefill, prompt de 1,8K | ~1.100 tok/s |
| Codificacion de vision (mmproj-Q8_0) | 51 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal MXFP4 ocupa 53,4 GB; sumando el drafter MTP (3,5 GB) y el proyector de vision (1,8 GB) se superan los 58 GB de pesos, mas cache KV para el contexto.
- En la configuracion medida de dos GPU, el reparto es de 21,1 GiB y 31,8 GiB, con ~10,7 GiB libres.
- GPU recomendadas: Radeon AI PRO R9700 combinada con Ryzen AI MAX+ Strix Halo (configuracion medida). No se dispone de datos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere al menos dos dispositivos o una GPU profesional con mas de 60 GB.
- Opciones de despliegue: motor Lucebox (`luce_server` con backend HIP), con auto-descubrimiento del sidecar MTP y del mmproj. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: prefill de ~1.100 tok/s con prompt de 1,8K; decodificacion de 89,3 a 132,6 tok/s segun carga y muestreo; codificacion de vision de 51 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (este) | 95B totales / 7B activos | no disponible (medido a 16K) | mistral-5-ecosystem-open-weight-license | GGUF en Lucebox y ggml-org |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; como modelo generativo de lenguaje, aplica el riesgo habitual de generar contenido incorrecto.
- Limitaciones de contexto o idioma: no se especifica la longitud maxima de contexto oficial ni los idiomas soportados; las mediciones se realizaron con 16K de contexto.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones de uso que deben revisarse en `LICENSE.md` antes de cualquier despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, y es una copia de la conversion de ggml-org en la revision `f3fb9c7ea5b4f026692ac12c81666e7692a6ed2b`; conviene verificar la integridad mediante los hashes sha256 publicados.
- El rendimiento reportado corresponde al motor Lucebox con hardware especifico (R9700 + Strix Halo); no hay datos de rendimiento en otras plataformas.
- Es una version "Preview", lo que implica que el modelo base puede cambiar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucebox/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversion original de ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: LICENSE.md en el repositorio
