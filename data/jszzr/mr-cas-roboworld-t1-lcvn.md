# jszzr/MR-CAS-RoboWorld-T1-LCVN

## Resumen

MR-CAS-RoboWorld-T1-LCVN es un paquete de reproducibilidad presentado por el equipo MR-CAS-RoboWorld para la Fase 2 del Track 1 (WorldNav) del desafio RoboWorld 2026. No se trata de un modelo fundacional nuevo, sino de un artefacto de competicion que contiene el codigo, la configuracion y los pesos necesarios para regenerar la submission con ID 1065585, que obtuvo una puntuacion oficial de 59.471 en la tarea de navegacion visual e instrucciones en lenguaje natural (Vision-and-Language Navigation) sobre el dataset LCVN.

El sistema es un ensemble heterogeneo que combina un backbone de vision-lenguaje Qwen3.8-27B adaptado con LoRA (r=32, alpha=64, torre de vision congelada) junto con un miembro NaVILA LLaMA3-8B. Sobre las representaciones ocultas del VLM se entrena un decodificador autorregresivo causal tipo Transformer que emite segmentos de arco de 0,25 m con 61 bins de cambio de rumbo, una cabeza de parada y una regresion auxiliar de rutas de 16 puntos.

El paquete es relevante para investigadores que trabajan en navegacion embodied y reproduccion de resultados, ya que documenta de forma exhaustiva las decisiones de diseno, el uso de informacion en tiempo de test y las limitaciones de reproducibilidad bit a bit. El repositorio ocupa 43,5 GB e incluye los pesos del ensemble, aunque los backbones preentrenados no se redistribuyen y deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: VLM Qwen3.8-27B con LoRA + NaVILA LLaMA3-8B + decodificador autorregresivo causal Transformer sobre estados ocultos |
| Parametros totales | no disponible (depende del miembro; el backbone principal es Qwen3.8-27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural del dataset LCVN) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene checkpoints y scripts; los backbones no se redistribuyen) |

## Arquitectura y entrenamiento

El nucleo del sistema es un VLM Qwen3.8-27B afinado con LoRA sobre las proyecciones del modelo de lenguaje (r=32, alpha=64) manteniendo congelada la torre de vision. A este se suma un miembro NaVILA basado en LLaMA3-8B. Sobre los estados ocultos del VLM se entrena un decodificador autorregresivo causal que produce segmentos de arco de 0,25 m, con una cabeza de 61 bins para el cambio de rumbo, una cabeza de peligro de parada, la fraccion de parada intra-segmento, una regresion auxiliar de rutas normalizadas de 16 puntos, un histograma de log-longitud de 32 bins y, opcionalmente, una cabeza de apuntamiento a meta (ARP) supervisada mediante camaras autocalibradas para las fuentes tartan_drive, scand y recon.

El entrenamiento combina teacher forcing con una correccion aproximada de rollout on-policy estilo DAgger (rampa del 30 % al 50 % del entrenamiento) y profesores de fotograma con validacion cruzada T0/T1 (--teacher-mix 0.5). El ensemble final promedia de forma anidada los miembros Q38, H2, Q38-E, AR, ART, ARJ y ARP con test-time augmentation por volteo (ensP). El post-procesado (build_final.sh) aplica fusion de longitud con modelo de velocidad para tartan, agrupacion por imagen de inicio, seleccion de longitud por MBR bajo la metrica oficial, calibracion de longitud por fuente con validacion cruzada de 2 folds, un desplazamiento b-shift en tiempo de test y conversion a acciones mediante r4_pipeline.py. Los datos de entrenamiento son exclusivamente el split train de LCVN (86.439 episodios) mas val_seen (10.806) y val_unseen (4.500), con particion 2-fold por hash de la clave visual; no se usaron datasets externos.

## Capacidades

- Navegacion visual e instrucciones: dado un fotograma RGB inicial y una instruccion en lenguaje natural, predice una secuencia de acciones en el marco del cuerpo [[dx, dy, dyaw], ...].
- Razonamiento multimodal: el backbone Qwen3.8-27B aporta comprension conjunta de imagen y texto.
- Decodificacion de rutas autorregresiva con segmentos de 0,25 m y control de parada.
- Prediccion de longitud de trayectoria mediante histograma de log-longitud y seleccion MBR.
- Ensemble multi-miembro con test-time augmentation por volteo.
- Clasificacion de fuente de datos (indoor, tartan_drive, etc.) a partir de geometria de letterbox, estadisticas de color, miniatura 16x16 y palabras de la instruccion.
- Procesamiento conjunto de episodios que comparten imagen de inicio (agrupacion por MD5 de miniatura en escala de grises).
- No se documentan capacidades de tool calling, agentes genericos, audio ni thinking mode.

## Casos de uso

- Reproduccion de resultados de competicion: el paquete permite regenerar la submission 1065585 ejecutando build_final.sh sobre predictions/ y aux/ (unos 3,5 minutos en CPU) y verificar la coincidencia byte a byte del test.json resultante.
- Investigacion en Vision-and-Language Navigation: sirve como referencia metodologica para combinar VLM con decodificadores autorregresivos de rutas y tecnicas de DAgger en entornos embodied.
- Desarrollo de agentes roboticos de navegacion indoor: el modelo traduce instrucciones en lenguaje natural a trayectorias ejecutables en el marco del cuerpo, adecuado para plataformas moviles con camara monocular.
- Benchmarking de ensembles multimodales: la estructura de miembros (Q38, H2, Q38-E, AR, ART, ARJ, ARP) permite estudiar el impacto de cada componente y del TTA por volteo en la metrica final.
- Navegacion en entornos outdoor no estructurados: las cabezas especificas para tartan_drive, scand y recon con camaras autocalibradas permiten adaptar el sistema a conduccion off-road.
- Auditoria de reglas de competicion: la seccion 1 del paquete documenta explicitamente el uso de informacion en tiempo de test (agrupacion por imagen de inicio), util para estudiar la frontera entre tecnicas permitidas y leakage.
- Formacion y docencia: el codigo, los comandos de entrenamiento y las verificaciones de integridad (SHA-256) constituyen un material didactico completo sobre pipelines de investigacion reproducibles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion oficial Fase 2 (submission 1065585) | 59.471 |
| Estimacion de validacion 2-fold OOF (val_seen + val_unseen, ponderada por cuotas de fuente del test) | 58.42 |
| Episodios de test procesados | 15.303 (originales y volteados) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la evaluacion se realiza sobre la metrica especifica del Track 1 (WorldNav) del desafio RoboWorld 2026.

## Requisitos de hardware

- El paquete se ejecuto en 2 nodos x 4 GPUs mediante Slurm + Pyxis (script run_q38.sbatch), lo que sugiere un requisito minimo de 8 GPUs de gama alta para el pipeline completo de entrenamiento e inferencia del ensemble.
- El backbone Qwen3.8-27B requiere, como minimo, GPUs con suficiente VRAM para un modelo de 27B; en precision bf16 se necesitan del orden de 54 GB solo para pesos, por lo que no cabe en GPUs consumer de 24 GB sin cuantizacion.
- El miembro NaVILA LLaMA3-8B puede ejecutarse en GPUs de 24 GB (RTX 4090, A10G) en bf16, o en 16 GB con cuantizacion de 8 bits.
- El post-procesado (build_final.sh) se ejecuta en CPU en aproximadamente 3,5 minutos.
- Opciones de despliegue: los scripts originales usan Slurm + Pyxis; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-CAS-RoboWorld-T1-LCVN | Ensemble (Qwen3.8-27B + NaVILA 8B + decodificador) | no disponible | VLN sobre LCVN | no disponible | HF (jszzr/MR-CAS-RoboWorld-T1-LCVN) |
| NaVILA LLaMA3-8B | 8B | no disponible | VLN embodied | no disponible | HF (a8cheng/navila-llama3-8b-8f) |
| Qwen3.8-27B | 27B | no disponible | VLM general | no disponible | HF (Qwen/Qwen3.8-27B) |

La comparativa con alternativas de la misma categoria (otros sistemas presentados al Track 1 de RoboWorld 2026) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada en la model card, por lo que el uso comercial queda sin regularizar y requiere contactar con el autor.
- El paquete no redistribuye los backbones preentrenados (Qwen3.8-27B, NaVILA LLaMA3-8B); es necesario descargarlos por separado y respetar sus licencias respectivas.
- El metodo procesa conjuntamente episodios que comparten imagen de inicio, lo que el propio autor senala como potencialmente relacionado con la regla de uso de informacion en tiempo de test; debe revisarse antes de reutilizarlo en otros contextos.
- Los desplazamientos b-shift (+0,0125 indoor, +0,02 tartan_drive) se eligieron a partir de puntuaciones de la leaderboard de la Fase 2, lo que introduce un ajuste dependiente del conjunto de evaluacion.
- La seccion 8 del paquete reconoce que no todo es reproducible bit a bit; el autor no detalla en el extracto disponible que componentes exactamente quedan fuera.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento fuera de la distribucion del dataset LCVN.
- El rendimiento esta validado unicamente en la metrica del Track 1 de RoboWorld 2026; no se garantiza su transferencia a otros dominios de navegacion.
- El tamano del repositorio (43,5 GB) y el requisito de 8 GPUs para el pipeline completo limitan su uso a entornos con infraestructura de computo significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jszzr/MR-CAS-RoboWorld-T1-LCVN
- Backbone Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Backbone NaVILA LLaMA3-8B: https://huggingface.co/a8cheng/navila-llama3-8b-8f
- Codigo fuente de NaVILA: https://github.com/AnjieCheng/NaVILA
- Dataset LCVN: https://huggingface.co/datasets/fly1113/LCVN
