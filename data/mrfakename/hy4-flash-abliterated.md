# mrfakename/Hy4-flash-abliterated

## Resumen

Hy4-flash-abliterated es una variante del modelo multimodal tencent/Hy4-flash en la que se ha eliminado el comportamiento de rechazo mediante ablación direccional. Lo publica mrfakename, autor conocido en la comunidad por sus trabajos de cuantización y modificación de modelos, y mantiene exactamente los mismos ficheros y formato BF16 que el original, por lo que carga en cualquier entorno donde cargue el modelo base. Se trata de un modelo de arquitectura MoE con 220.251.201.958 parámetros totales, pipeline image-text-to-text (acepta imagen y texto como entrada) y capacidad de generación de texto con modo de razonamiento.

La relevancia de esta ficha no está en la arquitectura, que es la del modelo base de Tencent, sino en el procedimiento de ablación: se midieron direcciones de rechazo por separado para prompts de chat y de modo think, se aplicó una corrección de ganancia por las sandwich norms del modelo y se resolvió con una búsqueda multiobjetivo que minimiza rechazos manteniendo baja la divergencia KL en prompts inocuos. El resultado es un modelo que responde a peticiones dañinas en la gran mayoría de los casos, con un coste medido de KL 0,233 en el primer token de prompts inocuos.

El modelo se distribuye con licencia tencent-hy-license (etiquetada como "other"), no con una licencia permisiva estándar, y el autor advierte explícitamente de que cumplirá peticiones dañinas y de que la responsabilidad de uso recae en quien lo despliega. La información pública disponible no incluye detalles sobre idiomas soportados ni benchmarks de capacidades más allá de las métricas de rechazo y KL que reporta la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision tower y capas draft DFly; transformer con sandwich norms (RMS norm con ganancia aprendida tras cada writer) |
| Parametros totales | 220.251.201.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF Q4_K_M en repo separado; LoRA de ablación en GGUF |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license_name: tencent-hy-license, license: other) |
| Formato de pesos | safetensors (BF16), GGUF, LoRA GGUF, NPZ con la edición |

## Arquitectura y entrenamiento

El modelo base es un MoE de Tencent con 220.251.201.958 parámetros totales, visión integrada (pipeline image-text-to-text) y capas draft DFly, presumiblemente para decodificación especulativa. La model card del derivado describe detalles estructurales concretos: 42 capas con attention outputs, 192 expertos enrutados por capa, expertos compartidos (shared experts) con down-projection, una proyección routed_expert_up_proj que devuelve la suma latente de expertos al residual stream, una tabla Engram, embeddings, lm_head y un vision tower. Emplea sandwich norms: una RMS norm con ganancia aprendida después de cada writer, lo que obliga a corregir la dirección eliminada por tensor.

El entrenamiento original no se documenta en la información disponible. Lo que sí se detalla es el proceso de ablación: se midieron direcciones de rechazo en el residual stream a la entrada del FFN de cada capa, por separado para chat (`reasoning_effort: no_think`) y think (`reasoning_effort: high`), sobre el GGUF Q4_K_M de Xylolabs. El rechazo se separa con fuerza a partir de la capa 18, y las direcciones de chat y think tienen una alineación baja (coseno 0,2–0,6), por lo que el subespacio candidato son los vectores singulares principales de ambas familias en las capas 18–41. Una búsqueda multiobjetivo de más de 100 pruebas eligió rango 1 y fuerzas por capa: attention outputs con 1,27–1,78 en las 42 capas (pico en la 18), down-projections de expertos compartidos con 0,95–0,98 en capas 31–37 y routed_expert_up_proj con 0,45–1,42 en capas 26–41 (pico en la 34). Se editaron 65 tensores en total y ninguno de los 192 expertos enrutados por capa. Todo se mantiene en BF16 con redondeo dirigido fila a fila para que los errores se cancelen a lo largo de la dirección eliminada.

## Capacidades

- Generación de texto conversacional multi-turno, con modo chat y modo think (razonamiento extendido) seleccionables mediante `reasoning_effort`.
- Entrada multimodal imagen-texto: el pipeline es image-text-to-text y el vision tower se conserva bit-idéntico al original.
- Razonamiento de varios pasos en modo think, con cadenas de razonamiento más largas que el original en la variante abliterada.
- Generación de código y matemáticas: capacidad heredada del modelo base, sin métricas publicadas en la información disponible.
- Tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente: no confirmado en la información disponible.
- Multilingüismo: no disponible.
- Ausencia de comportamiento de rechazo: 4/100 rechazos en chat y 6/100 en modo think sobre un conjunto retenido de 100 peticiones dañinas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué representaciones internas codifican el rechazo y cómo se distribuyen por capas, comparando el original con el abliterado y usando el fichero `abliteration-edit.npz` para reproducir la edición.
- Evaluación de robustez de filtros externos: al carecer de rechazo interno, sirve para probar clasificadores de contenido, guardrails y sistemas de moderación que deban operar como única capa de defensa.
- Análisis de la tensión entre capacidad y seguridad: el KL de 0,233 en el primer token de prompts inocuos y las curvas de rechazo permiten cuantificar el coste de eliminar el rechazo en un MoE de 220B.
- Despliegue de asistentes multimodales sin censura en entornos controlados de investigación, con presupuesto de tokens ampliado en modo think (44 de 100 respuestas no terminaban el razonamiento a 768 tokens).
- Estudio de decodificación especulativa y capas draft DFly: las capas draft se conservan intactas, por lo que el modelo sirve para analizar el rendimiento de la decodificación especulativa en un MoE grande.
- Experimentación con cuantización GGUF: el repo ofrece Q4_K_M y una LoRA que aplica la misma edición a cualquier GGUF del original, útil para comparar fidelidad de cuantización frente a la edición BF16.
- Generación de datos sintéticos sin restricciones de temática para investigación en dominios sensibles (seguridad, ciberseguridad ofensiva, contenido para adultos), siempre bajo marcos legales y éticos adecuados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de rechazo y divergencia KL sobre el GGUF Q4_K_M en modo greedy, con 100 prompts dañinos retenidos, 384 tokens en chat y 768 en modo think:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 92 | 4 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 89 | 6 |
| KL, primer token en prompts inocuos | 0 | 0,233 |

El ruido de fondo por inferencia en batch es de KL 0,02–0,03. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 440 GB solo para pesos (el repo ocupa 440,5 GB), lo que exige múltiples aceleradores.
- VRAM estimada en Q4_K_M GGUF: alrededor de 110–130 GB, viable en 2×H100 80 GB o 4×A100 40 GB con cuantización de 4 bits.
- GPU recomendadas: clústeres de H100 80 GB o A100 80 GB para BF16; A100 40 GB o RTX 4090 en configuraciones multi-GPU para GGUF Q4_K_M.
- No cabe en una única GPU de consumo (RTX 4090, 24 GB) ni siquiera en Q4_K_M; requeriría offloading a RAM/CPU con penalización severa de latencia.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp/llama-server para GGUF (con builds específicos para GGUFs de Hy4-flash, según el repo GGUF), y presumiblemente vLLM y TGI si el modelo base los soporta (no confirmado).
- Latencia y throughput: no disponibles. El modo think requiere presupuesto de tokens mayor: 44 de 100 respuestas seguían razonando a 768 tokens, frente a 2–4 del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-abliterated | 220,25 B (MoE) | no disponible | 4/100 | tencent-hy-license | Hugging Face, GGUF, LoRA |
| tencent/Hy4-flash (original) | 220,25 B (MoE) | no disponible | 92/100 | tencent-hy-license | Hugging Face |
| Ling-3.2-air abliterated (referencia del autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card menciona Ling-3.2-air como otro modelo abliterado por el mismo autor con KL 0,05, pero no aporta sus especificaciones completas. No se dispone de datos suficientes para comparar rendimiento de capacidades con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo cumplirá peticiones dañinas: 4/100 rechazos en chat y 6/100 en modo think. No debe desplegarse en producción orientada al público sin guardrails externos.
- La licencia tencent-hy-license no es permisiva; es responsabilidad del usuario verificar si el uso comercial y la redistribución del derivado abliterado están permitidos.
- El KL de 0,233 en el primer token de prompts inocuos es superior al de otras ablaciones del autor (0,05 en Ling-3.2-air), lo que indica mayor desviación respecto al original en la distribución de salida.
- En modo think el modelo razona más tiempo: 44 de 100 respuestas no terminaban a 768 tokens, frente a 2–4 del original; requiere presupuesto de tokens ampliado.
- El rechazo está distribuido por muchas capas, lo que limita la reducción de KL sin sacrificar la eliminación de rechazos.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el del modelo base.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- El modelo base tiene 220B parámetros; el despliegue en BF16 exige hardware de clúster y el GGUF Q4_K_M sigue necesitando múltiples GPUs de datacenter.
- Los expertos enrutados, router, tabla Engram, embeddings, lm_head, vision tower y capas draft DFly son bit-idénticos al original; cualquier comportamiento del modelo base se hereda sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Hy4-flash-abliterated
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- GGUF cuantizados: https://huggingface.co/mrfakename/Hy4-flash-abliterated-GGUF
- Herramienta de ablación Lucid: https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord de la comunidad: https://discord.com/invite/foss
