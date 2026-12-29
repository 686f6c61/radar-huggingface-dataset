# 1bit-MONSTER/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF

## Resumen
Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF es una conversión a formato GGUF del checkpoint inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, un modelo denso de 2B construido sobre Qwen/Qwen3.5-2B mediante una fusión de dieciséis checkpoints abiertos de la comunidad con ModuleFit. Lo publica 1bit-MONSTER, que convierte los pesos BF16 originales a GGUF y genera dos cuantizaciones optimizadas para inferencia local.

La relevancia reside en la combinación de tamaño reducido y contexto de 262.144 tokens: la arquitectura es híbrida, con capas de atención lineal gated delta-net y capas de atención plena, lo que reduce el coste de decodificación frente a un transformer estándar. El autor mide la calidad de cada cuantización con kl-divergence sobre wikitext-2 y etiqueta explícitamente Q8_0 como la cuantización de referencia adecuada (97,843 ± 0,322 % same top-1 frente a BF16), mientras que Q4_K_M no alcanza el umbral del 95 % (90,098 ± 0,661 %) y se distribuye con advertencia.

El modelo está pensado para despliegue local en equipos con poca memoria gráfica, incluidos sistemas con GPU integrada como el Ryzen AI MAX+ 395 con motor propio de 1bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (Qwen3_5ForConditionalGeneration): 24 capas, atención lineal gated delta-net más atención plena; hidden 2048, 8 cabezas de atención / 2 cabezas KV, 16 cabezas lineal-attention de key/value |
| Parametros totales | 1.942.653.248 (~1,94 B) según metadatos del Hub |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (cuantización de referencia) y Q4_K_M (con advertencia explícita de calidad) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a las licencias upstream de los checkpoints fusionados) |
| Formato de pesos | GGUF; referencia BF16 en safetensors de origen |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen3.5-2B y emplea una arquitectura híbrida que mezcla capas de atención plena con capas de atención lineal basadas en gated delta-net. El checkpoint resultante se obtuvo fusionando dieciséis checkpoints de dominio publicados por la comunidad con la técnica ModuleFit, partiendo del modelo base. Los pesos se distribuyen con vocabulario de 248.320 entradas, 24 capas, dimensión oculta de 2048 y una relación cabeza/KV de 8/2 más 16 cabezas lineales. Se excluyó el tower de visión multimodal en la conversión GGUF, por lo que la versión textual no procesa imágenes. El bloque MTP (multi-token prediction) del modelo base está presente en el archivo GGUF, aunque no se distribuye un archivo MTP separado.

No se documenta en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el checkpoint fusionado. La fusión ModuleFit y las cuantizaciones finales son intervenciones posteriores al entrenamiento base; ninguna añade entrenamiento adicional. La conversión a BF16 y las cuantizaciones Q8_0 y Q4_K_M se realizaron con `convert_hf_to_gguf.py` y `llama-quantize` del fork de llama.cpp fijado en commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`.

## Capacidades
- Generación de texto conversacional en formato chat, heredado de Qwen3.5 con plantilla byte-idéntica a la del modelo base.
- Razonamiento de múltiples pasos y decodificación con modo thinking del modelo base; la comprobación de la ruta Loom se hizo con thinking desactivado.
- Capacidades multilingües implícitas del modelo Qwen3.5 de base, aunque la lista de idiomas no está publicada para este checkpoint.
- Generación de código y matemáticas en función de las capacidades del modelo base y de los dieciséis especialistas fusionados, sin benchmark aportado en la model card.
- Soporte de contexto largo (262.144 tokens) combinado con atención lineal, adecuado para conversaciones extensas o documentos grandes.
- Uso en agentes y reasoning multi-paso, no verificado específicamente en la model card.
- Compatible con endpoints HTTP mediante `llama-server` o el motor de 1bit, y con el pipeline de transformers del Hub.

## Casos de uso
- Asistente conversacional local en portátil o mini-PC con 8 GB de RAM: la cuantización Q8_0 ocupa 1990 MiB y se puede ejecutar con llama.cpp u Ollama en CPU, manteniendo calidad casi BF16.
- Procesamiento de documentos largos (contratos, informes, historiales): ventana de 262.144 tokens permitida por el modelo base, útil para resumen y extracción sin chunking agresivo.
- Despliegue en Strix Halo (Ryzen AI MAX+ 395) con el motor 1bit y su ruta HRX: la model card documenta calidad de 96,13 % same top-1 en una prueba con 24 prompts × 24 tokens, lo que respalda esta integración.
- Chat de dominio sectorial combinado: al fusionar dieciséis dominios, el modelo busca cubrir varios nichos con un único fichero, especialmente cuando no se dispone de datos propios para fine-tuning.
- Integración en pipelines de CI o scripts de automatización con `llama-server -c 4096` o `1bit serve --device hrx`, ideal para entornos con límites de VRAM bajos.
- Prototipado de agentes o herramientas: punto de partida pequeño para validar prompts y evaluaciones antes de migrar a variantes mayores de Qwen3.5.
- Evaluación de cuantizaciones de terceros: el repo sirve como referencia reproducida para comparar métricas same top-1 y verificar umbrales en motores de inferencia propios.

## Benchmarks y rendimiento
| Metrica | Q8_0 | Q4_K_M | Referencia |
|---|---|---|---|
| Tamano (bytes) | 2.076.676.992 | 1.322.980.224 | BF16: 3.897.389.952 |
| Same top-1 vs BF16 (wikitext-2, 8×512 tokens) | 97,843 ± 0,322 % | 90,098 ± 0,661 % | 100 % |
| Peor chunk de 8 | 97,451 % | 90,098 % | — |
| Veredicto | PASS (≥95 %) | FAIL (<95 %) | — |
| Ruta Loom Q4_K_M (24 prompts × 24 tokens, greedy) | — | 96,13 % (522/543) | Referencia 95 % |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni tareas de razonamiento en la información disponible; solo constan las métricas de fidelidad de cuantización frente a BF16.

## Requisitos de hardware
- VRAM para Q8_0: ~2,0 GB de pesos más activaciones y KV cache; en la práctica, unos 3–4 GB para contexto moderado.
- VRAM para Q4_K_M: ~1,3 GB de pesos; encaja en GPUs integradas y en tarjetas de 4 GB.
- Cabe en tarjetas consumer sencillas: RTX 3060 8 GB, RTX 4060, RX 6600 y GPU integradas Radeon del Ryzen AI MAX+ 395.
- Recomendaciones de hardware para producción: A100 o H100 no son necesarias para 2B; cualquier acelerador moderno es suficiente.
- Despliegue mediante `llama-server`, `llama.cpp`, motor 1bit (`1bit serve --device hrx`), Ollama o vLLM (via conversión adicional).
- En la model card se midió con CPU de 4 hilos durante la evaluación de calidad; no se reportan latencias ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF (este) | 1,94 B | 262.144 | Apache-2.0 | GGUF Q8_0 y Q4_K_M; mezcla 16 especialistas con ModuleFit |
| Qwen/Qwen3.5-2B | ~2 B | 262.144 | Apache-2.0 | Modelo base oficial de Alibaba; sin fusión de especialistas, incluye multimodal original |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 1,94 B | 262.144 | Apache-2.0 | Pesos BF16 en safetensors; versión de referencia sin cuantizar |
| Checkpoints Qwen3.5-2B de la comunidad en GGUF | ~2 B | 262.144 | Apache-2.0 (heredada) | Depende del autor; no existe un estándar de calidad común |

El valor diferencial frente al modelo base y a otros GGUF comunitarios es la fusión de dieciséis dominios y las métricas de fidelidad publicadas por el cuantizador.

## Limitaciones y advertencias
- Q4_K_M no cumple el umbral de calidad del autor (90,098 % same top-1 vs BF16); la propia model card lo declara insuficiente para uso donde la fidelidad sea crítica.
- La evaluación de calidad se hizo en CPU, 4 hilos y 2.040 tokens de wikitext-2; puede no reflejar el rendimiento en otros dominios o idiomas.
- La versión GGUF es text-only: el tower de visión del modelo base fue excluido, por lo que no hay capacidades multimodal en este paquete.
- No se publica la lista de idiomas soportados ni información sobre las licencias individuales de los dieciséis checkpoints fusionados; el autor remite a las licencias upstream, que conviene revisar antes de redistribuir.
- Riesgo de alucinación y sesgos propio de un modelo de 2B; con contexto de 262.144 tokens el coste de almacenamiento de KV cache debe planificarse aunque la atención sea lineal.
- El bloque MTP está presente pero no se expone como archivo separado ni hay guía de uso publicada.
- La prueba de "Local Loom route" se refiere a un paquete local no subido al repo; no es reproducible directamente desde el Hub.
- No se aportan benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) que permitan valorar la fusión fuera de wikitext-2.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Modelo base original (BF16): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Repositorio del motor 1bit-MONSTER: https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos y metodología: https://1bit.gg/models.html y https://1bit.gg/bench.html
- Notas semanales del autor: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
