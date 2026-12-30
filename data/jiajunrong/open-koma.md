# JiajunRong/open-koma

## Resumen

open-koma es un harness de generacion y diseno de video local publicado por JiajunRong (usuario jjjjjjjjnnjnn en GitHub), orientado a GPUs de 8 GB de VRAM. No es un modelo de pesos: el repositorio de Hugging Face declara explicitamente "Weights bundled here: None (0 bytes)" y contiene unicamente codigo fuente, esquemas, placas originales CC0 y tests offline. El proyecto se presenta como "Local Wish-to-Video & Video Design harness for 8 GB GPUs" y su pipeline_tag es `text-to-video`.

Tecnicamente propone un grafo de planos ("shot graph") en biblioteca estandar pura, contratos de Video Design en 6 etapas, un servidor MCP con 8 herramientas y criticos "fail-closed" que auditan la salida generada. La version etiquetada es v0.6.0a0, con mejoras no liberadas de v0.6.1, y la licencia declarada es Apache-2.0. Es relevante ahora porque plantea una alternativa de orquestacion local sin alquiler de API, con puertas de calidad automatizadas y compatibilidad con flujos ComfyUI sobre hardware de consumo.

El modelo no publica parametros, arquitectura de red ni ventana de contexto: el objeto distribuido es el codigo del harness, que delega la generacion real en backends de video externos (el README menciona gating Apache-2.0 sobre `wan22*` y barreras `/free` de ComfyUI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (harness de orquestacion de video; no distribuye red neuronal) |
| Parametros totales | No disponible (0 bytes de pesos en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh, de, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (sin pesos empaquetados) |

## Arquitectura y entrenamiento

El repositorio no incluye un modelo entrenado. Lo que se distribuye es un sistema de software con varios componentes descritos en la model card: un grafo de planos implementado en biblioteca estandar pura, contratos de "Video Design" en 6 etapas, un servidor MCP de 8 herramientas y criticos de validacion con comportamiento fail-closed. En la version v0.6.0a0 se retiraron 30 fachadas de compatibilidad heredadas y se reconectaron `koma_h3/`, `scripts/` y `tests/` a modulos canonicos, con `legacy_loc` de 49.625 lineas y `v3_loc` de 15.183.

Entre las piezas tecnicas citadas destacan `scripts/wish.py` conectado por defecto a `v3` mediante `ModeAFunnelRunner` y `rehearse_shot_graph_pacing`, con ruta `--legacy` opcional; las puertas `real_video_gate.py` y `continuity_edit_gate.py`, que aplican auditoria anti-slideshow con IRLS afines de 6 grados de libertad, antialias gaussiano dual, compilacion de prompts con conciencia de negacion en EN/ZH y comprobaciones de linea temporal, saltos de corte y "audio cliff"; y `ChainedWindowPlanner` con traspasos Frame-0, planificacion de inserciones de 56 fotogramas y adaptador de marcadores `<Picture 1..N>`. No se documentan datos de entrenamiento, tokens, RLHF ni DPO porque no hay entrenamiento de red asociado.

## Capacidades

- Orquestacion de generacion de texto a video ("wish-to-video") sobre backends externos, con planificacion de grafo de planos.
- Contratos de Video Design en 6 etapas y ejecucion de `scripts/wish.py` con ruta v3 por defecto.
- Servidor MCP con 8 herramientas para integrar el harness en flujos de agentes.
- Criticos y puertas de calidad automatizadas: auditoria anti-slideshow, continuidad entre planos, deteccion de jump cuts, comprobacion de cadencia y de audio cliff.
- Auditoria de estilo de animacion: `audit_cel_ping_pong_vs_limited_cadence()`, `audit_seam_sharpness_step()`, `audit_motion_coupled_sharpness_drop()` y `evaluate_cadence_against_plan()`.
- Validacion de mezcla de audio declarativa (`comedy_mix_spec.py`) con BGM, cortes J/L y envolvente de ducking coseno.
- Soporte de cuatro idiomas declarados (en, zh, de, ja) en la metadata del repositorio.
- Integracion con ComfyUI mediante barreras `/free` y planificador de ventanas encadenadas.
- Paquete de regresion `koma-bench` con 13 pruebas y 780 tests de CPU.

## Casos de uso

- Produccion local de video anime en GPU de 8 GB: el harness planifica el grafo de planos y encadena ventanas para generar cortes sobre una RTX 5060 de 8 GB, como se muestra en las galerias `gallery-05..08`.
- Automatizacion de cortes encadenados: `ChainedWindowPlanner` gestiona traspasos Frame-0 y planos de recurso de 56 fotogramas, util para secuencias largas sin regenerar todo el plano.
- Control de calidad previo a publicacion: las puertas `real_video_gate.py` y `continuity_edit_gate.py` detectan slideshows, saltos de corte y discontinuidades de audio antes de liberar el material.
- Integracion en agentes mediante MCP: las 8 herramientas del servidor MCP permiten que un agente planifique, ejecute y audite videos desde un mismo entorno.
- Edicion de continuidad en ComfyUI: el adaptador de marcadores `<Picture 1..N>` y las barreras `/free` permiten sustituir planos manteniendo coherencia temporal y de personaje.
- Validacion de mezcla sonora en piezas de comedia: `comedy_mix_spec.py` comprueba limites de BGM, cortes J/L y atenuacion por ducking antes de renderizar.
- Regresion en CI: `koma-bench` (13/13 PASS) y los 780 tests de CPU permiten verificar cambios en el pipeline sin GPU.
- Cumplimiento de licencias en pipelines: el modo `--apache-only` restringe el uso a componentes compatibles con Apache-2.0, filtrando backends `wan22*`.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Tests de CPU | 780/780 PASS |
| `koma-bench` | 13/13 PASS |
| Critico AWE | 0.0 |
| Auditoria `shot_acting` (chibi-static-thor-v2) | 3/6 a 5/6 |
| InsightFace | Cero dependencia |

No se han publicado resultados de benchmarks de calidad de video (FVD, VBench, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- Objetivo declarado: GPUs de 8 GB de VRAM; la demo pura local se ejecuta en una RTX 5060 de 8 GB.
- La generacion real depende del backend de video externo configurado; el harness no incluye pesos, por lo que la VRAM final la determina el modelo de difusion o video elegido.
- GPU recomendadas: no disponible; el unico dato concreto es RTX 5060 de 8 GB para los cortes locales.
- Cabe en GPU de consumo: si, segun la documentacion, con 8 GB de VRAM.
- Opciones de despliegue: ejecucion local via `scripts/wish.py`, servidor MCP propio e integracion con ComfyUI (barreras `/free`).
- Latencia y throughput: no disponible. La demo de 1280x720, 106 fotogramas a 12 fps (8,80 s) se reparte en 50 fotogramas dorados y 56 fotogramas locales.

## Comparativa con modelos similares

| Proyecto | Tipo | Pesos incluidos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-koma | Harness de orquestacion de video | No (0 bytes) | No disponible | Apache-2.0 | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: sin backend de video configurado no genera nada; el repositorio solo aporta codigo, esquemas y tests.
- Riesgo de alucinacion no aplicable al harness, pero si a los modelos de video subyacentes que se conecten.
- Las previsualizaciones `gallery-05..08` son fan-art de mascota comunitaria y no se relicencian bajo Apache-2.0; su uso comercial esta restringido segun `THIRD_PARTY_LICENSES.md`, seccion 6.
- La version publicada es v0.6.0a0 (alfa) y parte de las mejoras descritas (v0.6.1) figuran como no liberadas.
- El modo `--apache-only` limita los backends permitidos (`wan22*` quedan bloqueados), lo que puede reducir opciones de generacion.
- Cobertura linguistica declarada en metadata (en, zh, de, ja) sin evaluacion publicada de calidad por idioma.
- Sin metricas de calidad de video ni de latencia publicadas; el rendimiento depende por completo del backend elegido y de la GPU.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, con tamano de 0,0 GB: adopcion y soporte comunitario minimos.

## Enlaces

- Hugging Face: https://huggingface.co/JiajunRong/open-koma
- Repositorio de codigo: https://github.com/jjjjjjjjnnjnn/open-koma
- Licencia: https://github.com/jjjjjjjjnnjnn/open-koma/blob/main/LICENSE
- Changelog: https://github.com/jjjjjjjjnnjnn/open-koma/blob/main/CHANGELOG.md
- Licencias de terceros: https://github.com/jjjjjjjjnnjnn/open-koma/blob/main/THIRD_PARTY_LICENSES.md
- Demo principal: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/hero-live-demo.webp
- Galeria 01: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-01-rooftop-train.webp
- Galeria 02: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-02-shoulder-turn.webp
- Galeria 03: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-03-ribbon-wind.webp
- Galeria 04: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-04-smile-4k.webp
- Galeria 05: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-05-local-zap-chain.webp
- Galeria 06: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-06-local-chase-rl.webp
- Galeria 07: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-07-local-parry-afro.webp
- Galeria 08: https://huggingface.co/JiajunRong/open-koma/resolve/main/docs/images/gallery-08-local-boop-finale.webp
