# loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom

## Resumen

`loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom` es un paquete de despliegue para el runtime AMD Loom, distribuido en el formato propietario `.loom` junto con un `model.json` de metadatos. No es un modelo entrenado desde cero: empaqueta el checkpoint GGUF sin modificar `shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw` en cuantizacion Q4_K_M, un modelo de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (nomenclatura A3B, propia de una arquitectura de mezcla de expertos). El paquete lo genera la herramienta `loom-port` (commit `85a695125d`) sin intervencion de ningun LLM en el proceso.

El valor del artefacto no reside en el modelo en si, sino en el runtime: Loom es una pila de ejecucion para GPU AMD orientada a hardware Strix Halo (APU con memoria unificada), y este paquete incluye programas compilados y ajustes de servidor calibrados para ese silicio. Segun la model card, el paquete sirve el modelo con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de una sola peticion simultanea.

Su relevancia es acotada pero concreta: demuestra una alternativa de inferencia a llama.cpp en GPU AMD con un margen de decodificacion del +11 % en contexto corto y del +18 % a 32k tokens, a costa de un prefill entre 84 % y 85 % mas lento. Es un artefacto de borrador ("draft runtime") que requiere compilar `loom-serve` desde una revision concreta del repositorio, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura A3B del checkpoint base; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun el runtime Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) sobre checkpoint GGUF Q4_K_M |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| Interfaz de API | `/v1/chat/completions` compatible con OpenAI |

## Arquitectura y entrenamiento

El checkpoint base emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que situa el coste de computo por token en el orden de un modelo denso de 3B mientras la capacidad de almacenamiento corresponde a un 35B. La cuantizacion Q4_K_M reduce el peso en disco y en memoria respecto al formato original, algo critico en un entorno de memoria unificada como Strix Halo. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO; la model card del paquete no los documenta y el modelo base es un finetune con etiqueta "uncensored" y "nsfw".

El paquete en si no modifica los pesos: `loom-port` genera programas `.loom` y una tarjeta `model.json` para ejecutar el GGUF en el runtime Loom. Las innovaciones tecnicas documentadas pertenecen al runtime y no al modelo: espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo), asignacion fija del pool de memoria (`--pool_backing=fixed`) para reservar memoria por adelantado en lugar de crecimiento elastico, y un backend ROCm con soporte de `amdgpu://`. La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: estado "no determinado" en la model card; no se ha verificado si el checkpoint expone etiquetas think ni esfuerzo de razonamiento configurable.
- Tool calling / function calling: estado "no determinado"; no hay evidencia de soporte en el paquete.
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite segun la model card.
- Entrada y salida de audio: no aplicable.
- Estrategias de muestreo: estado "no determinado".
- Contexto largo: hasta 40.960 tokens por peticion, con rendimiento de decodificacion medido a 32k tokens.
- Concurrencia: limitada a una peticion simultanea en el preset distribuido.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta calibrado para runners DevLab Dispatch con limite de 85 W, de modo que un desarrollador con ese hardware puede servir un MoE de 35B en Q4_K_M sin depender de llama.cpp. Es el escenario para el que se construyo el artefacto.
- Evaluacion comparativa de runtimes: los datos de la model card permiten reproducir la comparacion Loom frente a llama.cpp ROCm `b1413` con el mismo GGUF, los mismos prompts y el mismo runner, util para decidir que motor desplegar en un parque de equipos AMD.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido se mantiene entre 167,8 y 172,0 tokens/s en documentos de 1k a 32k, con decodificacion estable en 58,3 tokens/s a 32k, lo que hace viable el resumen o la extraccion sobre documentos largos en una sola peticion.
- Prototipado de asistentes conversacionales sin censura: el checkpoint base esta etiquetado como "uncensored" y "nsfw", por lo que encaja en entornos de investigacion sobre generacion de contenido sin filtros, siempre que el despliegue cumpla la normativa aplicable y la politica de la organizacion.
- Banco de pruebas de cuantizacion Q4_K_M: al ser un MoE de 35B con solo 3B activos, permite medir la perdida de calidad de la cuantizacion en un modelo grande con coste de decodificacion bajo, aunque la model card no aporta evidencias de correctitud.
- Servicio de chat de un solo usuario: con concurrencia de 1 y 4.096 tokens de salida maxima, el preset es adecuado para estaciones de trabajo individuales o demos, no para servidores multi-cliente.
- Integracion mediante cliente OpenAI: cualquier libreria que hable con `/v1/chat/completions` puede apuntar a `127.0.0.1:8080` sin adaptadores, lo que simplifica la sustitucion de backend en herramientas existentes.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime, no de calidad del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Comparacion Loom frente a llama.cpp ROCm, sobre AMD Strix Halo (DevLab Dispatch runner X2-LA03-S01-D02) a 85 W, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto (tok/s) | 60,4 | +11 % |
| Decodificacion, contexto 2k (tok/s) | 59,1 | +11 % |
| Decodificacion, contexto 32k (tok/s) | 58,3 | +18 % |
| Prefill, documento 1k (tok/s) | 172,0 | -84 % |
| Prefill, documento 2k (tok/s) | 171,1 | -84 % |
| Prefill, documento 8k (tok/s) | 169,9 | -85 % |
| Prefill, documento 16k (tok/s) | 168,7 | -85 % |
| Prefill, documento 32k (tok/s) | 167,8 | -85 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: los valores son la mediana de 3 sesiones (la sesion es la mediana de sus muestras; 4 muestras para `decode_2k`, una muestra para el resto). Loom se sirve con espera activa y su preset por defecto; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Los margenes se calculan como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Mediciones del 2026-12-20. El techo roofline no se calculo. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM o memoria unificada: no se indica cifra explicita. Con 35.000 millones de parametros en Q4_K_M (aproximadamente 4,5 bits por peso mas escalas), el peso ronda los 20 GB; hay que sumar cache KV para 40.960 tokens y el pool de memoria fijado con `--pool_backing=fixed`. El dato exacto no esta disponible en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo sobre el que se tomaron las mediciones. El backend es `amdgpu://` via ROCm.
- GPU recomendadas: no hay lista publicada. El paquete esta orientado a Strix Halo; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma que quepa en tarjetas consumer de 24 GB; el presupuesto de memoria unificada de Strix Halo es el escenario validado.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade mediante `lemonade pull`, aunque la model card advierte de que hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Descarga del paquete: `loom-fetch huggingface:loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom:chat --output=Qwen4-35B-A3B`.
- Latencia y throughput: decodificacion de 58,3 a 60,4 tok/s segun contexto; prefill de 167,8 a 172,0 tok/s; concurrencia de 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Q4_K_M en Loom) | 35B totales / 3B activos | 40.960 tokens | 60,4 tok/s decodificacion (prompt corto) en Strix Halo | MIT | Paquete Loom en Hugging Face, 201 descargas |
| Mismo GGUF en llama.cpp ROCm `b1413` | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | Decodificacion ~11-18 % inferior; prefill ~84-85 % superior | MIT (checkpoint) | Runtime publico estable |
| Checkpoint base `shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw` | 35B totales / 3B activos | no disponible | no disponible | MIT | GGUF en Hugging Face |
| Otros MoE de ~30-35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es de motor de inferencia, no de modelo: el mismo checkpoint rinde mas en decodificacion con Loom y mucho peor en prefill. No se han identificado en la informacion disponible alternativas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` y requieren compilar `loom-serve` desde esa revision; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen sin evidencia en la model card, por lo que la fidelidad numerica frente a la referencia de llama.cpp no esta demostrada.
- Prefill muy lento: entre 84 % y 85 % por debajo del mejor llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia de una sola peticion: no apto para servidores multi-usuario sin cambios en el preset.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Sin soporte de imagen en Loom, aunque el modelo original la admite.
- Contenido sin filtros: el checkpoint base esta etiquetado como "uncensored" y "nsfw", con la marca `not-for-all-audiences`; implica riesgo de generar contenido inapropiado y responsabilidad legal y reputacional para quien lo despliegue.
- Sesgos y alucinacion: no hay documentacion sobre sesgos, idiomas cubiertos ni tasas de alucinacion; al ser un finetune sin ficha tecnica detallada, estos riesgos no estan cuantificados.
- Licencia MIT: permite uso comercial, pero la licencia cubre el artefacto y no exime del cumplimiento normativo sobre el contenido generado.
- Huella de memoria: el pool fijo con `--pool_backing=fixed` reserva memoria por adelantado, lo que puede impedir el despliegue en equipos con memoria unificada justa.
- Trazabilidad: el paquete tiene 201 descargas y 0 likes, sin pipeline declarado ni idiomas declarados; es un artefacto de baja adopcion y sin validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom
- Checkpoint base: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50641964632
