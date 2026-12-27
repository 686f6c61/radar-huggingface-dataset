# Maxens404/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen
Huihui-Qwen3.8-27B-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B de Alibaba, distribuida en formato GGUF por el usuario Maxens404 a partir del trabajo original de huihui-ai. La tecnica de abliteration elimina direcciones de activacion asociadas a rechazos de seguridad mediante edicion de pesos, sin reentrenamiento, lo que permite obtener respuestas sin negativas en dominios que el modelo original declina.

El modelo base Qwen3.8-27B es de tipo multimodal image-text-to-text con atencion hibrida y un contexto nativo de 262.144 tokens, extensible hasta 1.048.576 mediante RoPE scaling yarn (factor 4). El repositorio publica numerosas variantes cuantizadas (IQ1_S hasta BF16, pasando por Q2_K_L, Q4_K_L, Q8_0_L y ediciones Ternary), varias de ellas derivadas de fuentes externas como unsloth, ISTA-DASLab, ukisai, ConwayResearch y prism-ml.

Es relevante porque combina tres propiedades poco habituales: evaluacion sin filtros restrictivos, cuantizaciones extremas de 2 bits (ternary) orientadas a ejecucion on-device y un contexto de 1M tokens. Ademas, el repositorio incluye un mecanismo de "patching" del modelo base que permite aplicar la abliteration sobre diferentes cuantizaciones sin duplicar almacenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (attention hybrida); capas SSM y MTP presentes segun la model card |
| Parametros totales | 27B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (ampliable a 1.048.576 con yarn, rope-scale 4) |
| Tipos de cuantizacion | IQ1_S, Q2_K_L, Q3_K_L, Q4_K_L, Q5_K_L, Q6_K_L, Q8_0_L, BF16, y variantes ternary 2-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con soporte mmproj separado para vision); libreria declarada transformers |
| Tamano del repo | 865,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida, combinando atencion estandar con componentes SSM (state-space model) segun los tensores referenciados en la model card (`ssm_out`, `attn_output`, `ffn_down`, `token_embd`). Incluye tambien una cabeza MTP (multi-token prediction) y modulos visuales, lo que explica el pipeline image-text-to-text y la necesidad de un archivo `mmproj` separado para el procesamiento de imagenes. La longitud de contexto nativa es de 262.144 tokens, extensible a 1.048.576 mediante RoPE scaling yarn.

La abliteration aplicada por Huihui-ai es una edicion post-entrenamiento que modifica pesos en las capas finales: en las versiones actuales solo se ablacionan las capas 17-52 o 22-52 (indexacion 0-based), dejando intactas las 15 o 22 primeras capas, el modulo MTP y la parte visual, con el objetivo de preservar el rendimiento original. No se ha realizado RLHF ni DPO adicional sobre el modelo abliterated; la variacion proviene exclusivamente de la edicion de pesos. Para las cuantizaciones por debajo de Q8_0 se recomiendan Q8_0 en los tensores objetivo de ablation (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`), lo que da lugar a las variantes `K_L` y `Q8_0_L`. La serie Ternary proviene de prism-ml/Ternary-Bonsai-2-27B-gguf y requiere los kernels de atencion hibrida ternary del fork PrismML-Eng/llama.cpp.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno en contexto muy largo.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el archivo `mmproj` en BF16.
- Respuestas sin mecanismos de rechazo (abliterated, uncensored) sobre practicamente cualquier tematica.
- Ejecucion con contexto de hasta 1.048.576 tokens mediante yarn RoPE scaling.
- Inferencia on-device gracias a cuantizaciones de 2 bits (ternary) y 1 bit (IQ1_S), orientadas a equipos con memoria limitada.
- Aceleracion CUDA y Metal mediante llama.cpp y sus forks.
- Compatible con endpoints de inferencia estandar y despliegue con llama-server.
- Capacidad de parcheo in-situ: los archivos `patch-unsloth` permiten aplicar la abliteration sobre cuantizaciones de terceros sin regenerar el modelo completo.

## Casos de uso
- Atencion al cliente automatizada con contexto muy largo: el modelo puede mantener conversaciones con historiales de hasta 1M tokens, util para agentes que deben recordar interacciones extensas y documentacion adjunta sin truncamiento.
- Analisis de documentos extensos (informes, expedientes, codigo fuente): la ventana de 262.144 tokens nativos permite procesar obras completas en una sola pasada, y la extension yarn hasta 1M cubre casos aun mayores.
- Investigacion en seguridad y red-teaming: al estar abliterated, sirve para estudiar generacion de contenido que modelos filtrados rechazan, probar adversarios y evaluar comportamientos sin que el modelo decline peticiones.
- Asistentes multimodal sobre imagenes: la combinacion de pipeline image-text-to-text y el archivo `mmproj` permite consultas sobre capturas, esquemas tecnicos o documentos escaneados.
- Despliegue en dispositivos de borde (on-device): las cuantizaciones ternary 2-bit e IQ1_S permiten ejecutar un 27B en memoria reducida usando llama.cpp con CUDA o Metal, en portatiles y estaciones de trabajo modestas.
- Evaluacion comparativa de algoritmos de cuantizacion: el repositorio agrupa variantes (unsloth UD, ISTA-DASLab GSQ-RCO, Swift, Saluki, Ternary) que permiten medir fidelidad frente al BF16 en un mismo marco.
- Pipelines de CI/CD con modelos parcheables: el mecanismo patch-unsloth permite aplicar la abliteration sobre cuantizaciones para conservar almacenamiento y reducir pasos de conversion.
- Generacion de codigo y explicaciones tecnicas sin restricciones de Refusal, util para automatizacion en entornos donde el modelo base rechazaria consultas legitimes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma precisa. La model card indica 2x RTX 6000 Pro para BF16 con 1M de contexto (k/v en BF16 y fa activado), pero no publica cifras de VRAM por cuantizacion.
- GPU recomendadas: RTX 6000 Pro (BF16 con contexto extendido), A100/H100 por capacidad de memoria para contextos largos y cuantizaciones altas; RTX 4090 como opcion consumer viable para cuantizaciones Q4_K_L o inferiores.
- Cabe en consumer GPU: si, con las cuantizaciones Q2_K_L, Q4_K_L o inferiores, usando contexto reducido. IQ1_S y ternary 2-bit estan disenadas para entornos con memoria muy limitada; el tamano exacto no se indica.
- Opciones de despliegue: llama.cpp (llama-server), con aceleracion CUDA y Metal; fork PrismML-Eng/llama.cpp obligatorio para la serie Ternary (el llama.cpp estandar no puede cargar esos archivos). Tambien es compatible con transformers segun metadatos.
- Latencia y throughput estimados: no disponibles.
- Notas de despliegue: para 1M de contexto se recomienda `--rope-scaling yarn --rope-scale 4 --yarn-orig-ctx 262144`, `-fa on`, `-c 1048576`, cache k/v en bf16, `-b 4096 -ub 1024 --jinja`. Con -np 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Abliterated | Disponibilidad |
|---|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 262.144 (1M con yarn) | Si | Apache 2.0 | Si | Hugging Face, repo Maxens404 |
| Qwen/Qwen3.8-27B | 27B | 262.144 | Si | Apache 2.0 | No | Hugging Face, original Alibaba |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 262.144 (1M con yarn) | Si | Apache 2.0 | Si | Hugging Face, repo original Huihui-ai |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | no disponible | no disponible | No | Hugging Face |

## Limitaciones y advertencias
- La abliteration es un procedimiento crudo de edicion de pesos que puede degradar el rendimiento en tareas de razonamiento, formato estructurado y coherencia, especialmente en cuantizaciones bajas.
- En versiones recientes solo se ablacionan las capas 17-52 o 22-52, dejando intactas las primeras 15 o 22 capas. Algunas variantes (Swift, Saluki, Ternary, GSQ-RCO, UD-DW) declaran que "puede aparecer un pequeno aviso de disclaimer".
- El modelo es uncensored: no filtra contenido danino, por lo que su uso en produccion exige controles externos y revision legal en funcion del entorno (RGPD, normativa de servicios digitales, terminos de la API de destino).
- La licencia Apache 2.0 del modelo base se mantiene, pero los derivados cuantizados o parcheados de terceros (unsloth, ISTA-DASLab, ukisai, ConwayResearch, prism-ml) pueden tener terminos propios que se deben verificar antes de uso comercial.
- La serie Ternary solo funciona con el fork PrismML-Eng/llama.cpp; el llama.cpp estandar no puede cargarla, lo que limita los entornos de despliegue.
- El repositorio mide 865,3 GB y contiene numerosas variantes; la descarga indiscriminada no es practica. Los archivos `K_L` y `Q8_0_L` no son cuantizaciones estandar y el tamanos puede no ser monotono (Q2_K_L puede ser mayor que Q3_K y Q4_K).
- La informacion sobre idiomas no esta disponible.
- No se han publicado cifras de benchmarks ni de latencia/throughput; no hay evidencia empirica publicada en la model card sobre la calidad tras la ablation.
- El autor no verifica el recuento de parametros ni el origen de algunos archivos derivados; los resultados pueden variar entre variantes de la misma familia.
- Riesgo de alucinacion alto en contextos de 1M tokens con cuantizaciones bajas; el alargamiento mediante yarn introduccion puede producir derivas en las posiciones lejanas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Maxens404/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de Huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Metodo de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki-27B-1.0: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Ternary-Bonsai-2-27B-gguf: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp con kernels ternary: https://github.com/PrismML-Eng/llama.cpp
- Documentacion de parcheado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
