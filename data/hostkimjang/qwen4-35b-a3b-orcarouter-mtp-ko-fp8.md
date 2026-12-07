# hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8

## Resumen

Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8 es una cuantización y fusión comunitaria del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta variante, publicada por el usuario hostkimjang, parte del checkpoint abliterated de OrcaRouter, incorpora un adaptador LoRA coreano de rango 24 fusionado en `lm_head` y exporta los expertos enrutados a FP8 con bloques de 128 × 128, manteniendo el resto de componentes en BF16. El resultado es un modelo multimodal imagen-texto orientado a generación de texto en coreano e inglés.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con una huella de memoria reducida sin degradar significativamente la calidad: según la auditoría del autor, la cuantización FP8 conserva un SQNR de 31,55 dB y una similitud coseno de 0,99965 frente al maestro BF16. Incluye además los 31 tensores MTP (multi-token prediction), los 333 tensores de visión y una corrección del parser de tool calling (HF #7) que preserva líneas `</parameter>` embebidas dentro de argumentos.

Es relevante ahora porque combina tres tendencias: cuantización FP8 de bloques para MoE, ajuste multilingüe específico para coreano y eliminación de restricciones de alineación (abliteration). El repo ocupa 81,5 GB y declara 56.823.261.843 parámetros totales en safetensors, aunque el nombre comercial del modelo base indica 35B totales y 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear_attn y full_attn alternadas), visión y MTP |
| Parametros totales | 56.823.261.843 (safetensors); el nombre del base indica 35B-A3B |
| Parametros activos | 3B (según denominación del modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con bloques 128 × 128 (expertos enrutados); BF16 en capas densas, Engram/PLE, lm_head, visión y MTP |
| Idiomas soportados | coreano (ko), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alternan atención lineal (`linear_attn`) y atención completa (`full_attn`): las capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39 son de atención completa, y el resto lineales. Cada capa contiene 256 expertos enrutados, de los que se muestrean 32 por capa en la auditoría. Incorpora además un módulo de predicción multi-token (MTP) con 31 tensores, un bloque de visión con 333 tensores BF16 y componentes Engram/PLE.

El entrenamiento original del base no está documentado en la información disponible. Esta variante no reentrena el modelo: aplica una cadena de fusiones. Primero toma el backbone abliterated de OrcaRouter (revisión `4ef6fe6`), del que importa los 31 tensores MTP (28 coinciden por SHA-256 con el checkpoint oficial Qwen, revisión `849378c8`). Después fusiona el adaptador LoRA coreano de LPFchan (rango 24, revisión `1807ec86`) en `lm_head.weight` a escala 1.0. Finalmente cuantiza los expertos enrutados a FP8 E4M3FN con activaciones dinámicas y bloques de 128 × 128, dejando el resto en BF16. La auditoría verifica 4.026.531.840 pesos por formato cuantizado y confirma 157 tensores no cuantizados bit a bit idénticos al maestro BF16.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con soporte multilingüe adicional.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`, 333 tensores de visión).
- Tool calling y function calling, con parser corregido que preserva `</parameter>` embebidos en argumentos.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Modo sin censura (abliterated): el backbone de OrcaRouter elimina los rechazos de alineación.
- Razonamiento multi-paso y uso en agentes, heredado del base Qwen4.
- Capacidad de cuantización a NVFP4 (W4A16) como exportación alternativa, con SQNR de 20,48 dB.

## Casos de uso

- Asistente conversacional en coreano: el ajuste LoRA en `lm_head` corrige la salida coreana, lo que lo hace adecuado para atención al cliente y chatbots en ese idioma con calidad superior al base sin ajustar.
- Procesamiento de documentos con imágenes: al ser `image-text-to-text`, puede extraer texto de capturas, formularios o diagramas y responder preguntas sobre ellos en coreano o inglés.
- Pipelines de agentes con tool calling: el parser corregido (HF #7) permite pasar argumentos que contengan etiquetas de cierre sin romper la llamada, útil en orquestadores que generan código o XML dentro de los parámetros.
- Generación de código y automatización de CI/CD: el soporte de function calling permite integrarlo en flujos que invocan herramientas externas y APIs.
- Investigación sobre alineación y abliteration: al estar sin censura, sirve para estudiar comportamientos del modelo sin rechazos, con fines de evaluación de seguridad.
- Despliegue en producción con vLLM: la cuantización FP8 reduce la VRAM de los expertos y el MTP acelera la decodificación, lo que abarata el serving de un MoE grande.
- Traducción y localización coreano-inglés: el ajuste multilingüe y la corrección de `lm_head` mejoran la fidelidad en ambos sentidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo publica la auditoría de espacio de pesos de la cuantización:

| Formato | SQNR (dB) | Similitud coseno | Error L2 relativo |
|---|---:|---:|---:|
| Block-128 FP8 | 31,550 | 0,999650 | 0,026455 |
| W4A16 NVFP4 | 20,479 | 0,995522 | 0,094636 |

La auditoría cubre 4.026.531.840 pesos por formato (32 de 256 expertos por capa, 40 capas, seed `20261206`) y confirma 157 tensores no cuantizados bit a bit idénticos al maestro BF16 (1.825.494.640 elementos, diferencia máxima absoluta cero). El autor anuncia tablas de benchmark en vivo sobre A100-80GB para un commit posterior, no incluidas aún.

## Requisitos de hardware

- VRAM estimada: el repo pesa 81,5 GB en safetensors; en FP8 los expertos ocupan aproximadamente la mitad que en BF16, pero las capas densas, visión, MTP y `lm_head` permanecen en BF16, por lo que la huella total ronda los 40-50 GB en inferencia.
- GPU recomendadas: A100-80GB y H100 para despliegue completo sin offload; el autor menciona benchmarks sobre A100-80GB.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB sin offload a CPU o cuantización adicional; sería necesario dividir el modelo entre VRAM y RAM o usar formatos más agresivos.
- Despliegue: vLLM es el runtime objetivo (tag `vllm`); llama.cpp y Ollama no están confirmados para esta arquitectura MoE con visión y MTP.
- Latencia y throughput: no disponibles; el MTP debería mejorar la decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Referencia oficial, con alineación y sin ajuste coreano |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B / 3B | no disponible | Apache 2.0 | safetensors BF16 | Backbone sin censura, sin FP8 ni fix coreano |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B / 3B | no disponible | Apache 2.0 | LoRA | Solo adaptador, no modelo completo |
| Esta variante | 56,8B en safetensors / 3B activos | no disponible | Apache 2.0 | safetensors FP8 | Fusión de los tres anteriores con auditoría de pesos |

## Limitaciones y advertencias

- El modelo está abliterated: no aplica rechazos de alineación, lo que lo hace inadecuado para aplicaciones que requieran filtrado de contenido sin capas adicionales de moderación.
- Riesgo de alucinación inherente al base Qwen4; la cuantización FP8 introduce un error L2 relativo del 2,6 % en los expertos, que puede amplificar ligeramente desviaciones.
- El ajuste coreano solo se aplica a `lm_head`; el resto de capas no fue reentrenado para coreano, por lo que la calidad en ese idioma puede ser desigual fuera de la capa de salida.
- No hay benchmarks de tareas publicados: no se puede verificar la degradación real frente al base BF16 más allá de la auditoría de pesos.
- La longitud de contexto no está documentada en la información disponible.
- El repo tiene 0 descargas y 0 likes, y fue creado el 2026-12-07: es un artefacto reciente y sin validación comunitaria.
- El número de parámetros en safetensors (56,8B) no coincide con el nombre comercial (35B-A3B); conviene verificar la configuración antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los checkpoints intermedios deben respetar sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Adaptador LoRA coreano: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
