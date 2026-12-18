# Chizuruscom/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una recopilacion de cuantizaciones GGUF derivadas de Qwen/Qwen3.8-27B a las que se ha aplicado la tecnica de abliteration, un metodo que elimina la direccion de rechazo en los pesos del modelo para reducir sus negativas a responder peticiones. El repositorio lo mantiene el usuario Chizuruscom y recoge variantes procedentes de distintos proyectos de cuantizacion (unsloth, ISTA-DASLab, prism-ml, ConwayResearch, ukisai), aplicando la ablacion sobre subconjuntos de capas.

El modelo es multimodal (pipeline image-text-to-text), con arquitectura de atencion hibrida y soporte declarado de contexto de hasta 1.048.576 tokens mediante escalado RoPE tipo YaRN sobre una ventana original de 262.144. El repositorio incluye tambien una variante ternaria de 2 bits (Ternary-Bonsai-2) que requiere un fork especifico de llama.cpp, lo que lo orienta a despliegue en dispositivos con recursos limitados.

La relevancia practica del repositorio reside en la combinacion de cuantizaciones de bajo bit, soporte multimodal y eliminacion de rechazos, todo bajo licencia Apache 2.0. No obstante, el proyecto se presenta explicitamente como una prueba de concepto, con advertencias sobre degradacion de calidad y sobre la necesidad de aplicar parches manuales en algunas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hybrid-attention), derivada de Qwen3.8-27B; incluye modulos MTP y vision |
| Parametros totales | 27B (segun el nombre del modelo; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens con RoPE scaling YaRN (escala 4, contexto original 262.144) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q2_K_L a Q6_K_L, UD (unsloth dynamic), UD-IQ1_S, GSQ-RCO, ternaria 2-bit (PTQ1 convertida parcialmente a Q2_K/Q3_K) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien disponible en transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer multimodal con atencion hibrida y modulos MTP (multi-token prediction) y vision. Sobre ese base, el repositorio aplica abliteration: se identifican y neutralizan las direcciones de los pesos responsables de los rechazos, siguiendo el enfoque de remove-refusals-with-transformers. En las variantes mas recientes la ablacion se restringe a las capas 17-52 o 22-52 (indice base 0), dejando las primeras capas sin modificar para conservar mejor el rendimiento original; los modulos MTP y vision no se tocan.

Las cuantizaciones de bajo bit (Q2_K a Q6_K) convierten los pesos objetivo de la ablacion (token_embd, output, ffn_down, ssm_out, attn_output) a Q8_0 para mejorar la calidad de respuesta, de ahi el sufijo `_L`; en Q8_0_L esos mismos pesos se guardan en BF16. La variante ternaria proviene de prism-ml/Ternary-Bonsai-2-27B-gguf y necesita los kernels de atencion hibrida ternaria del fork PrismML-Eng/llama.cpp, por lo que no funciona con llama.cpp estandar. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens con YaRN).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector multimodal `mmproj`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B.
- Eliminacion de rechazos (uncensored) mediante abliteration, con menor tasa de negativas a peticiones.
- Soporte de cuantizaciones extremas (ternaria 2-bit) para ejecucion en dispositivo.
- Compatibilidad con llama-server y endpoints compatibles con la API de OpenAI.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como cambia el comportamiento de rechazo tras la ablacion, comparando variantes con distintas capas abliteradas (17-52 frente a 22-52) y midiendo el impacto en calidad.
- Procesamiento de documentos largos con imagen: gracias al contexto de hasta 1M tokens y al soporte multimodal, puede analizar informes extensos con figuras o capturas en una sola pasada.
- Despliegue en dispositivo con recursos limitados: las variantes ternarias de 2 bits y las cuantizaciones IQ1_S/UD permiten ejecutar un modelo de 27B en hardware con poca VRAM, usando el fork de llama.cpp adecuado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q2_K_L a Q6_K_L y BF16 del mismo modelo, lo que facilita medir la degradacion por cuantizacion en tareas concretas.
- Generacion de codigo sin filtros en entornos de desarrollo internos: util para prototipado donde las negativas del modelo base resultan molestas, siempre con revision humana.
- Asistencia conversacional con imagenes en local: mediante llama-server y `--mmproj`, se puede montar un servicio multimodal en infraestructura propia con dos RTX 6000 Pro en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- BF16 con contexto de 1M: la propia model card indica 2x RTX 6000 Pro como configuracion de referencia para llama-server con `-ngl 99`, `-fa on`, `-c 1048576` y cache K/V en BF16.
- VRAM estimada: no disponible de forma oficial; el tamano del repo (865,3 GB) incluye todas las variantes y no permite inferir la VRAM de una cuantizacion concreta.
- Cuantizaciones de bajo bit (Q2_K_L, IQ1_S, ternaria 2-bit): pensadas para hardware consumer y on-device; no se especifican GPUs concretas.
- Opciones de despliegue: llama.cpp / llama-server (estandar para la mayoria de variantes); fork PrismML-Eng/llama.cpp obligatorio para la serie ternaria; tambien compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | Hasta 1M (YaRN) | Si | Apache 2.0 | Abliterated, multiples cuantizaciones GGUF |
| Qwen/Qwen3.8-27B | 27B | 262.144 original (ampliable) | Si | Apache 2.0 | Modelo base sin abliteration |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | Hasta 1M | Si | Apache 2.0 | Repositorio original del que deriva este |
| unsloth/Qwen3.8-27B-GGUF | 27B | 262.144 | Si | Apache 2.0 | Cuantizaciones dinamicas UD sin abliteration |

## Limitaciones y advertencias

- La abliteration es una prueba de concepto y puede degradar el rendimiento del modelo base, especialmente en tareas que dependen de la alineacion original.
- Las variantes con ablacion parcial (capas 17-52 o 22-52) pueden mostrar un aviso de advertencia en las respuestas, segun indica la model card.
- La cuantizacion no es estandar: Q2_K_L puede ocupar mas que Q3_K o Q4_K, y los tamanos tras conversion pueden diferir del GGUF original.
- La serie ternaria no funciona con llama.cpp estandar; requiere el fork PrismML-Eng/llama.cpp.
- Algunas variantes (patch-unsloth) requieren aplicar un parche manualmente antes de usar.
- El modelo no tiene filtros de seguridad; el uso en produccion exige controles externos de contenido.
- No hay datos sobre idiomas soportados ni sobre sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso real.
- El recuento de parametros no esta verificado y el tamano del repo no debe usarse para inferir VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chizuruscom/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio huihui-ai original: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Variante ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Metodo de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
