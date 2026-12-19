# nbKPS/Inkling-Small-REAP192-Refit-BF16

## Resumen

Inkling-Small-REAP192-Refit-BF16 es una variante podada del modelo multimodal Inkling-Small de ThinkingMachines, publicada por Kith Precision Services (usuario nbKPS en Hugging Face). Se trata de un modelo de mezcla de expertos (MoE) al que se le han aplicado tecnicas REAP (expert pruning) para reducir el numero de expertos enrutados por capa de 256 a 192, seguido de un proceso de refit capa por capa de las proyecciones down de los expertos enrutados y de los pesos del router para aproximar las salidas del modelo original.

El modelo se distribuye en BF16 y esta pensado como fuente para cuantizacion e investigacion. El repositorio incluye un manifiesto (`HEAL_MANIFEST.json`) que documenta todos los tensores modificados y las estadisticas de ajuste por capa, mientras que el resto de tensores son identicos byte a byte al corte de 192 expertos. Carga con el mismo codigo que el modelo original.

Su relevancia radica en que muestra una via practica para reducir el coste de inferencia de un MoE multimodal manteniendo el comportamiento del modelo base, con pesos de referencia en BF16 para construir versiones cuantizadas GGUF. El tamano del repositorio es de 403,1 GB y el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia `inkling_mm_model`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; versiones GGUF cuantizadas en el repo enlazado |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo original ThinkingMachines/Inkling-Small) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo deriva de ThinkingMachines/Inkling-Small, un modelo multimodal de arquitectura MoE con 256 expertos enrutados por capa en su configuracion original. Esta variante aplica la tecnica REAP (Lasby et al., 2025, arXiv:2510.13999) para podar los expertos enrutados de 256 a 192 por capa, es decir, una reduccion del 25 por ciento en el numero de expertos enrutados.

Tras el podado, se realiza un refit capa por capa: en cada capa MoE se reajustan las proyecciones down de los expertos enrutados y los pesos del router para aproximar las salidas del modelo original. El archivo `HEAL_MANIFEST.json` registra cada tensor modificado junto con las estadisticas de ajuste por capa. El resto de los tensores permanece byte-identico al corte de 192 expertos. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Inkling-Small, sin datos especificos publicados en esta ficha.
- Capacidades multimodales: el tag `multimodal` y la arquitectura `inkling_mm_model` indican soporte de entrada multimodal, aunque no se detallan que modalidades concretas.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision o audio en la informacion disponible.

## Casos de uso

- Investigacion sobre podado de MoE: el modelo sirve como referencia para estudiar el impacto de REAP y del refit capa por capa en un MoE multimodal, comparando las salidas con el modelo original de 256 expertos.
- Generacion de versiones cuantizadas: al estar en BF16 y acompanarse de un repo GGUF, es la fuente para producir y evaluar cuantizaciones para despliegue en hardware con memoria limitada.
- Despliegue en hardware de consumo y placas integradas: el repo enlazado menciona servicio nativo multi-lane con Annul (`annul_vellum_serve`) en AMD Strix Halo y Apple Silicon, lo que permite ejecutar el modelo en plataformas sin GPU de datacenter.
- Servicio de inferencia multimodal con memoria reducida: al recortar expertos enrutados un 25 por ciento, se reduce la huella de pesos activos frente al modelo base, adecuado para entornos donde la VRAM o la memoria unificada es la restriccion principal.
- Reproducibilidad de experimentos de compresion: el manifiesto de tensores modificados permite auditar exactamente que cambio respecto al corte de 192 expertos y verificar los resultados de ajuste por capa.
- Base para fine-tuning o adaptacion: los pesos BF16 pueden servir como punto de partida para ajustes especificos en dominios concretos, aunque la licencia debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 403,1 GB en BF16, lo que da una cota inferior de memoria para cargar los pesos completos en precision BF16, pero el recuento de parametros no esta verificado y no se puede inferir la VRAM exacta.
- GPU recomendadas: no disponible. Por el volumen de pesos, el despliegue en BF16 completo excede la memoria de GPUs de consumo y requiere GPUs de datacenter con memoria agregada o cuantizacion.
- Cabe en consumer GPU: no en BF16 completo; las versiones cuantizadas GGUF enlazadas estan orientadas a AMD Strix Halo y Apple Silicon con memoria unificada.
- Opciones de despliegue: carga con el mismo codigo que el modelo original; el repo enlazado menciona `annul_vellum_serve` de Annul `main` (`b4e42ab`) para servicio multi-lane con SoloSpec sin drafter. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Small-REAP192-Refit-BF16 | no disponible (repo 403,1 GB) | no disponible | no disponible | other (licencia del modelo base) | Hugging Face, 49 descargas |
| ThinkingMachines/Inkling-Small (base) | no disponible | no disponible | no disponible | licencia del modelo base | Hugging Face |
| nbKPS/Inkling-2-Small-Lean-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al derivar de Inkling-Small, hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia es `other` y se aplica la del modelo original ThinkingMachines/Inkling-Small; debe revisarse antes de cualquier uso comercial.
- Caveat de produccion: el recuento de parametros no esta verificado y el repositorio es de 403,1 GB en BF16, lo que implica requisitos de memoria muy elevados sin cuantizar.
- El podado de expertos (256 a 192) y el refit pueden introducir degradaciones respecto al modelo original que no se cuantifican en la informacion disponible.
- El modelo esta publicado como fuente para cuantizacion e investigacion; para servicio en produccion se remite al repo GGUF enlazado.
- Creado el 2026-11-02 y actualizado el 2026-12-16, con 49 descargas y 0 likes; la adopcion publica es muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Inkling-Small-REAP192-Refit-BF16
- Modelo base: https://huggingface.co/ThinkingMachines/Inkling-Small
- Repo GGUF enlazado: https://huggingface.co/nbKPS/Inkling-2-Small-Lean-GGUF
- Paper REAP: https://arxiv.org/abs/2510.13999
- Repositorio Annul: https://github.com/Kith-Precision-Services/annul
- Contacto del autor: info@kithps.com
