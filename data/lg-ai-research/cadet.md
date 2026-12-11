# LG-AI-Research/CADET

## Resumen

CADET es una colección de checkpoints de políticas de enrutamiento de PCB (diseño de pistas de circuito impreso) entrenadas por LG AI Research y publicadas junto al artículo "CADET: Construction of PCB Routing Instances with Executable Demonstrations". No es un modelo de lenguaje de propósito general, sino un conjunto de políticas de aprendizaje por refuerzo e imitación que resuelven la tarea concreta de trazar rutas en placas de circuito impreso dentro del entorno de simulación PCBWorld.

Cada checkpoint es una política basada en un transformer decoder-only de pequeño tamaño: 6 capas, dimensión de modelo 256, 8 cabezas de atención y FFN de 1024, lo que suma 6,8 millones de parámetros. El repositorio incluye seis variantes entrenadas con combinaciones distintas de imitación (behavior cloning sobre RouteDemos) y PPO, incluyendo entrenamiento desde cero y sobre datos reales de placas.

La relevancia del trabajo está en el dominio: automatizar el enrutamiento de PCB es un problema de optimización combinatoria con restricciones geométricas y eléctricas, y CADET demuestra que políticas transformer pequeñas, entrenadas con demostraciones ejecutables, pueden abordarlo. La licencia es restrictiva (EXAONE 1.2 NC, solo investigación y educación, sin uso comercial del modelo ni de las placas generadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (política de RL) |
| Parametros totales | 6,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (solo investigación y educación) |
| Formato de pesos | PyTorch (`.pt` con `policy_state_dict`, `args` y `obs_probe`) |

Detalles de la arquitectura: 6 capas, `d_model` 256, 8 cabezas de atención, FFN de 1024, semilla 42. Tamaño del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

La política es un transformer decoder-only que consume observaciones del entorno PCBWorld y produce acciones de enrutamiento. El modelo es deliberadamente compacto (6,8 M de parámetros) para permitir iteración rápida en un bucle de RL. Los seis checkpoints publicados corresponden a distintas estrategias de entrenamiento:

| Fichero | Fila del paper | Entrenamiento |
|---|---|---|
| `cadet.pt` | CADET | Behavior cloning sobre RouteDemos + fine-tuning con PPO |
| `cadet_bc.pt` | CADET-BC | Solo behavior cloning sobre RouteDemos |
| `ppo_routedemos.pt` | PPO (RouteDemos) | PPO desde cero sobre RouteDemos |
| `ppo_routedemos_no_tryroute.pt` | PPO (w/o TryRoute) | PPO desde cero sobre RouteDemos sin TryRoute |
| `ppo_d2.pt` | PPO (D2) | PPO desde cero sobre PCBWorld D2 |
| `ppo_real.pt` | PPO (real) | PPO desde cero sobre D3-B ref (placas reales) |

La innovación metodológica del paper es la construcción de instancias de enrutamiento con demostraciones ejecutables (RouteDemos), que permiten combinar imitación y refuerzo. El entrenamiento se realiza dentro de PCBWorld, el simulador publicado por el mismo grupo. Cada fichero incluye además una sonda de observación (`obs_probe`) para verificar la coherencia del espacio de observaciones al cargar los pesos.

## Capacidades

- Enrutamiento de pistas en placas de PCB dentro del simulador PCBWorld.
- Política de decisión secuencial (acción por paso) sobre observaciones del entorno de diseño.
- Aprendizaje por imitación y por refuerzo: variantes BC, PPO y combinadas.
- Generalización a placas reales en la variante `ppo_real.pt` (entrenada sobre D3-B ref).
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Automatización del enrutamiento en flujos de diseño de PCB: integrar la política en PCBWorld para generar rutas iniciales que un diseñador humano revise y refine, reduciendo el tiempo de trazado manual.
- Investigación en RL aplicado a EDA (electronic design automation): usar los checkpoints como línea base reproducible para comparar nuevos algoritmos de enrutamiento.
- Estudio de imitación frente a refuerzo: comparar `cadet_bc.pt` con `ppo_routedemos.pt` y `cadet.pt` para analizar cuánto aporta el fine-tuning con PPO sobre el behavior cloning.
- Evaluación de robustez en placas reales: emplear `ppo_real.pt` para medir la transferencia de políticas entrenadas en simulación a geometrías de placas reales (D3-B ref).
- Ablación de componentes del entorno: usar `ppo_routedemos_no_tryroute.pt` para cuantificar el impacto de la acción TryRoute en el rendimiento final.
- Docencia y experimentación: dado el tamaño reducido (6,8 M de parámetros) y la licencia educativa, sirve para prácticas de RL e imitación en un dominio de ingeniería concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper (arXiv:2611.16913) para las métricas, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: muy baja; con 6,8 M de parámetros los pesos ocupan decenas de MB, por lo que cualquier GPU consumer reciente es suficiente.
- GPU recomendadas: no se especifican; una RTX 3060 o superior basta para inferencia. Para entrenamiento con PPO conviene una GPU con más memoria por el entorno de simulación, no por el modelo.
- Cabe en cualquier GPU consumer y también en CPU para inferencia.
- Despliegue: carga directa con PyTorch (`torch.load`) del `policy_state_dict` dentro de PCBWorld; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de enrutamiento de PCB con políticas transformer publicadas bajo el mismo entorno.

## Limitaciones y advertencias

- Licencia EXAONE 1.2 NC: solo investigación y educación. No se permite el uso comercial del modelo ni de su salida, incluidas las placas enrutadas con él.
- El código de CADET y PCBWorld tiene licencia separada; hay que revisar ambos repositorios antes de reutilizar.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene capacidades generales.
- Dependencia fuerte del entorno PCBWorld: los pesos solo tienen sentido dentro de ese simulador y su espacio de observaciones.
- Riesgo de sobreajuste a la distribución de entrenamiento (RouteDemos, D2 o D3-B ref); el rendimiento en placas fuera de esa distribución no está documentado en la información disponible.
- Sin datos publicados de benchmarks ni de sesgos en el repositorio; la evaluación completa requiere consultar el paper.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación externa todavía.

## Enlaces

- Hugging Face: https://huggingface.co/LG-AI-Research/CADET
- Paper: https://huggingface.co/papers/2611.16913
- Código CADET: https://github.com/LGAI-Research/CADET
- Entorno PCBWorld: https://github.com/LGAI-Research/PCBWorld
- Licencia: https://huggingface.co/LG-AI-Research/CADET/blob/main/LICENSE
