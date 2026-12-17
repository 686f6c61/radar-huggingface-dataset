# MuratcanKoylan/phasenraum-v3-inkling-2-mini

## Resumen

PHASENRAUM v3 Inkling-2-Mini es un adaptador LoRA de rango 32 entrenado mediante aprendizaje por refuerzo multi-turno sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla MuratcanKoylan y su proposito es especializar al modelo base en la generacion de shaders GLSL audiovisuales de dos pasadas (WebGL2 / GLSL 330 con ping-pong RGBA16F) para direccion artistica de video generativo sincronizado con musica. El bundle publicado incluye tambien la variante PHASENRAUM v2, orientada a macro-fluid cinematografico de una sola pasada.

El modelo resuelve un problema muy concreto: producir codigo GLSL que compile, se ejecute a 15 FPS y mantenga coherencia estetica a lo largo de episodios de varios minutos, algo que los modelos generalistas fallan por deriva de feedback y por roturas de sintaxis en shaders. La relevancia actual radica en que demuestra un flujo completo de RL multi-turno con recompensas verificadas (compilacion, sincronia audio-visual, estetica con DINOv3+SigLIP2) sobre un modelo pequeno, con checkpoints publicos en Tinker y codigo abierto en GitHub.

El adaptador se distribuye como pesos LoRA sobre el modelo base; el repositorio de Hugging Face no contiene pesos completos (tamano 0.0 GB) y los checkpoints reales se sirven via Tinker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Inkling-2-Mini) con adaptador LoRA (rank=32, train_attn=True, train_mlp=True, train_unembed=True) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints Tinker (sampler_weights y weights); repo HF sin pesos (0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning LoRA de rango 32 sobre `thinkingmachines/Inkling-2-Mini`, con adaptadores aplicados a atencion, MLP y unembedding. El entrenamiento se realizo con Thinking Machines Tinker usando el algoritmo `stable_reinforce` en regimen de RL multi-turno. La variante v3 acumula 230 pasos de RL en su ronda principal (`rl_r2_step110`) mas 120 pasos en la etapa previa (`rl_r1_step120`); la variante v2 se entreno con 20 pasos de RL (`v2_rl_r1_s20`).

El diseno experimental separa dos motores. v2 genera un preludio GLSL analitico de macro-fluido en una sola pasada (relieve fluido advectado por curl, iluminacion Fresnel mineral, capitulos C2 quinticos). v3 elimina ese preludio y obliga al modelo a autorizar desde cero shaders de dos pasadas (Buffer A RGBA16F ping-pong + Image) en WebGL2 / GLSL 330, con verificacion de ping-pong a horizonte corto (18 fotogramas). El conjunto de datos cubre 6 estilos (4 de entrenamiento y 2 holdouts estrictos zero-shot) y 154 pistas Creative Commons de 7 generos, con 48+16 anclas visuales verificadas CC0/PDM.

## Capacidades

- Generacion de codigo GLSL/WebGL2 de dos pasadas para shaders audiovisuales.
- Direccion artistica multi-estilo: 6 esteticas distintas, con transferencia zero-shot a 2 estilos no vistos en entrenamiento.
- Sincronizacion audio-visual a 15 FPS verificada en evaluacion.
- Razonamiento multi-turno con refinamiento iterativo del shader a partir de feedback.
- Generacion de shaders de macro-fluido cinematografico de larga duracion (variante v2), con arcos narrativos de 6 capitulos.
- Capacidad de mantener coherencia sin deriva de saturacion en episodios de varios minutos (100% de paso en holdout en v2).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Instalaciones audiovisuales generativas: el modelo genera shaders GLSL sincronizados con pistas techno o electronica a 15 FPS, adecuado para proyecciones en tiempo real en navegador via WebGL2 sin dependencias nativas.
- VJing y conciertos en directo: v3 permite cambiar entre 6 estilos visuales y adaptarse a generos distintos (7 generos en el dataset) manteniendo el shader compilando y sin deriva durante setlists largos.
- Prototipado rapido de visuales para videoclips: el modelo autoriza desde cero shaders de dos pasadas con ping-pong RGBA16F, lo que permite efectos de retroalimentacion (feedback) complejos que un modelo generalista suele romper.
- Investigacion en RL multi-turno con recompensas verificables: el bundle incluye checkpoints intermedios (r1 y r2) y curvas de aprendizaje, util como referencia reproducible para estudiar `stable_reinforce` sobre tareas de codigo con verificacion automatica.
- Generacion de fondos animados para sitios web creativos: shaders WebGL2 ligeros que se ejecutan en el navegador del cliente, con control de estilo y sincronia con audio embebido.
- Evaluacion comparativa de modelos pequenos en tareas de codigo grafico: los benchmarks de holdout con 42 artistas no vistos y comparativas head-to-head contra Inkling-2-Small y baseline gold sirven como banco de pruebas para medir especializacion via LoRA+RL.

## Benchmarks y rendimiento

Resultados del holdout de v3 (n=36, 7 generos, 42 artistas no vistos):

| Regimen | Pass | Reward [95% CI] | Seen | 0-Shot | 15 FPS Sync | CC0 Craft | Style Spec | Win vs Gold |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `frontier_inkling_small_audio` | 25.0% | 0.076 [0.034, 0.122] | 0.034 | 0.160 | 0.203 | 0.058 | 0.037 | 0.0% |
| `base_inkling_2_mini_e05` | 77.8% | 0.327 [0.259, 0.391] | 0.311 | 0.360 | 0.287 | 0.294 | 0.234 | 6.9% |
| `base_inkling_2_mini_bok4` | 97.2% | 0.447 [0.408, 0.481] | 0.441 | 0.460 | 0.427 | 0.378 | 0.234 | 9.7% |
| `frontier_inkling_2_small_e05` | 86.1% | 0.405 [0.343, 0.463] | 0.414 | 0.387 | 0.398 | 0.363 | 0.250 | 12.5% |
| `frontier_inkling_2_small` | 88.9% | 0.432 [0.370, 0.489] | 0.408 | 0.481 | 0.395 | 0.406 | 0.279 | 19.4% |
| `rl_r1_step120` | 97.2% | 0.452 [0.407, 0.500] | 0.478 | 0.400 | 0.415 | 0.390 | 0.282 | 20.8% |
| `rl_r2_step110` | 100.0% | 0.514 [0.477, 0.549] | 0.502 | 0.536 | 0.467 | 0.409 | 0.318 | 27.8% |
| `rl_r2_step110_bok4` | 100.0% | 0.566 [0.530, 0.601] | 0.548 | 0.602 | 0.581 | 0.451 | 0.395 | 30.6% |
| `gold_baselines` | 100.0% | 0.603 [0.574, 0.631] | 0.570 | 0.669 | 0.558 | 0.463 | 0.315 | referencia |

Head-to-head ciego con debiasing de posicion (n=36):

| Enfrentamiento | Overall [95% CI] | Seen (n=24) | Zero-Shot (n=12) |
|---|---:|---:|---:|
| `v3 RL R2 (K=1)` vs `Base Inkling-2-Mini (K=1)` | 80.6% [68.1%, 91.7%] | 83.3% | 75.0% |
| `v3 RL R2 (K=1)` vs `Base Inkling-2-Mini (BoK-4)` | 66.7% [52.8%, 79.2%] | 68.8% | 62.5% |
| `v3 RL R2 (K=1)` vs `Frontier Inkling-2-Small (e0.5)` | 66.7% [52.8%, 80.6%] | 62.5% | 75.0% |
| `v3 RL R2 (BoK-4)` vs `Base Inkling-2-Mini (BoK-4)` | 62.5% [48.6%, 76.4%] | 58.3% | 70.8% |
| `v3 RL R2 (K=1)` vs `Frontier Inkling-2-Small (e0.7)` | 59.7% [45.8%, 73.6%] | 70.8% | 37.5% |

Holdout de v2 (n=8 episodios, 4 artistas techno no vistos):

| Regimen | Turn-2 Pass | Mean Reward | 15 FPS Micro Sync | Macro Arc | DINOv3+SigLIP2 Aesthetic | Continuity | Story Win vs Gold |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Base Inkling-2-Mini (R1-S0)` | 87.5% | 0.4449 | 0.3356 | 0.6406 | 0.5203 | 0.8750 | 7.1% |
| `v2 RL R1 Step 20 (000020)` | 100.0% | 0.5801 | 0.5075 | 0.8525 | 0.6393 | 1.0000 | 18.8% |
| `v2 RL R2 Step 10` | 100.0% | 0.5730 | 0.3822 | 0.8552 | 0.6831 | 1.0000 | 18.8% |
| `v2 RL R2 Final` | 100.0% | 0.5579 | 0.3374 | 0.8084 | 0.6726 | 0.9711 | 25.0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo base Inkling-2-Mini es de tamano no especificado en la informacion; el adaptador LoRA anade un coste marginal de rango 32).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: checkpoints servidos via Thinking Machines Tinker (`tinker://...`); el repositorio GitHub incluye scripts de servidor (`scripts/serve_player.py` en :8080 para v2, `scripts/serve_v3_studio.py` en :8083 para v3) que ejecutan los shaders en WebGL2 del navegador.
- Latencia y throughput: la evaluacion reporta sincronia de 15 FPS como metrica de rendimiento del shader generado, no del modelo.

## Comparativa con modelos similares

| Modelo | Rol | Pass | Reward | Win vs Gold | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PHASENRAUM v3 (`rl_r2_step110`) | Director audiovisual multi-estilo | 100.0% | 0.514 | 27.8% | MIT | Checkpoints Tinker + GitHub |
| PHASENRAUM v3 (`rl_r2_step110_bok4`) | Variante con BoK-4 | 100.0% | 0.566 | 30.6% | MIT | Checkpoints Tinker |
| Base Inkling-2-Mini (`e05`) | Modelo base sin RL | 77.8% | 0.327 | 6.9% | no disponible | Thinking Machines |
| Base Inkling-2-Mini (`bok4`) | Modelo base con BoK-4 | 97.2% | 0.447 | 9.7% | no disponible | Thinking Machines |
| Frontier Inkling-2-Small | Modelo mas grande | 88.9% | 0.432 | 19.4% | no disponible | Thinking Machines |
| Gold baselines | Referencia humana/oraculo | 100.0% | 0.603 | referencia | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos (tamano 0.0 GB); los checkpoints reales solo estan accesibles via identificadores `tinker://` de Thinking Machines.
- v3 reduce la fidelidad de fluido especializado en `macro_fluid_mineral` respecto a v2, por eliminar el preludio analitico y acortar la verificacion ping-pong a 18 fotogramas.
- v2 es de estilo unico; no soporta transferencia multi-estilo ni zero-shot.
- El rendimiento frente a los baselines gold es inferior (0.514 vs 0.603 en reward; 27.8% de victorias en v3, 25.0% en v2), lo que indica que el modelo aun no iguala a referencias humanas/oraculo.
- En head-to-head contra Frontier Inkling-2-Small (e0.7) en zero-shot, el win rate cae al 37.5%, mostrando degradacion en transferencia a estilos no vistos cuando el oponente es mas fuerte.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni restricciones adicionales de licencia (MIT permite uso comercial, pero el modelo base tiene su propia licencia no disponible).
- El modelo esta especializado en codigo GLSL audiovisual; su utilidad fuera de ese dominio no esta documentada.
- Las metricas de evaluacion dependen de recompensas compuestas (compilacion, sincronia, estetica con DINOv3+SigLIP2) que pueden no correlacionar con calidad artistica subjetiva.

## Enlaces

- Hugging Face: https://huggingface.co/MuratcanKoylan/phasenraum-v3-inkling-2-mini
- GitHub (codigo, studios e informes): https://github.com/muratcankoylan/phasenraum
- Checkpoint v3 Primary Sampler (`rl_r2_step110`): `tinker://7a32d7ec-7b8d-55d0-8661-dcc59b04e0c2:train:0/sampler_weights/final`
- Checkpoint v3 Primary Training State: `tinker://7a32d7ec-7b8d-55d0-8661-dcc59b04e0c2:train:0/weights/final`
- Checkpoint v3 Stage-1 Sampler (`rl_r1_step120`): `tinker://3ea6400f-ae7f-5f82-b4b1-1ddb98c8214e:train:0/sampler_weights/final`
- Checkpoint v2 Primary Macro-Fluid Sampler (`v2_rl_r1_s20`): `tinker://520c15b9-4295-594d-a4ea-34fcc4f2e328:train:0/sampler_weights/000020`
- Modelo base: `thinkingmachines/Inkling-2-Mini` (no se proporciona URL directa en la informacion disponible)
