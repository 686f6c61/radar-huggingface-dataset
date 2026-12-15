# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit

## Resumen

LFM3-1.7B-Uncensored-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab. Se trata de un derivado "uncensored" (etiquetado con el termino "abliterix"), es decir, una variante en la que se ha modificado el comportamiento de rechazo del modelo base para reducir las negativas a responder. El modelo esta pensado para despliegue en dispositivos Apple Silicon mediante el framework MLX.

El modelo base LFM3-1.7B pertenece a la familia LFM3 de LiquidAI y cuenta con aproximadamente 1.700 millones de parametros. Esta orientado a generacion de texto conversacional y despliegue en el borde (edge-deployment), con soporte declarado para chino e ingles. La cuantizacion a 6 bits reduce el peso en disco a unos 1,325 GiB, lo que facilita su ejecucion en equipos con memoria unificada limitada.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la propia model card advierte de que la evaluacion de origen corresponde al modelo BF16 original, no a esta exportacion cuantizada. No se proporcionan datos de benchmarks ni especificaciones detalladas de contexto o arquitectura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura) |
| Parametros totales | aproximadamente 1.7B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el repositorio solo contiene la version 6bit |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (formato MLX), 1 archivo de pesos, ~1.325 GiB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B. El repositorio es una exportacion cuantizada a 6 bits en formato MLX, generada a partir del modelo base y modificada para reducir el comportamiento de rechazo (etiqueta "abliterix"). No se indica el metodo concreto de cuantizacion ni el proceso de modificacion del comportamiento de rechazo.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro tipo de ajuste. La model card indica que la evaluacion de origen cubre el modelo BF16 original y recomienda verificar la exportacion cuantizada en las tareas propias del usuario.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation).
- Soporte multilingue limitado a chino e ingles (segun los metadatos).
- Comportamiento de rechazo reducido ("uncensored"), lo que implica menor tendencia a negarse a responder.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte de etiquetas think.

## Casos de uso

- Prototipado local en Apple Silicon: el modelo puede cargarse con MLX en equipos Mac con memoria unificada, aprovechando el formato nativo de 6 bits para experimentar con generacion de texto sin depender de la nube.
- Investigacion sobre comportamiento de rechazo: al ser una variante "uncensored", puede utilizarse en estudios comparativos sobre como cambia la tasa de negativas respecto al modelo base.
- Generacion de texto en chino e ingles: adecuado para tareas conversacionales sencillas en esos dos idiomas, siempre que se valide la calidad de la exportacion cuantizada.
- Evaluacion de cuantizacion: util para medir el impacto de la cuantizacion a 6 bits frente al modelo BF16 original en tareas concretas.
- Despliegue en el borde: el tamano reducido (~1.325 GiB en disco) permite integrarlo en aplicaciones locales con recursos limitados.
- Experimentacion academica: como punto de partida para analizar tecnicas de "abliteration" y sus efectos sobre la seguridad y la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible de forma explicita; el peso en disco es de aproximadamente 1.325 GiB, por lo que se requiere al menos esa cantidad de memoria mas el overhead de ejecucion.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4 y posteriores con memoria unificada).
- Cabe en consumer GPU: no se confirma; el formato MLX no esta pensado para GPU NVIDIA/AMD convencionales.
- Opciones de despliegue: MLX (libreria declarada); la model card menciona "oMLX u otro backend" como posibilidad no garantizada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit | ~1.7B | no disponible | lfm-open-license-v1.0 | MLX 6bit | 0 descargas, 0 likes |
| LiquidAI/LFM3-1.7B (base) | ~1.7B | no disponible | lfm-open-license-v1.0 | BF16 (original) | Modelo base en Hugging Face |
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX | ~1.7B | no disponible | lfm-open-license-v1.0 | MLX (otra precision) | Repositorio referenciado en la model card |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas del modelo; la model card advierte explicitamente de revisar la calidad y seguridad de las salidas.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un modelo de 1.7B, la tendencia a inventar informacion es relevante.
- La evaluacion de origen corresponde al modelo BF16 original, no a esta exportacion cuantizada a 6 bits; el rendimiento real puede diferir.
- Soporte multilingue limitado a chino e ingles; no se garantiza calidad en castellano.
- Restricciones de licencia: lfm-open-license-v1.0; es necesario revisar los terminos para uso comercial y conservar avisos de licencia, copyright y atribucion al redistribuir.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se garantiza compatibilidad con otros backends.
- No se documentan capacidades de tool calling, agentes ni contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Guia original (repositorio previo): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Archivos fuente (repositorio previo): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit/blob/main/LICENSE
