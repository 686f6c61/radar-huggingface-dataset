# kr4ckhe4d/huihui-qwen4-35b-a3b-abliterated-iq8r-dflash2-radiance

## Resumen

Este repositorio contiene una cuantización y empaquetado del modelo Huihui-Qwen4-35B-A3B-abliterated, una variante del Qwen4-35B-A3B de Alibaba a la que se han ablacionado los mecanismos de rechazo en las capas 3 a 31. El autor del empaquetado es kr4ckhe4d, que distribuye el resultado como un contenedor `.rad` (Radiance) de 54,20 GiB pensado para ejecutarse sobre ROCm en GPUs AMD, no como pesos convencionales en safetensors o GGUF.

El problema que resuelve es doble: por un lado ofrece una versión "uncensored" del modelo base, orientada a investigación y a casos donde el filtrado de seguridad estorba; por otro, optimiza el despliegue en hardware AMD mediante cuantización int8 rotada sin datos de calibración (receta IQ8R) y decodificación especulativa con el drafter DFlash2. Se trata de un modelo multimodal image-text-to-text, con torre de visión incluida y una tabla n-gram por capas (PLE) de 19,1 GiB que domina el tamaño del archivo.

La relevancia es de nicho: el modelo está pensado para Radiance 2.9.0 sobre ROCm, con configuración de tensor parallel para pares de tarjetas como R9700 (32 GB) y RX 9070 XT (16 GB). No hay datos publicados de benchmarks para este archivo concreto y el autor reconoce no haber medido la calidad frente a una referencia BF16 del modelo abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de visión y decodificación especulativa DFlash2 |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos (según nomenclatura del modelo base) |
| Longitud de contexto | 200 000 tokens máximo en conversión; 131 072 configurados en el ejemplo de despliegue |
| Tipos de cuantizacion | IQ8R (int8 rotado, escala bf16 por fila y 128 de K, Hadamard); matrices de mezcla de hiperconexión en E4M3; tabla n-gram PLE en E4M3; lm_head int8; router, norms, embedding y torre de visión en bf16; drafter en int8 rotado con cabeza a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance 2.9.0), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados más un experto compartido (trunk), y una tabla n-gram por capas (PLE) que en este empaquetado ocupa 19,1 GiB del archivo. La ablación de rechazos se aplicó en las capas 3 a 31 sobre la versión BF16 de huihui-ai, que a su vez deriva del Qwen4-35B-A3B de Alibaba. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica del empaquetado es la cuantización IQ8R sin datos de calibración: cada bloque de 128 elementos a lo largo de la dimensión K se rota con una transformada de Hadamard y se redondea a int8 con búsqueda de escala, guardando una escala bf16 por fila. El drafter DFlash2 de RadixArk se incluye como decodificador especulativo en int8 rotado (cabeza a 2 bits), y la capa MTP no se escribe porque el contenedor usa DFlash2 para el borrador. La conversión tardó 29 minutos en CPU y requirió copiar el directorio `tokenizer-compat/` desde el repositorio oficial de Qwen, ausente en el repo de huihui.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 200 000 tokens (131 072 en la configuración de ejemplo).
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión incluida en bf16.
- Modo de razonamiento con niveles de esfuerzo configurables (low, high, xhigh) y presupuestos de tokens asociados.
- Decodificación especulativa mediante DFlash2, con ventana de borrador adaptativa y hasta 7 tokens especulativos por paso.
- Salidas sin filtrado de seguridad en las capas ablacionadas, orientadas a contenido que el modelo original rechazaría.
- Soporte de caché de prefijo en disco mediante instantáneas de estado delta-net, pensado para reutilizar prefijos en turnos de agente.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué tipo de contenido genera un modelo con los rechazos ablacionados en capas concretas, comparándolo con el modelo base original en condiciones controladas.
- Evaluación de cuantización en hardware AMD: sirve para medir la degradación de calidad de IQ8R frente a BF16 y para validar recetas de cuantización rotada sin calibración en GPUs ROCm.
- Procesamiento de documentos con imagen y texto: la torre de visión y el contexto largo permiten analizar capturas, diagramas o páginas escaneadas junto a instrucciones extensas en una sola pasada.
- Despliegue en estaciones de trabajo con dos GPUs AMD: la configuración de tensor parallel 2 sobre R9700 y RX 9070 XT permite servir un modelo de 35B en hardware de consumo profesional con decodificación especulativa.
- Generación de código y explicaciones técnicas: el ejemplo de velocidad del autor incluye prompts de código y de demostraciones matemáticas con velocidades de 347 a 408 tok/s, adecuadas para asistentes interactivos.
- Agentes con prefijos largos: la caché de prefijo en disco y las instantáneas de estado delta-net permiten reutilizar contexto entre turnos de un agente sin reprocesar el prompt completo.
- Experimentación con contenido sensible en entornos cerrados: útil para probar filtros propios o clasificadores sobre salidas no censuradas, siempre en investigación y nunca en aplicaciones públicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad para este archivo concreto. El autor indica que no disponía de una referencia BF16 del modelo abliterado para medir la degradación. Sí se aportan datos de velocidad y una referencia de calidad de la misma receta aplicada al Qwen4 stock:

| Metrica | Valor | Contexto |
|---|---|---|
| KLD medio (receta IQ8R sobre Qwen4 stock) | 0,0265 | 32 prompts de chat, top-20, frente a BF16 |
| Mismo token top-1 (receta IQ8R sobre Qwen4 stock) | 96,3 % | 32 prompts de chat, top-20 |
| KLD llama.cpp Q8_0 (referencia) | 0,0238 | Mismo test |
| KLD UD-Q6_K_XL (referencia) | 0,0267 | Mismo test |
| Decodificación con DFlash2 | 293,5 tok/s | R9700 + RX 9070 XT, tp 2, 128K, bf16 KV, greedy, 4 prompts x 512 tokens |
| Decodificación IQ8R stock | ~309 tok/s | Mismo setup |
| Prefill a 8K / 30K | ~5,5K / 6,1K tok/s | Mismo setup |

## Requisitos de hardware

- VRAM: el archivo pesa 54,20 GiB; en el ejemplo del autor se reparte entre una Radeon AI PRO R9700 (32 GB) y una RX 9070 XT (16 GB) con tensor parallel 2.
- El tensor parallel 2 dimensiona ambos rangos a la tarjeta más pequeña; el autor indica que configuraciones de 8 y 10 GiB se rechazan al arrancar.
- Se necesita un pool de host fijado en memoria de 11 GiB (11264 MiB) y el proceso bloquea unos 13,9 GiB de RAM de host.
- La tabla n-gram de 19,1 GiB puede colocarse en disco (`ngram-placement: disk=DIR`); se recomienda NVMe, ya que en un SSD SATA un prompt de ~118K tardó 72 s frente a 16 s.
- No cabe en una única GPU de consumo de 16 o 24 GB; requiere al menos una tarjeta de 32 GB o el par descrito.
- Despliegue exclusivamente mediante Radiance 2.9.0 en Docker sobre ROCm (`stilldeadcode/radiance:2.9.0`), con acceso a `/dev/kfd` y `/dev/dri`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad`.
- Throughput medido: 293,5 tok/s de decodificación y ~5,5K a 6,1K tok/s de prefill en el par de GPUs indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (huihui Qwen4-35B-A3B IQ8R DFlash2) | 35B totales, ~3B activos | 200K máximo, 128K configurado | `.rad` (Radiance) | apache-2.0 | Hugging Face, 0 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | BF16 (safetensors) | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn (Qwen4 stock) | 35B totales, ~3B activos | no disponible | `.rad` (Radiance) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido por la ablación de rechazos en las capas 3 a 31; las salidas pueden ser sensibles, controvertidas o inapropiadas para público general o menores.
- El propio autor desaconseja el uso en producción o en aplicaciones públicas comerciales y recomienda uso experimental y de investigación.
- Riesgo elevado de alucinación y de contenido dañino no mitigado; no hay evaluación de calidad publicada para este archivo.
- La ablación puede degradar capacidades generales del modelo, pero no se ha medido la magnitud de esa degradación.
- El formato `.rad` ata el modelo a Radiance 2.9.0 y a ROCm; no es portable a otros runners sin reconversión.
- El drafter DFlash2 se entrenó sobre Qwen4 stock, no sobre la versión abliterada, lo que explica la caída de velocidad frente al IQ8R stock (~309 frente a 293,5 tok/s).
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, y el archivo `.rad` seguía subiéndose según la model card; conviene verificar el sha256 antes de usarlo.
- La licencia apache-2.0 del empaquetado no exime de las obligaciones legales y éticas del uso de contenido generado sin filtrado.
- No hay información sobre idiomas soportados ni sobre el comportamiento multilingüe del modelo abliterado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kr4ckhe4d/huihui-qwen4-35b-a3b-abliterated-iq8r-dflash2-radiance
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta IQ8R de referencia: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo original de Qwen (referenciado para el tokenizer): https://huggingface.co/Qwen/Qwen4-35B-A3B
