# mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated, publicada por el usuario mradermacher. Se trata de un derivado orientado a roleplay (RP) y a conversacion sin censura, obtenido mediante la tecnica de "abliteration", que elimina o atenua los mecanismos de rechazo del modelo base. El repositorio contiene unicamente los pesos cuantizados, no el modelo original ni informacion sobre el proceso de entrenamiento.

El modelo cuenta con 7.463.013.674 parametros totales segun los datos de safetensors, lo que lo situa en la franja de los 7-8 mil millones de parametros. A pesar de la nomenclatura "E4B" del nombre (que en la familia Gemma 3 designa variantes eficientes), el dato real de parametros corresponde a un modelo denso de ese orden. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la licencia.

La relevancia de esta ficha es limitada y practica: sirve para desarrolladores que quieran ejecutar localmente un modelo conversacional afinado para roleplay sin restricciones de contenido, utilizando las cuantizaciones ya preparadas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso, derivado de la familia Gemma) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated. Por el nombre y el tamano (7.463 millones de parametros), cabe inferir que deriva de un modelo de la familia Gemma, pero no hay confirmacion en la informacion proporcionada. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

La unica innovacion tecnica documentada es el proceso de "abliteration" aplicado al modelo base, cuyo objetivo es reducir los comportamientos de rechazo. Esta ficha no puede verificar como se implemento dicho proceso ni que impacto tuvo sobre las capacidades generales del modelo. La model card del repositorio solo incluye metadatos de la herramienta de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y dialogos multi-turno.
- Comportamiento sin censura presumiblemente derivado del proceso de abliteration (no verificado de forma independiente).
- No hay evidencia en la informacion disponible de soporte de tool calling o function calling.
- No hay evidencia de soporte de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso mediante APIs compatibles con el formato de Hugging Face.

## Casos de uso

- Roleplay local sin conexion: el modelo puede ejecutarse en un equipo de sobremesa con llama.cpp u Ollama gracias a sus cuantizaciones Q4_K_M y Q5_K_M, pensadas para GPUs de consumo. Es adecuado para sesiones de rol conversacional donde se busca un tono sin restricciones.
- Prototipado de personajes conversacionales: util para desarrolladores que disenan chatbots de ficcion interactiva y necesitan un modelo que mantenga la coherencia de personaje sin rechazos tematicos.
- Investigacion sobre alineacion y abliteration: sirve como material de estudio para comparar el comportamiento de un modelo base frente a su version ablacionada, evaluando la perdida de capacidades y los sesgos introducidos.
- Generacion de narrativa creativa para adultos: el fine-tuning orientado a RP permite producir dialogos y escenas de ficcion con menos filtros, aunque la calidad y la coherencia a contextos largos no estan documentadas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q3_K_S y Q2_K permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM, util para pruebas rapidas en portatiles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la compresion en la calidad de las respuestas para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el numero de parametros y la cuantizacion):
  - x-f16: en torno a 15 GB.
  - Q8_0: en torno a 8 GB.
  - Q6_K: en torno a 6,5 GB.
  - Q5_K_M / Q5_K_S: en torno a 5,5 GB.
  - Q4_K_M / Q4_K_S: en torno a 4,5-5 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: en torno a 3,5-4 GB.
  - Q2_K: en torno a 2,8-3 GB.
  - IQ4_XS: en torno a 4 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para las cuantizaciones de mayor precision; RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) para Q5-Q8; GPUs con 6-8 GB para Q3-Q4. A100 y H100 son sobredimensionadas para este tamano, salvo para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas para Q4 en adelante; las cuantizaciones Q2 y Q3 caben en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. Dependen en gran medida de la cuantizacion, del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF (este) | 7.463 M | no disponible | GGUF | no disponible | Roleplay sin censura, 12 cuantizaciones |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, 3B activos) | no disponible | GGUF | no disponible | Abliterated, mayor tamano y coste |
| Modelo base master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated | no disponible | no disponible | safetensors (presumiblemente) | no disponible | Version sin cuantizar del que deriva esta ficha |

La comparativa con alternativas de la misma categoria (modelos de roleplay sin censura de 7-8B) no puede completarse con rigor porque no se dispone de datos de rendimiento ni de licencia de este modelo. Se recomienda contrastar con otras cuantizaciones de la misma familia publicadas por mradermacher.

## Limitaciones y advertencias

- Ausencia total de informacion sobre la licencia: no se puede confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, matematicas, codigo) y aumentar la probabilidad de respuestas incoherentes o toxicas.
- Riesgo elevado de alucinacion, comun en modelos de 7-8B afinados para roleplay y sin datos de evaluacion publicados.
- No se documentan sesgos conocidos, pero la ausencia de filtros de seguridad implica que el modelo puede reproducir contenido sesgado, ofensivo o inapropiado.
- Longitud de contexto e idiomas no disponibles: no se puede garantizar un buen rendimiento en castellano ni en conversaciones de muchos turnos.
- Repositorio sin descargas ni validacion de la comunidad (0 descargas, 0 likes en la fecha de consulta), lo que reduce la confianza en la calidad de las cuantizaciones.
- El tag "uncensored" no garantiza un comportamiento seguro: en produccion conviene anadir capas de moderacion externas.
- Las cuantizaciones de baja precision (Q2_K, Q3) pueden introducir perdida notable de calidad en un modelo de este tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
- Ejemplo de otra cuantizacion del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
