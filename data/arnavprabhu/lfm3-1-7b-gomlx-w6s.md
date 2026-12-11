# arnavprabhu/LFM3-1.7B-GoMLX-W6S

## Resumen

LFM3-1.7B-GoMLX-W6S es una cuantización de 6 bits por bloques del modelo LiquidAI/LFM3-1.7B, publicada por el desarrollador independiente arnavprabhu para su motor de inferencia GoMLX, orientado a Apple Silicon. El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de Liquid AI, diseñada para despliegue en el borde (edge) con arquitectura de tipo líquido y capacidades conversacionales. Esta versión concreta aplica cuantización simétrica por bloques de enteros (`gomlx_sym_block_int`, GS=128) con una rotación Walsh-Hadamard rápida (FWHT-128) fusionada en registro, como alternativa a FP8 en hardware Apple.

La relevancia de esta ficha radica en que propone un formato de pesos W6S que, según el autor, ocupa menos memoria (1,65 GB frente a 2,04 GB de MXFP8 y 3,46 GB del original en BF16) y ofrece mayor velocidad de prefill y decodificación en un Apple M5 Pro, manteniendo una coincidencia de palabra exacta del 98,1 % respecto al modelo sin comprimir. Es, por tanto, una pieza de infraestructura para quien quiera ejecutar un modelo conversacional pequeño en Macs con memoria unificada, no un modelo nuevo entrenado desde cero.

Conviene subrayar que el repositorio declara 549.202.688 parámetros en safetensors, muy por debajo de los 1,7 B que sugiere el nombre, lo que apunta a que el checkpoint publicado contiene solo una parte de los tensores o una representación empaquetada de 6 bits. Es un dato que el lector debe verificar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo líquido (LFM3), base LiquidAI/LFM3-1.7B; cuantización simétrica por bloques de enteros con FWHT-128 |
| Parametros totales | 549.202.688 (según safetensors del repo); el nombre indica 1,7 B sobre el modelo base |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6S (6 bits simétrico por bloques, GS=128, sin sesgo, sin Ra), con rotación Walsh-Hadamard de 128 puntos y clipping MSE por bloque |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (librería mlx, custom_code, tag gomlx_sym_block_int) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer de la familia Liquid Foundation Models, pensado para despliegue en el borde y uso conversacional. Esta publicación no entrena el modelo: es una cuantización del checkpoint original. La innovación técnica está en el esquema de compresión: cuantización simétrica por bloques de enteros de 6 bits (`gomlx_sym_block_int`) con tamaño de grupo 128, sin sesgo y sin factor Ra, combinada con una rotación Walsh-Hadamard rápida de 128 puntos fusionada en registro (FWHT-128) y clipping MSE por bloque. El autor la presenta como alternativa a FP8 en Apple Silicon, argumentando que el hardware M5 no dispone de instrucción tensorial nativa FP8×FP8 y cae a dequantización BF16 (techo de 30,5 TFLOPS en M5 Pro) mientras sigue pagando ancho de banda de 8 bits en decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que se trata de una cuantización y no de un entrenamiento. El autor menciona que los kernels NAX INT8 se habilitan automáticamente en Apple M6 (gen >= 17) y que los kernels nativos para M5 requieren el Metal Toolchain de Xcode.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base LFM3-1.7B.
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Inferencia local en Apple Silicon con API compatible con OpenAI y Web UI mediante `omlx serve`.
- Carga automática de kernels personalizados de Apple Silicon sin flags adicionales.
- Capacidades de tool calling, agentes o visión: no disponible en la información proporcionada (aunque los tags incluyen `mlx-vlm`, no se detalla su uso).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno en el escritorio del usuario con una huella de 1,65 GB de RAM unificada, dejando memoria libre para otras aplicaciones. Adecuado por su tamaño reducido y su velocidad de decodificación de 129,3 tok/s en M5 Pro.
- Procesamiento de documentos largos en local: con una velocidad de prefill de 8.727 tok/s en prompts de 4K, resulta útil para resumir o extraer información de correos, notas o borradores sin enviar datos a la nube.
- Autocompletado y redacción en editores: la velocidad de decodificación (110-146 tok/s según la variante) supera ampliamente la lectura humana (5-8 tok/s), lo que permite streaming instantáneo en herramientas de escritura.
- Prototipado de aplicaciones con API compatible con OpenAI: `omlx serve` expone un endpoint OpenAI-compatible, de modo que se puede integrar en pipelines existentes sin reescribir clientes.
- Evaluación de cuantizaciones en investigación: sirve como referencia para comparar W6S frente a MXFP8, Q4 y BF16 en términos de coincidencia exacta de palabra, PPL y KL, según las métricas del autor.
- Despliegue en dispositivos con memoria limitada: al ocupar un 52 % menos que el original BF16 (1,65 GB frente a 3,46 GB), encaja en Macs de gama de entrada con memoria unificada ajustada.
- Traducción y atención multilingüe ligera: los 16 idiomas declarados permiten tareas de traducción o clasificación textual en entornos locales.

## Benchmarks y rendimiento

Datos publicados por el autor en un Apple M5 Pro de 64 GB (no verificados de forma independiente):

| Version | Precision vs original | Prefill (tok/s) | Decode (tok/s) | Tamano |
|---|---:|---:|---:|---:|
| Original BF16 | 100,0 % | 7.455 | 74,7 | 3,46 GB |
| MLX MXFP8 | 97,3 % | 6.992 | 112,7 | 2,04 GB |
| GoMLX W6S (este modelo) | 98,1 % | 8.727 | 129,3 | 1,65 GB |
| GoMLX W8S | 99,3 % | 9.570 | 112,1 | 2,01 GB |
| GoMLX Hybrid W6/W4 | 96,0 % | 9.079 | 146,2 | 1,39 GB |
| MLX Q4 | 94,0 % | 7.409 | 161,3 | 1,35 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas de eficiencia y fidelidad de cuantización, no de calidad de tarea.

## Requisitos de hardware

- RAM unificada: 1,65 GB para los pesos en W6S (frente a 2,04 GB en MXFP8 y 3,46 GB en BF16).
- GPU: Apple Silicon M1 a M6; los kernels Metal 4 NAX se habilitan automáticamente en M5 y M6; los kernels nativos para M5 requieren el Metal Toolchain de Xcode.
- Cabe en cualquier Mac con memoria unificada suficiente para el sistema operativo y la aplicación; el autor lo prueba en un M5 Pro de 64 GB, pero el tamaño permite configuraciones mucho menores.
- Despliegue: motor GoMLX (obligatorio, carga kernels personalizados), servidor `omlx serve` con API compatible con OpenAI y Web UI. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en M5 Pro: prefill de 8.727 tok/s con prompt de 4K y decodificación de 129,3 tok/s. No hay datos de latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision vs BF16 | Tamano | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| GoMLX W6S (este) | 549 M declarados (1,7 B nominal) | no disponible | 98,1 % | 1,65 GB | lfm1.0 | Hugging Face |
| GoMLX W8S | 1,7 B nominal | no disponible | 99,3 % | 2,01 GB | lfm1.0 | Hugging Face |
| GoMLX Hybrid W6/W4 | 1,7 B nominal | no disponible | 96,0 % | 1,39 GB | lfm1.0 | Hugging Face |
| MLX MXFP8 | 1,7 B nominal | no disponible | 97,3 % | 2,04 GB | lfm1.0 | Hugging Face |
| MLX Q4 | 1,7 B nominal | no disponible | 94,0 % | 1,35 GB | lfm1.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de información sobre alternativas de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del motor GoMLX: no funciona con MLX estándar, llama.cpp, Ollama ni vLLM sin conversión adicional.
- Plataforma restringida a Apple Silicon; no hay soporte para GPU NVIDIA, AMD ni CPU x86.
- El recuento de parámetros en safetensors (549 M) no coincide con el nombre (1,7 B); verificar la integridad del checkpoint antes de usarlo.
- Las métricas de rendimiento y precisión las publica el autor y no han sido verificadas de forma independiente.
- Licencia lfm1.0: revisar las restricciones de uso comercial antes de desplegar en producción.
- Riesgo de alucinación inherente a un modelo de 1,7 B; no apto para tareas que exijan alta precisión factual sin verificación.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas.
- La cuantización W6S introduce una pérdida de fidelidad del 1,9 % en coincidencia exacta de palabra frente al original, que puede acumularse en generaciones largas.
- El soporte de tool calling, agentes y visión no está confirmado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Fork oMLX: https://github.com/jundot/omlx
- Variante W8S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S
- Variante Hybrid W6/W4: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4
- Licencia: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S/blob/main/LICENSE
