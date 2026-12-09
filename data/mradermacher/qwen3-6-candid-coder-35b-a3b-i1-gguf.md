# mradermacher/Qwen3.6-Candid-Coder-35B-A3B-i1-GGUF

## Resumen

Qwen3.6-Candid-Coder-35B-A3B-i1-GGUF es una recopilación de cuantizaciones GGUF (con y sin imatrix) del modelo DarkKitsune/Qwen3.6-Candid-Coder-35B-A3B, publicada por el cuantizador mradermacher. El modelo base es un derivado de la familia Qwen 3.5/3.6 orientado a programación y uso como agente, con etiquetas que indican capacidades de razonamiento, tool-use y una variante "abliterated/uncensored", es decir, con los mecanismos de rechazo atenuados. El nombre "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 35.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque esta cifra de parámetros activos no está confirmada en la información disponible.

El repositorio no contiene pesos en formato safetensors del modelo original, sino únicamente ficheros GGUF cuantizados para su uso con llama.cpp y derivados. El tamaño total del repositorio es de 279,4 GB, repartido entre las distintas variantes de cuantización (desde i1-Q2_K de 13,3 GB hasta i1-Q6_K de 29,3 GB). Es relevante para desarrolladores que quieran ejecutar un modelo de código y razonamiento de gran tamaño en hardware local o en servidores con GPU de gama alta, eligiendo el equilibrio entre calidad y consumo de memoria.

La licencia no está declarada en la información disponible, lo que supone un riesgo a la hora de plantear uso comercial. El modelo solo declara inglés como idioma soportado. La fecha de creación del repositorio (2026-10-28) y la de actualización (2026-12-09) sitúan su publicación en el contexto temporal indicado por los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (según nomenclatura A3B; no confirmado en la información disponible) |
| Parámetros totales | 35.505.251.456 (35,5 B) |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base DarkKitsune/Qwen3.6-Candid-Coder-35B-A3B. Por la nomenclatura "35B-A3B" y las etiquetas asociadas a la familia Qwen 3.5, cabe inferir una arquitectura de mezcla de expertos con activación dispersa, pero no se confirma en los datos proporcionados. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias.

Las etiquetas del repositorio indican que el modelo ha sido sometido a un proceso de "abliteration", una técnica de modificación de pesos orientada a reducir los comportamientos de rechazo del modelo alineado original. También aparecen etiquetas relacionadas con razonamiento, uso de herramientas y programación (agent, coding, code, tool-use, reasoning). No se dispone de información sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en inglés, con etiquetas think asociadas a modos de razonamiento extendido (no confirmado en detalle).
- Generación y asistencia en programación (coding, code), presumiblemente con soporte para múltiples lenguajes de programación.
- Uso de herramientas y function calling (tool-use), adecuado para flujos de agente.
- Razonamiento multi-paso orientado a tareas de agente.
- Variante "uncensored/abliterated": menor tendencia a rechazar peticiones, con las implicaciones éticas y de seguridad que ello conlleva.
- Capacidades multilingües: solo se declara inglés; no hay evidencia de soporte de otros idiomas.
- No se dispone de información sobre visión, audio u otras modalidades.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en editores o CLI para autocompletar y generar código en inglés, ejecutándose con llama.cpp sobre una estación de trabajo con suficiente memoria.
- Agente de automatización de tareas de desarrollo: gracias a las capacidades de tool-use, puede encadenar llamadas a herramientas (ejecución de tests, consulta de repositorios) en pipelines de CI/CD.
- Generación de código en producción con revisión humana: útil para scaffolding, refactorizaciones y generación de tests, con la cautela de que la licencia no está declarada.
- Razonamiento sobre bases de código: con un contexto presumiblemente amplio (no confirmado), podría emplearse para responder preguntas sobre repositorios y documentación técnica.
- Experimentación en investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Despliegue en servidores con GPU de gama alta: las cuantizaciones i1-Q5_K_M o i1-Q6_K permiten servir el modelo con mayor fidelidad en entornos con 24-48 GB de VRAM.
- Prototipado rápido en local: las cuantizaciones pequeñas (i1-IQ3_S, i1-Q4_K_S) permiten probar el modelo en hardware de consumo antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): i1-Q2_K ~13,3 GB; i1-IQ3_S ~15,7 GB; i1-Q4_K_S ~20,5 GB; i1-Q4_K_M ~21,8 GB; i1-Q5_K_M ~25,4 GB; i1-Q6_K ~29,3 GB. Hay que añadir memoria para el contexto KV.
- GPU recomendadas: para las cuantizaciones de mayor calidad, GPU con 24 GB o más (RTX 3090/4090, A6000, L40S); para i1-Q6_K conviene disponer de 32-48 GB (A100 40 GB, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones hasta i1-Q4_K_M aproximadamente; las variantes IQ3 y Q4_K_S son las más holgadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-Candid-Coder-35B-A3B (i1-GGUF) | 35,5 B totales (activos no disponibles) | no disponible | no disponible | GGUF | Variante abliterated/uncensored, orientada a código y agentes |
| Qwen2.5-Coder-32B | 32,5 B | 128 K | Apache 2.0 | safetensors, GGUF | Referencia en código, licencia permisiva |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos) | 128 K | DeepSeek License | safetensors, GGUF | MoE ligero, buenos resultados en código |
| Codestral-22B | 22 B | 32 K | Mistral Non-Production | safetensors, GGUF | Restricciones de uso comercial |

La comparativa con modelos concretos se basa en conocimiento general de la familia; los datos de rendimiento del modelo evaluado no están disponibles, por lo que no se puede establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; es imprescindible contactar con el autor del modelo base antes de usarlo en producción.
- Variante "abliterated/uncensored": reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, peligroso o no alineado con políticas de seguridad.
- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de código y razonamiento factual.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación empírica.
- El repositorio solo contiene GGUF cuantizados; para usar el modelo en precisión completa hay que acudir al repositorio del modelo base.
- El tamaño del repositorio (279,4 GB) y la existencia de múltiples particiones pueden complicar la descarga y el almacenamiento.
- No hay información sobre sesgos específicos del modelo base ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.6-Candid-Coder-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/DarkKitsune/Qwen3.6-Candid-Coder-35B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.6-Candid-Coder-35B-A3B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.6-Candid-Coder-35B-A3B-i1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
