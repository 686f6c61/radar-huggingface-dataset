# mradermacher/Sage-Decision-1.5-27B-GGUF

## Resumen

Sage-Decision-1.5-27B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Sage-Decision-1.5-27B, publicado por el usuario mradermacher a partir del modelo original de internlm. Se trata, por tanto, de un repositorio de conversión y cuantización, no de un modelo entrenado desde cero: el autor toma los pesos en formato Hugging Face del modelo base y genera múltiples variantes GGUF para su uso en motores de inferencia local como llama.cpp u Ollama.

El modelo subyacente tiene 26.895.998.464 parámetros (aproximadamente 27.000 millones), lo que lo sitúa en la categoría de modelos densos de gran tamaño, adecuados para tareas de razonamiento, generación de texto y conversación. El repositorio ocupa 17,2 GB e incluye variantes de cuantización que van desde Q2_K hasta Q8_0 y F16, pasando por Q3, Q4, Q5, Q6 e IQ4_XS.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantización agresiva, aunque la información pública disponible sobre el modelo base es muy limitada: no se especifican arquitectura detallada, contexto, licencia ni idiomas en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (derivado de pesos en formato Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Sage-Decision-1.5-27B en la informacion proporcionada. Los metadatos del repositorio indican que la conversion se realizo desde el formato Hugging Face (`convert_type: hf`) con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que confirma que se trata de una cuantizacion post-entrenamiento (PTQ) de un modelo ya entrenado, no de un reentrenamiento.

El numero de parametros (26,9B) sugiere un modelo denso de gran tamano, pero no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe consultarse en el repositorio del modelo original de internlm.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Razonamiento y toma de decisiones: el nombre "Sage-Decision" sugiere un enfoque hacia tareas de decision, aunque no se detallan capacidades concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Ejecucion local de un modelo de 27B en GPU de consumo: gracias a las cuantizaciones Q4_K_M o Q3_K_M, el modelo puede cargarse en tarjetas con 16-24 GB de VRAM, permitiendo inferencia privada sin depender de la nube.
- Atencion al cliente automatizada: el tag `conversational` sugiere que el modelo puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe verificarse antes de desplegarlo en produccion.
- Prototipado de asistentes de decision: el nombre del modelo indica una orientacion a tareas de decision, por lo que puede emplearse en entornos de evaluacion para generar recomendaciones o clasificaciones textuales.
- Servicio mediante endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en infraestructuras de inferencia que exponen una API compatible con Hugging Face, facilitando la integracion en pipelines existentes.
- Investigacion sobre cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, lo que lo convierte en un buen banco de pruebas para medir el impacto de la cuantizacion en calidad y velocidad en un modelo de 27B.
- Despliegue en entornos con memoria limitada: las variantes Q2_K e IQ4_XS permiten ejecutar el modelo en hardware con menos de 12 GB de VRAM, a costa de una mayor perdida de calidad.
- Generacion de codigo y matematicas: no hay evidencia en la informacion proporcionada de que el modelo tenga capacidades destacadas en estas areas; debe validarse empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del modelo y cuantizacion):
  - F16: aproximadamente 54 GB (2 bytes por parametro para 26,9B).
  - Q8_0: aproximadamente 28-30 GB.
  - Q6_K: aproximadamente 22-24 GB.
  - Q5_K_M: aproximadamente 18-20 GB.
  - Q4_K_M: aproximadamente 15-17 GB.
  - Q3_K_M: aproximadamente 12-14 GB.
  - Q2_K: aproximadamente 9-11 GB.
  - IQ4_XS: aproximadamente 14-16 GB.
- GPU recomendadas: A100 80GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; GPUs de 12-16 GB para Q3_K_M e IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizaciones agresivas, en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en infraestructura de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-27B-GGUF | 26,9B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base internlm/Sage-Decision-1.5-27B | 26,9B | no disponible | no disponible | Hugging Face (safetensors) | Hugging Face (internlm) |
| Alternativas de ~27B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria. Se recomienda consultar el repositorio del modelo base para obtener datos de rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haber informacion sobre el dataset de entrenamiento, no pueden evaluarse sesgos.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo de gran tamano, existe riesgo de alucinacion, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su uso en escenarios multilingues o de contexto largo.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en los metadatos; debe verificarse en el repositorio del modelo base antes de cualquier uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad. Las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad. La fecha de creacion (2026-12-16) y actualizacion (2026-12-16) son recientes y no hay historial de mantenimiento.
- Al ser una cuantizacion de terceros, la calidad final depende de la conversion realizada por mradermacher; se recomienda validar frente al modelo base en tareas representativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Decision-1.5-27B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-27B
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
