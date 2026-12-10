# mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por mr-andrey-isachenko y cuantizado a GGUF por mradermacher. Se construye sobre una base Qwen4 con 56.376.690.560 parametros totales (segun los safetensors del repositorio) y una designacion "35B-A3B" que indica 35.000 millones de parametros totales y 3.000 millones activos por token, aunque el recuento real de safetensors difiere de esa etiqueta. El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) y "unslop" (depuracion de estilo generico), y esta optimizado para uso agentico, tool calling y codigo.

La relevancia actual del modelo reside en su orientacion a despliegues de agentes con tool use, decodificacion especulativa (MTP) y compatibilidad con vLLM, ademas de su publicacion bajo licencia Apache 2.0, lo que facilita su uso comercial. La version que nos ocupa es una cuantizacion estatica en GGUF (desde Q2_K hasta Q8_0) pensada para inferencia en llama.cpp y entornos de consumer GPU, con soporte multimodal mediante ficheros mmproj.

El modelo soporta tres idiomas declarados (ingles, chino y ruso) y se distribuye con un conjunto de datasets propios para contraste, evaluacion de arena y RLVR sobre SQL. Su naturaleza "abliterated" implica que se han eliminado los mecanismos de rechazo, lo que tiene implicaciones directas en seguridad y moderacion que se detallan en las limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen4; soporte MTP y decodificacion especulativa |
| Parametros totales | 56.376.690.560 (segun safetensors); etiqueta comercial 35B |
| Parametros activos | 3B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del autor. Incorpora soporte para MTP (Multi-Token Prediction) y decodificacion especulativa, funcionalidades que aceleran la generacion al predecir varios tokens por paso. El repositorio incluye ficheros mmproj, lo que indica capacidad multimodal (vision) en la version original, aunque la cuantizacion GGUF separa el proyector multimodal del cuerpo del modelo.

El entrenamiento reportado incluye fases de RLHF/GRPO (el tag "grpo" aparece en los metadatos) y un proceso de "abliteration" para eliminar comportamientos de rechazo, seguido de "unslop" para reducir el estilo generico de salida. Los datasets asociados son Tenet-Contrast-TriAnchor (contraste), Tenet-Unslop-Arena-Bench (evaluacion de arena) y Tenet-Incident-SQL-RLVR (RLVR sobre consultas SQL). No se dispone del numero exacto de tokens de entrenamiento ni de la composicion detallada del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas.
- Generacion de codigo y tareas de programacion (tag "coding").
- Tool calling y function calling (tag "tool-use").
- Uso agentico y razonamiento multi-paso (tag "agentic").
- Capacidades multimodales (vision) mediante el proyector mmproj incluido.
- Soporte de decodificacion especulativa y MTP para acelerar inferencia.
- Multilingue en ingles, chino y ruso.
- Modo "abliterated": ausencia de rechazos por defecto en las respuestas.
- Compatibilidad con vLLM y endpoints compatibles (tag "endpoints_compatible").

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias) y mantener contexto conversacional, apoyado por su naturaleza agentica.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con cuantizaciones Q4_K_M que caben en GPUs de consumo.
- Agentes autonomos multi-paso: su orientacion agentic y su soporte de function calling permiten construir agentes que planifican, ejecutan herramientas y razonan sobre resultados intermedios.
- Asistencia en analisis SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL, util para generar y depurar queries en herramientas de BI.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q2_K a Q4_K_M (25-37 GB) permiten ejecucion en llama.cpp con GPUs de 24-48 GB, adecuado para prototipado y entornos con requisitos de privacidad.
- Procesamiento multimodal de documentos: con el fichero mmproj, el modelo puede recibir imagenes junto a texto para tareas de extraccion o descripcion, util en digitalizacion de documentos.
- Generacion de contenido multilingue (en/zh/ru): adecuado para equipos que operan en esos mercados y necesitan un unico modelo para varias lenguas.
- Evaluacion y benchmarking interno: los datasets de arena y contraste permiten reproducir evaluaciones comparativas dentro de organizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF):
  - Q2_K: ~25,7 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~27,9-31,0 GB.
  - IQ4_XS: ~31,8 GB.
  - Q4_K_S / Q4_K_M: ~35,3-36,7 GB.
  - Q5_K_S / Q5_K_M: ~40,8-41,6 GB.
  - Q6_K: ~51,8 GB.
  - Q8_0: ~60,4 GB.
  - Proyector multimodal: ~0,7 GB (Q8_0) o ~1,0 GB (f16).
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0; A100 40 GB o RTX 6000 Ada para Q4/Q5; RTX 4090 (24 GB) solo para cuantizaciones Q2_K con offload parcial o contextos reducidos.
- Cabe en consumer GPU: si, en RTX 4090/3090 con Q2_K y posible offload a RAM; Q4_K_M requiere 48 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (modelo base en safetensors), TGI (modelo base), endpoints compatibles.
- Latencia y throughput: no disponibles; el uso de MTP y decodificacion especulativa deberia mejorar el throughput respecto a un transformer denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 (este) | 56,4B (etiqueta 35B) | 3B | no disponible | Apache 2.0 | GGUF, safetensors | Abliterated, agentic, multimodal, MTP |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Modelo base sin abliteration ni unslop |
| Modelos MoE de ~30-40B con 3B activos | ~30-40B | ~3B | variable | variable | variable | Categoria similar; datos concretos no disponibles |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que otros modelos bloquearian. No es adecuado para aplicaciones sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error.
- Proceso "unslop" no verificado de forma independiente; el estilo de salida puede diferir del esperado.
- Idiomas limitados a ingles, chino y ruso; el castellano no esta declarado como soportado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.
- La etiqueta "35B" no coincide con el recuento real de safetensors (56,4B); conviene verificar el consumo real de memoria.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos traslada la responsabilidad de moderacion al desplegador.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.
- No hay garantias de soporte ni mantenimiento por parte del autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de arena: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset SQL RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
