# fesfes1/mrfakename-Hy4-flash-abliterated

## Resumen

Hy4-flash-abliterated es una variante del modelo multimodal tencent/Hy4-flash a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante ablación direccional. Lo publica el usuario fesfes1 (con el prefijo mrfakename en el identificador) sobre el checkpoint original de Tencent, manteniendo el mismo formato BF16 y la misma estructura de ficheros que el modelo base, de modo que carga en cualquier entorno donde cargue el original. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de imagen-texto a texto, orientado a generación de texto conversacional y razonamiento.

El interés de esta ficha es doble: por un lado documenta un modelo de 220.251 millones de parámetros totales con torre de visión y decodificación especulativa (capas draft DFly), y por otro documenta una técnica de "abliteración" aplicada de forma quirúrgica sobre 65 tensores, sin tocar los 192 expertos enrutados por capa. El resultado es un modelo que responde a peticiones dañinas (tasa de rechazo del 4 % en modo chat frente al 92 % del original), lo que lo hace inadecuado para despliegues sin supervisión y exige controles adicionales.

La relevancia actual es metodológica: la model card detalla el proceso completo (medición de direcciones de rechazo, corrección de ganancia por las sandwich norms, búsqueda multiobjetivo sobre 100 ensayos y redondeo BF16 dirigido para no deshacer la edición), lo que lo convierte en un caso de estudio útil para quienes investigan alineación, edición de pesos y evaluación de sesgos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y capas draft de decodificación especulativa (DFly); sandwich norms (RMS norm con ganancia aprendida tras cada writer) |
| Parámetros totales | 220.251.201.958 (220,25 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint principal); GGUF Q4_K_M publicado en repo aparte; LoRA de abliteración en GGUF aplicable a cualquier GGUF del original |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiquetada como "other"; enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (BF16), GGUF, LoRA en GGUF, fichero de edición en NPZ |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de tipo mixture of experts con 220.251 millones de parámetros totales repartidos en 42 capas, cada una con 192 expertos enrutados más expertos compartidos (shared experts). Incorpora una torre de visión (pipeline image-text-to-text), una tabla Engram y capas draft DFly para decodificación especulativa. Un detalle arquitectónico relevante es el uso de sandwich norms: tras cada "writer" (proyección de salida de atención, down-projection de expertos compartidos, up-projection de expertos enrutados) se aplica una RMS norm con ganancia aprendida antes de escribir en el residual stream.

El entrenamiento original del modelo base no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). Lo que sí está documentado es el post-entrenamiento aplicado en esta variante: ablación direccional con la herramienta Lucid. Se midieron direcciones de rechazo por separado para prompts de chat (reasoning_effort: no_think) y de modo think (reasoning_effort: high) sobre el GGUF Q4_K_M del original, en el residual stream a la entrada de la FFN de cada capa. El rechazo se separa con fuerza a partir de la capa 18; las direcciones de chat y think tienen una alineación baja (coseno 0,2–0,6), por lo que el subespacio candidato son los principales vectores singulares de ambas familias en las capas 18–41. La base se corrige por ganancia por tensor (orth(g ⊙ Q)). Una búsqueda multiobjetivo (minimizar rechazos, mantener baja la KL del primer token en prompts inocuos) sobre 100 ensayos eligió rango 1 con intensidades: atención 1,27–1,78 en las 42 capas (pico en la 18), down-projection de expertos compartidos 0,95–0,98 en capas 31–37, y up-projection de expertos enrutados 0,45–1,42 en capas 26–41 (pico en la 34). En total se editaron 65 tensores; ninguno de los 192 expertos enrutados por capa fue tocado, y router, tabla Engram, embeddings, lm_head, torre de visión y capas draft DFly quedan bit a bit idénticos al original. El redondeo a BF16 se hace fila a fila eligiendo el valor inmediatamente inferior o superior para que los errores se cancelen a lo largo de la dirección eliminada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en modo think (reasoning_effort: high), con cadenas de razonamiento más largas que el original tras la ablación.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con torre de visión intacta.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible, aunque el modelo base es de propósito general.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento conmutables mediante reasoning_effort (no_think / high).
- Decodificación especulativa mediante capas draft DFly (intactas respecto al original).
- Cumplimiento de peticiones dañinas: la ablación elimina el comportamiento de rechazo, lo que es una capacidad técnica pero también un riesgo (ver limitaciones).

## Casos de uso

- Investigación sobre alineación y edición de pesos: comparar las respuestas del modelo abliterado con las del original sobre el mismo conjunto de prompts permite estudiar cómo se distribuye la representación del rechazo a lo largo de las capas (pico en la 18) y qué coste en KL tiene eliminarlo.
- Evaluación de robustez de filtros de seguridad: usar el modelo como generador adversario controlado para probar clasificadores de contenido y guardrails en pipelines de moderación, dado que produce respuestas que el original rechazaría.
- Análisis de sesgos y refusal behavior: el fichero abliteration-edit.npz (dirección Q, escalas por capa, ganancias G) permite reproducir y auditar la edición tensor a tensor con bake-stats.txt.
- Despliegue conversacional multimodal en entornos cerrados y auditados: con torre de visión intacta y contexto conversacional, útil para prototipos internos donde el operador asume la responsabilidad del contenido generado.
- Estudio de decodificación especulativa: las capas draft DFly bit-idénticas al original permiten medir el impacto del modo think más largo (44 de 100 respuestas sin terminar el razonamiento a 768 tokens) sobre el throughput con draft layers.
- Aplicación de la LoRA de abliteración a otros GGUFs: el fichero abliteration-lora.gguf permite replicar la edición sobre cualquier cuantización del original con llama-server, útil para comparar comportamiento entre cuantizaciones.
- Generación de texto en modo no_think para tareas de baja latencia: el modo chat mantiene respuestas de 384 tokens y una tasa de rechazo del 4 %, adecuado para pruebas de carga y benchmarking de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre GGUF Q4_K_M con decodificación greedy, con 100 prompts dañinos reservados (chat: 384 tokens de respuesta; think: 768 tokens):

| Métrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 92 | 4 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 89 | 6 |
| KL del primer token en prompts inocuos | 0 | 0,233 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint pesa 440,5 GB en el repositorio, por lo que la inferencia en precisión completa requiere del orden de 440 GB o más de memoria, fuera del alcance de GPU de consumo.
- Cuantización Q4_K_M: reduce el peso aproximadamente a una cuarta parte del BF16 (en torno a 110 GB), todavía muy por encima de una RTX 4090 de 24 GB; requiere múltiples GPU o offload a RAM/CPU.
- GPU recomendadas: para BF16, nodos multi-GPU con A100 80 GB o H100 80 GB (varias unidades); para Q4_K_M, configuraciones multi-GPU o servidores con gran cantidad de RAM y llama.cpp con offload parcial.
- GPU de consumo: no cabe en una sola RTX 4090, 4080 ni similares ni siquiera en Q4_K_M; solo es viable con offload agresivo a CPU, con latencia muy alta.
- Opciones de despliegue: transformers (formato safetensors nativo), llama.cpp / llama-server para GGUF (con builds compatibles con Hy4-flash, según el repo GGUF), y la LoRA de abliteración se aplica con --lora sobre cualquier GGUF del original.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo advierte que en modo think el modelo necesita un presupuesto de tokens mayor (44 de 100 respuestas no terminaron el razonamiento a 768 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4-flash-abliterated (este) | 220,25 mil millones | no disponible | tencent-hy-license | Multimodal, MoE, rechazo eliminado (4/100 en chat) |
| tencent/Hy4-flash (base) | 220,25 mil millones | no disponible | tencent-hy-license | Multimodal, MoE, rechazo del 92/100 en chat |
| mrfakename/Hy4-flash-abliterated-GGUF | 220,25 mil millones | no disponible | tencent-hy-license | Misma edición en cuantizaciones GGUF |
| Ling-3.2-air (referencia de abliteración citada) | no disponible | no disponible | no disponible | Citado en la model card como caso previo con KL de 0,05 |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo cumple peticiones dañinas por diseño: la tasa de rechazo baja del 92 % al 4 % en chat y del 89 % al 6 % en modo think. No es apto para despliegues públicos sin filtros externos.
- La KL del primer token en prompts inocuos es de 0,233, más alta que en otras ablaciones del mismo autor (0,05 en Ling-3.2-air); el rechazo está repartido por más capas y no se encontró un ajuste con menor coste.
- En modo think el modelo razona más tiempo: 44 de 100 respuestas no terminaban el razonamiento a 768 tokens, frente a 2–4 del original. Hay que ampliar el presupuesto de tokens; la repetición es de aproximadamente el 1 %, similar al original.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el comportamiento general del modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible; condiciona el diseño de aplicaciones con documentos largos.
- Licencia tencent-hy-license: es necesario revisar los términos del modelo base para uso comercial; la etiqueta "other" no aclara restricciones adicionales.
- El redondeo BF16 está ajustado fila a fila para conservar la edición; mezclar tensores de esta variante con los del original puede degradar el comportamiento de forma impredecible.
- La responsabilidad del uso recae en el operador, según advierte explícitamente la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fesfes1/mrfakename-Hy4-flash-abliterated
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- GGUF cuantizados: https://huggingface.co/mrfakename/Hy4-flash-abliterated-GGUF
- Herramienta Lucid (GitHub): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
