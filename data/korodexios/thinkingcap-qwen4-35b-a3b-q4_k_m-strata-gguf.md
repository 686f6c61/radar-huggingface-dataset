# korodexios/ThinkingCap-Qwen4-35B-A3B-Q4_K_M-Strata-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B es un fine-tune del modelo Qwen4-35B-A3B de Qwen, desarrollado por BottleCap AI, orientado a reducir el numero de tokens de razonamiento manteniendo la calidad de respuesta. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text), pensado para tareas conversacionales, razonamiento y generacion de codigo. El repositorio aqui descrito es un reempaquetado no oficial de las cuantizaciones GGUF de BottleCap AI, preparado por el usuario korodexios para que sean compatibles con el motor de inferencia Strata.

El reempaquetado no altera los pesos: cada tensor es identico byte a byte a los ficheros originales de BottleCap AI. El unico cambio es la organizacion de los tensores en dos ficheros en lugar de tres, que es el formato que espera el setup de Strata (el mismo layout que usan los GGUF de Unsloth para Qwen4). Se ofrecen cuatro niveles de cuantizacion (IQ4_XS, Q4_K_M, Q6_K y Q8_0) mas un fichero mmproj compartido para el procesamiento de imagenes.

El modelo base tiene 56.376.690.560 parametros segun los metadatos del Hub, con una ventana de contexto que el setup de Strata configura hasta 1.048.576 tokens. La licencia es Apache 2.0. Es relevante para desarrolladores que quieran ejecutar un MoE de ~56B con vision en hardware consumer (RTX 3090) usando el motor Strata, con velocidades reportadas de 148-216 tok/s en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (metadatos Hub) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens (configurado en el setup de Strata) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (BF16 no disponible para Strata) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por cuantizacion) + mmproj f16 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, segun se desprende del nombre (35B-A3B, donde A3B indica parametros activos por token) y del hecho de que Strata es un motor de inferencia especializado en MoE. Incluye un componente de vision (pipeline image-text-to-text) servido mediante un fichero mmproj separado en f16 de 0,90 GB. El repositorio incluye ademas una tabla n-gram / PLE (`per_layer_token_embd.weight`) aislada en el segundo shard, lo que sugiere el uso de embeddings por capa o mecanismos de prediccion especulativa basados en n-gramas.

El fine-tune de BottleCap AI se centra en reducir los tokens de razonamiento ("thinks with fewer tokens"), aunque no se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El reempaquetado de korodexios no modifica pesos ni realiza reentrenamiento: solo reorganiza los tensores en dos ficheros para compatibilidad con Strata. El setup de Strata genera un fichero `trunk40.gguf` (~23 GB para Q4_K_M) que es una copia de los pesos del shard 1 en el formato interno del motor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" configurable (on/off) y nivel de esfuerzo (`--effort high`).
- Procesamiento de imagenes (image-text-to-text) mediante el fichero mmproj.
- Generacion de codigo (el autor reporta una respuesta de codigo de ~900 tokens como prueba de velocidad).
- Soporte de tool calling / function calling: el motor admite la opcion `undeclared_tool_calls` para gestionar llamadas a herramientas no declaradas.
- Soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction), con un draft layer propio de Strata (~2,7 GB).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con 148 tok/s en Q4_K_M sobre una RTX 3090, el modelo puede generar respuestas de codigo de varios cientos de tokens en pocos segundos, adecuado para autocompletado o explicacion de fragmentos en un IDE.
- Razonamiento con presupuesto de tokens ajustado: el fine-tune de BottleCap reduce los tokens de pensamiento, lo que abarata el coste por consulta en tareas de razonamiento de varios pasos donde la latencia importa.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados combinando el mmproj con el contexto largo.
- Agentes con tool calling: la opcion `undeclared_tool_calls` y el soporte de MTP permiten construir agentes que invocan funciones externas con baja latencia en hardware consumer.
- Procesamiento de contexto muy largo: la ventana configurable de hasta 1.048.576 tokens con KV cache en int8 permite resumir o consultar corpus extensos en una sola pasada.
- Despliegue en estaciones de trabajo con una sola GPU: las cuantizaciones IQ4_XS (20,5 GB de VRAM) y Q4_K_M caben en 24 GB, lo que habilita prototipos de investigacion sin infraestructura de centro de datos.
- Servicio conversacional de bajo coste: Q6_K y Q8_0 pueden ejecutarse parcialmente desde RAM cuando no caben en VRAM, ofreciendo un compromiso entre calidad y requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta velocidades de inferencia medidas en una RTX 3090 con Strata:

| Cuantizacion | Tamano descarga | Velocidad (tok/s) | VRAM | Notas |
|---|---|---|---|---|
| IQ4_XS | 32 GB | 167 | 20,5 GB | MTP off |
| Q4_K_M | 35 GB | 148 (216 con MTP) | no disponible | MTP on |
| Q6_K | 51 GB | 123 | no cabe en 24 GB | Parte de expertos desde RAM |
| Q8_0 | 60 GB | 116 | no cabe en 24 GB | Parte de expertos desde RAM |

Las cifras provienen de una unica ejecucion corta (~900 tokens de respuesta de codigo, thinking off), no de un benchmark sistematico.

## Requisitos de hardware

- VRAM estimada: 20,5 GB para IQ4_XS; Q4_K_M requiere aproximadamente 24 GB para caber completamente; Q6_K y Q8_0 exceden 24 GB y leen parte de los expertos desde RAM.
- GPU probada: RTX 3090 (24 GB) en Linux, con Strata commit `7db50583b`, engine 0.1.77.
- GPU recomendadas: RTX 3090 o superior para IQ4_XS y Q4_K_M; A100/H100 para Q6_K y Q8_0 con todo en VRAM.
- Cabe en GPU consumer: si, IQ4_XS y Q4_K_M en RTX 3090/4090 (24 GB).
- Opciones de despliegue: motor Strata (unico soportado oficialmente por este repack); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Espacio en disco: ~36 GB de descarga para Q4_K_M, ~59 GB durante el setup (genera `trunk40.gguf` de ~23 GB), ~36 GB para ejecutar.
- Latencia y throughput: 148 tok/s (Q4_K_M sin MTP), 216 tok/s con MTP, 167 tok/s (IQ4_XS), 123 tok/s (Q6_K), 116 tok/s (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (este repack) | 56,4B totales | hasta 1.048.576 | Apache 2.0 | GGUF (2 shards) + mmproj | Hugging Face, motor Strata |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF (original) | 56,4B totales | no disponible | Apache 2.0 | GGUF (3 shards) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Repack no oficial: no esta revisado ni respaldado por BottleCap AI, el equipo de Qwen ni el proyecto Strata.
- Compatibilidad limitada a Strata: el layout de dos shards esta pensado para ese motor; otros motores (llama.cpp, Ollama, vLLM) pueden no aceptarlo.
- Setup destructivo en disco: requiere ~59 GB libres durante la configuracion y genera un `trunk40.gguf` que debe verificarse contra el shard 1; conservar el shard 1 si se repite el setup.
- Nombres de fichero obligatorios: Strata espera los nombres de Unsloth; es necesario crear enlaces simbolicos con esos nombres o el setup falla.
- Q6_K y Q8_0 no caben en 24 GB de VRAM: parte de los expertos se lee desde RAM, con impacto en latencia no cuantificado.
- Sin BF16: Strata no tiene kernels BF16 para expertos, por lo que no se ofrece esa precision.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base y el fine-tune.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el repack hereda las condiciones del modelo base, cuyos terminos adicionales no se detallan.
- Las velocidades reportadas son de una unica ejecucion corta, no de un benchmark reproducible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/korodexios/ThinkingCap-Qwen4-35B-A3B-Q4_K_M-Strata-GGUF
- Modelo base (BottleCap AI): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- GGUF original de BottleCap AI: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
