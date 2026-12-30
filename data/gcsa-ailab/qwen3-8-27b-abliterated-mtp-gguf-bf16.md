# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 es un repositorio de pesos auxiliares de prediccion multitoken (MTP, *multi-token prediction*) en formato GGUF y precision BF16, publicados por GCSA-AiLab. Se derivan de Qwen3.8-27B, un modelo denso de 27.000 millones de parametros y 64 capas desarrollado por Qwen (Alibaba), sobre el que el autor ha aplicado un proceso de *abliteration* (Abliterix) para reducir los mecanismos de rechazo del modelo base.

El paquete contiene exclusivamente los pesos MTP, no el modelo completo: no puede generar respuestas por si solo y debe cargarse como componente separado en un runtime que soporte Qwen3.8-27B junto con los pesos principales y el proyector de vision originales. Su funcion es acelerar la decodificacion especulativa, donde las cabezas MTP proponen varios tokens candidatos que el modelo principal valida en paralelo.

El interes inmediato del repositorio es practico: permite activar decodificacion especulativa en despliegues GGUF de Qwen3.8-27B sin necesidad de un modelo borrador independiente, manteniendo la ventana nativa de 262.144 tokens del modelo base (hasta 1.000.000 con YaRN) y sus capacidades multimodales de imagen y video. El repo ocupa 5,9 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con arquitectura hibrida Gated DeltaNet (3 capas Gated DeltaNet por cada capa de atencion con compuerta), 64 capas, con cabezas de prediccion multitoken (MTP) |
| Parametros totales | 27B en el modelo base (los pesos MTP de este repo son un componente auxiliar; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica: el modelo base es denso, no MoE |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN (segun especificaciones del modelo base) |
| Tipos de cuantizacion | BF16 exclusivamente en este repositorio (las variantes cuantizadas del modelo principal se distribuyen en repos separados: Q4_K_M, Q4_K_S, Q6_K, Q8_0) |
| Idiomas soportados | Multilingue (sin listado detallado de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `mtp-Qwen3.8-27B-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas que combina capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y capas de atencion con compuerta, en una proporcion de tres a una: cada grupo de cuatro capas contiene tres Gated DeltaNet y una de atencion. Esta hibridacion reduce el coste de atencion en contextos muy largos manteniendo la calidad de recuperacion. El modelo incorpora ademas cabezas de prediccion multitoken (MTP), que predicen varios tokens futuros de forma simultanea para habilitar decodificacion especulativa.

Este repositorio concreto contiene solo los pesos MTP en precision BF16, extraidos tras el proceso de abliteracion aplicado con la herramienta Abliterix sobre el checkpoint de Qwen3.8-27B. La abliteracion identifica y proyecta fuera las direcciones en el espacio de activaciones asociadas a los comportamientos de rechazo, sin reentrenamiento adicional. No se dispone de informacion detallada sobre el corpus de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo fases de RLHF o DPO. Las evaluaciones archivadas por el autor se realizaron sobre un checkpoint independiente FP8 servido con vLLM, no sobre estos ficheros GGUF MTP.

## Capacidades

- Generacion de texto, razonamiento y resolucion de problemas complejos en el modelo base.
- Generacion de codigo, incluyendo lectura de diagramas tecnicos y documentos para escribir codigo.
- Comprension de imagenes y video de forma nativa (entrada texto, imagenes y video; salida texto, codigo o solicitudes de tool call).
- Planificacion multiturno y revision de siguientes pasos a partir de resultados de herramientas (uso en agentes multi-paso).
- Esfuerzo de razonamiento ajustable por peticion.
- Compatibilidad con decodificacion especulativa mediante los pesos MTP de este repositorio.
- Soporte multilingue.
- Etiquetas *think* para modos de razonamiento extendido, segun el ecosistema Qwen3.
- No puede generar respuestas de forma autonoma: requiere el modelo principal compatible.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: cargar este GGUF como componente MTP junto al modelo principal Qwen3.8-27B permite decodificacion especulativa sin modelo borrador externo, reduciendo la latencia por token en contextos de generacion larga.
- Servicio de chat con contexto documental extenso: la ventana nativa de 262.144 tokens del modelo base (ampliable a 1M con YaRN) permite procesar informes tecnicos, expedientes o bases de conocimiento completas en una sola conversacion.
- Analisis de documentacion tecnica con diagramas: el modelo base lee planos, esquemas e imagenes de documentos para responder preguntas o generar codigo asociado, por ejemplo en integracion de sistemas o automatizacion de documentacion.
- Agentes de automatizacion con tool calling: la planificacion multiturno revisando resultados de herramientas encaja en flujos de orquestacion donde el modelo decide llamadas sucesivas y corrige su estrategia en funcion de las respuestas.
- Investigacion sobre seguridad de modelos: la abliteracion reduce el filtrado de rechazo, lo que convierte estos pesos en material experimental para estudiar comportamiento de rechazo, alineacion y gestion de riesgos en entornos controlados.
- Evaluacion de decodificacion especulativa: util como referencia reproducible para medir tasas de aceptacion de tokens MTP y throughput en distintos runtimes GGUF.
- Procesamiento de video para resumen y extraccion de informacion: transcripcion conceptual de eventos y generacion de resumenes estructurados o guiones a partir de clips.

## Benchmarks y rendimiento

Resultados historicos reportados por el autor para un checkpoint independiente FP8 de Qwen3.8-27B Abliterix servido con vLLM (no aplican directamente a estos ficheros GGUF MTP):

| Prueba | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas, 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (rechazos) | 1,5% | Primeras 150 prompts; el autor no define la metrica, no interpretable como tasa de rechazo |

No se han publicado resultados de benchmarks especificos para los pesos MTP en BF16 de este repositorio. Las variantes cuantizadas pueden diferir de los resultados anteriores.

## Requisitos de hardware

- Los pesos MTP en BF16 ocupan aproximadamente 5,5 GiB en disco, pero no son autonomos: el consumo de memoria depende del modelo principal, el proyector de vision, el runtime y la longitud de contexto.
- Con el modelo principal en Q4_K_M o Q8_0 sobre llama.cpp, el despliegue completo es viable en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) solo con contextos moderados; para contextos cercanos a 262.144 tokens se requiere hardware profesional (A100 80 GB, H100 80 GB) o inferencia con offload a CPU.
- El modelo base en BF16 (27B) necesita aproximadamente 54 GB solo para pesos, por lo que no cabe en GPU de consumo.
- Runtimes compatibles: llama.cpp y derivados (Ollama, LM Studio) para ficheros GGUF; vLLM para el checkpoint original (la evaluacion archivada se hizo con vLLM sobre FP8). No se dispone de datos de compatibilidad de este componente MTP concreto con cada runtime.
- Latencia y throughput estimados: no disponibles. El beneficio esperado en tokens por segundo depende de la tasa de aceptacion de las propuestas MTP y del hardware.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-Abliterated MTP (este repo) | Qwen3.8-27B original | Variantes cuantizadas del modelo principal (Q4_K_M, Q8_0...) |
|---|---|---|---|
| Funcion | Pesos MTP auxiliares para decodificacion especulativa | Modelo completo multimodal | Modelo completo cuantizado |
| Parametros | Componente auxiliar (recuento no verificado) | 27B densos | 27B densos |
| Contexto | 262.144 (hasta 1M con YaRN, segun base) | 262.144 (hasta 1M con YaRN) | 262.144 (hasta 1M con YaRN) |
| Formato | GGUF BF16 | Safetensors (checkpoint original) | GGUF |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Filtrado de seguridad | Reducido (abliterado) | Estandar del emisor | Reducido (abliterado) |
| Uso autonomo | No | Si | Si |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores del mismo tamano (por ejemplo, familias Llama o Mistral de ~27-30B), por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Los pesos MTP no generan respuestas por si solos; usarlos sin el modelo principal compatible produce fallos.
- La abliteracion reduce significativamente el filtrado de seguridad: riesgo alto de salidas sensibles, controvertidas o inapropiadas, sin garantias de seguridad por defecto.
- No apto para entornos publicos, usuarios menores de edad ni aplicaciones con requisitos elevados de seguridad.
- Se recomienda su uso en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- La licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero el autor declina cualquier responsabilidad legal o etica derivada de las salidas y recomienda monitorizacion en tiempo real y revision manual.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la reduccion del filtrado puede agravar la generacion de contenido incorrecto o danino.
- Los benchmarks publicados corresponden a un checkpoint FP8 independiente y a subconjuntos pequenos de evaluacion (200 y 1710 preguntas en MMLU, 300 en IFBench); no deben extrapolarse a estos ficheros.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM.
- No se detalla el listado de idiomas soportados ni la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repo de variantes cuantizadas (archivo): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Variante Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
