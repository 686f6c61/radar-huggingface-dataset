# Gen4536/G4-LuneLight-v1.1-31B-exl3

## Resumen

G4-LuneLight-v1.1-31B-exl3 es una colección de cuantizaciones EXL3 del modelo de rol conversacional (roleplay) zerofata/G4-LuneLight-v1.1-31B, un fine-tuning sobre la familia Gemma 4 de 31B parámetros. El autor de las cuantizaciones es Gen4536, que publica cuatro artefactos en formato EXL3 (ExLlamaV3) con recetas de calibración específicas para datos de roleplay, pensadas para cubrir el hueco de VRAM que el autor original del modelo deja sin cubrir en tarjetas de 12 y 16 GB.

El problema que resuelve es doble. Por un lado, el modelo base solo se distribuye en el ecosistema GGUF a partir de IQ3_M (14,4 GB), lo que deja a las GPU de 12 GB con cuantizaciones de terceros de 2 bits de calidad incierta. Por otro, el autor de estas cuantizaciones aporta una evaluación formal de la degradación de calidad (divergencia KL sobre texto de rol) que compara sus ficheros con los GGUF de zerofata y mradermacher y con el único EXL3 alternativo de la versión 1.1.

La relevancia es práctica: es una de las pocas publicaciones que documenta empíricamente el efecto de la calibración específica de dominio en cuantizaciones de 2 bits, mostrando que una receta de calibración de roleplay reduce a la mitad la KL sobre texto de rol sin degradar el texto general. El modelo es de uso exclusivamente en texto (generación), con pesos en formato EXL3 y licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles de atención y capas no disponibles en la información proporcionada) |
| Parametros totales | 31B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 36K con caché de 4 bits (2.00 bpw); 16K con caché de 4 bits (2.15 bpw); 32K con caché de 8 bits o 64K con caché de 4 bits (3.00 bpw); no especificada para 5.00 bpw |
| Tipos de cuantizacion | EXL3 a 2.00 bpw, 2.15 bpw, 3.00 bpw y 5.00 bpw, todos con H6 y autocalibración (SC) sobre datos de roleplay |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), pesos en GPU de 8,40 GB / 8,95 GB / 12,06 GB / 19,38 GB según bpw |

## Arquitectura y entrenamiento

El modelo base es un fine-tuning de rol de la familia Gemma 4 con 31B parámetros, según la información proporcionada. No se detallan en la documentación disponible la composición del dataset de fine-tuning, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El modelo base incorpora una torre de visión, ya que el EXL3 alternativo de jcursed la cuantiza a 6 bits, lo que sugiere que el modelo original es multimodal; las cuantizaciones de este repositorio no especifican el tratamiento de la torre de visión.

La innovación técnica documentada está en el proceso de cuantización, no en la arquitectura. Los cuatro artefactos usan una receta de roleplay personalizada y un conjunto de calibración específico de rol. El autor reporta una comparación controlada a 2,15 bpw: la misma receta construida con la mezcla de calibración por defecto de ExLlamaV3 y con el conjunto de calibración de roleplay. La calibración de rol redujo la KL sobre texto de rol a la mitad (factor 0,485; IC 95 % 0,442–0,528; inferior en las 16 conversaciones evaluadas) y no produjo diferencia significativa sobre texto general (factor 1,038; IC 95 % 0,988–1,103). Todos los ficheros publicados emplean esa calibración.

## Capacidades

- Generación de texto conversacional orientada a roleplay, con presets de SillyTavern proporcionados por el autor del modelo base (variantes Think y NoThink).
- Modo de razonamiento con etiquetas think, según los presets Gemma 4 - Think y Gemma 4 - NoThink referenciados en la model card.
- Capacidad multimodal potencial heredada del modelo base (torre de visión presente en el original), aunque no se documenta su comportamiento tras la cuantización EXL3.
- Soporte de conversaciones multi-turno con contexto largo: hasta 64K tokens con caché de 4 bits en la cuantización de 3,00 bpw.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del modo think.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Roleplay conversacional en GPU de 12 GB: la cuantización de 2,15 bpw (8,95 GB en GPU) permite ejecutar el modelo con 16K de contexto en caché de 4 bits en tarjetas como la RTX 3060 de 12 GB, un escenario que el modelo base no cubre con sus GGUF oficiales.
- Roleplay con contexto muy largo en 12 GB: la variante de 2,00 bpw (8,40 GB) sacrifica algo de fidelidad al original pero habilita 36K de contexto en caché de 4 bits, útil para sesiones de rol con trasfondo extenso o memoria de personaje.
- Despliegue en GPU de 16 GB: la cuantización de 3,00 bpw (12,06 GB) ofrece 32K de contexto en caché de 8 bits o 64K en caché de 4 bits, adecuada para RTX 4060 Ti 16 GB, RTX 4070 Ti Super o A4000.
- Servicio de rol de alta fidelidad en 24 GB o más: la variante de 5,00 bpw (19,38 GB) preserva más del modelo original y encaja en RTX 3090, RTX 4090 o A5000, para usuarios que priorizan calidad sobre velocidad.
- Investigación sobre cuantización: el repositorio incluye datos de KL sobre texto de rol y texto general que permiten estudiar el impacto de la calibración de dominio en cuantizaciones agresivas, un caso de uso metodológico poco cubierto en la literatura de modelos de rol.
- Integración en frontends de rol: los presets de SillyTavern del autor del modelo base funcionan con estas cuantizaciones, lo que permite montar un stack completo (ExLlamaV3 + SillyTavern) sin ajustes adicionales.
- Evaluación comparativa de formatos: sirve como referencia para comparar EXL3 frente a GGUF en el mismo rango de pesos en GPU (por ejemplo, 3,00 bpw EXL3 con 12,06 GB frente a IQ3_XXS con 12,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL frente al modelo original, específicas de la cuantización:

| Comparación | KL en texto de rol | KL en texto general |
|---|---|---|
| 2,15 bpw con calibración de rol frente a calibración por defecto | 0,485× (IC 95 % 0,442–0,528; mejor en 16/16 conversaciones) | 1,038× (IC 95 % 0,988–1,103; sin diferencia significativa) |
| 3,00 bpw propio frente a IQ4_XS de zerofata | 0,0331 frente a 0,0340 (prácticamente empatados, con 4,7 GB menos en GPU) | no disponible |

Los datos de la tabla proceden de las pruebas del autor de las cuantizaciones; no se dispone de resultados de benchmarks de capacidad del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en GPU, según el autor): 8,40 GB (2,00 bpw), 8,95 GB (2,15 bpw), 12,06 GB (3,00 bpw) y 19,38 GB (5,00 bpw). Hay que sumar la memoria de la caché KV según el contexto y el bits por valor de la caché.
- GPU de 12 GB: RTX 3060 12 GB, RTX 4070, RTX 5070; recomendadas las variantes de 2,00 y 2,15 bpw.
- GPU de 16 GB: RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, A4000; recomendada la variante de 3,00 bpw.
- GPU de 24 GB o más: RTX 3090, RTX 4090, A5000, A6000; recomendada la variante de 5,00 bpw.
- Cabe en GPU de consumo: sí, en todas las tarjetas de 12 GB o más con las variantes correspondientes.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato EXL3); no compatible con llama.cpp, Ollama ni TGI, que requieren GGUF u otros formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Pesos en GPU | Contexto | Calibración | Licencia |
|---|---|---|---|---|---|
| EXL3 2,00 bpw (este repo) | EXL3 | 8,40 GB | 36K (caché 4 bits) | Rol (SC) | Apache-2.0 |
| EXL3 2,15 bpw (este repo) | EXL3 | 8,95 GB | 16K (caché 4 bits) | Rol (SC) | Apache-2.0 |
| EXL3 3,00 bpw (este repo) | EXL3 | 12,06 GB | 32K (caché 8 bits) / 64K (caché 4 bits) | Rol (SC) | Apache-2.0 |
| EXL3 5,00 bpw (este repo) | EXL3 | 19,38 GB | no disponible | Rol (SC) | Apache-2.0 |
| i1-IQ2_XS (mradermacher) | GGUF | 9,5 GB | no disponible | no disponible | Apache-2.0 (heredada) |
| i1-IQ2_S (mradermacher) | GGUF | 10,1 GB | no disponible | no disponible | Apache-2.0 (heredada) |
| i1-IQ3_XXS (mradermacher) | GGUF | 12,1 GB | no disponible | no disponible | Apache-2.0 (heredada) |
| IQ3_M (zerofata) | GGUF | 14,4 GB | no disponible | no disponible | Apache-2.0 |
| EXL3 3,0 bpw (jcursed) | EXL3 | 12,06 GB | no disponible | Por defecto, torre de visión a 6 bits | Apache-2.0 (heredada) |
| Q4_K_M, IQ4_XS, Q5_K_M, Q8_0 (zerofata) | GGUF | 18,7 / 16,7 / 21,8 / 32,6 GB | no disponible | no disponible | Apache-2.0 |

En calidad de rol, el 3,00 bpw de este repositorio empata con IQ4_XS (KL 0,0331 frente a 0,0340) ocupando 4,7 GB menos en GPU. El autor no publica comparaciones de capacidad (benchmarks estándar) frente a otros modelos de 31B, por lo que la comparativa se limita al eje de cuantización y formato.

## Limitaciones y advertencias

- Modelo orientado a roleplay y contenido NSFW (etiqueta not-for-all-audiences); no es adecuado como asistente general sin evaluar su comportamiento fuera del dominio.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad factual en la información disponible.
- Las cuantizaciones de 2,00 y 2,15 bpw son agresivas; el autor documenta la degradación en KL, pero no la calidad percibida en conversaciones largas más allá de las 16 evaluadas.
- Idiomas soportados no documentados; el comportamiento multilingüe del modelo base no se ha verificado en estas cuantizaciones.
- Solo funciona con ExLlamaV3; no hay artefactos GGUF en este repositorio, lo que limita su uso a ecosistemas con esa librería.
- La licencia Apache-2.0 permite uso comercial, pero el carácter NSFW del fine-tuning y los sesgos heredados del modelo base deben evaluarse antes de cualquier despliegue en producción.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria amplia.
- El tratamiento de la torre de visión tras la cuantización EXL3 no se documenta; no se debe asumir capacidad multimodal funcional.
- Las fechas de creación y actualización del repositorio (diciembre de 2026) deben tratarse con cautela si se comparan con el estado actual del ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gen4536/G4-LuneLight-v1.1-31B-exl3
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Preset SillyTavern Gemma 4 - Think: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B/raw/main/Gemma4-Think.json
- Preset SillyTavern Gemma 4 - NoThink: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B/raw/main/Gemma4-NoThink.json
- Cuantizaciones GGUF de mradermacher: no disponible (no se incluye URL en la información proporcionada)
- EXL3 3,0 bpw de jcursed: no disponible (no se incluye URL en la información proporcionada)
