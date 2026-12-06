# cortex-ai-nova/NOVA-Doent-v1

## Resumen

NOVA-Doent-v1 es un checkpoint intermedio de preentrenamiento publicado en Hugging Face bajo el identificador `cortex-ai-nova/NOVA-Doent-v1`. Segun la model card, corresponde al run de entrenamiento interno con nombre en codigo `numbat`, descrito como un modelo de clase Mythos de Anthropic, capturado en el paso 1.830.000 de un total de aproximadamente 1.960.000 pasos. Se trata, por tanto, de pesos sin post-entrenamiento ni RLHF, con salida de tipo "raw pretraining-completion".

El modelo emplea una arquitectura hibrida que combina Gated DeltaNet (GDN) y Multi-head Latent Attention (MLA), con capas feed-forward de tipo Mixture-of-Experts (1.224 expertos, top-48 mas 1 compartido) y Multi-Token Prediction (MTP). Segun la informacion del autor, el checkpoint tiene aproximadamente 14 billones de parametros, 114 capas y esta cuantizado en NVFP4. El repositorio ocupa 60,0 GB, aunque la model card menciona 772 shards con un total de unos 7,72 TB de datos tensoriales, discrepancia que conviene tener presente.

La relevancia de esta publicacion es dudosa y debe tratarse con cautela: el autor no aclara el origen de los pesos, la licencia no esta declarada y el propio repositorio se presenta con un tono que no permite verificar la procedencia. Para un evaluador tecnico, el interes principal esta en la implementacion de referencia incluida (`modeling_numbat.py`), que describe una arquitectura poco habitual, mas que en el uso practico del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet (GDN) + Multi-head Latent Attention (MLA) con capas MoE y Multi-Token Prediction |
| Parametros totales | ~14T (segun model card) |
| Parametros activos | no disponible (MoE con 1.224 expertos, top-48 + 1 compartido; no se indica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (checkpoint publicado); pesos originales de entrenamiento en BF16 no liberados |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (772 shards, ~7,72 TB de datos tensoriales segun la model card; el repo declara 60,0 GB) |

## Arquitectura y entrenamiento

La arquitectura descrita combina dos mecanismos de atencion: Gated DeltaNet (un modelo de estado recurrente con compuertas, orientado a eficiencia en secuencias largas) y Multi-head Latent Attention (MLA, atencion con compresion latente de claves y valores). Sobre ese tronco hibrido se apilan capas de mezcla de expertos con 1.224 expertos, activando los 48 mejores mas uno compartido por token. El modelo incorpora ademas una cabeza de Multi-Token Prediction, accesible mediante el metodo `NumbatForCausalLM.draft` de la implementacion de referencia. El tokenizador es un BPE a nivel de byte con 131.072 tokens.

El checkpoint corresponde al paso 1.830.000 de un run de aproximadamente 1.960.000 pasos, es decir, en la fase final del preentrenamiento pero sin post-entrenamiento, sin RLHF ni DPO. La model card indica que los pesos originales en BF16 y el estado del optimizador nunca salieron del cluster de entrenamiento y que esta copia es la version cuantizada a NVFP4 que el equipo de evaluacion usa para correr evaluaciones sobre una porcion de Trainium2. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de alineamiento, porque no existio.

## Capacidades

- Generacion de texto autoregresiva a partir de un checkpoint de preentrenamiento, sin ajuste instructivo.
- Razonamiento y codigo: capacidades potenciales derivadas del preentrenamiento, no verificadas ni documentadas con evaluaciones publicas.
- Tool calling y function calling: no disponible; no hay evidencia de que el checkpoint haya sido entrenado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el tokenizador de 131.072 tokens sugiere cobertura amplia, pero no se documenta.
- Modo thinking, vision o audio: no disponibles.
- Multi-Token Prediction: si, mediante la cabeza MTP incluida en la implementacion de referencia.

## Casos de uso

- Estudio de arquitecturas hibridas GDN/MLA: el repositorio incluye `configuration_numbat.py` y `modeling_numbat.py`, que permiten inspeccionar y ejecutar una implementacion de referencia de la pila completa, util para investigadores que quieran reproducir o adaptar el diseno.
- Investigacion sobre cuantizacion NVFP4 a gran escala: los shards permiten analizar el formato de bloques de escala E4M3 con payload E2M1 y verificar el redondeo RTNE en un modelo de gran tamano.
- Experimentos de mezcla de expertos: con 1.224 expertos y top-48, el checkpoint sirve para estudiar enrutamiento, balanceo de carga y comportamiento de expertos compartidos en un regimen poco comun.
- Analisis de checkpoints intermedios de preentrenamiento: al estar capturado en el paso 1.830.000, permite comparar la calidad de completaciones antes y despues de la fase final del entrenamiento.
- Pruebas de carga y validacion de pipelines de safetensors: el indice de 772 shards y la comprobacion `load_state_dict(strict=True)` son utiles para validar herramientas de carga distribuida.
- Benchmarking de runtimes de inferencia: util para medir latencia y memoria de motores como vLLM o Neuron en un modelo con MTP y atencion hibrida, siempre que se disponga del hardware adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Con ~14T de parametros en NVFP4 (4 bits), el peso bruto rondaria los 7 TB, lo que exige un cluster multi-nodo; la model card menciona unos 85 Trainium2 solo para alojar los pesos.
- GPU recomendadas: no es viable en GPU consumer. Requeriria un despliegue multi-nodo con aceleradores de gran memoria (Trainium2 segun el autor, o equivalentes tipo H100/H200/B200 en configuracion distribuida).
- GPU consumer: no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: la model card solo menciona la implementacion de referencia `modeling_numbat.py` y un runtime interno "Neuron-parallel". No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (arquitectura hibrida GDN/MLA con MoE de 1.224 expertos y cuantizacion NVFP4) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Checkpoint de preentrenamiento sin post-entrenamiento: no sigue instrucciones, no esta alineado y produce completaciones crudas; no es apto para uso en produccion como asistente.
- Procedencia no verificable: el autor no explica como obtuvo los pesos y la model card incluye afirmaciones no comprobables sobre un supuesto leak de codigo fuente. Tratar el contenido con escepticismo.
- Licencia no declarada: sin licencia explicita no hay autorizacion clara para uso comercial ni para redistribucion; en la practica, el uso queda en un limbo legal.
- Discrepancia de tamano: el repo declara 60,0 GB frente a los ~7,72 TB descritos en la model card; conviene verificar el contenido real antes de planificar cualquier despliegue.
- Riesgo de alucinacion: alto en un modelo sin alineamiento; las salidas no deben tratarse como fiables.
- Idiomas y contexto: sin datos; no se puede garantizar comportamiento multilingue ni ventanas de contexto concretas.
- Coste de infraestructura: inasumible fuera de entornos de investigacion con clusters dedicados.
- Posible confusion con material de terceros: el nombre "Anthropic" y "Claude Code" aparecen en la model card sin que el repositorio pertenezca a dicha organizacion, lo que refuerza la necesidad de cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Doent-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
