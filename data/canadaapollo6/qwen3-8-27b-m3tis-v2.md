# CanadaApollo6/Qwen3.8-27B-M3TiS-v2

## Resumen

Qwen3.8-27B-M3TiS-v2 es un paquete de pesos publicado por CanadaApollo6 que empaqueta el checkpoint cuantizado EXL3 de 4,00 bpw de Qwen3.8-27B, un modelo denso vision-lenguaje de 27 mil millones de parametros desarrollado originalmente por Qwen, junto con un side-adapter opcional Block-Exit Ark-GDN V3 para inferencia de contexto largo. El paquete esta pensado para ejecutarse en el motor M3TiS sobre una unica GPU de consumo NVIDIA RTX 3090 con 24 GiB de VRAM, lo que lo convierte en una via practica para servir un modelo multimodal de 27B en hardware de gama alta domestica sin recurrir a GPUs de centro de datos.

La relevancia actual del bundle reside en su estrategia de gestion de la cache KV: el side-adapter Ark-GDN, de solo 24.028.416 parametros en BF16 (menos del 0,09 % del modelo base), adapta las 16 capas de atencion completa y deja intactas las 48 capas recurrentes nativas, apuntando a una retencion global de KV del 15 % con una rama Gated DeltaNet de coste O(1) para los bloques desalojados. Segun la model card, esto permite decodificar a 128K de contexto a 45,56 tok/s en una RTX 3090, frente a 14,91 tok/s con WHT-Q4 KV, y sostener 256K de contexto en modo serie a 30,39 tok/s, escenarios en los que BF16 KV y WHT-Q4 KV agotan la VRAM.

El repositorio ocupa 16,9 GB e incluye los dos shards safetensors del checkpoint EXL3, el encoder de vision, los ficheros de configuracion y tokenizacion, y el directorio `ark-gdn/` con el adaptador. La licencia declarada es Apache 2.0, heredada de los pesos upstream de Qwen y turboderp. El numero de parametros reportado por safetensors es de 8.430.253.296, coherente con un checkpoint cuantizado a 4 bits del modelo denso de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje con capas de atencion completa y capas recurrentes nativas (Gated DeltaNet); cuantizacion EXL3 |
| Parametros totales | 27B en el modelo base; 8.430.253.296 segun safetensors del checkpoint cuantizado |
| Parametros activos | No aplica (modelo denso, sin expertos enrutados) |
| Longitud de contexto | Hasta 128K con DFlash2 drafter; hasta 256K en modo serie sin drafter (segun model card) |
| Tipos de cuantizacion | EXL3 4,00 bpw (checkpoint incluido); KV cache con Ark-GDN, WHT-Q4 o BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parametros con capacidad vision-lenguaje: incorpora un encoder de vision y un decoder de lenguaje, y combina 16 capas de atencion completa con 48 capas recurrentes nativas basadas en Gated DeltaNet. El checkpoint incluido en este bundle es la cuantizacion EXL3 de 4,00 bpw publicada por turboderp en la rama `4.00bpw`, que preserva tanto los pesos del lenguaje como el encoder de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada.

La innovacion tecnica del bundle es el side-adapter Block-Exit Ark-GDN V3, destilado contra Qwen/Qwen3.8-27B con el adaptador LoRA Pi y distribuido en `ark-gdn/`. Consta de 24.028.416 parametros en BF16 (proyecciones) y FP32 (router y tensores de normalizacion), lo que representa menos del 0,09 % del modelo de 27B. Adapta exclusivamente las 16 capas de atencion completa, mantiene sin cambios las 48 capas recurrentes y aplica una rama Gated DeltaNet de coste O(1) sobre los bloques de KV desalojados, con un objetivo de retencion global de KV del 15 %. El bundle se complementa con el drafter DFlash2 (1.019,5 MiB) y el adaptador LoRA Pi para decodificacion especulativa y ajuste de comportamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Procesamiento de imagen y texto de entrada (pipeline `image-text-to-text`) mediante el encoder de vision incluido.
- Razonamiento y respuesta en contextos largos de hasta 128K tokens con el drafter DFlash2, y hasta 256K en modo serie.
- Decodificacion especulativa mediante el drafter DFlash2, que acelera la generacion en la RTX 3090.
- Gestion eficiente de cache KV con el side-adapter Ark-GDN, que permite sostener contextos largos en 24 GiB de VRAM.
- Ajuste de comportamiento mediante el adaptador LoRA Pi referenciado en el catalogo M3TiS.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal sobre documento largo: el modelo puede recibir imagenes de paginas escaneadas junto con texto y razonar sobre ellas en ventanas de hasta 128K tokens, gracias al encoder de vision y al side-adapter Ark-GDN que mantiene la cache KV dentro de los 24 GiB de la RTX 3090.
- Analisis de imagenes tecnicas con contexto extenso: para revision de planos, capturas de pantalla o diagramas acompanados de especificaciones textuales largas, el bundle permite una sola pasada de hasta 128K tokens sin fragmentar la entrada.
- Procesamiento de conversaciones de atencion al cliente con historial largo: la ventana de 128K con DFlash2 permite mantener el historial completo de un caso multi-turno y las imagenes adjuntas del cliente en una unica sesion.
- Despliegue local en estacion de trabajo con RTX 3090: el bundle esta calibrado para 24 GiB de VRAM y 64 GiB de RAM de sistema, lo que facilita prototipado y evaluacion en hardware de consumo sin depender de la nube.
- Investigacion sobre cache KV y contexto largo: el side-adapter Ark-GDN, con su retencion del 15 % y su rama Gated DeltaNet O(1), sirve como banco de pruebas reproducible para comparar estrategias de KV (Ark-GDN, WHT-Q4, BF16) en la misma GPU.
- Generacion de descripciones de imagen para catalogos o accesibilidad: el pipeline image-text-to-text permite producir texto descriptivo a partir de imagenes, con la posibilidad de anadir contexto textual largo en la misma llamada.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 incluido permite medir el impacto del speculative decoding en latencia y throughput sobre una RTX 3090 en escenarios de 128K.

## Benchmarks y rendimiento

La model card proporciona mediciones de decodificacion en una RTX 3090 con el side-adapter Ark-GDN, comparadas con WHT-Q4 KV y BF16 KV:

| Escenario | Contexto (tokens de prompt) | Throughput | Estado y KV cache | VRAM restante |
|---|---|---|---|---|
| Ark-GDN + DFlash2 | 129.003 (128K) | 45,56 tok/s | 2.188,8 MiB | 1,19 GiB |
| WHT-Q4 KV | 128K | 14,91 tok/s | 3.020,7 MiB | No disponible |
| BF16 KV | 64K o superior | No disponible | Agota memoria | No disponible |
| Ark-GDN, modo serie, sin drafter | 260.074 (256K) | 30,39 tok/s | 4.021,3 MiB | 0,43 GiB |
| BF16 KV y WHT-Q4 KV | 256K | No disponible | Agotan memoria | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB para el checkpoint EXL3 de 4,00 bpw con cache KV gestionada por Ark-GDN; BF16 KV agota la memoria a partir de 64K y WHT-Q4 KV a partir de 256K.
- GPU de referencia: NVIDIA RTX 3090 (24 GiB). No se documentan otras GPU en la model card.
- RAM de sistema: 64 GiB en la estacion de referencia, necesarios para la tabla de embeddings y los buffers del cargador.
- Almacenamiento: 16 GiB en NVMe para el bundle, mas espacio para drafter, adaptador y caches locales.
- Cabe en GPU de consumo: si, en RTX 3090; no se documenta compatibilidad con otras GPU de consumo.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`, `m3tis serve`) con API local en `http://127.0.0.1:8080`; soporte de `--ark-gdn`, `--no-drafter`, `--max-ctx` y `--ark-gdn-threshold-scale`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,56 tok/s a 128K con Ark-GDN y DFlash2; 14,91 tok/s con WHT-Q4 KV a 128K; 30,39 tok/s a 256K en modo serie sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-M3TiS-v2 | 27B (8,43B en safetensors cuantizados) | 128K con drafter; 256K en serie | EXL3 4,00 bpw, safetensors | Apache 2.0 | Hugging Face (43 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Pesos originales | Apache 2.0 | Hugging Face |
| turboderp/Qwen3.8-27B-exl3 | 27B | No disponible | EXL3 4,00 bpw | Apache 2.0 | Hugging Face (rama `4.00bpw`) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle esta calibrado explicitamente para Linux con RTX 3090 (24 GiB) y 64 GiB de RAM; no se documenta su funcionamiento en otras GPU, sistemas operativos o configuraciones.
- La ventana de 256K solo es viable en modo serie y sin el drafter DFlash2; con el drafter activo el limite practico es 128K en la RTX 3090.
- BF16 KV agota la memoria a partir de 64K y WHT-Q4 KV a partir de 256K, por lo que la eleccion de la estrategia de cache KV condiciona los contextos alcanzables.
- Reducir `--ark-gdn-threshold-scale` (por ejemplo a 0,85) conserva mas bloques KV globales y mejora el recall a costa de la velocidad de decodificacion.
- El side-adapter Ark-GDN solo adapta las 16 capas de atencion completa; las 48 capas recurrentes nativas no se modifican, lo que limita su alcance a la gestion de la cache KV global.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, cobertura idiomatica ni evaluaciones de calidad del modelo base en la informacion proporcionada.
- El repositorio tiene 43 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright upstream de Qwen y turboderp incluido en `LICENSE`.
- El modelo depende del motor M3TiS y de su ecosistema (drafter DFlash2, LoRA Pi); no se documenta compatibilidad con otros runners.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CanadaApollo6/Qwen3.8-27B-M3TiS-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint EXL3 de turboderp (rama `4.00bpw`): https://huggingface.co/turboderp/Qwen3.8-27B-exl3/tree/4.00bpw
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Adaptador LoRA Pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Herramienta ark-gdn: https://github.com/CanadaApollo6/ark-gdn
