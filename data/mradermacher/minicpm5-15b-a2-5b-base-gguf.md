# mradermacher/MiniCPM5-15B-A2.5B-Base-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Base es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. Este repositorio concreto, publicado por mradermacher, contiene las cuantizaciones GGUF estaticas del modelo base original, pensadas para su despliegue en llama.cpp y entornos de inferencia local. El modelo esta disenado para generacion de texto con enfasis en contexto largo, tool calling y ejecucion en dispositivos de borde (edge-ai).

La relevancia de este modelo radica en su relacion entre parametros totales y activos: al activar solo una fraccion de los 15B en cada paso de inferencia, ofrece un coste computacional cercano a un modelo de 2.5B manteniendo una capacidad de representacion propia de un modelo de mayor tamano. Esto lo hace atractivo para despliegues con restricciones de VRAM y para escenarios de agentes que requieren multiples llamadas a herramientas.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El modelo esta entrenado principalmente en ingles y chino, aunque los tags del repositorio incluyen `conversational` y `tool-calling`, lo que sugiere soporte para dialogos multi-turno y function calling. La informacion publicada no detalla la longitud exacta de contexto ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |
| Tamano del repo | 102.5 GB |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B-Base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts sobre un transformer, con 15B parametros totales de los cuales aproximadamente 2.5B se activan por token. Esta configuracion reduce el coste de inferencia respecto a un modelo denso de 15B, manteniendo la capacidad de un modelo grande. Los tags del repositorio indican soporte de contexto largo y tool calling, aunque no se especifica la ventana de contexto exacta.

Segun los metadatos de la model card, el entrenamiento utilizo los siguientes datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3 (datos web), UltraData-Math (matematicas), UltraData-Code (codigo), UltraData-SFT-2605 y UltraData-SFT-Agent-2609 (supervision fina y agentes) y UltraData-RL-2609 (refuerzo). La presencia de datasets de SFT y RL indica fases de ajuste supervisado y aprendizaje por refuerzo, aunque no se publican los detalles de tokens, composicion exacta ni hiperparametros. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones (tags `conversational` y `text-generation`).
- Tool calling / function calling, segun los tags del repositorio y el dataset UltraData-SFT-Agent-2609.
- Soporte para agentes y razonamiento multi-paso, derivado del entrenamiento con datos de agentes.
- Contexto largo (tag `long-context`), aunque la longitud exacta no esta documentada.
- Orientacion a despliegue en dispositivos de borde (tags `on-device` y `edge-ai`).
- Capacidades matematicas y de codigo, inferidas de los datasets UltraData-Math y UltraData-Code.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino, con soporte de contexto largo y tool calling para consultar sistemas de ticketing o bases de conocimiento.
- Agentes de automatizacion de tareas: gracias al entrenamiento con datos de agentes (UltraData-SFT-Agent-2609) y al bajo coste de inferencia de su MoE, es adecuado para pipelines con multiples llamadas a herramientas en secuencia.
- Generacion de codigo asistida: el entrenamiento con UltraData-Code permite su uso en autocompletado y generacion de fragmentos de codigo, integrable en editores o pipelines de CI/CD mediante function calling.
- Razonamiento matematico y resolucion de problemas: el dataset UltraData-Math sugiere capacidad para tareas de calculo y explicacion paso a paso.
- Despliegue en dispositivos de borde: las cuantizaciones GGUF desde Q2_K (5.7 GB) hasta Q8_0 (16.1 GB) permiten ejecucion en portatiles y estaciones de trabajo con GPU de consumo, gracias a los ~2.5B parametros activos.
- Procesamiento de documentos largos: el tag `long-context` y la ventana ampliada (no cuantificada en la informacion disponible) permiten resumir o extraer informacion de documentos extensos en ingles o chino.
- Servicio de inferencia economico: con vLLM o llama.cpp, el modelo ofrece throughput alto por el bajo numero de parametros activos, adecuado para APIs de generacion de texto a escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos): Q2_K ~5.7 GB, Q3_K_S ~6.7 GB, Q3_K_M ~7.3 GB, Q3_K_L ~7.9 GB, IQ4_XS ~8.2 GB, Q4_K_S ~8.7 GB, Q4_K_M ~9.2 GB, Q5_K_S ~10.5 GB, Q5_K_M ~10.8 GB, Q6_K ~12.4 GB, Q8_0 ~16.1 GB. Hay que anadir el espacio para KV cache segun la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090/4080 (16-24 GB) para Q4_K_S; A100 40/80 GB o H100 para Q8_0 con contexto largo o despliegue multi-usuario.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 8 GB (con contexto corto) hasta Q8_0 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors), TGI (modelo base), y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles. Al activar ~2.5B parametros por token, se espera un throughput superior al de un modelo denso de 15B, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Base (este) | 15B | ~2.5B | no disponible | Apache 2.0 | GGUF / safetensors |
| Qwen2.5-14B | 14B (denso) | 14B | 32K (tipico) | Apache 2.0 | safetensors / GGUF |
| Mixtral 8x7B | 46.7B | ~12.9B | 32K | Apache 2.0 | safetensors / GGUF |
| DeepSeek-V2-Lite | 15.7B | ~2.4B | 32K | MIT | safetensors |

La comparacion con Qwen2.5-14B y Mixtral 8x7B es orientativa: el primero es denso y con mayor coste por token, el segundo tiene mas parametros activos. DeepSeek-V2-Lite es el comparable mas cercano por relacion total/activos, aunque su contexto documentado es mayor. No se dispone de datos de rendimiento del modelo evaluado para comparar calidad.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Longitud de contexto: no documentada en la informacion disponible; conviene verificar en la model card del modelo base antes de usarlo con documentos largos.
- Alucinacion: al ser un modelo base (sin ajuste de instrucciones en esta variante Base), puede generar contenido factualmente incorrecto con mayor facilidad que variantes alineadas; no se documentan evaluaciones de seguridad.
- Sesgos: no se publican evaluaciones de sesgo; los datos web (Ultra-FineWeb) pueden introducir sesgos de dominio y culturales.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir las obligaciones de atribucion y las condiciones de los datasets de entrenamiento si redistribuye derivados.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Variante Base: este repositorio es el modelo base, no la variante instruct/chat; para dialogos y tool calling en produccion conviene usar la variante ajustada correspondiente.
- Sin datos de benchmarks ni de latencia: la idoneidad para produccion debe validarse con pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Base-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Base-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Base-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
