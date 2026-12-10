# hypalogos/Qwen4-35B-A3B-Hypalogos-Q8-GGUF

## Resumen

Qwen4-35B-A3B-Hypalogos-Q8-GGUF es una cuantizacion en 8 bits del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y publicado en Hugging Face bajo licencia Apache 2.0. Esta version concreta la ha construido el autor hypalogos, optimizada y medida especificamente para su propio motor de inferencia (Hypalogos Inference Engine), aunque tambien es cargable en llama.cpp en las builds que incorporan soporte para Qwen4-35B-A3B desde diciembre de 2026.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 55.518.065.792 parametros totales segun los safetensors del modelo original, del que solo se activa una fraccion por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). Incorpora ademas atencion lineal con compuertas tipo SSM, atencion dispersa con proyecciones de indexado, una tabla de embeddings de n-gramas por capa y una cabeza de prediccion multi-token (MTP) que se distribuye como archivo separado para decodificacion especulativa. El pipeline declarado es image-text-to-text, con un codificador visual que se sirve como archivo mmproj independiente.

La relevancia de esta ficha radica en que es una de las dos unicas builds publicadas por Hypalogos (Q4 y Q8) y representa la opcion mas fiel al modelo original: 0.021 de divergencia KL frente a BF16 a 2K tokens de contexto y un 94,4% de coincidencia en el token mas probable. A cambio exige dos GPU o una GPU con parte del modelo en RAM del sistema, con un peso aproximado de 36,8 GB para las GPU mas 12,1 GB que un runtime puede mantener en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (compuertas SSM), atencion dispersa con indexer, tabla de embeddings de n-gramas por capa y cabeza MTP separada |
| Parametros totales | 55.518.065.792 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens por defecto en las recetas Hypalogos; la comprobacion de compatibilidad ofrece ajustes para el maximo de 1.000.000 de tokens |
| Tipos de cuantizacion | Q8_0 en todas las matrices de pesos (expertos enrutados incluidos); IQ4_NL para la tabla de embeddings de n-gramas; F32 para compuertas de atencion lineal, routers, convoluciones y normas; BF16 para proyecciones del indexer; mmproj en F16 con normas, sesgos y embedding posicional en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, drafter MTP y mmproj de vision en archivos separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55.518 millones de parametros totales y aproximadamente 3.000 millones activos por token. La arquitectura combina atencion lineal con compuertas tipo SSM (tensores `ssm_beta_alpha`), atencion dispersa con proyecciones de indexado en BF16, routers de expertos (`ffn_gate_inp*`), convoluciones y una tabla de embeddings de n-gramas por capa (`per_layer_token_embd`). Incluye una cabeza de prediccion multi-token (MTP) que se distribuye como archivo independiente y que el motor Hypalogos emplea para acelerar la generacion mediante decodificacion especulativa.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta esta ficha es el proceso de cuantizacion: se parte del GGUF BF16 de Unsloth y de la importance matrix de ggml-org, y se aplica `llama-quantize` con `--imatrix`, tipo de salida Q8_0, tipo Q8_0 para el token embedding, `--prune-layers 40` y un archivo de receta por tensor (`recipe/Hypalogos-Q8.txt`). El resultado se ajusta con una pequena edicion de cabecera para eliminar la cabeza de prediccion del archivo principal.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de hasta 262.144 tokens por defecto y hasta 1.000.000 de tokens con ajustes de compatibilidad.
- Razonamiento y codigo: las mediciones de calidad se han realizado sobre transcripciones de codigo agentico, lo que indica soporte para tareas de programacion y razonamiento multi-paso.
- Vision y documentos: con el archivo `mmproj-Qwen4-35B-A3B-F16.gguf` en la misma carpeta, el motor lee imagenes y documentos PDF dentro de la conversacion; sin el, el modelo solo procesa texto.
- Decodificacion especulativa mediante la cabeza MTP (`mtp-Qwen4-35B-A3B-shared-Q8_0.gguf`), que acelera la respuesta.
- Modo thinking (etiquetas think) soportado por el motor, con posibilidad de desactivarlo para respuestas directas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo se ha evaluado sobre transcripciones de codigo agentico y alcanza unos 129 tokens por segundo en dos GPU Radeon AI PRO R9700 con thinking desactivado y modo greedy, lo que lo hace adecuado para autocompletado y generacion de parches en pipelines de CI/CD.
- Analisis de documentos PDF con imagenes: gracias al mmproj de vision, puede extraer y razonar sobre contenido de facturas, informes escaneados o capturas dentro de una misma conversacion, sin necesidad de OCR externo.
- Atencion al cliente con contexto largo: la ventana de 262K tokens permite mantener historiales extensos de conversacion y documentacion de producto en el mismo contexto, reduciendo perdidas de informacion en dialogos multi-turno.
- Revision de codigo en repositorios grandes: con contexto de hasta 1M tokens en configuracion extendida, puede ingerir varios archivos y discutir cambios entre ellos, util para revisiones automatizadas de pull requests.
- Agentes autonomos con tool calling: el tag `endpoints_compatible` y el pipeline conversacional permiten integrarlo en orquestadores de agentes que encadenan llamadas a herramientas y razonamiento multi-paso.
- Despliegue en estaciones de trabajo con dos GPU: las recetas `qwen4-q8-2gpu` (dos GPU y 32 GB de RAM) y `qwen4-q8-1gpu` (una GPU con parte del modelo en RAM, 96 GB o 64 GB con el limite del driver elevado) permiten montar un asistente local sin depender de la nube.
- Generacion de codigo asistida en IDE: la baja divergencia KL (0.021 a 2K) y el 94,4% de coincidencia en el token mas probable frente a BF16 lo hacen adecuado para sustitucion de autocompletado donde la fidelidad al modelo original importa.

## Benchmarks y rendimiento

| Metrica | Hypalogos Q4 | Hypalogos Q8 (esta ficha) |
|---|---|---|
| Divergencia KL, contexto 2K | 0.034 | 0.021 |
| Divergencia KL, contexto 16K | 0.035 | 0.024 |
| Mismo token superior, contexto 2K | 92,7% | 94,4% |
| Mismo token superior, contexto 16K | 94,7% | 95,9% |

Rendimiento de inferencia publicado: aproximadamente 129 tokens por segundo en una conversacion de codigo (thinking desactivado, greedy, unos 2.000 tokens de codigo en el contexto) sobre dos GPU AMD Radeon AI PRO R9700 con el motor Hypalogos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 36,8 GB de pesos para las GPU, mas unos 12,1 GB (tabla de n-gramas y token embedding) que el runtime puede mantener en RAM del sistema.
- Configuracion recomendada: dos GPU con al menos 32 GB de RAM del sistema (receta `qwen4-q8-2gpu`); alternativa de una GPU con 96 GB de RAM del sistema, o 64 GB elevando el limite del driver (receta `qwen4-q8-1gpu`).
- GPU probadas en la documentacion: AMD Radeon AI PRO R9700 en configuracion de dos unidades. No se detallan resultados para A100, H100 ni RTX 4090 en la informacion disponible.
- No cabe en GPU de consumo de 24 GB sin descargar parte del modelo a RAM del sistema; el peso de 48,8 GB del archivo GGUF supera la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: Hypalogos Inference Engine 1.1.0 o superior (recomendado, con deteccion automatica del mmproj) y llama.cpp en builds con soporte para Qwen4-35B-A3B desde diciembre de 2026.
- Latencia y throughput: aproximadamente 129 tokens por segundo en el escenario descrito; el resto de condiciones y mediciones estan en la pagina de benchmarks de Hypalogos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hypalogos-Q8 (esta ficha) | 55.518 M totales, ~3.000 M activos | 262K por defecto, hasta 1M | Apache 2.0 | GGUF Q8_0 | 0.021 KL a 2K; requiere dos GPU o una con RAM |
| Qwen4-35B-A3B-Hypalogos-Q4 | 55.518 M totales, ~3.000 M activos | 262K por defecto, hasta 1M | Apache 2.0 | GGUF Q4 | 0.034 KL a 2K; una GPU, mas rapido en chat individual |
| Qwen4-35B-A3B (BF16 original) | 55.518 M totales, ~3.000 M activos | hasta 1M | Apache 2.0 | safetensors BF16 | Referencia de calidad; mayor requisito de memoria |

No se dispone de datos de benchmarks estandar para comparar con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: 0.021 de KL a 2K y 0.024 a 16K, con un 94,4% y 95,9% de coincidencia en el token superior. No es equivalente al modelo original en todos los casos.
- El archivo principal no incluye la cabeza MTP; sin el drafter `mtp-Qwen4-35B-A3B-shared-Q8_0.gguf` en la misma carpeta se pierde la aceleracion por decodificacion especulativa.
- El soporte de vision requiere el archivo `mmproj-Qwen4-35B-A3B-F16.gguf` y el motor Hypalogos 1.1.0 o superior; con versiones anteriores o sin el archivo, el modelo solo procesa texto.
- El motor Hypalogos es el entorno para el que se construyo y midio el archivo; en llama.cpp los resultados pueden diferir de las cifras publicadas.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- El requisito de memoria (36,8 GB en GPU mas 12,1 GB en RAM) limita el despliegue a estaciones de trabajo o servidores; no es viable en portatiles consumer.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` y la `LICENSE` incluidos en el repositorio por posibles atribuciones adicionales del modelo base.
- El modelo base es de diciembre de 2026; conviene verificar la disponibilidad de builds de llama.cpp con soporte para Qwen4-35B-A3B antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Hypalogos Q4: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q4-GGUF
- Motor de inferencia Hypalogos: https://hypalogos.ai
- Benchmarks: https://hypalogos.ai/benchmarks.html
- Guia de inicio: https://hypalogos.ai/getting-started.html
