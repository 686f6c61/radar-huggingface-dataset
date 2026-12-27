# mradermacher/Fx-Phys-i1-GGUF

## Resumen

Fx-Phys-i1-GGUF es la versión cuantizada en formato GGUF del modelo Fx-Phys, desarrollado por endless-frontic y cuantizado por mradermacher con calibración imatrix. Se trata de un modelo multimodal orientado a razonamiento científico, física, finanzas y uso de herramientas, construido sobre una arquitectura Qwen3.6 de mezcla de expertos (MoE) según las etiquetas del repositorio.

El modelo cuenta con aproximadamente 35.500 millones de parámetros en los tensores publicados y un repositorio que alcanza los 279,4 GB, lo que refleja la inclusión de múltiples versiones cuantizadas. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de producción, y la disponibilidad de cuantizaciones desde 13,3 GB (i1-Q2_K) hasta 29,3 GB (i1-Q6_K) permite desplegarlo en un rango amplio de hardware.

El interés ahora radica en que combina capacidades multimodales y de razonamiento físico-matemático en un formato ejecutable con llama.cpp y compatible con endpoints, aunque la escasez de benchmarks publicados y la limitación a inglés son factores a considerar antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen3.6, multimodal |
| Parametros totales | 35.505.251.456 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también archivo imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card indica que el modelo base es endless-frontic/Fx-Phys y que la cuantización se realizó con transformación a HF y generación de quants imatrix, usando la etiqueta "qwen3.6" y "mixture-of-experts". La arquitectura subyacente es por tanto un transformer de mezcla de expertos multimodal con capacidad de procesamiento de visión, ya que el README señala explícitamente que es un "vision model" y que los archivos mmproj se incluyen en el repositorio de quants estáticos.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni las innovaciones técnicas (decodificación especulativa, atención lineal, etc.). El modelo está orientado, según las etiquetas, a razonamiento científico, física y finanzas, además de soportar tool-use, lo que sugiere un ajuste orientado a tareas de uso de herramientas y resolución de problemas cuantitativos, pero no se aporta información verificable sobre el proceso de ajuste.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Razonamiento científico y físico (etiqueta "physics", "scientific-reasoning").
- Aplicaciones y razonamiento financiero (etiqueta "finance").
- Capacidad multimodal de visión, con soporte de archivos mmproj para procesamiento de imágenes.
- Soporte de tool-use / function calling (etiqueta "tool-use").
- Capacidades conversacionales (etiqueta "conversational") y compatibilidad con endpoints.
- No se documentan capacidades de audio, thinking mode ni agentes multi-paso explícitos.

## Casos de uso

- Asistente de resolución de problemas de física: el modelo puede recibir enunciados textuales e imágenes de diagramas y generar pasos de cálculo razonados, aprovechando su orientación a razonamiento científico y su componente multimodal.
- Análisis financiero asistido: extracción y cálculo sobre documentos financieros, siempre que se use en inglés y con validación humana de las cifras producidas.
- Integración en pipelines con tool calling: combinación del modelo con funciones externas (calculadoras, APIs de datos) para automatizar consultas cuantitativas en lugar de calcular de memoria.
- Procesamiento de documentación técnica con imágenes: revisión de diagramas, esquemas y figuras de papers o manuales junto con el texto explicativo, aprovechando el soporte mmproj.
- Despliegue local en estaciones de trabajo con GGUF: ejecución en llama.cpp para casos de uso con requisitos de privacidad, seleccionando la cuantización en función de la VRAM disponible (desde aproximadamente 13 GB para Q2_K hasta 29 GB para Q6_K).
- Servicio de chat especializado en ciencias con endpoints: exposición mediante servidores compatibles con la API de OpenAI para uso en herramientas internas de I+D, gracias a la etiqueta endpoints_compatible.
- Generación de resúmenes técnicos en inglés: condensación de artículos y notas técnicas con terminología física, aceptando la limitación de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo de cuantización más overhead): alrededor de 14 GB para i1-Q2_K (13,3 GB), 16-17 GB para IQ3_S (15,7 GB), 22-23 GB para i1-Q4_K_M (21,8 GB) y 30-31 GB para i1-Q6_K (29,3 GB).
- GPU recomendadas: para i1-Q4_K_M, una RTX 4090 (24 GB) o una A100/H100 de 40-80 GB; para Q6_K, memoria de 32 GB o superior, como A100 40 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4080/4090 (16-24 GB) usando cuantizaciones Q2_K a Q4_K_S; las cuantizaciones Q5/Q6 requieren GPUs de 32 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints; el componente multimodal requiere los archivos mmproj del repositorio estático.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fx-Phys-i1-GGUF | ~35,5 B (MoE) | no disponible | Ciencia, física, finanzas, multimodal, tool-use | Apache 2.0 | GGUF (imatrix) + safetensors en base |
| Fx-Phys-GGUF (static) | ~35,5 B (MoE) | no disponible | Igual, cuantizaciones estáticas sin imatrix | Apache 2.0 | GGUF estáticos con mmproj |
| Modelo base endless-frontic/Fx-Phys | ~35,5 B (MoE) | no disponible | Igual, sin cuantizar | Apache 2.0 | Safetensors en HF |

Nota: no se dispone de datos de benchmarks ni de modelos comparables de terceros con especificaciones verificables en la información proporcionada, por lo que la comparación se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés ("en"); el rendimiento en castellano no está verificado.
- Razonamiento físico y financiero: no hay benchmarks publicados, por lo que la fiabilidad real en dominios técnicos o financieros es desconocida y no debe asumirse.
- Riesgo de alucinación elevado en tareas numéricas y de cálculo (física, finanzas) sin herramientas de verificación; conviene integrar tool calling para cálculos críticos.
- Sesgos conocidos: no disponibles por falta de documentación sobre el dataset.
- Multimodalidad: las cuantizaciones GGUF requieren los archivos mmproj del repositorio estático; sin ellos se pierde la capacidad de visión.
- Tamaño de contexto: no se documenta, por lo que no se puede planificar su uso en tareas que requieran ventanas largas.
- Número de parámetros activos desconocido: una cuantización de ~21 GB no indica la huella de memoria real durante la activación de expertos; el cálculo de VRAM efectivo puede subestimar los requisitos en runtime.
- Licencia Apache 2.0: permite uso comercial, aunque se recomienda revisar el archivo LICENSE del repositorio base y las condiciones de los modelos derivados de Qwen.
- Cuantizaciones extremas (Q2_K, IQ3) degradan la calidad; el propio README sugiere alternativas como IQ3_XXS o IQ4_XS frente a Q3_K*.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fx-Phys-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Fx-Phys-GGUF
- Modelo base: https://huggingface.co/endless-frontic/Fx-Phys
- Vista de descargas del autor: https://hf.tst.eu/model#Fx-Phys-i1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
