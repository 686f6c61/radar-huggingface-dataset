# IPEC-COMMUNITY/SpatialRT

## Resumen

SpatialRT es un conjunto de checkpoints de políticas entrenadas (model zoo) publicado por IPEC-COMMUNITY, asociado al artículo *SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation* (arXiv:2612.14607). El repositorio reúne pesos de políticas para robótica y IA encarnada (embodied AI) entrenados íntegramente en el motor de simulación SpatialRT, con verificación zero-shot en Unreal Engine 5.8.2 (Nanite + Lumen + Chaos).

El paquete cubre varios dominios: un VLA aéreo de 1,10B parámetros (`AeroBrain-1B`, basado en `Qwen3.5-0.8B` más un experto de flujo de 233M), navegación visual e instruccional (VLN) aérea e interior, vuelo en cañones urbanos 3D, manipulación con Franka Panda de 9 DoF y locomoción con Unitree Go2 (12 DoF) y G1 (29 DoF). El repositorio ocupa 12,8 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en la velocidad de entrenamiento reportada (hasta 397,7× de aceleración de simulación frente a alternativas) y en la transferencia zero-shot a un motor fotorrealista, lo que reduce la brecha sim-to-real en tareas de navegación y control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: VLA (`AeroBrain-1B`: `Qwen3.5-0.8B` + experto de flujo de 233M), `CMA+PM` (ResNet-50 RGB-D + BiLSTM + GRU-512), `X-NavDP` (difusión acoplada), `NavRL` (PPO con crítico de seguridad), `ViNT`, `DD-PPO`, PPO para manipulación y locomoción |
| Parametros totales | 1,10B en `AeroBrain-1B`; 218M en `X-NavDP`; 55,92M en `CMA+PM`; resto no disponible |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt` / `.ckpt`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, `.ckpt`) |

## Arquitectura y entrenamiento

El repositorio no contiene un único modelo, sino un zoo de políticas con paradigmas distintos. El componente principal, `AeroBrain-1B`, es un VLA que combina un backbone de lenguaje `Qwen3.5-0.8B` con un experto de flujo de 233M parámetros, afinado en línea mediante Flow-GRPO y EG-FPO. Otras políticas emplean RL visual (PPO con crítico de seguridad, DD-PPO), difusión acoplada con RL (`X-NavDP`), transformers de navegación visual (`ViNT`) y arquitecturas recurrentes para VLN continua (`CMA+PM`, con ResNet-50 RGB-D, BiLSTM y GRU de 512 unidades en dos capas).

El entrenamiento se realizó en el motor SpatialRT (CUDA puro), con datos del dataset `SpatialWorld` y su benchmark `SpatialWorld-Bench v1.0` (3.600 episodios). Se reportan tiempos de entrenamiento muy reducidos: 10,8 minutos para el VLA aéreo (397,7× de aceleración), 69,7 minutos para el VLN de 72 edificios (41,3× frente a 48 h en Habitat) y 2,8–8,7 minutos para las políticas de manipulación, locomoción y navegación interior. La validación se hizo zero-shot en Unreal Engine 5.8.2.

## Capacidades

- Generación de acciones y políticas de control para robótica (navegación, manipulación, locomoción).
- Navegación visual e instruccional (VLN) en entornos interiores y aéreos.
- Vuelo en entornos 3D complejos (cañones de rascacielos, ráfagas de 5,5 m/s, UAVs intrusos).
- Manipulación con agarre friccional (Franka Panda, 9 DoF, 17 cascos de colisión).
- Locomoción cuadrúpeda (Unitree Go2, 12 DoF) y bípeda (Unitree G1, 29 DoF, escaleras de 30 peldaños).
- Aprendizaje por refuerzo en línea (GRPO, EG-FPO, DAgger, PPO) y destilación de políticas.
- Soporte multilingüe de instrucciones en inglés y chino.
- No se documentan capacidades de tool calling, agentes conversacionales ni visión general fuera del contexto robótico.

## Casos de uso

- Navegación autónoma de drones en interiores y corredores urbanos: usar `AeroBrain-1B` o `OpenVLN` con instrucciones en lenguaje natural para planificar rutas con restricción de 5 m, aprovechando el 80,0% de SR reportado en `OpenFlyV2`.
- Inspección de fachadas y cañones urbanos: desplegar `NavRL` Safety-Critic en entornos de más de 4 km con ráfagas e intrusos, donde reporta 93,8% de SR y 0,0% de colisión.
- Robots de reparto interior: integrar `CMA+PM` o `NavRL-RGBD` en plataformas con cámara RGB-D para navegación por edificios Matterport3D, con 28,4% de SR en 11 casas no vistas.
- Manipulación industrial con brazo Franka: emplear `panda_9dof_frictional_grasp_ppo.pt` para tareas de agarre friccional, con 75,0% de SR verificado en UE5.
- Locomoción de cuadrúpedos en obra: usar `go2_quadruped_visual_door_barricade_ppo.pt` para atravesar puertas y barricadas con 75,0% de SR.
- Escalada de escaleras con humanoide: aplicar `g1_humanoid_29dof_30stairs_ppo.pt` para tránsito de escaleras de 30 peldaños a 500 Hz de contacto.
- Aceleración de pipelines de entrenamiento RL: usar SpatialRT como simulador para reducir de días a minutos el entrenamiento de políticas, útil en iteración de investigación.

## Benchmarks y rendimiento

| Modelo / tarea | SR | OSR | SPL | Colisión |
|---|---|---|---|---|
| `AeroBrain-1B` Flow-GRPO (OpenFlyV2) | 80,0% | 88,0% | 0,800 | 0,0% |
| `OpenVLN` + GRPO (VLN aéreo 5 m) | 37,5% | 41,7% | 0,362 | no disponible |
| `OpenFlyV2` + EG-FPO (VLN aéreo 5 m) | 20,8% | no disponible | no disponible | 12,5% |
| `NavRL` Safety-Critic (cañones 3D) | 93,8% | no disponible | 0,912 | 0,0% |
| `X-NavDP-3D` (cañones 3D) | 87,5% | no disponible | 0,866 | 12,5% |
| `Aerial Gym` GRU-PPO (cañones 3D) | 81,3% | no disponible | 0,813 | no disponible |
| `OpenFly-IL` + PPO (cañones 3D) | 75,0% | no disponible | 0,750 | no disponible |
| `CMA+PM` (R2R-CE, 72 edificios) | 28,4% | 37,5% | 0,255 | no disponible |
| `NavRL-RGBD` (interior UE5) | 43,8% | no disponible | 0,438 | no disponible |
| `S2E` (interior UE5) | 37,5% | no disponible | 0,374 | no disponible |
| `ViNT` (interior UE5) | 31,3% | no disponible | 0,292 | no disponible |
| `X-NavDP` difusión RL (interior UE5) | 25,0% | no disponible | 0,247 | no disponible |
| `DD-PPO` (interior UE5) | 18,8% | no disponible | no disponible | no disponible |
| Franka Panda 9-DoF (UE5) | 75,0% | no disponible | no disponible | no disponible |
| Unitree Go2 12-DoF (UE5) | 75,0% | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 12,8 GB, por lo que el checkpoint mayor (`AeroBrain-1B`) requiere al menos ~4–6 GB en fp16, aunque no se confirma.
- GPU recomendadas: los entrenamientos citan configuraciones de 8× A800; para inferencia no se especifica.
- Encaje en GPU de consumo: no confirmado; por tamaño de parámetros, `AeroBrain-1B` y `X-NavDP` (218M) podrían caber en RTX 4090, pero no hay datos oficiales.
- Despliegue: los pesos son PyTorch (`.pt`/`.ckpt`) y se ejecutan en el motor SpatialRT y en Unreal Engine 5.8.2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se reportan 136,6K FPS en entrenamiento de manipulación y 971,7K FPS en locomoción; no hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialRT (`AeroBrain-1B`) | 1,10B | no disponible | 80,0% SR en OpenFlyV2 | Apache 2.0 | Hugging Face |
| SpatialRT (`X-NavDP`) | 218M | no disponible | 25,0% SR interior UE5 | Apache 2.0 | Hugging Face |
| SpatialRT (`CMA+PM`) | 55,92M | no disponible | 28,4% SR R2R-CE | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un zoo de políticas específicas por tarea; no es un modelo generalista de lenguaje.
- Los resultados son zero-shot en UE 5.8.2; el rendimiento en robots físicos reales no está documentado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en instrucciones de lenguaje: no evaluado.
- Idiomas limitados a inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar dependencias de `Qwen3.5-0.8B` y de los datasets `SpatialWorld`.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; madurez de producción no verificada.
- No se documentan requisitos de hardware ni formatos cuantizados, lo que dificulta el despliegue en edge.

## Enlaces

- Hugging Face: https://huggingface.co/IPEC-COMMUNITY/SpatialRT
- Paper (arXiv): https://arxiv.org/abs/2612.14607
- HF Paper Page: https://huggingface.co/papers/2612.14607
- GitHub: https://github.com/xkqin/SpatialRT
- Dataset (equipo): https://huggingface.co/datasets/IPEC-COMMUNITY/SpatialWorld
- Dataset (mirror): https://huggingface.co/datasets/xkqin/SpatialWorld
- Web: https://spatialrt.com
- Discord: https://discord.gg/b6hfTtGtDU
