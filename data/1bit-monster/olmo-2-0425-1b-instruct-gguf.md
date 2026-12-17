# 1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF

## Resumen

OLMo-2-0425-1B-Instruct-GGUF es un mirror del repositorio oficial de AllenAI `allenai/OLMo-2-0425-1B-Instruct-GGUF`, publicado por el usuario 1bit-MONSTER. Contiene el archivo cuantizado `OLMo-2-0425-1B-Instruct-Q4_K_M.gguf`, correspondiente al modelo instructivo OLMo 2 de 1B parametros de AllenAI en formato GGUF con cuantizacion Q4_K_M. El autor no ha recuantizado ni reconvertido los pesos: re-hospeda los bytes originales de AllenAI en una revision concreta.

El modelo base, OLMo-2-0425-1B-Instruct, es un transformer decoder-only de ~1.48 mil millones de parametros, disenado para generacion de texto conversacional y ajustado con instrucciones. Su relevancia practica radica en que es un modelo pequeno, con licencia Apache 2.0, entrenado de forma abierta (datos, codigo y checkpoints publicos), lo que lo hace adecuado para entornos con recursos limitados, investigacion en alineamiento y despliegues en CPU o GPU de consumo.

Este repositorio concreto anade valor al incluir mediciones de rendimiento del motor 1bit sobre AMD Strix Halo (Ryzen AI Max+ 395) y una advertencia explicita del autor: la cuantizacion Q4_K_M no alcanza su umbral de calidad interno (87.1 % de coincidencia top-1 frente al F16, con KLD medio de 0.0628), por lo que recomienda usar Q8_0 o superior si se prioriza la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 (~1.48B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es OLMo-2-0425-1B-Instruct de AllenAI, un transformer decoder-only de ~1.48B parametros de la familia OLMo 2, publicada en abril de 2025. La informacion disponible en este repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card oficial de AllenAI, no incluida aqui.

Este repositorio es un mirror sin modificaciones de los pesos: el autor indica que re-hospeda los bytes de `allenai/OLMo-2-0425-1B-Instruct-GGUF` en la revision `62f8c199538474c3e33ed5d7e0580abd66686a27`, sin recuantizar ni reconvertir. La unica aportacion tecnica propia es la medicion de rendimiento del archivo Q4_K_M en el motor 1bit sobre AMD Strix Halo, junto con una evaluacion de calidad de la cuantizacion mediante `llama-perplexity --kl-divergence` (8 ventanas de 512 tokens sobre wikitext-2, en CPU).

## Capacidades

- Generacion de texto conversacional en formato instructivo (pipeline `conversational` segun los metadatos del Hub).
- Razonamiento basico y respuesta a instrucciones, propio de un modelo ajustado con instrucciones de ~1.5B parametros.
- Generacion de codigo y matematicas basicas: capacidad esperable en la familia OLMo 2 Instruct, aunque no hay datos de benchmarks en la informacion disponible.
- Soporte multilingue: no disponible (los idiomas no estan declarados en los metadatos).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible; el modelo es exclusivamente de texto.
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).

## Casos de uso

- Inferencia en CPU o equipos de consumo: al ser un GGUF Q4_K_M de ~0.9 GB, puede ejecutarse con llama.cpp en portatiles sin GPU dedicada, ideal para prototipos y pruebas locales de asistentes conversacionales.
- Despliegue en hardware AMD Strix Halo: el autor proporciona mediciones especificas en Ryzen AI Max+ 395 (Radeon 8060S) con el motor 1bit, con 10.741 tok/s de prompt processing y 210 tok/s de generacion, lo que lo hace viable para aplicaciones interactivas en ese hardware.
- Clasificacion y extraccion de informacion en pipelines ligeros: un modelo de 1.5B con contexto conversacional puede etiquetar textos, resumir documentos cortos o extraer campos estructurados en entornos con presupuesto de computo reducido.
- Educacion e investigacion en IA abierta: al ser un modelo de AllenAI con licencia Apache 2.0 y entrenamiento abierto, es adecuado para estudiar tecnicas de ajuste fino (LoRA, SFT) y analizar el comportamiento de modelos pequenos alineados.
- Chatbot de bajo coste para entornos embebidos: su huella de memoria (~1 GB en Q4_K_M) permite integrarlo en dispositivos edge o contenedores pequenos donde no cabe un modelo de 7B o superior.
- Evaluacion comparativa de cuantizaciones: este repositorio documenta metricas de fidelidad (87.1 % top-1, KLD 0.0628 frente a F16), por lo que sirve como caso de estudio para medir el impacto de Q4_K_M en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de rendimiento y fidelidad de cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs F16 | 87.1 % | 8 x 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs F16 | 0.0628 | `llama-perplexity --kl-divergence` |
| pp512 (prompt processing) | 10.741 ± 419 tok/s | Strix Halo, HRX, llama.cpp build 5776842df |
| tg128 (generacion) | 210 ± 0.3 tok/s | Strix Halo, HRX, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan antiguo) | 7.652 tok/s | Medido en 2026-09, backend retirado |
| tg128 (backend Vulkan antiguo) | 215 tok/s | Medido en 2026-09, backend retirado |

## Requisitos de hardware

- VRAM estimada: ~0.9 GB para el archivo Q4_K_M (tamano del repo 0.9 GB); en la practica, entre 1 y 2 GB de memoria total considerando overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con >= 2 GB de VRAM puede ejecutarlo; el autor lo ha probado en AMD Ryzen AI Max+ 395 (Radeon 8060S, memoria unificada) con el motor 1bit.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, integradas con memoria compartida) e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (ruta GGUF estandar), motor 1bit (`1bit serve -m OLMo-2-0425-1B-Instruct-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., no verificados en la informacion disponible).
- Latencia y throughput: en Strix Halo con HRX, 10.741 tok/s de prompt processing y 210 tok/s de generacion (medido con `llama-bench`, una ventana en una maquina compartida). No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (este mirror, Q4_K_M) | ~1.48B | no disponible | Apache 2.0 | GGUF | Hub (mirror de 1bit-MONSTER) |
| allenai/OLMo-2-0425-1B-Instruct-GGUF (oficial) | ~1.48B | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Hub oficial de AllenAI |
| SmolLM / MiniCPM (mencionados como familia en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de contexto, rendimiento y cuantizaciones de los modelos comparables no estan disponibles en la informacion proporcionada. La unica comparativa documentada es frente al propio archivo F16 del modelo oficial, con 87.1 % de coincidencia top-1 para el Q4_K_M.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: el propio publicador advierte que Q4_K_M mide 87.1 % de coincidencia top-1 frente al F16 (KLD 0.0628), por debajo de su barra del 95 %. Recomienda usar Q8_0 o superior del repositorio oficial si se prioriza la calidad.
- Riesgo de alucinacion: inherente a un modelo de ~1.5B parametros; su capacidad de razonamiento y factualidad es limitada en comparacion con modelos de 7B o superiores.
- Sesgos conocidos: no disponible en la informacion proporcionada; los sesgos del modelo base deben consultarse en la model card oficial de AllenAI.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en este repositorio; hay que remitirse al modelo base.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribucion a AllenAI como autor del modelo y de la cuantizacion original.
- Caveat de produccion: este repositorio es un mirror no oficial con 206 descargas y 0 likes; para uso en produccion conviene descargar directamente de `allenai/OLMo-2-0425-1B-Instruct-GGUF` y verificar la revision y el sha256.
- Mediciones de rendimiento limitadas: los datos de throughput corresponden a una unica maquina (Strix Halo) y una ventana de medicion en un equipo compartido; no son extrapolables a otros entornos.

## Enlaces

- Repositorio Hugging Face (este mirror): https://huggingface.co/1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF
- Repositorio oficial GGUF de AllenAI: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
