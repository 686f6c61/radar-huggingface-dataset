# mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF es una coleccion de cuantizaciones GGUF estaticas publicada por el usuario mradermacher a partir del modelo SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16. Se trata de un derivado de la familia Qwen (etiquetado como "Qwen4" en el nombre) con una arquitectura MoE de 35B de parametros totales y 3B activos, segun el sufijo "35B-A3B" del propio identificador.

El repositorio ocupa 62,3 GB y los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos. Incluye 12 variantes de cuantizacion en formato GGUF (desde Q2_K hasta Q8_0, mas x-f16 e IQ4_XS), lo que permite desplegar el modelo en un rango amplio de hardware, desde equipos de consumo hasta servidores con GPU.

Su relevancia practica reside en que las cuantizaciones GGUF habilitan la inferencia local con llama.cpp, Ollama y motores compatibles sin necesidad de infraestructura de GPU de datacenter, algo especialmente util para un modelo MoE que en BF16 requeriria alrededor de 112 GB de memoria. No hay informacion publicada sobre licencia, idiomas ni benchmarks en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere transformer MoE de la familia Qwen) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo "A3B" del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF, DPO u otros). El identificador apunta a un modelo de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos, lo que implicaria un coste de inferencia por token comparable al de un modelo denso de 3B mientras la capacidad de representacion corresponde a los 35B. Los metadatos del Hub reportan 56,3B de parametros de pesos, cifra que no coincide con los 35B del nombre; esta discrepancia no se puede resolver con la informacion disponible.

El proceso de cuantizacion si esta documentado: se trata de conversiones estaticas desde el checkpoint BF16 de SharkQuant con quantize_version 2 y convert_type hf, publicadas en 12 variantes que cubren desde 2 bits (Q2_K) hasta 8 bits (Q8_0) y punto flotante de 16 bits (x-f16). No se indica si se aplico imatrix ni tecnicas de calibracion adicionales.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y el pipeline "endpoints_compatible" sugieren uso en dialogos multi-turno.
- Razonamiento y resolucion de tareas generales segun la familia Qwen; no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local en CPU y GPU mediante formatos GGUF con distintas tasas de compresion.

## Casos de uso

- Inferencia local en estaciones de trabajo: las variantes Q4_K_M o Q5_K_M permiten ejecutar el modelo en un unico equipo con GPU de consumo o CPU con suficiente RAM, sin depender de servicios en la nube.
- Despliegue en portatiles y equipos de gama media: con Q2_K o Q3_K_S el peso se reduce de forma significativa respecto al BF16, haciendo viable el modelo en entornos con 24-32 GB de memoria unificada o RAM de sistema.
- Prototipado rapido de asistentes conversacionales: el tag conversacional y el formato GGUF permiten levantar un endpoint de chat con llama.cpp server o Ollama en minutos para evaluar calidad antes de invertir en hardware mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir la degradacion de calidad frente a x-f16 en tareas concretas del usuario.
- Servidores sin GPU dedicada: las cuantizaciones de baja precision (Q2_K, Q3_K) permiten ejecutar un MoE en servidores con CPU y RAM abundante, aprovechando que solo 3B parametros estan activos por token.
- Integracion en pipelines de investigacion: el formato GGUF es compatible con herramientas de evaluacion (llama-perplexity, lm-evaluation-harness adaptado) para estudios reproducibles de cuantizacion en modelos MoE.
- Aplicaciones con requisitos de privacidad: al ejecutarse localmente, los datos de usuario no salen del equipo, util en entornos con restricciones de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (calculada sobre 56,3B parametros de metadatos; el nombre del modelo sugiere 35B, lo que reduciria estas cifras aproximadamente un 38%):
  - x-f16: ~112 GB
  - Q8_0: ~60 GB
  - Q6_K: ~46 GB
  - Q5_K_M: ~39 GB
  - Q4_K_M: ~34 GB
  - IQ4_XS: ~30 GB
  - Q3_K_M: ~27 GB
  - Q2_K: ~20 GB
- GPU recomendadas: para x-f16 o Q8_0 se requiere multi-GPU con A100 80GB o H100 80GB; Q4_K_M o inferiores caben en una RTX 6000 Ada (48 GB) o en dos RTX 4090 (24 GB cada una) con tensor split.
- GPU de consumo: las variantes Q2_K y Q3_K_S son las unicas con probabilidad de caber en una RTX 4090 o RTX 5090 si el modelo resultante se acerca a los 35B parametros del nombre; con 56,3B no caben en 24 GB.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles GGUF. vLLM y TGI no aceptan GGUF directamente y requeririan el checkpoint BF16 original.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el throughput esperado seria alto en relacion al tamano total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF | 35B-A3B segun nombre; 56,3B en metadatos | no disponible | no disponible | GGUF | Hub, 0 descargas, 0 likes |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 | 35B-A3B segun nombre | no disponible | no disponible | safetensors (BF16) | Hub, checkpoint origen |
| Qwen3-30B-A3B | 30B-A3B (MoE) | 32K-128K segun variante | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |
| Qwen3-235B-A22B | 235B-A22B (MoE) | hasta 128K | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |

La comparativa con Qwen3-30B-A3B y Qwen3-235B-A22B se incluye por similitud de familia y patron MoE de 3B activos en el primer caso; no hay datos de rendimiento del modelo Mako para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sin model card tecnica: el README solo contiene metadatos del proceso de cuantizacion; no hay descripcion de arquitectura, datos de entrenamiento ni capacidades verificadas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Antes de produccion hay que consultar la licencia del checkpoint origen SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 y la de la familia Qwen subyacente.
- Discrepancia de parametros: los metadatos del Hub declaran 56,3B parametros mientras el nombre indica 35B-A3B; los requisitos de VRAM reales pueden variar notablemente segun cual sea el dato correcto.
- Riesgo de alucinacion: al ser derivado de un modelo base nunca evaluado publicamente en este repo, no hay evidencia de calidad, seguridad ni tasa de alucinacion.
- Idiomas no declarados: no se puede asumir soporte de castellano u otros idiomas sin pruebas.
- Cero descargas y cero likes: el repositorio no tiene validacion de la comunidad; conviene revisar la integridad de los archivos y comparar con el checkpoint BF16 origen.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma perceptible y no se recomiendan en produccion.
- Formato GGUF: incompatible con vLLM y TGI en su version estandar; requiere llama.cpp, Ollama u otro motor compatible.
- Fecha de creacion 2026-12-24: repositorio extremadamente reciente, sin historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Checkpoint origen BF16: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16
- Perfil del cuantizador: https://huggingface.co/mradermacher
