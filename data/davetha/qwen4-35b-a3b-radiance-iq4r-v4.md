# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4 es una cuantización en formato Radiance del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El autor de esta conversión es davetha, que publica el contenedor a través del repositorio de Radiance en Codeberg. El objetivo es empaquetar el modelo en aproximadamente 20,5 GiB para que quepa en una única GPU de 32 GB, como una Radeon AI PRO R9700, manteniendo un contexto largo de unos 200K tokens con caché KV en int8.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (trellis de cuatro bits con rotación Hadamard y GPTQ sobre Hessianos) orientada al ecosistema ROCm y RDNA4; por otro, advierte de que el artefacto está en estado "in progress" en el momento de su publicación, por lo que no debe tratarse como un build estable de producción.

No se dispone de información verificada sobre el número exacto de parámetros totales, la composición del dataset de entrenamiento ni los resultados de benchmarks del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión, cabeza MTP y delta-net |
| Parametros totales | no disponible (la nomenclatura del nombre sugiere 35B totales, sin confirmar) |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | ~200K tokens con caché KV en int8 (objetivo declarado) |
| Tipos de cuantizacion | IQR-V4 trellis de 4 bits en expertos enrutados; trellis de 5 bits en las dos entradas más anchas; int8 rotado en lineales restantes y experto compartido; int8 en lm_head; E4M3 en mezcladores de hiperconexión y tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención, una delta-net, un experto compartido, una torre de visión y una cabeza MTP (multi-token prediction). La model card de esta conversión menciona además una tabla n-gram que se mantiene en RAM del host y mezcladores de hiperconexión en formato E4M3, lo que sugiere una arquitectura híbrida con componentes auxiliares más allá del bloque transformer clásico.

El proceso de cuantización aplica GPTQ sobre Hessianos registrados a partir del modelo en bf16, con una rotación Hadamard de 128 puntos, y distribuye la precisión de forma no uniforme: los expertos enrutados usan trellis IQR-V4 de 4 bits tanto en gate_up como en down, las dos entradas más anchas (atención q/gate y entrada de delta-net) suben a trellis de 5 bits, y el resto de lineales y el experto compartido se rotan a int8. La torre de visión y la cabeza MTP se conservan sin cuantizar. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base, aunque las capacidades concretas de esta cuantización no se han validado todavía.
- Procesamiento de visión: la torre de visión se conserva en el contenedor, por lo que se espera soporte multimodal.
- Predicción multi-token (MTP) mediante la cabeza conservada, potencialmente útil para decodificación especulativa.
- Contexto largo de hasta ~200K tokens con caché KV en int8, según el objetivo declarado.
- Soporte de tool calling y agentes: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en una sola GPU de 32 GB: el contenedor está dimensionado para caber en una Radeon AI PRO R9700 con `tp: 1`, lo que permite servir el modelo sin paralelismo de tensor en estaciones de trabajo con ROCm.
- Procesamiento de documentos largos: con ~200K tokens de contexto y caché KV en int8, encaja en tareas de resumen y extracción sobre contratos, informes o expedientes extensos.
- Análisis de imágenes combinado con texto: al conservarse la torre de visión, puede emplearse en pipelines de inspección visual o descripción de capturas dentro del mismo contenedor.
- Evaluación de cuantizaciones: útil para investigadores que quieran medir la degradación KL frente al modelo en bf16 y frente al build int8 del mismo autor.
- Prototipado en hardware de consumo profesional: al reducir el peso a ~20,5 GiB, permite experimentar con un MoE de gran tamaño en equipos RDNA4 sin recurrir a clústeres.
- Integración en flujos con decodificación especulativa: la cabeza MTP conservada abre la puerta a acelerar la generación en entornos Radiance compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de calidad (KL frente a bf16 y frente al build int8) y de velocidad se publicarán cuando finalice la calibración.

## Requisitos de hardware

- VRAM estimada: ~20,5 GiB en la tarjeta para el contenedor, más la tabla n-gram en RAM del host.
- GPU objetivo: una Radeon AI PRO R9700 de 32 GB (RDNA4) con ROCm.
- Configuración de paralelismo: `tp: 1`, es decir, una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24-32 GB de VRAM y soporte ROCm/RDNA4; no se garantiza en GPUs de 16 GB.
- Opciones de despliegue: exclusivamente Radiance, y requiere el soporte de Qwen4 incluido en el PR 801 del repositorio de Radiance. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4 (este) | no disponible | ~200K (objetivo) | IQR-V4 4/5 bits + int8 | Apache 2.0 | En progreso, requiere PR 801 |
| Qwen4-35B-A3B-Radiance-IQ8R | no disponible | no disponible | int8 | Apache 2.0 | Disponible, dos tarjetas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | Apache 2.0 | Disponible en Hugging Face |

## Limitaciones y advertencias

- El artefacto está marcado como "in progress": la calibración seguía ejecutándose en el momento de la publicación y no hay pesos finales ni métricas de calidad.
- Requiere una versión de Radiance con el soporte de Qwen4 del PR 801, que puede no estar fusionada ni ser estable.
- El formato Radiance no es compatible con el ecosistema estándar (safetensors, GGUF, vLLM, llama.cpp), lo que limita la portabilidad.
- La cuantización a 4 y 5 bits en los expertos puede introducir degradación frente a bf16; no se han publicado cifras de KL que lo cuantifiquen.
- La tabla n-gram reside en RAM del host, por lo que el requisito real de memoria del sistema es superior a los 20,5 GiB de VRAM.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si añaden restricciones adicionales.

## Enlaces

- https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://codeberg.org/StillDeadcode/radiance
- https://codeberg.org/StillDeadcode/radiance/pulls/801
- https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R
- https://discord.gg/launch80
