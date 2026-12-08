# Lutr0/OpenChoice-v2-Pro-26B-A4B-GGUF

## Resumen

OpenChoice v2 Pro 26B-A4B GGUF es una cuantización en formato GGUF de Base Labs groundhog-1, un modelo derivado de Gemma 4 26B-A4B con arquitectura Mixture of Experts (MoE). Lo publica el desarrollador Lutr0 como parte del ecosistema OpenChoice v2.0.0, y no es un modelo de chat ni de generación de texto: es un modelo de decisión diseñado para devolver probabilidades sobre tres categorías (Choice, Score y Noul) a través de la API HTTP de OpenChoice. Esta orientación lo diferencia de los LLM convencionales y lo hace útil para sistemas que necesitan puntuar o clasificar opciones con una salida probabilística calibrada.

El paquete pesa 19,0 GB e incluye un GGUF Q4_K_M de 16,54 GiB, un proyector visual F16 de 1,11 GiB procedente de Unsloth y los metadatos de decisión y de atención no causal propios de OpenChoice. No se ha realizado entrenamiento adicional para esta variante: es una conversión y cuantización del modelo base con la configuración del runtime de OpenChoice. La licencia es mixta: Apache-2.0 para la base Gemma, MIT para las modificaciones de Base Labs y Apache-2.0 para las modificaciones de OpenChoice.

Su relevancia actual reside en que ofrece una vía de ejecución en CPU para un modelo MoE de 26B parámetros totales con capacidades de visión, manteniendo el consumo de memoria en torno a 19,3 GiB de RSS máximo según el benchmark del autor. Está pensado para entornos donde no hay GPU dedicada y se necesita una lectura de decisión reproducible, no una interfaz conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) derivado de Gemma 4 26B-A4B, con metadatos de atención no causal de OpenChoice |
| Parametros totales | 25.971.339.550 (aproximadamente 26B) |
| Parametros activos | A4B (aproximadamente 4B activos por token, según la nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (embeddings de tokens y tensor de salida en Q8_0); proyector visual en F16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT y Apache-2.0 (licencia mixta: base Apache-2.0, modificaciones de Base Labs MIT, modificaciones de OpenChoice Apache-2.0) |
| Formato de pesos | GGUF (modelo) y F16 GGUF (proyector visual) |

## Arquitectura y entrenamiento

El modelo es una conversión GGUF de baselabs/groundhog-1, que a su vez deriva de google/gemma-4-26B-A4B-it. La arquitectura es un transformer con mezcla de expertos: 26B parámetros totales con aproximadamente 4B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. OpenChoice añade metadatos de decisión y de atención no causal que modifican el comportamiento de lectura del modelo para producir probabilidades sobre las categorías Choice, Score y Noul. El runtime está pensado para ejecutarse en CPU con offload de expertos a GPU opcional.

No se realizó entrenamiento nuevo para esta variante: es una cuantización y un empaquetado del modelo base con los metadatos de OpenChoice v2.0.0. El autor indica que el post-entrenamiento del modelo upstream (Base Labs) incluyó conjuntos de benchmarks públicos, por lo que las tareas públicas heredadas no pueden certificarse como no vistas. El paquete no contiene texto de entrada de benchmarks ni filas de entrenamiento. El proyector visual procede de la versión de Unsloth de Gemma 4 26B-A4B-it GGUF y se validó con cuatro comprobaciones contrafactuales de imagen, todas superadas con el runtime HTTP de OpenChoice.

## Capacidades

- Lectura de decisión probabilística: devuelve probabilidades para las categorías Choice, Score y Noul mediante la API de OpenChoice.
- Procesamiento multimodal de imagen: incluye proyector visual F16 y admite peticiones con imágenes en el runtime HTTP.
- Ejecución en CPU: el runtime está optimizado para CPU con offload opcional de expertos a GPU.
- Soporte de atención no causal: los metadatos de OpenChoice modifican el esquema de atención respecto a un modelo causal estándar.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica integración con el servidor HTTP de OpenChoice.
- No es un modelo de chat ni de generación libre de texto: no debe usarse como asistente conversacional.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Puntuación de opciones en sistemas de recomendación: el modelo devuelve probabilidades para la categoría Score, lo que permite ordenar candidatos con una señal calibrada en lugar de una generación de texto libre.
- Clasificación binaria o multietiqueta con umbral probabilístico: la categoría Choice permite decidir entre alternativas con una salida numérica interpretable, adecuada para pipelines de decisión automatizada.
- Filtrado de contenidos con categoría de abstención: la categoría Noul permite que el sistema exprese incertidumbre o rechazo ante entradas ambiguas, útil en moderación y control de calidad.
- Verificación visual en CPU: con el proyector F16 y las comprobaciones contrafactuales de imagen, puede usarse para tareas de decisión sobre imágenes en entornos sin GPU dedicada.
- Evaluación de decisiones en investigación: el runtime reproducible y el recibo de benchmark permiten replicar experimentos de lectura de decisión sobre tareas públicas congeladas.
- Despliegue en entornos con memoria limitada: con 19,3 GiB de RSS máximo en CPU, encaja en servidores sin GPU o con GPU de gama baja mediante offload de expertos (`--cpu-moe vram4g`).
- Integración en servicios HTTP internos: el servidor de OpenChoice expone endpoints para peticiones de decisión y de visión, lo que facilita su incorporación a microservicios existentes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| JevBench-231 (tareas públicas heredadas, congeladas, `bb05a33`) | 209/231 (90,48%) | `suffix_nc`, sin symmetry pooling, CPU, cero errores de ejecución |
| Comprobaciones contrafactuales de imagen | 4/4 superadas | Runtime HTTP de OpenChoice con proyector F16 |
| Memoria residente máxima | 19,3 GiB | Benchmark del autor en CPU |
| VRAM en offload de expertos | 3,98 GiB | Medido sobre Q8_0, no sobre el Q4_K_M de este repositorio |

El autor advierte que el resultado de JevBench-231 no es un compuesto oficial actual de JevBench ni una evaluación sellada, y que el post-entrenamiento upstream incluyó conjuntos de benchmarks públicos, por lo que las tareas heredadas no pueden certificarse como no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU puro; con offload de expertos (`--gpu force --cpu-moe vram4g`) se midieron 3,98 GiB de VRAM sobre Q8_0.
- Memoria RAM: el benchmark del autor reporta 19,3 GiB de RSS máximo en CPU con el paquete Q4_K_M.
- GPU recomendadas: no disponible; el diseño es CPU-first y el offload de expertos está pensado para GPUs con al menos 4 GiB de VRAM.
- Cabe en GPU de consumo: sí, mediante offload parcial de expertos; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: runtime de OpenChoice v2.0.0 con llama.cpp compilado para CPU (`bash scripts/build_llamacpp.sh cpu`); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenChoice v2 Pro 26B-A4B GGUF | 26B totales, ~4B activos | no disponible | 90,48% en JevBench-231 heredado | MIT y Apache-2.0 | GGUF en Hugging Face |
| baselabs/groundhog-1 | 26B totales, ~4B activos | no disponible | no disponible | Apache-2.0 (base) y MIT (modificaciones) | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado alternativas de la misma categoría de modelo de decisión con datos verificables.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: usarlo como asistente conversacional no reproduce su lectura de decisión.
- El resultado de JevBench-231 corresponde a tareas públicas heredadas y congeladas; no es una evaluación oficial actual ni sellada.
- El post-entrenamiento upstream incluyó benchmarks públicos, por lo que existe riesgo de contaminación en las tareas heredadas.
- El paquete debe mantenerse íntegro: manifiesto, modelo, proyector y procesador deben usarse juntos; una UI de chat independiente no reproduce la lectura de decisión.
- El resultado de VRAM de 3,98 GiB se midió sobre Q8_0, no sobre el Q4_K_M de este repositorio.
- Idioma limitado al inglés; no se documentan capacidades multilingües.
- Licencia mixta con obligaciones de atribución: es necesario conservar LICENSE, LICENSE-APACHE-2.0 y NOTICE.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lutr0/OpenChoice-v2-Pro-26B-A4B-GGUF
- Modelo base: https://huggingface.co/baselabs/groundhog-1
- Modelo upstream: https://huggingface.co/google/gemma-4-26B-A4B-it
- Proyector visual de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF/blob/main/mmproj-F16.gguf
- Repositorio OpenChoice: https://github.com/lutr0/openchoice
- Release v2.0.0: https://github.com/lutr0/openchoice/releases/tag/v2.0.0
- Ejemplos HTTP del runtime: https://github.com/lutr0/openchoice/blob/v2.0.0/README.md#2-send-a-decision-text-or-multimodal-vision
- Recibo del benchmark JevBench-231: https://github.com/lutr0/openchoice/blob/v2.0.0/results/v2/groundhog1_q4_cpu_jevbench231_receipt.json
- Comprobaciones de visión: https://github.com/lutr0/openchoice/blob/v2.0.0/results/v2/vision_e2e_groundhog1_pro.json
