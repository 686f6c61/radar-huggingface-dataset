# jakeatx/Mistral-5-Nano-95B-A7B-ATX-AI4-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-ATX-AI4-GGUF es una cuantización GGUF del modelo base Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), desarrollado originalmente por Mistral AI y redistribuido por el usuario jakeatx. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 98.492.754.063 parámetros totales según los metadatos del Hub y aproximadamente 7B parámetros activos por token (denominación A7B), lo que permite servir un modelo de casi 100B en hardware de consumo.

La relevancia de esta ficha radica en su formato de cuantización híbrido AmpInt+ / MXFP4 a 3,56 bits por peso (bpw) en tarjeta, con un tamaño de fichero de 44,34 GB (41,30 GiB totales, 40,50 GiB excluyendo embeddings). Está diseñado específicamente para ejecutarse en una única RTX 3090 o 3090 Ti de 24 GB con caché automática de expertos MoE en GPU y RAM del host, o en dos RTX 3090 (48 GB) con servicio P2P completamente en VRAM.

El repositorio incluye además un vector de control proyectivo opcional de 793,7 KiB para decensurado en tiempo de ejecución, que se carga en 3,0 ms sin modificar los pesos en disco. El modelo tiene pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; incluye capa MTP (multi-token prediction) de lookahead integrada |
| Parametros totales | 98.492.754.063 (98,49B) |
| Parametros activos | Aproximadamente 7B (denominación A7B; cifra exacta no disponible) |
| Longitud de contexto | 106.496 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | GGUF híbrido AmpInt+ / MXFP4 a 3,56 bpw en tarjeta (3,60 bpw fichero completo, 3,53 bpw solo tronco); caché KV de 4 bits SJ-KVaRN 4/4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 98,49B parámetros totales y aproximadamente 7B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Incluye una capa MTP (multi-token prediction) de lookahead integrada que actúa como borrador para decodificación especulativa, y admite caché KV cuantizada a 4 bits (esquema SJ-KVaRN 4/4). La model card menciona además un vector de control proyectivo ("control-vector") de decensurado en tiempo de ejecución, con 3 direcciones ortonormales sobre 22 capas activas (L8–32).

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La cuantización de jakeatx redistribuye 648 MiB desde la capa borrador de lookahead hacia los 512 pares de expertos del tronco de mayor impacto en código y tareas agénticas, con una capa borrador recalibrada. Según la model card, la evaluación de 7 dominios con 3.584 tokens puntuados frente a referencia de precisión completa reporta un error de cuantización de 0,0087 (96,1% Top-1) sin sesgo de caché, y la evaluación de código, agentes y recuperación con 12.288 tokens reporta 0,0062 agrupado (97,3% Top-1) sin sesgo.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con pipeline image-text-to-text (entrada de imagen y texto).
- Capacidades de código y tareas agénticas, reforzadas en la actualización del 22 de diciembre de 2026 mediante reasignación de presupuesto de cuantización a los expertos de mayor impacto en código y agentes.
- Recuperación (retrieval) y evaluación de dominios específicos, con error de cuantización medido de 0,0048 en el dominio de retrieval sin sesgo de caché.
- Decodificación especulativa mediante capa MTP de lookahead integrada.
- Caché KV de 4 bits (SJ-KVaRN 4/4) para reducir huella de memoria en contexto largo.
- Vector de control proyectivo opcional de decensurado en tiempo de ejecución (requiere llamAmpere v0.9.2.1+).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local en una única RTX 3090 de 24 GB: el modelo cabe en tarjeta con cuantización de 3,56 bpw y caché de expertos MoE automática en GPU más RAM del host, lo que permite ejecutar un modelo de ~98B en hardware de consumo con `-ngl 99 --cpu-moe -c 106496`.
- Servicio completamente en VRAM con dos RTX 3090 (48 GB): el modo P2P all-VRAM elimina el tráfico de expertos por PCIe y es adecuado para cargas de producción con latencia estable.
- Asistente de código y agentes en contexto largo: la ventana de 106.496 tokens y el refuerzo de cuantización en expertos de código y agentes permiten mantener conversaciones y tareas multi-paso con repositorios o documentos extensos.
- Evaluación y prototipado de modelos MoE de gran tamaño en investigación: el formato GGUF con error de cuantización medido frente a referencia de precisión completa (96,1% Top-1 sin sesgo en 7 dominios) permite comparar comportamiento cuantizado con precisión completa sin necesidad de clústeres.
- Generación multimodal imagen-texto: el pipeline image-text-to-text permite entrada de imagen junto con texto para tareas de descripción, análisis o razonamiento sobre contenido visual.
- Control de contenido en tiempo de ejecución: el vector de decensurado de 793,7 KiB cargado en 3,0 ms permite ajustar el comportamiento del modelo en espacio de activaciones residuales sin modificar los pesos en disco.
- Despliegue en Windows y Linux con llama-server: los comandos documentados para ambos sistemas permiten servir el modelo como API compatible con endpoints en entornos de desarrollo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de error de cuantización frente a referencia de precisión completa:

| Evaluacion | Tokens puntuados | Sesgo de cache | Error cuantizacion | Top-1 |
|---|---|---|---|---|
| 7 dominios (sin sesgo) | 3.584 | 0% | 0,0087 | 96,1% |
| 7 dominios (por defecto) | 3.584 | 4% | 0,011 | 95,8% |
| 7 dominios (rapido) | 3.584 | 10% | 0,013 | 95,4% |
| Codigo/agentes/retrieval (sin sesgo) | 12.288 | 0% | 0,0062 agrupado | 97,3% |
| Codigo/agentes/retrieval (por defecto) | 12.288 | 4% | 0,0066 agrupado | 97,1% |
| Codigo/agentes/retrieval (rapido) | 12.288 | 10% | 0,0074 agrupado | 96,9% |

Velocidad de decodificación medida en contexto 96K con sesgo de caché del 4%: 109,6 tok/s, con paridad frente a la versión anterior (109,7 tok/s).

## Requisitos de hardware

- VRAM estimada: 24 GB para una RTX 3090 / 3090 Ti con caché de expertos MoE automática en GPU y RAM del host; 48 GB para dos RTX 3090 en modo P2P all-VRAM.
- GPU recomendadas: RTX 3090 o 3090 Ti (arquitectura Ampere, 24 GB) para el modo de una tarjeta; dos RTX 3090 para servicio completo en VRAM. El formato es específico de Ampere y no carga en llama.cpp estándar.
- Compatibilidad con GPU de consumo: sí, en RTX 3090 / 3090 Ti de 24 GB; no se documenta compatibilidad con otras series.
- Opciones de despliegue: llamAmpere v0.9.2 o superior (v0.9.2.1+ recomendada para el sesgo de caché del 4% por defecto, kernel de prefill rápido y vector de decensurado incluido), con `llama-server` en Linux y Windows. No es compatible con llama.cpp estándar.
- Latencia y throughput: 109,6 tok/s en decodificación a 96K de contexto con sesgo de caché del 4% (medido en la actualización del 22 de diciembre de 2026).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~95B con ~7B activos) ni métricas estándar que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El fichero usa el diseño de cuantización personalizado de llamAmpere para Ampere (RTX 30-series) y no carga en llama.cpp estándar; requiere llamAmpere v0.9.2 o superior.
- El vector de decensurado opcional requiere llamAmpere v0.9.2.1+ y opera en espacio de activaciones residuales; no modifica los pesos en disco.
- La licencia es mistral-5-ecosystem-open-weight-license (etiqueta "other"), con enlace al fichero LICENSE.md del modelo base; las restricciones concretas de uso comercial no están detalladas en la información proporcionada.
- Los idiomas soportados no están disponibles, por lo que no se puede garantizar cobertura multilingüe.
- El sesgo de caché de decodificación por defecto del 4% introduce un error de cuantización medido de 0,011 (95,8% Top-1) frente a 0,0087 (96,1% Top-1) en modo sin sesgo; para máxima fidelidad debe usarse `--moe-cache-prior 0`.
- El modo de una sola RTX 3090 depende de RAM del host para los expertos no cacheados en GPU, lo que puede afectar la latencia según el ancho de banda de memoria del sistema.
- Riesgo de alucinación y sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Los checksums SHA-256 están documentados en el repositorio y en el fichero SHA256SUMS; la versión anterior del fichero (44.340.565.248 bytes) tenía hash `65b9c21572f921ec727bb8f588f1c371066c3c509a592b564d293f5b6dbcfd3e`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Mistral-5-Nano-95B-A7B-ATX-AI4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
