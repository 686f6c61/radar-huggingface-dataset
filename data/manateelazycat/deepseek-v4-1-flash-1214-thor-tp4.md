# manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4

## Resumen

DeepSeek-V4.1-Flash-1214-Thor-TP4 es un paquete de artefactos derivado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `manateelazycat` bajo el identificador `cloud.lazycat.aipod.deepseek-v41-1214-tp4`. No es un modelo entrenado desde cero, sino una redistribución pre-fragmentada en tensor parallelism de 4 vías (TP=4) optimizada para un clúster de 4 unidades NVIDIA Jetson AGX Thor (T5000) interconectadas mediante un conmutador óptico de 4 x 25 GbE (100 GbE agregados). El paquete incluye los 48 shards oficiales del modelo base, una capa de superposición denominada Scheme A1 Uncensored, pesos multimodales de visión y vídeo, y un runtime ARM64 CUDA para `sm_110a`.

El modelo es multimodal (pipeline `image-text-to-text`) y combina cuantizaciones FP8 y MXFP4, además de componentes propietarios del ecosistema DeepSeek como Engram y CFMLP. La relevancia actual es acotada: se trata de un despliegue de nicho para hardware edge de NVIDIA (Jetson Thor) con interconexión óptica, empaquetado como `.lpk` para LazyCat AI Pod, y con una capa "uncensored" que modifica 124 tensores de proyección residual. El repositorio ocupa 528,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con componentes Engram y CFMLP; sharding TP=4 sobre 4 x Jetson AGX Thor |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, MXFP4 (aceleración solo del drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards base + 1 shard de superposición A1 + pesos de visión), más artefactos binarios propietarios (`.dsw`, `.bin`, `.lpk`, `.tar.gz`) |

## Arquitectura y entrenamiento

La información disponible describe el empaquetado y el runtime, no el entrenamiento del modelo base. El checkpoint se compone de 48 shards safetensors oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (shards `model-00001..00046-of-00048` en `checkpoint/` y `model-00047..00048-of-00048` en `engram/`), más una superposición independiente `openuncensored-1214-a1-patch.safetensors` de 124 tensores de proyección residual y 1,58 GiB. Se incluye un `safetensors-layout.json` que mapea los tensores base y los 124 tensores de la superposición A1.

El motor de inferencia es un port de `Picom-code/pico-dgx-ds4` (variante `ds41f-4xgx10-switchless`) a Thor `sm_110a` con colectivos ópticos zero-copy (`/dev/mgbe_zc`). Entre las innovaciones técnicas declaradas figuran: atención dispersa PTX nativa Blackwell `sm_110a` con formatos E2M1/E4M3, allreduce MXI6 HC de ancho bajo, prefill mHC con `L2::evict_first`, allgather de 256 bits `v4.u64`, decodificación especulativa DSpark de 7 borradores en una sola pasada sin pérdida, PLD por consenso, omisión condicional de `cf_mlp`, auto-reparación de topología FEC y L2/L3 del enlace óptico, y un sidecar multimodal de visión y vídeo habilitado por defecto. No se proporcionan datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (visión y vídeo habilitados por defecto mediante el sidecar `vision/`).
- Procesamiento de imágenes y vídeo con procesador y tokenizador incluidos en `vision/`.
- Decodificación especulativa con 7 borradores (DSpark) y PLD por consenso para reducir latencia.
- Componentes Engram (hashmap compartido `engram_hashmap.bin`) y CFMLP (`cfmlp_cml.bin`) para mecanismos de memoria y cómputo condicional.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Despliegue edge multimodal en clúster de 4 Jetson AGX Thor: el paquete está pre-fragmentado en TP=4 y listo para instalar como `.lpk`, por lo que permite servir un modelo multimodal de gran tamaño en hardware embebido sin re-sharding manual.
- Procesamiento de vídeo en el borde: el sidecar de visión y vídeo habilitado por defecto permite análisis de flujo de vídeo local en entornos con conectividad limitada, usando el conmutador óptico de 100 GbE para los colectivos entre nodos.
- Investigación sobre decodificación especulativa: el runtime incluye DSpark de 7 borradores y PLD por consenso, útil para medir ganancias de latencia en hardware Blackwell `sm_110a`.
- Evaluación de capas "uncensored": la superposición A1 de 124 tensores permite comparar el comportamiento del modelo base frente a la variante modificada en tareas de seguridad y alineamiento.
- Auditoría de motores de inferencia personalizados: el paquete incluye un bundle de código fuente verificable (`deepseek41-1214-tp4-source-0.1.17.tar.gz`), adecuado para revisar implementaciones PTX, colectivos ópticos y auto-reparación de red.
- Prototipado de asistentes multimodales en entornos aislados: al ser un paquete autocontenido con runtime ARM64 y plano de control estático en Go, se puede desplegar en redes air-gapped sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 528,9 GB y está diseñado para repartirse entre 4 nodos (aproximadamente 132 GB por nodo, aunque la distribución real por rank no se detalla).
- GPU recomendadas: 4 x NVIDIA Jetson AGX Thor (T5000), con CUDA `sm_110a` (Blackwell). No hay soporte declarado para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPU de consumo; el runtime es específico para ARM64 CUDA `sm_110a`.
- Opciones de despliegue: paquete `.lpk` de LazyCat AI Pod, runtime ARM64 `deepseek41-1214-tp4:runtime-0.1.17-arm64`, binarios de plano de control Go para linux-amd64 y linux-arm64. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Thor-TP4 | no disponible | no disponible | MIT | Hugging Face y ModelScope (repo de terceros) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Repositorio oficial citado como upstream |
| Picom-code/pico-dgx-ds4 (`ds41f-4xgx10-switchless`) | no disponible | no disponible | no disponible | Motor de inferencia de referencia para DGX |

No se dispone de datos de rendimiento ni de especificaciones de parámetros para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La superposición "Scheme A1 Uncensored" modifica 124 tensores de proyección residual; su efecto sobre seguridad, sesgos y alucinación no está documentado y debe evaluarse antes de uso en producción.
- El paquete depende de hardware muy específico (4 x Jetson AGX Thor, `sm_110a`, conmutador óptico 100 GbE) y de un runtime propietario; no es portable a GPUs convencionales.
- La licencia MIT se declara en la model card, pero el modelo base upstream y los binarios propietarios (`.dsw`, `.lpk`, runtime) pueden tener condiciones adicionales no reflejadas en este repositorio.
- No hay información sobre idiomas soportados, longitud de contexto ni calidad multilingüe.
- El repositorio tiene 0 descargas y 0 likes, y su creador es un usuario individual, no el equipo de DeepSeek; conviene verificar la integridad de los shards frente al repositorio oficial antes de confiar en ellos.
- El campo "Untouched" aplicado a los 48 shards oficiales es una afirmación del autor no verificada en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4
- Modelo base citado: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (referencia en la model card, sin URL explícita)
- Motor de referencia citado: `Picom-code/pico-dgx-ds4` (referencia en la model card, sin URL explícita)
- ModelScope: misma ID de repositorio citada en la model card, sin URL explícita
