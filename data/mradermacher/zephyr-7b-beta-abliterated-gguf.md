# mradermacher/zephyr-7b-beta-abliterated-GGUF

## Resumen

zephyr-7b-beta-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo richardyoung/zephyr-7b-beta-abliterated, un derivado de Zephyr-7B-beta al que se le ha aplicado una técnica de eliminación de rechazos (refusal removal) conocida como abliteration. El trabajo de cuantización lo firma mradermacher, mientras que la modificación del modelo original corresponde a Richard J. Young. El resultado es un modelo conversacional de 7.241.732.096 parámetros (aproximadamente 7,2 mil millones) que responde sin las negativas típicas de los modelos alineados.

La relevancia de este artefacto es doble: por un lado, ofrece el modelo en múltiples niveles de cuantización (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite ejecutarlo en hardware de consumo; por otro, su naturaleza de "uncensored" lo convierte en una herramienta de investigación para estudiar mecanismos de rechazo, red-teaming y evaluación de seguridad. No es un modelo para producción orientada al usuario final sin salvaguardas adicionales.

El modelo hereda la arquitectura y el entrenamiento de Zephyr-7B-beta (basado en Mistral-7B) y solo modifica el comportamiento de rechazo mediante técnicas de representación. La licencia declarada es MIT, aunque el acceso al modelo base en Hugging Face está condicionado a una solicitud manual con campos de uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B vía Zephyr-7B-beta) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Zephyr-7B-beta original: 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (transformers library_name declarada, pero el repo contiene GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7,2 mil millones de parámetros, descendiente de la familia Mistral-7B a través de Zephyr-7B-beta. La intervención de abliteration consiste en identificar y suprimir la dirección de representación asociada al comportamiento de rechazo en el espacio latente del modelo, de modo que las respuestas que antes se negaban pasan a generarse. Esta técnica se enmarca en el campo de representation engineering y no requiere reentrenamiento completo, sino una modificación quirúrgica de los pesos.

El autor del modelo base (richardyoung) declara que se trata de un modelo de eliminación de rechazos liberado para investigación en seguridad de IA, con acceso condicionado a una solicitud manual. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO específicas para esta variante; dichos datos corresponden al Zephyr-7B-beta original y no se confirman aquí. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y ofrece tanto quants estándar como una variante con imatrix en un repositorio separado (i1-GGUF).

## Capacidades

- Generación de texto conversacional multi-turno en inglés, heredada de Zephyr-7B-beta.
- Respuestas sin rechazo ante solicitudes que un modelo alineado estándar declinaría, por diseño de la abliteration.
- Razonamiento general, código y matemáticas a nivel de un modelo de 7B (sin datos de benchmark específicos en esta ficha).
- Soporte de formato de chat conversacional (pipeline declarado como conversacional).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni modo thinking explícito.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve para estudiar qué tipos de solicitudes activan mecanismos de rechazo en modelos alineados y cómo la abliteration los modifica, comparando respuestas antes y después de la intervención.
- Red-teaming y evaluación de salvaguardas: útil para generar ataques adversariales y probar clasificadores de contenido o filtros de salida en pipelines de moderación.
- Experimentación personal en hardware de consumo: las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB) permiten ejecutarlo en GPU de gama media o incluso en CPU con llama.cpp.
- Docencia y cursos sobre alineamiento: sirve para demostrar de forma práctica qué es la eliminación de rechazos y sus implicaciones éticas.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción o guiones donde el modelo alineado original podría negarse por contenido sensible.
- Pruebas de robustez de aplicaciones: integrar el modelo en un entorno controlado para verificar que las capas de seguridad propias de la aplicación funcionan independientemente del modelo subyacente.
- Benchmarking de cuantizaciones: comparar la degradación de calidad entre Q2_K, Q4_K_M y Q8_0 sobre el mismo modelo base para elegir el equilibrio tamaño/calidad en despliegues locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ~2,8 GB; Q3_K_M ~3,6 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (tamaños de fichero; la VRAM real añade overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo necesarias para f16 o despliegues con mucho contexto concurrente.
- Cabe en GPU de consumo: sí, desde Q2_K en adelante; Q4_K_M es el punto dulce habitual para 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con endpoints; vLLM y TGI requieren convertir a safetensors o usar el repo base.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zephyr-7b-beta-abliterated-GGUF (este) | 7,2B | no disponible | MIT | GGUF, sin rechazos, solo inglés |
| Zephyr-7B-beta (original) | 7,2B | 32.768 (según model card original, no confirmado aquí) | MIT | Alineado con DPO, con rechazos |
| Mistral-7B-Instruct-v0.2 | 7,2B | 32.768 | Apache 2.0 | Alineado, base de muchos derivados |
| Llama-3.1-8B-Instruct | 8,0B | 128.000 | Llama 3.1 Community License | Más reciente, multilingüe, con restricciones de uso |

## Limitaciones y advertencias

- Modelo sin rechazos por diseño: puede generar contenido dañino, ilegal o sensible; no debe desplegarse de cara al público sin filtros propios.
- Sesgos heredados de Zephyr-7B-beta y de los datos de entrenamiento originales; la abliteration no elimina sesgos, solo el comportamiento de rechazo.
- Riesgo elevado de alucinación, típico de modelos de 7B; no apto para tareas de alta precisión sin verificación.
- Solo inglés según la model card; el rendimiento en castellano no está garantizado.
- La licencia MIT se declara en el repo, pero el acceso al modelo base en Hugging Face requiere solicitud manual y aceptación de condiciones de uso (campos gated); conviene revisar los términos del autor original antes de uso comercial.
- La cuantización introduce degradación de calidad, especialmente en Q2_K y Q3_K_S; para producción se recomienda Q4_K_M o superior.
- No se documentan garantías de seguridad, evaluaciones de sesgo ni auditorías; el uso en producción requiere validación propia.
- El campo "pipeline" no está disponible y la librería declarada (transformers) no coincide con el formato real de los pesos (GGUF), lo que puede causar confusión al cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/zephyr-7b-beta-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/richardyoung/zephyr-7b-beta-abliterated
- Quants con imatrix: https://huggingface.co/mradermacher/zephyr-7b-beta-abliterated-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#zephyr-7b-beta-abliterated-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
