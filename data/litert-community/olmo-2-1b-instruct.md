# litert-community/OLMo-2-1B-Instruct

## Resumen

OLMo-2-1B-Instruct (LiteRT-LM) es una conversion del modelo allenai/OLMo-2-0425-1B-Instruct de AllenAI al formato `.litertlm`, realizada por la comunidad litert-community con la herramienta oficial litert-torch. El objetivo es ejecutar generacion de texto en local sobre dispositivos (telefonos Android, portatiles y navegadores con WebGPU), sin depender de la nube. El modelo base pertenece a la familia OLMo-2, completamente abierta: pesos, datos de entrenamiento y codigo bajo licencia Apache-2.0.

La relevancia de esta version radica en el empaquetado para LiteRT-LM, el runtime on-device de Google (antes TensorFlow Lite) y en una cuantizacion int4 blockwise (bloque 32) con clipping optimo OCTAV, que reduce el peso del archivo a 0,93 GB y permite inferencia a 48,8 tokens/s en decodificacion sobre la GPU de un Galaxy S26. El archivo incluye tokenizador y plantilla de prompt Tülu, y se puede cargar directamente desde Hugging Face en el navegador (demo Web chat con WebGPU) o en Android mediante Google AI Edge Gallery.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo-2 de AllenAI; informacion detallada de capas no disponible en la model card) |
| Parametros totales | 1B (segun nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache `ekv4096`) |
| Tipos de cuantizacion | int4 blockwise (bloque 32) con OCTAV optimal-clipping simetrico; embeddings en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, 0,93 GB); SHA-256 `625bacab866b2802524d758cfa16533d47d7a573b81b72087f257b88bff4e17f` |

## Arquitectura y entrenamiento

Esta ficha se centra en la conversion del modelo base de AllenAI al runtime LiteRT-LM de Google. El proceso se realizo con litert-torch (antiguo ai-edge-torch) sin parches de fork, en el commit `bf0d0e8` del 14 de diciembre de 2026. La cuantizacion aplicada es int4 con agrupacion en bloques de 32 parametros y clipping optimo OCTAV simetrico, con embeddings en int8 y computo entero. El paquete incluye el tokenizador y la plantilla nativa Tülu de OLMo-2 (`<|user|>` / `<|assistant|>`, token de parada `<|endoftext|>`).

No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El modelo base, OLMo-2-0425-1B-Instruct, pertenece a la familia OLMo-2 de AllenAI, presentada como completamente abierta (pesos, datos, codigo de entrenamiento y licencia Apache-2.0). La principal innovacion de esta conversion es el empaquetado portable `.litertlm`, que ejecuta el mismo archivo en macOS, Linux, Windows, Android y navegador (WebGPU).

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no especificados en la model card).
- Seguimiento de instrucciones mediante la plantilla de chat Tülu (`<|user|>` / `<|assistant|>`).
- Razonamiento basico y respuesta a preguntas dentro de la ventana de 4096 tokens.
- Ejecucion local 100% on-device, sin conexion ni servicios en la nube.
- Inferencia acelerada en GPU via LiteRT (Android, macOS con WebGPU) y en CPU como alternativa.
- Servidor API local compatible con OpenAI (`litert-lm serve`).
- Integracion en aplicaciones Android mediante Google AI Edge Gallery 1.0.16+ (importacion directa desde Hugging Face).
- Demo de chat en navegador con WebGPU descargando el archivo desde la rama `web` del repositorio.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en Android: integrar el `.litertlm` en una app via LiteRT (Kotlin `com.google.ai.edge.litert:litert`) o Google AI Edge Gallery para respuestas en local sin red; cabe en telefonos de 8 GB (el archivo pesa 0,93 GB).
- Chat en navegador sin backend: usar la demo WebChat con WebGPU para probar prototipos de asistente directamente en el cliente, sin infraestructura de servidores.
- Prototipado de aplicaciones edge en portatiles: el mismo bundle corre en macOS, Linux y Windows con `litert-lm run`, lo que permite desarrollo y pruebas con un unico artefacto (48,8 tokens/s en decodificacion sobre GPU de Galaxy S26).
- API local compatible con OpenAI: arrancar `litert-lm serve` para exponer el modelo a herramientas que ya hablan el protocolo OpenAI, util para entornos aislados o pruebas de integracion.
- Privacidad y cumplimiento en escritorio: procesar prompts sensibles (notas, correos, documentos cortos) en local en CPU o GPU, evitando enviar datos a terceros.
- Educacion y demostraciones: la demo WebGPU y la app Gallery permiten mostrar inferencia de LLM en dispositivo sin instalar toolchains pesadas, aprovechando la carga directa desde Hugging Face.
- Clasificacion y resumen de textos cortos en pipelines moviles: con ventana de 4096 tokens y plantilla de chat, se puede usar para tareas acotadas de extraccion o reformulacion siempre que los prompts no superen ~2048 tokens en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Datos de rendimiento de inferencia publicados por el autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 48,8 tokens/s | Galaxy S26 GPU, LiteRT-LM v0.19.0 (2026-11-14), archivo previo al 2026-12-14 |
| Prefill | 690 tokens/s para 1024 tokens | Galaxy S26 GPU, LiteRT-LM v0.19.0 (2026-11-14) |
| Precisión de la conversion | error maximo 4e-7 frente al original | litert-torch, Galaxy S26, LiteRT 2.2.0, Android 16 (2026-09-05, caso de prueba del convertidor) |

## Requisitos de hardware

- VRAM/tamano del archivo: 0,93 GB en disco para el `.litertlm` int4 blockwise; el repo completo ocupa 4,7 GB. La copia del modelo en Kubernetes/Android requiere memoria para pesos + KV cache de 4096 tokens (cifra exacta de memoria no disponible).
- GPU recomendadas: GPU integrada de moviles Android (Galaxy S26 como referencia) y aceleracion WebGPU en escritorio. Para el modelo base sin cuantizar (OLMo-2-1B-Instruct) se necesita aproximadamente 2 GB en fp16, aunque esta cifra no figura en la model card.
- Dispositivos consumer: cabe holgadamente en telefonos de 8 GB de RAM y en portatiles con GPU integrada o Apple Silicon (referencia de medicion con Metal en Apple M4 Max con litert-lm 0.15.0).
- Opciones de despliegue: `litert-lm` (CLI `run`, `import`, `serve` con API compatible con OpenAI), Google AI Edge Gallery 1.0.16+ en Android, y demo web con WebGPU. vLLM, llama.cpp, Ollama o TGI no son compatibles con el formato `.litertlm`.
- Latencia/throughput: 48,8 tokens/s decodificacion y 690 tokens/s de prefill en GPU de Galaxy S26 (LiteRT-LM v0.19.0). No hay cifras publicadas para CPU ni para escritorio.
- Requisito de entorno: Python 3.10 o superior para `litert-lm` (pip falla en macOS con Python 3.9.6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OLMo-2-1B-Instruct (LiteRT-LM) | ~1B | 4096 | `.litertlm` int4 block32 | Apache-2.0 | On-device, demo WebGPU, Gallery Android |
| allenai/OLMo-2-0425-1B-Instruct | ~1B | no disponible | safetensors (modelo base) | Apache-2.0 | Modelo base original, pesos abiertos, datos y codigo abiertos |
| Otras variantes OLMo-2 de litert-community | no disponible | no disponible | `.litertlm` | Apache-2.0 | Otras tallas de la familia convertidas por la misma comunidad; detalles no disponibles |

No se dispone de datos de benchmarks comparativos que permitan contrastar rendimiento con alternativas como Gemma o Llama en tamano 1B.

## Limitaciones y advertencias

- Posible fallo silencioso en GPU con prompts largos: con la configuracion por defecto, si el prompt supera ~2048 tokens (incluyendo texto de sistema y turnos previos), el modelo puede copiar mal numeros largos o entrar en repeticiones sin lanzar error; el autor recomienda usar CPU para prompts largos.
- Ventana de contexto efectiva reducida en GPU: aunque el KV cache llega a 4096, la advertencia anterior limita los prompts a ~2048 tokens en la practica.
- Riesgo de alucinacion propio de un modelo de 1B: no hay datos de evaluacion de fidelidad en la model card.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento multilingue sin evaluacion propia.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero las condiciones del modelo base deben verificarse en su ficha.
- Cargas parciales e inconsistencias de cache: el CLI `litert-lm` (0.14.0 a 0.19.2) puede conservar un archivo incompleto en `~/.litert-lm/cache/huggingface/...` y reutilizarlo sin verificar tamano; tras el reemplazo del archivo el 2026-12-14, hay que borrar la cache o reimportar para evitar ejecutar la version anterior.
- El archivo de la rama `web` (demo de navegador, 931 MB) corresponde a una version anterior a los cambios del 2026-11-15, por lo que puede diferir del archivo principal.
- Requisitos de entorno estrictos: Python >= 3.10 para `litert-lm`; en macOS con Python 3.9.6 la instalacion de 0.20.0 falla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/OLMo-2-1B-Instruct
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/OLMo-2-1B-Instruct
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Medicion de litert-torch (referencia de precision): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
