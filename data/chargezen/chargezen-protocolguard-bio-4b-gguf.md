# Chargezen/Chargezen-ProtocolGuard-Bio-4B-GGUF

## Resumen

Chargezen-ProtocolGuard-Bio-4B-GGUF es la distribucion en formato GGUF del modelo ProtocolGuard-Bio-4B, un modelo de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B y ajustado por Chargezen para tareas de revision de reproducibilidad de protocolos de laboratorio humedo (wet-lab), comprobacion volumetrica de diluciones y preparacion de auditorias cGMP. El objetivo es ofrecer un asistente de apoyo a la decision para equipos de I+D y control de calidad que necesitan validar procedimientos internos sin exponer SOPs ni registros de lote a servicios externos.

La relevancia tecnica de esta publicacion reside en el pipeline de conversion a GGUF: el checkpoint original procede de pesos fusionados de Apple MLX, y la conversion directa a GGUF corrompe la generacion porque mlx_lm aplica un desplazamiento de +1.0 en los tensores RMSNorm 1D y permuta los ejes de los pesos conv1d. Chargezen documenta la inversion exacta de ambas operaciones (81 tensores RMSNorm y 24 tensores conv1d) antes de ejecutar convert_hf_to_gguf.py y llama-quantize, y verifica la coherencia numerica con llama-simple.

El repositorio incluye dos cuantizaciones verificadas: Q4_K_M (2,55 GB) para portatiles de laboratorio de 8-16 GB y Q8_0 (4,17 GB) para estaciones de control de calidad aisladas de 16 GB o mas. El modelo esta orientado a generacion de texto en ingles y declara compatibilidad con Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3.5-4B (detalles de capas y atencion no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros, sobre el que Chargezen aplica un ajuste especifico para el dominio de protocolos de laboratorio. La informacion disponible no detalla el metodo de ajuste del checkpoint base (no se indica si hubo SFT, RLHF o DPO en la etapa upstream); si se documenta que existe un adaptador LoRA hermano (Chargezen-ProtocolGuard-Bio-4B-LoRA) y una version MLX de 4 bits, lo que sugiere un flujo de ajuste fino con LoRA sobre el modelo base.

El elemento diferencial del entrenamiento y evaluacion es el conjunto AssayProtocolBench-2027, con n = 60 protocolos disjuntos por grupo. La model card reporta que el modelo post-entrenado, combinado con la anotacion [COMPUTED_WETLAB_PROTOCOL_FACTS], alcanza un 98,33 % de exactitud multi-campo frente al 31,67 % de Qwen/Qwen3.5-4B sin adaptar (intervalo de confianza bootstrap del 95 % para el incremento: [+53,33 %, +78,33 %]; prueba exacta de McNemar p = 1,819e-12). No se especifica el volumen de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica destacada es la cadena de exportacion a GGUF: inversion del desplazamiento +1.0 en 81 tensores RMSNorm 1D, reordenacion de los ejes de 24 tensores conv1d, conversion a f16 con convert_hf_to_gguf.py y cuantizacion con llama-quantize. Cada build se valida con llama-simple comprobando retencion de conocimiento general (por ejemplo, "The capital of France is" produce "Paris") y generacion de JSON de dominio antes de publicarse.

## Capacidades

- Generacion de texto conversacional en ingles orientada a documentos tecnicos de laboratorio.
- Revision de reproducibilidad de protocolos wet-lab y comprobacion de diluciones volumetricas.
- Generacion de salidas estructuradas en JSON para auditoria de protocolos (la model card muestra ejemplos con temperatura 0.0).
- Apoyo a la preparacion de auditorias cGMP y respuesta a observaciones FDA 483.
- Modo conversacional con historial multi-turno (etiqueta conversational en el Hub).
- Compatibilidad con endpoints de inferencia estandar y despliegue local sin conexion.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Revision de protocolos de laboratorio humedo: el modelo puede recibir el texto de un SOP o protocolo y devolver un JSON con los campos criticos verificados, gracias al ajuste especifico sobre AssayProtocolBench-2027 y a las capacidades de generacion estructurada documentadas.
- Comprobacion volumetrica de diluciones: en tareas de calculo de ratios y concentraciones, el modelo puede contrastar los valores declarados en el protocolo con los parametros introducidos y marcar discrepancias antes de la ejecucion en banco.
- Preparacion de auditorias cGMP: los equipos de calidad pueden usar el modelo, ejecutado en Ollama en estaciones aisladas, para generar listas de comprobacion previas a inspeccion y resumir hallazgos de documentacion sin enviar datos a la nube.
- Analisis de observaciones FDA 483: el modelo puede estructurar respuestas y planes de accion correctiva a partir de la descripcion de una observacion regulatoria, con temperatura 0.0 para maximizar determinismo.
- Despliegue offline en portatiles de laboratorio: la cuantizacion Q4_K_M (2,55 GB) permite ejecutar el modelo en equipos de 8-16 GB mediante Ollama o llama.cpp, manteniendo los SOPs dentro de la organizacion.
- Estaciones de control de calidad aisladas: la variante Q8_0 (4,17 GB) esta pensada para servidores de QC de 16 GB o mas que necesitan mayor precision en los logits sin acceso externo.
- Integracion en flujos R&D multi-plataforma: al distribuirse como GGUF, el mismo binario funciona en Linux, Windows y macOS (CPU, Metal o CUDA), lo que facilita unificacion de herramientas entre equipos de desarrollo.

## Benchmarks y rendimiento

La unica evaluacion cuantitativa publicada en la informacion disponible es sobre AssayProtocolBench-2027 (n = 60 protocolos disjuntos por grupo), con el modelo emparejado con la anotacion [COMPUTED_WETLAB_PROTOCOL_FACTS]:

| Modelo | Exactitud multi-campo |
|---|---|
| Chargezen-ProtocolGuard-Bio-4B (post-entrenado) | 98,33 % |
| Qwen/Qwen3.5-4B (sin adaptar) | 31,67 % |

Incremento del 66,66 puntos porcentuales; IC bootstrap del 95 %: [+53,33 %, +78,33 %]; prueba exacta de McNemar p = 1,819e-12. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Tampoco se reportan metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para Q4_K_M y 4,5 GB para Q8_0, incluyendo margen para la cache KV; el tamano de contexto no esta publicado, por lo que el consumo real de cache puede variar.
- GPU recomendadas: no se especifica una lista concreta; el autor indica compatibilidad con CPU, Metal y CUDA. La model card menciona ejecucion verificada en Apple M5 Pro y uso en portatiles de laboratorio de 8-16 GB.
- Compatibilidad con GPU de consumo: si, cabe en GPU consumer de 8 GB y superiores con Q4_K_M, y en GPU de 12 GB o mas con Q8_0; tambien es viable en modo CPU.
- Opciones de despliegue: Ollama (ollama run hf.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-GGUF:Q4_K_M) y llama.cpp (llama-cli -hf ... con --temp 0.0 -n 220), segun los comandos documentados. No se mencionan vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Chargezen-ProtocolGuard-Bio-4B-GGUF | 4,2 mil millones | No disponible | 98,33 % en AssayProtocolBench-2027 | Apache-2.0 | GGUF (Q4_K_M, Q8_0) |
| Qwen/Qwen3.5-4B (base) | Aproximadamente 4 mil millones (segun el mapeo a 4.205.751.296 en este fork) | No disponible | 31,67 % en AssayProtocolBench-2027 | No disponible en esta ficha | Safetensors y otras |
| Chargezen-ProtocolGuard-Bio-4B-LoRA | Misma base con adaptador | No disponible | No disponible | Apache-2.0 | LoRA |
| Chargezen-ProtocolGuard-Bio-4B-MLX-4bit | Cuantizado a 4 bits para Apple MLX | No disponible | No disponible | Apache-2.0 | MLX |

El unico benchmark comparable dentro del ecosistema es AssayProtocolBench-2027, donde el modelo post-entrenado supera claramente al base Qwen/Qwen3.5-4B. No hay datos de comparacion con otros modelos de dominio biologico o clinico publicado en la informacion disponible.

## Limitaciones y advertencias

- Aviso explicito del autor: el modelo y su benchmark sirven para revision de reproducibilidad de protocolos, comprobacion de diluciones y preparacion de auditorias cGMP, y no sustituyen la firma de aprobacion de lote por QA/RA bajo 21 CFR Part 211 ni las guias ICH Q2/Q7.
- Idiomas: deklarado solo ingles (en). El uso en castellano u otros idiomas no esta validado y puede degradar la precision.
- Penetraron de alucinaciones en contenido tecnico-regulatorio: al ser un modelo de 4 mil millones de parametros ajustado en un dominio muy concreto (n = 60 protocolos en el benchmark), las generalizaciones fuera del dominio de AssayProtocolBench-2027 no estan demostradas.
- Temperatura 0.0 recomendada de forma implicita en los ejemplos: en modo creativo las salidas estructuradas pueden perder consistencia.
- Longitud de contexto no publicada: no es posible dimensionar tareas de revision de documentos largos sin evaluacion propia.
- Sin soporte declarado de tool calling ni capacidades de vision: no es adecuado para pipelinas de agentes que requieran llamadas a funciones.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen/Qwen3.5-4B (licencia del base no detallada en esta informacion).
- Tamano del repo de 7,2 GB: la descarga requiere espacio en disco equivalente en la estacion de trabajo.
- Datos publicados el 26 de diciembre de 2026 con 0 descargas y 0 likes: el ecosistema de validacion externa es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-GGUF
- Adaptador LoRA hermano: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-LoRA
- Version MLX de 4 bits: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-MLX-4bit
- Modelo ONNX relacionado: https://huggingface.co/Chargezen/Chargezen-AssayDrift-10M-ONNX
- Demostracion en Space (WASM): https://huggingface.co/spaces/Chargezen/WetLab-Assay-Reproducibility-and-FDA483-Auditor
- Articulo de ingenieria (wet-lab protocol reproducibility y FDA 483 en Apple M5 Pro): https://chargezen.com/blog/wet-lab-protocol-reproducibility-fda-483-macbook-mlx
- Workspace privado Chargezen One: https://chargezen.com/one
