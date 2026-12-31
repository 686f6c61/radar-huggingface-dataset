# AXERA-TECH/SmolVLM2-256M-Video-Instruct-AX650-llama.cpp

## Resumen

SmolVLM2-256M-Video-Instruct-AX650-llama.cpp es una distribucion empaquetada por AXERA-TECH del modelo multimodal SmolVLM2-256M-Video-Instruct de HuggingFaceTB, adaptada para ejecutarse integramente sobre la NPU de los SoC Axera AX650 y AX650N mediante el backend generico `ggml-axera` de llama.cpp. El paquete incluye los pesos cuantizados en Q8_0 (167 MiB), el proyector visual en F16 (181 MiB) y binarios ARM64 precompilados de la familia llama.cpp (build `38fc17d0e`), de modo que cualquier placa AX650 puede arrancar inferencia multimodal sin compilar nada.

El modelo base es un VLM de 162.974.016 parametros con soporte de imagen y fotogramas de video, orientado a comprension visual de bajo coste y OCR ligero. La relevancia de esta distribucion reside en que el autor publica cifras de rendimiento verificadas en placa: 87,87 tok/s en decodificacion de texto puro, 77,73 tok/s en decodificacion imagen-texto y un TTFT en caliente de 1.378,7 ms con 5 slices y 357 tokens visuales (bus.jpg), con una ocupacion total de CMM de 485,5 MiB y 261,0 MiB de memoria del sistema host.

Se publica bajo Apache-2.0, heredada del modelo upstream, y esta pensada para despliegues en el borde (edge) con muy poca memoria, donde un VLM de mas de 3B parametros no cabe o no resulta rentable en latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (transformer de lenguaje + codificador visual ViT, inferido del paquete `mmproj`; arquitectura interna exacta no disponible) |
| Parametros totales | 162.974.016 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de prueba `-c 8192`; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q8_0 (modelo principal) y F16 (proyector visual); modo ViT INT8 opcional en tiempo de ejecucion via `AX650_VIT_INT8=1` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`SmolVLM2-256M-Video-Instruct-Q8_0.gguf`, `mmproj-SmolVLM2-256M-Video-Instruct-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo订阅 base es SmolVLM2-256M-Video-Instruct, un VLM de la familia SmolVLM2 de HuggingFaceTB. En este repositorio solo se distribuyen los artefactos de inferencia en formato GGUF para llama.cpp: el modelo de lenguaje cuantizado a Q8_0 y el proyector multimodal (`mmproj`) en F16, que es el componente que convierte las representaciones del codificador visual en embeddings consumibles por el transformer de texto. El backend `ggml-axera` ejecuta la totalidad del grafo en la NPU del AX650, sin caidas a CPU, segun el autor.

No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni sobre si se aplicaron etapas de RLHF o DPO. La model card del repositorio se centra en el empaquetado para AX650 y en los resultados de rendimiento, no en el proceso de entrenamiento del modelo base. La innovacion tecnica destacable de este repositorio es el propio backend `ggml-axera` como backend generico de NPU, con adaptacion dia 0 a GGUF estandar y un modo de cuantizacion INT8 del ViT que reduce 49,9 MiB de CMM manteniendo la exactitud de OCR, segun el autor.

## Capacidades

- Comprension de imagen (image-text-to-text) mediante el pipeline `image-text-to-text`.
- Comprension de fotogramas de video (el modelo base pertenece a la linea Video-Instruct).
- Reconocimiento optico de caracteres (OCR) de texto en imagen; el autor reporta identificacion precisa de texto en la carroceria de un autobus en la prueba con `bus.jpg`.
- Generacion de texto conversacional en ingles.
- Inferencia multimodal con ventana configurable de hasta 8192 tokens.
- Ejecucion 100% en NPU en el AX650/AX650N, con opciones de modo solo texto (`VISION=0`) y modo ViT de 12 bits (`AX650_VIT_INT8=0`).
- Servicio con API compatible con OpenAI (`llama-server` en el puerto 8080) para integracion conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- OCR en dispositivos de borde: leer matricula, etiquetas, tickets o rotulos en una placa AX650N con menos de 500 MiB de CMM asignados, usando el modo `AX650_VIT_INT8=1` que el autor indica que mantiene la exactitud de OCR respecto al modo de 12 bits.
- Inspeccion visual en camaras IP: clasificar y describir escenas o fotogramas en una placa de 4 GiB, a 77,73 tok/s de decodificacion, sin GPU y con bajo consumo.
- Asistente de accesibilidad para texto en imagenes: generar descripciones en tiempo real de carteles o pantallas a partir de una foto tomada por el usuario, aprovechando el TTFT en caliente de 1.378,7 ms.
- Servidor multimodal local compatible con OpenAI: arrancar `llama-server` en el puerto 8080 y exponer un endpoint `chat/completions` con imagenes a aplicaciones existentes que ya hablan el protocolo OpenAI.
- Analisis de fotogramas de video en vigilancia o domotica: procesar secuencias cortas de imagenes con un VLM compacto que cabe en el presupuesto de memoria de un SoC de 4 GiB de CMM.
- Prototipado rapido de VLM en hardware Axera: servir de referencia reproducible con `bench.sh` para medir `pp512`, `pp2048`, `pp4096` y `tg128` antes de integrar un VLM mayor.
- Clasificacion documental en kioscos o terminales de punto de venta: extraer texto visible de fotos de documentos dentro de un flujo conversacional en ingles.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre AX650N con 4 GiB de CMM, build `38fc17d0e`, `-c 8192` y un solo usuario:

| Prueba | Resultado |
|---|---|
| `llama-bench` (`-ngl 99 -fa 1 -b 512 -ub 512`) `pp512` | 1.985,7 tok/s |
| `pp2048` | 1.588,0 tok/s |
| `pp4096` | 1.187,5 tok/s |
| `tg128` | 87,87 tok/s |
| `tg64` a `d0` | 91,17 tok/s |
| `tg64` a `d4096` | 54,04 tok/s |
| `tg64` a `d7680` | 38,73 tok/s |
| Memoria pico en texto puro (`-c 8192`) | ΔCMM 352,2 MiB / VmHWM 188,1 MiB |
| TTFT multimodal, `AX650_VIT_INT8=1` | 1.378,7 ms |
| Decodificacion imagen-texto, `AX650_VIT_INT8=1` | 77,73 tok/s |
| Memoria pico multimodal, `AX650_VIT_INT8=1` | ΔCMM 485,5 MiB / VmHWM 261,0 MiB |
| TTFT multimodal, `AX650_VIT_INT8=0` (12-bit) | 1.569,8 ms |
| Decodificacion imagen-texto, `AX650_VIT_INT8=0` | 75,38 tok/s |
| Memoria pico multimodal, `AX650_VIT_INT8=0` | ΔCMM 535,4 MiB / VmHWM 257,9 MiB |

Los benchmarks multimodales se realizaron sobre `bus.jpg` con 5 slices y 357 tokens visuales. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Placa objetivo: AX650 o AX650N con 4 GiB de CMM y 2 GiB de memoria del sistema; el autor describe ese presupuesto como "ampliamente suficiente".
- VRAM / memoria pico: 352,2 MiB de CMM en texto puro a 8K y 485,5 MiB de CMM en multimodal con ViT INT8; 535,4 MiB con ViT de 12 bits.
- Memoria del host: 188,1 MiB (VmHWM) en texto puro y 261,0 MiB en multimodal.
- Almacenamiento: unos 460 MiB para modelo, pesos visuales y binarios; se recomienda reservar al menos 1 GiB.
- GPU: no aplica; la ejecucion es en la NPU integrada del SoC AX650/AX650N.
- Despliegue: binarios ARM64 precompilados en `bin/` (`llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`) con scripts `run.sh` y `bench.sh`; requiere las librerias de sistema de la placa (`/soc/lib`) para el backend `ggml-axera`.
- Latencia y throughput: 1.378,7 ms de TTFT y 77,73 tok/s en multimodal; 87,87 tok/s en texto puro; degradacion a 38,73 tok/s a 7.680 tokens de profundidad.
- Parada del servicio: se debe usar `Ctrl+C` (SIGINT) para liberar recursos de NPU y CMM de forma completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| SmolVLM2-256M-Video-Instruct-AX650-llama.cpp | 162.974.016 | 8192 en configuracion de prueba | Apache-2.0 | NPU AX650/AX650N via `ggml-axera` | Adaptacion para NPU; rendimiento medido en placa |
| HuggingFaceTB/SmolVLM2-256M-Video-Instruct | 162.974.016 | no disponible | Apache-2.0 | GPU/CPU via transformers | Modelo base upstream; sin backend de NPU |
| SmolVLM2-500M-Video-Instruct | no disponible en la informacion suministrada | no disponible | Apache-2.0 (upstream) | GPU/CPU | Variante de mayor tamano de la misma familia |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que la comparacion se limita a parametros, licencia y modo de ejecucion.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles (`en`); el soporte de otros idiomas no esta garantizado.
- El tamano de 162.974.016 parametros limita la calidad de razonamiento, conocimientos y seguimiento de instrucciones frente a VLM de miles de millones de parametros; el autor solo reporta pruebas de OCR y descripcion de una imagen.
- Riesgo de alucinacion en descripciones visuales y en OCR, especialmente con texto pequeno o imagenes de baja calidad; no se publican tasas de error.
- El rendimiento decodificacion cae con el contexto: de 91,17 tok/s a 38,73 tok/s entre `d0` y `d7680`.
- La cuantizacion Q8_0 y el modo ViT INT8 son aproximaciones; el autor afirma equivalencia de exactitud en OCR en su prueba, pero es una unica medicion.
- Licencia Apache-2.0: permisiva para uso comercial, sin restricciones especificas adicionales en la informacion disponible, pero conviene revisar el `LICENSE` del repositorio y el del modelo upstream.
- El despliegue depende de binarios ARM64 precompilados (`38fc17d0e`) y del backend `ggml-axera`; no se documenta en la informacion disponible la compatibilidad con versiones mas recientes de llama.cpp ni con otras plataformas.
- El repo registra 0 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y validaciones externas es muy reducido.
- La API compatible con OpenAI se expone por HTTP en el puerto configurado; no se documentan en la informacion disponible controles de autenticacion, rate limiting ni seguridad de red.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/SmolVLM2-256M-Video-Instruct-AX650-llama.cpp
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
