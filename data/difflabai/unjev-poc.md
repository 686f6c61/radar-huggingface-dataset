# difflabai/unjev-poc

## Resumen

`difflabai/unjev-poc` es un checkpoint de investigacion (prueba de concepto, no apto para produccion) publicado por difflabai bajo licencia Apache-2.0. Se trata de una politica de computer-use que combina un generador y un critico de tipo GAN puro ("ParticleGAN") de apenas 19,43 M de parametros, entrenada sin recompensas de RL y sin perdida supervisada de acciones, que actua sobre un VLM congelado (`Hcompany/Holo-3.1-9B`) del que extrae mapas de atencion QKV en una unica pasada forward en BF16.

El modelo demuestra que una politica muy pequena, estrictamente libre de capas de normalizacion (sin LayerNorm, RMSNorm, BatchNorm, QK-Norm ni AdaLN) y entrenada solo con perdidas adversarial y de prior, puede controlar aplicaciones web no vistas, juegos zero-shot y un escritorio Linux en vivo a traves de NVIDIA NOCA a unos 5 acciones por segundo en una sola GPU. El bundle `model.pt` (86,4 MB) incluye generador EMA, critico y un prior ParticleGAN aprendido de 16.384 x 128, lo que permite reranking de particulas en test-time con K=16 argmax D.

Su relevancia actual es metodologica: explora alternativas a los agentes GUI basados en VLM autoregresivos grandes, con un coste de inferencia minimo y sin decodificacion autoregresiva, aunque con limitaciones explicitas de arquitectura y de datos documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE sin normalizacion ("zero-norm autobalancing MoE") con HNDL inline; generador GAN + critico D + prior ParticleGAN |
| Parametros totales | 19,43 M en el bundle (generador 11,90 M + critico 7,53 M + prior 2,10 M); el VLM base congelado Holo-3.1-9B se usa aparte |
| Parametros activos | 8,74 M por token en el generador (MoE) |
| Longitud de contexto | No disponible (secuencia interna de 610 tokens en el generador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pt` (bundle PyTorch con generador EMA, critico y prior) |

## Arquitectura y entrenamiento

El generador `UnjevSmHndlNoNormFullRes610Generator` (11,90 M de parametros, 8,74 M activos por token) es un transformer MoE con autobalanceo y sin ninguna capa de normalizacion en G ni en D. El critico `FullRes-609` (7,53 M) y un prior ParticleGAN aprendido de 16.384 x 128 (2,10 M) completan el bundle. La politica no genera tokens de forma autoregresiva: en una unica pasada forward en BF16 sobre `Hcompany/Holo-3.1-9B` (con `lm_head` eliminado, ~15,6 GiB de VRAM) extrae mapas de atencion QKV cross-modales (rejilla `attn_grid` de 18x30 = 540, `h_vis_grid` de 9x15, `h_txt` y `h_ans`) que alimentan al generador.

El entrenamiento (`unified_v20`) usa exclusivamente dos perdidas: adversarial (peso 1,0, penalizacion 1,0) y de prior. No hay perdida supervisada de acciones (cross-entropy, L1 ni MSE), ni RL, ni recompensas. El checkpoint corresponde a `wait-v6 @ step 40.000`. Los datasets citados en la model card son `martyn/unjev-md-qkv-cache`, `OS-Copilot/OS-Atlas-data`, `Aria-UI/Aria-UI_Data`, `yiye2023/GUIAct`, `xlangai/aguvis-stage2`, `OS-Copilot/ScreenSpot-v2`, `Writer/omniact` y `ServiceNow/ui-vision`; no se detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento. En inferencia se aplica reranking de particulas en test-time con K=16 argmax D.

## Capacidades

- Control de interfaz grafica (computer-use): genera acciones sobre pantalla a partir de instrucciones en lenguaje natural.
- Grounding vision-accion en una sola pasada: extrae atencion cross-modal del VLM congelado sin decodificacion autoregresiva.
- Generalizacion zero-shot a aplicaciones web no vistas y a juegos.
- Operacion sobre escritorio Linux en vivo mediante NVIDIA NOCA (entorno aislado en contenedor).
- Reranking de particulas en test-time (K=16 argmax D) para mejorar la seleccion de accion.
- Inferencia a ~5 acciones por segundo (5,51 FPS / 181,4 ms por paso con K=1; 4,91 FPS / 203,7 ms por paso con K=16) en una RTX A6000 a 960x576.
- Soporte de tool calling, agentes multi-paso, vision general, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas web repetitivas: el modelo puede rellenar formularios, buscar y pulsar botones en aplicaciones web no vistas, ejecutandose dentro del contenedor NOCA a ~5 acciones por segundo.
- Evaluacion de agentes GUI en investigacion: sirve como baseline ligero (19,43 M de parametros entrenables) para comparar politicas GAN frente a agentes VLM autoregresivos en suites como ScreenSpot-v2.
- Pruebas de regresion de interfaces: un agente que opera la UI de forma autonoma en un VM desechable permite detectar flujos rotos sin intervencion humana.
- Demostracion de entrenamiento sin RL ni supervisión de acciones: util como referencia reproducible para estudiar si las perdidas adversariales y de prior bastan para aprender politicas de control.
- Control de juegos zero-shot en entornos aislados: el modelo puede jugar a juegos no vistos dentro del contenedor, util para investigacion en generalizacion.
- Prototipado de pipelines de computer-use con VLM congelado: permite validar la extraccion de mapas QKV de Holo-3.1-9B y el bucle de acciones antes de invertir en modelos mayores.
- Sanity check de infraestructura NOCA: el script `run_noca_vm.py --health-check` permite verificar el VM en CPU sin cargar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un `eval_summary.json` con holdouts sin fuga de datos, una Arena de 5 suites y metricas en vivo del VM NOCA, pero no se incluyen cifras concretas en la informacion proporcionada.

Datos de rendimiento de inferencia si disponibles:

| Metrica | Valor |
|---|---|
| FPS (K=1) | 5,51 (181,4 ms/paso) |
| FPS (K=16 argmax D) | 4,91 (203,7 ms/paso) |
| GPU de medida | RTX A6000 |
| Resolucion nativa | 960x576 |
| VRAM del VLM congelado | ~15,6 GiB (BF16, `lm_head` eliminado) |

## Requisitos de hardware

- VRAM estimada: ~18-20 GB en total (Holo-3.1-9B en BF16 con `lm_head` eliminado, ~15,6 GiB, mas la politica y el critico de 19,43 M de parametros).
- GPU recomendadas: RTX A6000 (medida de referencia), A100, H100; cualquier GPU con 18-20 GB o mas de VRAM.
- GPU de consumo: no cabe en GPUs de consumo de 8-12 GB; si en modelos de 24 GB (RTX 3090/4090) si se dispone de margen suficiente para el VLM en BF16.
- Despliegue: scripts propios del repositorio `github.com/difflabai/unjev` (`scripts/launch_noca_vm.sh`, `scripts/run_noca_vm.py`), con Podman o Docker para el contenedor Ubuntu 24.04 Xfce4 del VM NOCA (~2 GiB de disco). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~5 acciones por segundo en RTX A6000 (ver tabla anterior). Requiere Python 3.11+.
- Comprobacion en CPU: `--health-check` permite verificar el VM sin GPU ni PyTorch.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni comparaciones con otros agentes GUI, por lo que no es posible establecer una comparativa cuantitativa con alternativas como agentes basados en VLM autoregresivos.

## Limitaciones y advertencias

- Prueba de concepto de investigacion: el autor indica explicitamente que no es apto para produccion.
- Seguridad: debe ejecutarse estrictamente dentro del contenedor aislado NVIDIA NOCA (`scripts/launch_noca_vm.sh`); nunca conectarlo a un escritorio anfitrion ni a sesiones con cuentas, credenciales o archivos personales.
- El contenedor exporta `WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1` (con `WEBKIT_DISABLE_DMABUF_RENDERER=1`) para que Epiphany renderice bajo TigerVNC en Podman rootless; es una medida de higiene solo para el contenedor de desarrollo/POC.
- Entrenado sin RL ni supervisión de acciones: el comportamiento puede ser menos fiable que el de agentes supervisados.
- Limitaciones arquitectonicas y de dataset explicitamente documentadas por el autor (no detalladas en la informacion disponible).
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado de POC y las advertencias de seguridad desaconsejan su uso en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay senales de mantenimiento o adopcion.
- No se dispone de informacion sobre cuantizacion, por lo que no se puede reducir la huella de VRAM del VLM base mediante ese mecanismo segun los datos proporcionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/difflabai/unjev-poc
- Repositorio de codigo: https://github.com/difflabai/unjev
- Documentacion del VM NOCA: https://github.com/difflabai/unjev/blob/main/docs/NOCA_VM.md
- Dataset de cache QKV: https://huggingface.co/datasets/martyn/unjev-md-qkv-cache
- Modelo base congelado: https://huggingface.co/Hcompany/Holo-3.1-9B
- NVIDIA NOCA: https://github.com/NVIDIA/NOCA
- Demo en video: https://huggingface.co/difflabai/unjev-poc/resolve/main/assets/demo.mp4
