# johnlockejrr/Qwen3.8-Flash-Next-HGN

## Resumen

Qwen3.8-Flash-Next-HGN es un paquete de pesos en formato nativo Halogen `.hgn` (v2) derivado del modelo oficial Qwen/Qwen3.8-Flash-Next de Qwen/Alibaba, publicado en BF16. Lo desarrolla el usuario johnlockejrr como reempaquetado para el runtime halogen-flash-server, no como un modelo nuevo: la arquitectura, los pesos subyacentes y los terminos de licencia provienen de Qwen. La conversion se realizo con la herramienta bf16-to-hgn 0.1.0 (build CUDA) bajo el perfil v2 y la politica de cuantizacion `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (torre de vision) y decodificacion especulativa mediante una cabeza MTP (multi-token prediction) embebida en el checkpoint principal. El paquete incorpora ademas una tabla de lookup n-gram obligatoria y un sidecar de vision opcional. El objetivo es permitir el despliegue del modelo en el ecosistema Halogen, que no es compatible con Transformers, vLLM ni llama.cpp.

Es relevante para quienes ya operan halogen-flash-server y necesitan pesos que provengan directamente del snapshot BF16 oficial (incluyendo MTP, vision y n-gram), en lugar de sidecars HGN extraidos de importaciones GGUF previas. El repositorio ocupa 118,8 GB y la descarga completa ronda los 111 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP embebido y torre de vision (arquitectura Qwen3.8-Flash-Next) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero la cifra no figura en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Halogen v2: I4R (expertos enrutados), HT4 (matrices densas HT y LM head), Q6G64 (mixers hyper-connection), Q4C-P (embeddings y proyecciones pequenas), Q8G64 (matrices densas/mixer del MTP), BF16 (vision), FP8G (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el campo license del repo) |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con atencion estandar y capacidades multimodales; esta ficha no dispone de detalles sobre el numero de capas, dimension oculta, numero de expertos ni regimen de enrutamiento. El paquete HGN preserva la arquitectura original y solo altera la representacion numerica de los pesos. La innovacion tecnica del lado del empaquetado es la integracion de la cabeza MTP (multi-token prediction, usada para decodificacion especulativa) dentro de `model.hgn`, sin fichero `mtp.hgn` separado, y la inclusion de una tabla de lookup n-gram como fichero propio que el runtime pagina en memoria.

El proceso de conversion parte de los safetensors BF16 oficiales (131 shards) y aplica cuantizacion RTN con esquemas trellis/Q4C-P/I4R. La verificacion (`verify`) reporto `provenance_attested: true` y coincidencia exacta de los tensores de vision con BF16 (copia en crudo); los tensores cuantizados presentan el error de reconstruccion habitual frente a BF16, que no constituye una medida de calidad de inferencia. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, RLHF/DPO ni proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional (heredados del modelo base Qwen3.8-Flash-Next).
- Procesamiento de vision: la torre de vision se activa con `HALOGEN_VISION_TOWER=1` y se sirve desde el sidecar BF16.
- Decodificacion especulativa mediante la cabeza MTP embebida, que acelera la generacion en el runtime Halogen.
- Aceleracion por tabla de lookup n-gram (fichero obligatorio junto al checkpoint).
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/v1/responses`) a traves de halogen-flash-server.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Despliegue self-hosted en hardware de memoria unificada: el paquete esta pensado para hosts tipo Strix Halo que puedan mantener residentes los ~62 GiB del checkpoint y mapear la tabla n-gram; encaja en escenarios de inferencia local con requisitos de privacidad.
- Servicio de chat con API OpenAI-compatible: al exponer `/v1/chat/completions` en el puerto 8731, se puede conectar directamente a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Procesamiento de documentos con imagenes: activando la torre de vision se pueden enviar capturas, diagramas o paginas escaneadas junto a texto para tareas de extraccion y resumen multimodal.
- Generacion acelerada de texto largo: la cabeza MTP y la tabla n-gram reducen el coste por token en cargas de generacion extensa, util para sintesis de informes o resumenes de documentos largos.
- Evaluacion comparativa de cuantizaciones: al ser una recuantizacion verificada de BF16 con manifiesto de procedencia, sirve para medir el impacto de la politica Halogen v2 frente al modelo original en tareas concretas.
- Entornos aislados con Podman o Docker: el montaje read-only del directorio de modelos y el contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.19.1` facilitan despliegues reproducibles en infraestructura con passthrough de GPU AMD (`/dev/kfd`, `/dev/dri`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta que la verificacion de conversion completo con `provenance_attested: true` y que los tensores de vision coinciden exactamente con BF16; no incluye metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni cifras de latencia o throughput.

## Requisitos de hardware

- Descarga completa: aproximadamente 111 GiB (`model.hgn` 62,11 GiB, tabla n-gram 47,68 GiB, vision 0,84 GiB, mas tokenizer y metadatos).
- Checkpoint residente: unos 62 GiB, mas espacio para la tabla n-gram mapeada en memoria y la KV cache del runtime.
- Hardware objetivo: hosts dedicados con memoria unificada de clase Strix Halo; no esta pensado para GPU de consumo con VRAM discreta convencional.
- Conversion: el autor indica GPUs de clase RTX 3090 con backends CUDA para HT, I4R y Q4C-P (solo afecta a la generacion del paquete, no a la inferencia).
- Despliegue: exclusivamente mediante halogen-flash-server (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.19.1`) o runtime Halogen equivalente. No carga en Transformers, vLLM, llama.cpp ni Ollama.
- Aceleracion GPU en contenedor: Podman con `--device /dev/kfd --device /dev/dri --group-add keep-groups`; en Docker, `--group-add video --group-add render`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-HGN (este) | no disponible (MoE) | no disponible | `.hgn` (Halogen v2) | qwen-community-1.0 | halogen-flash-server |
| Qwen/Qwen3.8-Flash-Next (BF16 original) | no disponible (MoE) | no disponible | safetensors BF16 | qwen-community-1.0 | Transformers, vLLM, TGI y otros |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible (MoE) | no disponible | `.hgn` | qwen-community-1.0 | halogen-flash-server |

La diferencia principal frente al original es el formato y la cuantizacion: este paquete reduce el peso del checkpoint respecto a BF16 y anade MTP, vision y n-gram procedentes del snapshot oficial, a cambio de perder compatibilidad con el ecosistema estandar. Frente al paquete de referencia de peonist-ai, la model card destaca que aqui los componentes auxiliares no provienen de sidecars extraidos de GGUF.

## Limitaciones y advertencias

- Incompatibilidad total con Transformers, vLLM, llama.cpp y herramientas equivalentes: solo funciona en halogen-flash-server o runtime Halogen.
- La tabla n-gram (`qwen38-flash-next-ngram.hgn`) es obligatoria y debe mantenerse junto al checkpoint con su nombre actual.
- El fichero de checkpoint se llama `model.hgn`, no `qwen38-flash-next-v2.hgn`; algunos despliegues Halogen que autodetectan el nombre estandar pueden requerir renombrarlo.
- La cuantizacion introduce error de reconstruccion frente a BF16 en los tensores comprimidos (I4R, HT4, Q6G64, Q4C-P, Q8G64); no es equivalente bit a bit al checkpoint del publicador.
- El autor advierte que la compatibilidad de formato no implica equivalencia con el checkpoint stock del publicador, ya que la politica del conversor Halogen se calibra de forma independiente.
- Licencia qwen-community-1.0: es necesario revisar `LICENSE` en el repositorio del modelo base para condiciones de uso comercial y restricciones adicionales.
- Riesgo de alucinacion, sesgos conocidos y limitaciones idiomaticas: no disponibles en la informacion proporcionada; deben evaluarse sobre el modelo base.
- El repositorio tiene 609 descargas y 1 like, con actualizacion reciente (noviembre de 2026); el soporte de la comunidad es limitado.
- El consumo de memoria (~111 GiB de descarga, ~62 GiB residentes mas n-gram y KV) excluye su uso en estaciones de trabajo convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen3.8-Flash-Next-HGN
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Conversor bf16-to-hgn: https://github.com/Quat3rnion/bf16-to-hgn
- Organizacion peonist-ai: https://github.com/peonist-ai
- Paquete Halogen de referencia: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.19.1
