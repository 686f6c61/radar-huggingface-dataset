# cookieshake/Qwen4-35B-A3B-KO-Gate-oQ6

## Resumen

Qwen4-35B-A3B-KO-Gate-oQ6 es una conversión cuantizada en formato MLX del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, un ajuste en coreano de la familia Qwen4 con arquitectura MoE (Mixture of Experts). El autor de la conversión es cookieshake, que la ha generado con la herramienta oMLX 0.8.5 aplicando su esquema de cuantización oQ en nivel 6 (precisión mixta, sensibilidad medida contra un proxy uniforme de 4 bits). El resultado es un repositorio de 48 GB que, según los pesos en safetensors, contiene 55.964.637.075 parámetros totales.

El modelo está pensado exclusivamente para inferencia en Apple Silicon mediante la librería oMLX, no en mlx-lm estándar, porque incluye tensores específicos de oMLX (`ngram_embedding.weight_scale`). Su idioma declarado es únicamente el coreano, y la licencia es Apache 2.0. Es relevante ahora como ejemplo temprano de cuantización de precisión mixta orientada a sensibilidad por tensor en el ecosistema MLX, aunque su utilidad práctica está limitada por los requisitos de memoria y por la falta de verificación de generación por parte del autor.

La model card advierte de que la generación no fue verificada: en un Mac de 64 GB, oMLX rechaza cargar el modelo porque la memoria proyectada supera el techo de 52 GB de Metal. El autor indica que está destinado a equipos con 96 GB o más de memoria unificada, y que la variante oQ4 del mismo pipeline sí fue verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`), variante A3B con expertos activos reducidos |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 6 (precisión mixta, sensibilidad medida contra proxy uniforme de 4 bits); solo esta variante oQ6 publicada |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, requiere oMLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del tag `qwen4_moe`, que indica una mezcla de expertos de la familia Qwen4. El nombre "A3B" es coherente con una variante de aproximadamente 3.000 millones de parámetros activos sobre un total de casi 56.000 millones, pero este dato no está confirmado en la documentación proporcionada. El modelo base es un ajuste en coreano (sufijo KO-Gate) de Qwen4, del que no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable no está en el modelo en sí, sino en el proceso de cuantización: oMLX aplica oQ nivel 6 con precisión mixta, midiendo la sensibilidad de cada tensor frente a un proxy uniforme de 4 bits para asignar más bits donde más importa. El resultado incorpora tensores propios de oMLX, como `ngram_embedding.weight_scale`, y un tokenizador `tokenization_qwen4.py` idéntico al del repositorio oficial de Qwen, que exige `trust_remote_code`.

## Capacidades

- Generación de texto en coreano, idioma único declarado en la model card.
- Herencia de las capacidades del modelo base Qwen4-35B-A3B-KO-Gate, no documentadas en esta ficha.
- No hay información sobre tool calling, function calling ni razonamiento multi-paso.
- No hay información sobre capacidades de visión, audio ni modo de razonamiento explícito.
- No hay información sobre capacidades multilingües más allá del coreano.
- La generación no ha sido verificada por el autor en esta variante concreta.

## Casos de uso

- Evaluación de cuantización oQ6 en Apple Silicon: sirve para medir la calidad de la precisión mixta de oMLX frente a la variante oQ4, en equipos con 96 GB o más de memoria unificada.
- Investigación sobre MoE cuantizados en MLX: permite estudiar cómo se comporta un modelo de casi 56.000 millones de parámetros totales con expertos dispersos bajo cuantización de 6 bits.
- Procesamiento de texto en coreano en local: para equipos Mac de gama alta que necesiten inferencia privada sin depender de la nube, siempre que se valide la calidad de salida.
- Reproducción de pipelines de cuantización: como referencia para ingenieros que quieran replicar el flujo de oMLX 0.8.5 con nivel oQ6 y comparar sensibilidades por tensor.
- Pruebas de integración con oMLX: validar la carga de tensores específicos (`ngram_embedding.weight_scale`) y el uso de `trust_remote_code` en entornos de desarrollo.
- Benchmarking de memoria y latencia: estimar el techo de memoria Metal y el rendimiento en Macs de 96 GB o 128 GB antes de desplegar variantes más ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 48 GB de pesos; el autor indica que en un Mac de 64 GB oMLX rechaza la carga por superar el techo de 52 GB de Metal.
- Hardware recomendado: Mac con 96 GB o más de memoria unificada (Apple Silicon); el autor lo destina explícitamente a 96 GB+.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, etc.) ni en Macs de 64 GB según la propia model card.
- Despliegue: exclusivamente mediante oMLX 0.8.5 o superior, con `trust_remote_code` activado; no es compatible con mlx-lm estándar.
- Latencia y throughput: no disponibles; la generación no fue verificada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-oQ6 (este) | 55.964.637.075 | no disponible | Apache 2.0 | MLX/oMLX, 48 GB | oQ6, generación no verificada |
| pbomaster/Qwen4-35B-A3B-KO-Gate | no disponible | no disponible | Apache 2.0 (heredada) | pesos originales | Modelo base en coreano |
| Variante oQ4 del mismo pipeline | no disponible | no disponible | Apache 2.0 | MLX/oMLX | Verificada por el autor, menor tamaño |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Generación no verificada: el autor no pudo cargar el modelo en un Mac de 64 GB, por lo que la calidad de salida no está confirmada.
- Requiere oMLX: no carga en mlx-lm estándar por los tensores específicos de oMLX.
- Requiere `trust_remote_code`: el tokenizador se ejecuta como código remoto, lo que implica un riesgo de seguridad si no se audita.
- Idioma limitado al coreano: no se declaran capacidades multilingües.
- Sin datos de benchmarks, contexto ni parámetros activos confirmados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia del modelo base y del ajuste coreano.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-KO-Gate-oQ6
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Herramienta oMLX: https://github.com/jundot/omlx
