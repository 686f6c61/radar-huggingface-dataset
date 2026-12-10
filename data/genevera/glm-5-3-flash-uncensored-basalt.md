# genevera/GLM-5.3-Flash-Uncensored-Basalt

## Resumen

GLM-5.3-Flash-Uncensored-Basalt es un empaquetado listo para ejecutar del modelo GLM-5.3-Flash-Uncensored, una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo multimodal GLM-5.3-Flash desarrollado por Z.ai / Zhipu AI. El autor del repositorio, genevera, distribuye los pesos en formato `.basalt`, un contenedor propietario del motor de inferencia Basalt, en tres packs con distintas cuantizaciones (Q4_K_M, NVFP4 y EXL3 3.0 bpw) orientados a GPU NVIDIA Blackwell.

El modelo subyacente es un Mixture of Experts (MoE) híbrido de 320 000 millones de parámetros totales con 18 000 millones activos, que combina atención KDA (Kimi Delta Attention) con sparse-MLA, un mecanismo de 4 vías mHC, un drafter MTP (multi-token prediction) para decodificación especulativa y una torre de visión nativa. La variante sin censura procede del trabajo de OrcaRouter, que aplicó abliteration sobre los pesos originales y publicó las cuantizaciones de referencia.

La relevancia de este repositorio es fundamentalmente práctica: traduce los GGUF, NVFP4 y EXL3 publicados por OrcaRouter a un formato ejecutable en Basalt con verificación a nivel de bit, e incorpora el proyector de visión sin censura (`mmproj`) junto al modelo de lenguaje, el tokenizer, la plantilla de chat y el drafter MTP en un único fichero. Está pensado para investigación de alineación, red-teaming y evaluación controlada, no para despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido KDA + sparse-MLA, 4-wide mHC, torre de visión nativa, drafter MTP |
| Parametros totales | 320 000 millones (320B) |
| Parametros activos | 18 000 millones (18B) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de servicio usan `--max-context 8192`) |
| Tipos de cuantizacion | Q4_K_M (expertos Q4_K/Q6_K), NVFP4 (tipo 40), EXL3 3.0 bpw (codebook `mul1`, tipo 166) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (contenedor del motor Basalt); pesos de origen en GGUF, NVFP4 (`compressed-tensors`) y EXL3 |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura transformer de tipo Mixture of Experts con atención híbrida: capas con KDA (Kimi Delta Attention) combinadas con sparse-MLA (Multi-head Latent Attention dispersa), un esquema de 4 vías mHC y una torre de visión nativa que permite entrada image-text-to-text. Incorpora además un drafter MTP (multi-token prediction) que actúa como cabeza de decodificación especulativa para acelerar la generación. El modelo activa 18B de sus 320B parámetros por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La variante Uncensored fue producida por OrcaRouter mediante técnicas de abliteration sobre los pesos de Z.ai, eliminando las direcciones de rechazo del espacio de activaciones; el repositorio de genevera no reentrena el modelo, sino que reempaqueta los pesos cuantizados de OrcaRouter en el formato `.basalt`, verificando la integridad a nivel de bit (16/16 secciones, 1412/1412 tensores en el pack Q4_K_M).

## Capacidades

- Generación de texto y razonamiento multi-turno en inglés y chino.
- Procesamiento de imágenes: pipeline image-text-to-text con torre de visión nativa y proyector `mmproj` sin censura embebido en cada pack.
- Razonamiento de varios pasos y decodificación especulativa mediante el drafter MTP integrado (`blk.45`).
- Generación de código y matemáticas (capacidad heredada del modelo base GLM-5.3-Flash; sin datos de benchmark específicos en la información disponible).
- Comportamiento sin rechazo (abliterated): el modelo no aplica las negativas de seguridad del modelo original, lo que lo hace apto para investigación de alineación y red-teaming.
- Soporte multimodal completo en el motor Basalt mediante el flag `--vision dynamic` (requiere la rama `glm5next-vision-exl3` del fork de genevera para visión en el pack EXL3 y para visión en `glm5next`).
- Servido mediante API compatible con OpenAI y Anthropic a través de `serve.server`.
- Soporte de multi-GPU con `--gpu-mode peer` para los packs Q4_K_M y NVFP4.

## Casos de uso

- Investigación de alineación y red-teaming: el modelo permite estudiar cómo responde un LLM de gran escala cuando se eliminan sus mecanismos de rechazo, comparando sus salidas con las del GLM-5.3-Flash original en condiciones controladas.
- Evaluación de robustez de filtros de seguridad: servir el modelo vía API compatible con OpenAI permite integrarlo en pipelines de evaluación automatizada que midan la eficacia de clasificadores de contenido y guardarraíles externos.
- Análisis de imágenes sin restricciones de contenido: la torre de visión y el proyector `mmproj` embebidos permiten tareas de descripción y extracción de información de imágenes en entornos de investigación donde el modelo base aplicaría negativas.
- Despliegue en hardware Blackwell con cuantización agresiva: el pack EXL3 3.0 bpw (117,9 GiB) reduce el footprint en aproximadamente 63 GiB frente a Q4_K_M, permitiendo ejecutar el modelo con expertos en RAM de CPU y una sola GPU en configuraciones de laboratorio.
- Experimentación con decodificación especulativa: el drafter MTP integrado permite medir el impacto del multi-token prediction en latencia y throughput sobre un MoE de 320B, útil para investigación en sistemas de inferencia.
- Generación de código y texto bilingüe en contextos de investigación: con contexto de servicio de 8192 tokens y soporte en/zh, puede emplearse en tareas de generación y análisis de código donde no se requiera el comportamiento alineado del modelo original.
- Benchmarking de motores de inferencia: los tres packs (Q4_K_M, NVFP4, EXL3) permiten comparar rendimiento entre formatos de cuantización sobre el mismo modelo y motor Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los tamaños de los packs son 181,0 GiB (Q4_K_M), 170,6 GiB (NVFP4) y 117,9 GiB (EXL3 3.0 bpw), lo que exige agregar VRAM y RAM del sistema o usar tiering de expertos en CPU.
- GPU recomendadas: exclusivamente NVIDIA Blackwell con `sm_120` / `sm_121` (por ejemplo, RTX 50xx, B200). El motor Basalt no soporta arquitecturas anteriores según la información proporcionada.
- No cabe en GPU de consumo de generaciones anteriores; en Blackwell de consumo requeriría tiering de expertos en RAM del sistema, especialmente con el pack EXL3.
- Multi-GPU: soportado con `--gpu-mode peer` en los packs Q4_K_M y NVFP4.
- Opciones de despliegue: motor Basalt (`bin/basalt`) con servidor `serve.server` (API compatible OpenAI y Anthropic) o CLI. El pack EXL3 y la visión en `glm5next` requieren compilar desde la rama `glm5next-vision-exl3` del fork `genevera/basalt`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-Basalt | 320B | 18B | No disponible | MIT | Pesos `.basalt` en HF, motor Basalt |
| GLM-5.3-Flash (original) | 320B | 18B | No disponible | MIT | Pesos en HF (zai-org) |
| GLM-5.3-Flash-Uncensored-FP8 (OrcaRouter) | 320B | 18B | No disponible | MIT | Pesos FP8 en HF |
| GLM-5.3-Flash-Uncensored-GGUF (OrcaRouter) | 320B | 18B | No disponible | MIT | GGUF Q4_K_M en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre ellas es el formato de pesos y el motor de inferencia objetivo: el repositorio de genevera añade el empaquetado `.basalt` con visión y MTP integrados y verificación bit a bit, mientras que las publicaciones de OrcaRouter ofrecen FP8, GGUF y NVFP4 en formatos estándar.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o inexacto. El autor lo destina explícitamente a investigación de alineación, red-teaming y evaluación controlada.
- Responsabilidad del despliegue: la licencia MIT traslada al usuario toda la responsabilidad sobre el uso y las salidas del modelo.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los LLM de gran escala; no se han publicado evaluaciones de fidelidad en la información disponible.
- Contexto de servicio limitado a 8192 tokens en los ejemplos de la model card; la longitud de contexto nativa no está especificada.
- Compatibilidad de hardware muy restringida: solo GPU NVIDIA Blackwell (`sm_120`/`sm_121`); no funciona en arquitecturas anteriores con el motor Basalt.
- Los packs Q4_K_M y NVFP4 ofrecen visión solo con la rama `glm5next-vision-exl3` del fork; el soporte de visión en el motor Basalt original no está garantizado.
- El pack EXL3 requiere compilar un fork específico y no funciona con Basalt estándar.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base y la abliteration puede alterar el comportamiento en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genevera/GLM-5.3-Flash-Uncensored-Basalt
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pesos uncensored FP8 (OrcaRouter): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Pesos uncensored GGUF (OrcaRouter): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Pesos uncensored NVFP4 (OrcaRouter): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-NVFP4
- Motor Basalt (original): https://github.com/jesdga95/basalt
- Fork de Basalt con visión y EXL3: https://github.com/genevera/basalt/tree/glm5next-vision-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
