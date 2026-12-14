# mradermacher/Riemann-RUA-27B-GGUF

## Resumen

Riemann-RUA-27B-GGUF es la version cuantizada en formato GGUF del modelo Riemann-RUA-27B, publicada por el usuario mradermacher. Se trata de un modelo conversacional de aproximadamente 26.900 millones de parametros (26.895.998.464 segun los metadatos del Hub), derivado del repositorio original de bolwang. La ficha corresponde exclusivamente a los archivos cuantizados estaticos generados con herramientas tipo llama.cpp, no al modelo base.

El modelo esta orientado a tareas conversacionales, segun la etiqueta `conversational` del Hub, y se distribuye en multiples niveles de cuantizacion (desde Q2_K hasta F16) para facilitar su despliegue en hardware con distintos presupuestos de memoria. El tamano total del repositorio es de 17,2 GB, lo que refleja la suma de todas las variantes cuantizadas publicadas.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~27B en GPUs de consumo o en servidores con VRAM limitada mediante cuantizacion, sin necesidad de infraestructura de gran escala. No obstante, la ausencia de model card detallada, licencia explicita e idiomas declarados limita la evaluacion completa del modelo a partir de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun nomenclatura habitual de la serie) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el repo base original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF unicamente indica que se trata de "static quants" del modelo `bolwang/Riemann-RUA-27B`, es decir, conversiones estaticas a GGUF realizadas con un pipeline de cuantizacion (se observan metadatos como `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`).

Los metadatos del Hub confirman un total de parametros de 26.895.998.464, coherente con un modelo denso de ~27B. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia gestionada.
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local en estacion de trabajo: al publicarse en GGUF con variantes desde Q2_K hasta F16, el modelo puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, permitiendo prototipado offline sin depender de APIs externas.
- Servicio conversacional autoalojado: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar un chatbot interno sobre vLLM o TGI (si el backend soporta GGUF) para atencion a usuarios con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que facilita estudios de trade-off entre calidad y memoria para un modelo de ~27B en distintos entornos.
- Integracion en pipelines de inferencia con presupuesto de VRAM reducido: las variantes Q3_K_S o Q2_K permiten cargar el modelo en GPUs de 12-16 GB, habilitando pruebas de concepto en hardware modesto.
- Generacion de texto en entornos air-gapped: al ser pesos estaticos GGUF, pueden copiarse a redes aisladas y ejecutarse sin conexion.
- Base para fine-tuning o destilacion posterior: aunque el formato GGUF no es ideal para entrenamiento, el modelo base original (`bolwang/Riemann-RUA-27B`) puede servir como punto de partida para adaptaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - F16: ~54 GB (no cabe en GPU de consumo).
  - Q8_0: ~28-30 GB.
  - Q6_K: ~22-24 GB.
  - Q5_K_M / Q5_K_S: ~19-21 GB.
  - Q4_K_M / Q4_K_S / IQ4_XS: ~15-17 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: ~12-14 GB.
  - Q2_K: ~9-11 GB.
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M y superiores; RTX 3090 (24 GB) para Q4_K_M y Q5_K_S; GPUs de 16 GB (RTX 4080, A4000) para Q4_K_S o Q3_K_L; GPUs de 12 GB (RTX 3060 12 GB) para Q3_K_S o Q2_K.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 y menores; F16 y Q8_0 requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI solo si soportan GGUF en la version en uso (no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, un modelo denso de ~27B en GGUF suele compararse con familias como Gemma 2 27B, Mistral Small 24B o Qwen2.5 32B, pero no hay informacion en esta ficha que permita afirmar equivalencia de capacidades, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Riemann-RUA-27B-GGUF | ~26,9B | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, sesgos, idiomas ni evaluaciones.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; debe consultarse el repositorio base `bolwang/Riemann-RUA-27B` antes de desplegar en produccion.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas no es posible estimar la fiabilidad factual.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del presumible ingles.
- Longitud de contexto desconocida: limita el diseno de aplicaciones que requieran ventanas largas.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda validar con tareas representativas antes de usar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- El modelo es una conversion de terceros (mradermacher) sobre el modelo de bolwang; posibles incidencias deben reportarse al autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Riemann-RUA-27B-GGUF
- Modelo base original: https://huggingface.co/bolwang/Riemann-RUA-27B
- Perfil del cuantizador: https://huggingface.co/mradermacher
