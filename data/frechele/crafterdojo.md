# frechele/CrafterDojo

## Resumen

CrafterDojo es un conjunto de pesos preentrenados publicado por frechele (Junyeong Park, Hyeonseo Cho y Sungjin Ahn) dentro del proyecto de investigacion CrafterDojo, una suite integrada para construir agentes encarnados de final abierto en el entorno Crafter (y su variante Craftax-Classic). No es un modelo de lenguaje generativo al uso, sino una coleccion de redes de aprendizaje por refuerzo y vision-lenguaje orientadas a la toma de decisiones secuenciales en un mundo abierto 2D.

El repositorio agrupa seis checkpoints distintos: tres politicas de behavior cloning (CrafterVPT-tiny, base y large), un codificador video-caption CrafterCLIP basado en la arquitectura MineCLIP con backbone ViT-B/16, una politica que sigue instrucciones (CrafterSteve-1, implementada como LoRA sobre CrafterVPT-base) y un prior CVAE texto-objetivo visual (CrafterSteve-1 prior). Todos se entrenaron sobre la mezcla CrafterPlay `sv_gh_pp-10B_20ep` (expertos Survival + Gatherer) en Craftax-Classic.

Su relevancia radica en que ofrece, con licencia MIT y pesos en safetensors, una base reproducible para investigacion en agentes encarnados, imitation learning y control guiado por lenguaje, un area donde escasean checkpoints abiertos y comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas VPT (behavior cloning) para CrafterVPT; ViT-B/16 para CrafterCLIP (arquitectura MineCLIP); LoRA sobre CrafterVPT-base para CrafterSteve-1; CVAE para el prior texto-objetivo |
| Parametros totales | no disponible (el repo pesa 1,0 GB en total, incluyendo todos los checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponibles (las instrucciones de CrafterSteve-1 se expresan en lenguaje natural, pero no se especifica cobertura idiomatica) |
| Licencia | MIT |
| Formato de pesos | safetensors (con configuraciones YAML de arquitectura) |

## Arquitectura y entrenamiento

CrafterDojo integra varias arquitecturas complementarias. CrafterVPT (tiny, base y large) son politicas de imitacion por behavior cloning entrenadas sobre trayectorias de expertos en Craftax-Classic; los ficheros YAML incluidos definen sus configuraciones. CrafterCLIP es un codificador video-caption que sigue la arquitectura MineCLIP con backbone ViT-B/16, pensado para alinear observaciones visuales con descripciones textuales. CrafterSteve-1 es una politica que sigue instrucciones construida como adaptador LoRA sobre CrafterVPT-base, acompanada de un prior CVAE que mapea texto a un objetivo visual.

Todos los modelos se entrenaron sobre la mezcla CrafterPlay `sv_gh_pp-10B_20ep`, combinando expertos de las tareas Survival y Gatherer. Cada fichero safetensors registra su ejecucion de entrenamiento en la cabecera de metadatos, y los tensores compartidos de CLIP en CrafterCLIP se almacenan una sola vez y se referencian mediante la entrada de metadatos `aliases`. No se detalla el numero de tokens, trayectorias ni si hubo fases de RL adicionales mas alla del behavior cloning.

## Capacidades

- Control de agente en el entorno Crafter / Craftax-Classic mediante politicas de behavior cloning (CrafterVPT en tres tamanos).
- Codificacion conjunta video-texto para representaciones visuales alineadas con descripciones (CrafterCLIP).
- Seguimiento de instrucciones en lenguaje natural para generar objetivos visuales intermedios (CrafterSteve-1 y su prior CVAE).
- Aprendizaje por imitacion a partir de trayectorias de expertos (Survival y Gatherer).
- Base para investigacion en agentes encarnados de final abierto y evaluacion reproducible.
- No es un modelo de chat ni de generacion de texto libre; no se documentan capacidades de tool calling, agentes multi-paso fuera del entorno ni multilingues.

## Casos de uso

- Investigacion en imitation learning: usar CrafterVPT-base o large como politica de referencia y comparar curvas de recompensa frente a nuevas variantes de behavior cloning en Craftax-Classic.
- Control guiado por lenguaje: emplear CrafterSteve-1 junto con su prior CVAE para convertir instrucciones textuales en objetivos visuales y evaluar el seguimiento en tareas de recoleccion o supervivencia.
- Representacion visual para agentes: integrar CrafterCLIP como codificador de observaciones en pipelines propios de RL o vision-lenguaje que necesiten embeddings alineados con descripciones.
- Reproduccion de resultados: cargar los checkpoints con `crafterdojo.common.checkpoint.load_state_dict` y reproducir las evaluaciones del paper arXiv:2508.13530 sobre la mezcla `sv_gh_pp-10B_20ep`.
- Aprendizaje por refuerzo con inicializacion: partir de CrafterVPT como red inicial y aplicar fine-tuning con RL para estudiar el efecto del preentrenamiento por imitacion.
- Generacion de datos sinteticos: usar las politicas entrenadas para rodar episodios en Craftax-Classic y recolectar trayectorias adicionales para entrenar otros agentes.
- Estudio de adaptadores eficientes: analizar la LoRA de CrafterSteve-1 como ejemplo de adaptacion de bajo rango de una politica VPT a una tarea de seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1,0 GB, por lo que cada checkpoint individual es manejable en GPU de consumo.
- GPU recomendadas: no se especifican; por el tamano de los pesos (ViT-B/16 y politicas VPT de escala pequena a media), caben previsiblemente en GPUs consumer como RTX 3060 o superiores, aunque no hay datos confirmados.
- Despliegue: carga mediante los helpers del repositorio `github.com/frechele/CrafterDojo` (script `scripts/download_weights.sh` y `crafterdojo.common.checkpoint.load_state_dict`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrafterDojo (este) | Suite RL/BC para Crafter | no disponible | no disponible | MIT | Hugging Face + GitHub |
| CrafterVPT (referencia original) | Politica VPT para Crafter | no disponible | no disponible | no disponible | no disponible |
| MineCLIP | Codificador video-texto | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en el entorno Crafter / Craftax-Classic; no es un modelo de lenguaje general ni sirve para tareas fuera de ese dominio sin reentrenamiento.
- No se documentan sesgos, pero al entrenarse sobre expertos Survival y Gatherer hereda las limitaciones de esas trayectorias.
- Riesgo de alucinacion no aplicable en el sentido habitual; si es relevante la generalizacion limitada fuera de la distribucion de entrenamiento.
- La cobertura idiomatica de las instrucciones de CrafterSteve-1 no esta especificada.
- Licencia MIT permite uso comercial, pero los pesos dependen de los terminos de Crafter y Craftax, que no se detallan en la informacion disponible.
- No se publican benchmarks ni metricas de rendimiento en la model card, lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/frechele/CrafterDojo
- Paper: https://arxiv.org/abs/2508.13530
- Codigo: https://github.com/frechele/CrafterDojo
- Proyecto: https://sites.google.com/view/crafterdojo
