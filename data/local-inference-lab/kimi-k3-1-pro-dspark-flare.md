# local-inference-lab/kimi-k3.1-pro-dspark-flare

## Resumen

Kimi K3.1 Pro con DSpark para Flare es un paquete de despliegue firmado que combina el modelo base Kimi K3.1 Pro (desarrollado originalmente por Moonshot AI) con el borrador especulativo Inferact DSpark, empaquetado por Local Inference Lab para el runtime Hyperflare/Flare. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada para inferencia multi-GPU de gran escala sobre hardware Blackwell (arquitectura GB202), con pesos en BF16 y decodificacion especulativa integrada.

El objetivo del paquete es servir hasta ocho peticiones concurrentes (con cuatro ranuras de imagen simultaneas) en un unico host Linux x86-64 equipado con dieciseis GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, conectadas en cuatro rangos consecutivos por conmutador PCIe Gen5. La version v6 que nos ocupa incorpora optimizaciones sin perdida (bit-exactas en BF16) sobre el prefill y el decode, con mejoras de rendimiento respecto a las versiones v4 y v5 anteriores.

La relevancia de esta ficha es doble: por un lado documenta un caso real de despliegue de un modelo de gran tamano con paralelismo tensorial TP16 y paralelismo de contexto DCP8; por otro, ilustra el estado del arte en tecnicas de decodificacion especulativa (DSpark) y de gestion de cache KV para contextos de hasta 1.048.576 tokens. El repositorio ocupa 1.486,5 GB y el recuento de parametros reportado por safetensors es de 68.933.243, dato que no es coherente con el volumen del repositorio y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE y atencion KDA (segun referencias del model card a capas KDA y ventanas MoE); detalles completos no disponibles |
| Parametros totales | 68.933.243 reportados por safetensors (dato no coherente con el tamano del repo de 1.486,5 GB; no disponible el dato fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`max_model_len`) en la configuracion Vision TP16 |
| Tipos de cuantizacion | Pesos BF16 (lossless); tag 8-bit; opcion `--online-mxfp8-scope kda-input` con atencion, MoE, vision y routing en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia personalizada, etiquetada como `other`); consultar el fichero LICENSE del repositorio |
| Formato de pesos | safetensors; runtime propietario Flare (libreria `flare`) |

## Arquitectura y entrenamiento

El paquete se apoya en el modelo base Kimi K3.1 Pro de Moonshot AI, sobre el que se anade el borrador especulativo Inferact DSpark. La model card menciona explicitamente capas KDA (atencion con decodificacion lineal, presumiblemente) y ventanas MoE, lo que sugiere una arquitectura hibrida con mezcla de expertos y mecanismos de atencion eficiente. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base original y no se incluye en esta ficha.

La innovacion tecnica destacable de este paquete es la integracion de decodificacion especulativa DSpark con `--mtp-draft-tokens 7`, junto con un conjunto de optimizaciones de sistema: `flashinfer#153` (buffer `assembled` auto-retirante y all-gather `ce_local` canalizado), `hyperflare-recipes#63` (push de historial DCP8 con posted-write de 2 saltos consciente del conmutador, -34,4% en `prefill4096`), `hyperflare-recipes#62` (prefill con row-sharding hasta 1024 tokens) y `hyperflare-recipes#71` (stream auxiliar `_mix` y encadenamiento de gather `sm_local` entre ventanas MoE y fronteras de capa KDA). Ademas, se activa PCIe Relaxed Ordering y colectivos all-push de 4 conmutadores. El resultado es un prefill 100% bit-exacto en BF16 en todas las longitudes de prompt (8K a 128K).

## Capacidades

- Generacion de texto conversacional y de respuesta a preguntas, con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de vision de alta resolucion (`vision65536`), con hasta cuatro ranuras de imagen concurrentes y hasta 65.536 imagenes de alta resolucion por peticion segun la model card.
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI (`/v1/chat/completions`, parametro `tool_choice`).
- Servicio concurrente de hasta ocho peticiones simultaneas (`--max-concurrency 8`), configurable a 4 o 1.
- Decodificacion especulativa con borrador DSpark (7 tokens de borrador por defecto) para acelerar la generacion.
- Razonamiento multi-paso y agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: gracias a su contexto de 1.048.576 tokens, el modelo puede ingerir informes completos, expedientes o bases de codigo de gran tamano en una sola peticion sin truncamiento, lo que resulta adecuado para tareas de resumen y extraccion sobre corpus largos.
- Atencion al cliente automatizada de alta concurrencia: con ocho peticiones concurrentes y un decode agrupado de 375,67 tok/s (93,92 tok/s por peticion), el despliegue puede sostener un servicio conversacional multi-turno con latencias predecibles.
- Procesamiento de imagenes en pipelines de inspeccion o documentacion: las cuatro ranuras de vision concurrentes y el soporte `vision65536` permiten clasificar, describir o extraer datos de imagenes de alta resolucion dentro de un flujo automatizado.
- Generacion de codigo y asistencia a desarrolladores: el soporte de tool calling y la API compatible con OpenAI facilitan su integracion en asistentes de IDE o pipelines de CI/CD que invoquen herramientas externas (ejecucion de tests, consulta de repositorios).
- Analisis de codigo base completo: con contexto de un millon de tokens, el modelo puede revisar repositorios enteros, detectar dependencias cruzadas y proponer refactorizaciones con vision global del proyecto.
- Investigacion y sintesis bibliografica: el modelo puede procesar grandes volumenes de articulos y patentes en una sola sesion, generando resumenes comparativos y tablas de evidencia.
- Despliegue on-premise de alta seguridad: al ejecutarse en un unico host con GPU locales y pesos firmados verificados en el arranque (`publisher.json`), encaja en entornos con requisitos de soberania de datos donde no se permite enviar informacion a APIs externas.

## Benchmarks y rendimiento

Los datos publicados corresponden a rendimiento de inferencia (no a benchmarks de calidad como MMLU o HumanEval), medidos sobre 16 GPU RTX PRO 6000 Blackwell de 96 GB con driver 620.70.10 y PCIe Relaxed Ordering activado.

| Metrica | Resultado | Notas |
|---|---:|---|
| Prefill 8K sin cache (7.517 tok, media) | 4.716,8 tok/s (1,59 s TTFT) | +1,5% vs v5; 100% lossless BF16 |
| Prefill 16K sin cache (14.927 tok, media) | 4.752,6 tok/s (3,14 s TTFT) | +2,1% vs v5; pico 4.791,0 tok/s |
| Prefill 32K sin cache (29.557 tok, media) | 4.825,8 tok/s (6,12 s TTFT) | +3,4% vs v5; +41,2% vs v4 |
| Prefill 64K sin cache (59.007 tok, media) | 4.903,5 tok/s (12,03 s TTFT) | +2,4% vs v5; pico 4.906,0 tok/s |
| Prefill 128K sin cache (117.907 tok, media) | 4.863,6 tok/s (24,24 s TTFT) | Escalado plano hasta 128K (-0,8% vs 64K) |
| Decode concurrente 8 peticiones (agrupado, 3 semillas) | 375,67 tok/s agrupado; 93,92 tok/s por peticion | Pico de lote 402,46 tok/s |
| Vision TP16 (`vision65536`) | 2.161 paginas KV; 2.212.864 slots de token KV; 108 snapshots | `max_model_len=1.048.576` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el despliegue de referencia utiliza 16 GPU de 96 GB (1.536 GB de VRAM total). El repositorio ocupa 1.486,5 GB, por lo que se recomienda reservar aproximadamente 1,55 TB para la instalacion y el espacio de trabajo de descarga.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Workstation (96 GB) en configuracion de 16 unidades conectadas mediante cuatro conmutadores PCIe Gen5. No se documenta compatibilidad con A100, H100 ni otras familias.
- GPU de consumo: no cabe en ninguna GPU consumer; el despliegue minimo documentado es de 16 GPU profesionales.
- Opciones de despliegue: runtime propietario Flare (CLI `flare` compilada desde `NVIDIA/hyperflare-inference` en el commit `da752e07` o posterior), con requisitos de Rust 1.95, C/C++, CMake, `protoc` y cabeceras OpenSSL. Probado sobre CUDA 13.5 / driver 620.70.10 y toolkit CUDA 13.2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de sistema recomendados: `NVreg_EnablePCIERelaxedOrderingMode=1`, `ulimit -Sn 65536`, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, sin `NCCL_GRAPH_FILE`.
- Latencia y throughput: TTFT de 1,59 s para 8K, 3,14 s para 16K, 6,12 s para 32K, 12,03 s para 64K y 24,24 s para 128K. Decode agrupado de hasta 402,46 tok/s en pico.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones comparables de modelos alternativos en la informacion proporcionada. La comparativa se limita a las versiones previas del mismo paquete:

| Version | Prefill 32K (tok/s) | Prefill 64K (tok/s) | Notas |
|---|---:|---:|---|
| v4 | 3.416,8 | no disponible | Referencia anterior |
| v5 | 4.667,8 | 4.790,7 | Optimizaciones previas |
| v6 (esta ficha) | 4.825,8 | 4.903,5 | Row-shard BF16, DCP8 2-hop, RO=1 |

Comparativa con modelos de la misma categoria (mismo tamano o misma tarea): no disponible.

## Limitaciones y advertencias

- El recuento de parametros reportado por safetensors (68.933.243) es incoherente con el tamano del repositorio (1.486,5 GB); no debe usarse como referencia fiable del tamano real del modelo.
- El despliegue requiere hardware muy especifico (16 GPU Blackwell de 96 GB) y un runtime propietario (Flare) sin soporte documentado para ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- La licencia `kimi-k3.1-pro` es personalizada y esta etiquetada como `other`; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- Los pesos estan firmados y el runtime verifica la firma contra `publisher.json` en el primer arranque; modificaciones locales de los pesos o del paquete pueden invalidar la verificacion.
- No se documentan idiomas soportados ni evaluaciones multilingues, por lo que el rendimiento fuera del ingles es desconocido.
- No se han publicado evaluaciones de sesgos, alucinacion o robustez para este paquete; se desconoce el comportamiento en dominios sensibles.
- La informacion sobre capacidades de razonamiento multi-paso, modo thinking y agentes no esta confirmada en la documentacion disponible.
- El rendimiento medido depende de ajustes de sistema concretos (PCIe Relaxed Ordering, driver 620.70.10, topologia de cuatro conmutadores); desviarse de ellos puede reducir el throughput de forma significativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-inference-lab/kimi-k3.1-pro-dspark-flare
- Tag fijado de la version v6: https://huggingface.co/local-inference-lab/kimi-k3.1-pro-dspark-flare/tree/kimi-k31-dspark-tp16-dcp8-c8-kda-v6
- Runtime Hyperflare/Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Modelo base Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo base con DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Fichero de firma del publicador: https://huggingface.co/local-inference-lab/kimi-k3.1-pro-dspark-flare/resolve/gb202/publisher.json
