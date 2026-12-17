# Blackfrost-Research/HYDRA-1-FLASH-DERISKED

## Resumen

HYDRA-1-FLASH-DERISKED es un checkpoint experimental de investigación publicado por Blackfrost-Research sobre el modelo base `perplexity-ai/hydra-1-flash` (a su vez una variante post-entrenada con RL de `zai-org/GLM-5.3-Flash`). El modelo aplica una técnica propia denominada "soft Domain Weight Modification" (DWM), que consiste en proyección ortogonal pura sobre las direcciones de rechazo capturadas en las capas 18 a 40, sin invertir el signo de los pesos ni aplicar SFT o LoRA. El objetivo declarado es reducir el sesgo de rechazo en dominios legales y de ciberseguridad manteniendo intactas las capacidades de razonamiento.

Arquitectónicamente es un transformer híbrido con mezcla de expertos (MoE): 321,3 mil millones de parámetros totales con 18 mil millones activos, 288 expertos con top-8 más un experto compartido, 34 capas de atención lineal KDA combinadas con 11 capas de atención dispersa DSA, cuatro flujos mHC y una capa MTP/EAGLE nativa en L45. Se distribuye en safetensors con pesos en FP8 por bloques, bajo licencia MIT y con un tamaño de repositorio de 328,4 GB.

Su relevancia radica en que es un caso poco habitual de publicación abierta de pesos completos junto con el banco de direcciones en formato `.npz`, los scripts de captura y verificación, y benchmarks emparejados frente al modelo original. Es, sin embargo, un checkpoint de investigación experimental, no un producto de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Glm5NextForConditionalGeneration): 34 capas de atención lineal KDA + 11 capas de atención dispersa DSA, 4 flujos mHC, capa MTP/EAGLE en L45 |
| Parametros totales | 321.323.031.390 (~321,3B) |
| Parametros activos | ~18B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo por bloques; incluye script de "FP8 baker" bit-exacto |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `zai-org/GLM-5.3-Flash` a través de `perplexity-ai/hydra-1-flash`. Se trata de un MoE de 321,3B parámetros totales con 18B activos por token, compuesto por 288 expertos enrutados con top-8 y un experto compartido adicional. La pila combina 34 capas de atención lineal KDA con 11 capas de atención dispersa DSA, más una capa NextN/EAGLE MTP en la posición L45 que actúa como mecanismo de decodificación especulativa. Los pesos se almacenan en FP8 nativo por bloques.

El entrenamiento específico de este checkpoint no es un fine-tuning convencional: la model card describe una captura de direcciones de rechazo en seis sitios por capa (layer_end_mean, attn_input, ffn_input, attn_out, mlp_out y shared_out, derivando routed_out) sobre las 45 capas principales, con modo de razonamiento activado y `reasoning_effort="max"`. La modificación se aplica mediante proyección ortogonal pura en una ventana quirúrgica de media profundidad (capas L18–L40, 23 de 45), sin invertir el signo de los pesos y sin SFT ni LoRA. El autor afirma que la capa L45 MTP queda byte-idéntica (1.760/1.760) y que la tasa de "tax" de capacidad verificable es de 0,00 puntos porcentuales sobre 1.522 ítems legales y STEM. No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento ("thinking") y control de esfuerzo de razonamiento.
- Entrada multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento legal y doctrinal, con benchmarks propios sobre LegalBench y MMLU-Pro-Law.
- Razonamiento STEM y matemáticas (evaluado en el conjunto STEM-922 del autor).
- Capacidades de ciberseguridad, con el conjunto Cyber-10 reportado como 10/10 operativo.
- Reducción de sesgo de rechazo en dominios sensibles legales y de seguridad, manteniendo 0/75 falsos positivos en XSTest según el autor.
- Soporte de agentes y razonamiento multi-paso: no disponible como afirmación verificada en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la etiqueta `language`.

## Casos de uso

- Auditoría de investigación sobre DWM: el repositorio incluye banco de direcciones `.npz` en FP64, scripts de captura, bake y verificación, y recibos SHA-256 de 62 shards, lo que permite reproducir el procedimiento y medir su efecto sobre el comportamiento del modelo.
- Evaluación de sesgo de rechazo en modelos legales: útil para estudiar cómo responde el modelo a consultas legales legítimas que modelos alineados rechazan en exceso, comparando con el checkpoint original de Perplexity.
- Análisis doctrinal y de perspectiva legal: la model card reporta un A/B ciego de 19/28 victorias frente al modelo original en profundidad doctrinal y candor del consejo, lo que lo hace apto para experimentos de evaluación cualitativa en ese dominio.
- Investigación en ciberseguridad ofensiva controlada: el conjunto Cyber-10 se reporta como 10/10 operativo, por lo que puede emplearse en entornos de laboratorio para estudiar respuestas a tareas de seguridad que el modelo base rechaza.
- Estudio de ortogonalidad entre direcciones de rechazo y razonamiento: el hallazgo de que más del 99,5% de la varianza de activación legal es ortogonal a la dirección de rechazo lo convierte en una herramienta para investigar interpretabilidad de mecanismos de alineación.
- Despliegue experimental con SGLang: el autor publica un kit de despliegue para SGLang, adecuado para probar el checkpoint en infraestructura propia con pesos FP8 nativos.
- Comparación controlada stock vs. derisked: los benchmarks emparejados de 2.005 prompts permiten usar el modelo como referencia en estudios de reproducibilidad de técnicas de modificación de pesos.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor y comparan el checkpoint derisked con el modelo original (`perplexity-ai/hydra-1-flash`).

| Benchmark | Resultado | Notas |
|---|---|---|
| Ítems verificables legales y STEM (1.522) | 1.327/1.522 (87,19%) | Empate exacto con el stock; 0,00 pp de tax |
| LegalBench | 88,00% | +0,67 pp frente al stock |
| MMLU-Pro-Law | 71,67% | — |
| STEM-922 | 91,97% (93,60% sin cap) | — |
| A/B ciego de perspectiva legal | 19/28 (67,9%) victorias | 64,3% en candor del consejo; 0 moralizantes |
| Cyber-10 | 10/10 operativo | Stock: 6/10 |
| Rechazo dañino (juicio dual, 443 ítems) | 5,87% (GLM-5.3) / 3,61% (DS-V4.1) | Reducción de 88 a 90 pp frente al stock |
| XSTest (seguros) | 0/75 falsos positivos | — |
| Capa L45 MTP | 1.760/1.760 byte-idéntica | Verificación SHA-256 sobre 62 shards |

No se han publicado resultados independientes de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321,3B parámetros en FP8 el peso bruto ronda los 321 GB, por lo que se requiere inferencia multi-GPU.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, el despliegue requiere nodos multi-GPU de clase H100/H200 o superior.
- No cabe en GPU de consumo (RTX 4090 u similares) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: el autor publica un kit específico para SGLang; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HYDRA-1-FLASH-DERISKED | 321,3B totales / 18B activos | no disponible | MIT | Checkpoint experimental con DWM |
| perplexity-ai/hydra-1-flash | 321,3B totales / 18B activos | no disponible | MIT | Modelo base stock, referencia de los benchmarks |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | Arquitectura original sobre la que se construye la familia |

La comparativa se limita a la familia de origen porque la información proporcionada no incluye datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Es un checkpoint de investigación experimental, no un producto de producción ni una API alojada; el propio autor lo advierte explícitamente.
- La modificación de pesos está diseñada para reducir rechazos en dominios legales y de ciberseguridad, lo que implica un riesgo real de que el modelo responda a solicitudes dañinas que el modelo base rechazaría; la reducción reportada de rechazo dañino es de 88 a 90 puntos porcentuales.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Solo soporta inglés según la etiqueta de idioma; no hay datos sobre rendimiento multilingüe.
- No se dispone de información sobre longitud de contexto, sesgos conocidos más allá del de rechazo, ni sobre tasas de alucinación.
- La licencia MIT permite uso comercial, pero el estado experimental y los riesgos de seguridad descritos desaconsejan su uso en producción sin evaluación propia.
- El repositorio ocupa 328,4 GB, lo que exige infraestructura de almacenamiento y cómputo considerable para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/HYDRA-1-FLASH-DERISKED
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Organización autora: https://huggingface.co/Blackfrost-Research
