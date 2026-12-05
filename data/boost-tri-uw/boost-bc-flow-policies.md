# boost-tri-uw/boost-bc-flow-policies

## Resumen

`boost-bc-flow-policies` es una colección de 19 políticas de control robótico entrenadas mediante *behavior cloning* (imitación) con un backend de *flow matching*, publicada por el usuario `boost-tri-uw` en Hugging Face. No es un modelo de lenguaje ni un transformer generativo de texto: es un conjunto de pesos de actor (`ema_actor.pt`) para tareas de manipulación robótica en simulador, pensado como base fija de partida para *fine-tuning* con aprendizaje por refuerzo (RL). El repo ocupa 1,7 GB y se distribuye bajo licencia "other".

El interés de la publicación está en su enfoque metodológico: en lugar de ofrecer un único checkpoint, el autor proporciona políticas calibradas a tasas de éxito graduadas (aproximadamente 10, 25, 50, 75 y 90 %) sobre las mismas demostraciones. Esto permite a un investigador de RL escoger un punto de partida con un nivel de competencia controlado y estudiar cómo el *fine-tuning* mejora (o degrada) una política base débil frente a una fuerte. Las tareas cubiertas son MimicGen Stack D0 y D1, robosuite Tool Hang, FurnitureBench one_leg y Adroit Pen.

Las políticas se entrenaron con el codebase `rfm_rl` (componente `GenerativeActor`, backend de flow), cuyos detalles experimentales se documentan en `RSS_EXPERIMENTS.md` del repositorio del autor. La model card no especifica arquitectura de red, número de parámetros ni tamaño de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de flow matching, backend `GenerativeActor` del codebase `rfm_rl`; capas y dimensiones no publicadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por pasos, no modelo de contexto) |
| Tipos de cuantizacion | no disponible (pesos en `ema_actor.pt`, formato PyTorch `state_dict`) |
| Idiomas soportados | no aplica (modelo robótico; sin capacidades lingüísticas) |
| Licencia | other (términos no detallados en la model card) |
| Formato de pesos | PyTorch `state_dict` (`.pt`); normalización en `norm.npz` solo para Pen |
| Observaciones | imagen agentview + wrist 96x96 + propiocepción 9-d (Stack D0) |
| Tareas cubiertas | Stack D0, Stack D1, Tool Hang, FurnitureBench one_leg, Adroit Pen |
| Numero de politicas | 19 |
| Tamano del repo | 1,7 GB |

## Arquitectura y entrenamiento

El modelo es una política de *behavior cloning* con formulación de *flow matching*: en lugar de una regresión directa de acciones o una política gaussiana, aprende un campo de velocidad que transforma ruido en trayectorias de acción, lo que permite modelar distribuciones multimodales de comportamiento. El componente se denomina `GenerativeActor` dentro del codebase `rfm_rl`, y los detalles de configuración resueltos se incluyen en cada carpeta como `config.yaml` y `train_overrides.yaml`.

El entrenamiento usa demostraciones del dataset `amandlek/mimicgen_datasets`. Para Stack D0 son 1010 demostraciones (10 humanas de `source/stack.hdf5` más 1000 generadas por MimicGen de `core/stack_d0.hdf5`, con las humanas primero). Los niveles débiles son checkpoints tempranos del mismo entrenamiento sobre las mismas demostraciones, manteniendo el schedule completo de *learning rate* en las ejecuciones cortas. En Adroit Pen, los niveles de 75 % o superior emplean demostraciones de experto. Las tasas de éxito se midieron sobre semillas nuevas no usadas para seleccionar el checkpoint, con intervalos de ±7 puntos a n=200 y ±4,5 puntos a n=500 (2σ).

## Capacidades

- Control robótico por imitación en tareas de manipulación: apilado de cubos, inserción de herramientas, ensamblaje de muebles y manejo de un bolígrafo.
- Política visual-motora: consume imágenes de cámara (agentview y muñeca, 96x96) junto con propiocepción de 9 dimensiones.
- Generación de acciones multimodal mediante flow matching, adecuada para demostraciones con ambigüedad de comportamiento.
- Punto de partida calibrado para RL: cinco niveles de competencia por tarea (10/25/50/75/90 %), más un nivel `srmax` cuando el objetivo no se alcanza.
- Metadatos de despliegue incluidos (`deploy_metadata.json`) con claves y formas de observación y acción.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en *fine-tuning* con RL: usar un checkpoint de nivel 50 % como base y medir la ganancia de éxito tras entrenamiento RL, comparando contra bases de nivel 10 % y 75 % para estudiar el efecto del punto de partida.
- Estudio de currículos de competencia: entrenar RL desde niveles graduados para analizar si partir de una política débil acelera o estabiliza el aprendizaje frente a partir de una fuerte.
- Reproducción de experimentos: las configuraciones resueltas (`config.yaml`, `train_overrides.yaml`) y las evaluaciones crudas (`eval/*.json`) permiten replicar exactamente las tasas de éxito publicadas.
- Evaluación de algoritmos de RL sobre políticas de flow: el conjunto ofrece cinco entornos distintos (Stack, Tool Hang, FurnitureBench, Pen) con el mismo backend, útil para comparar algoritmos con una base común.
- Benchmarking de simulación a realidad: las políticas de Stack D0 y Tool Hang, con observaciones visuales a 96x96, sirven como referencia para estudiar transferencia sim-a-real en manipulación.
- Docencia y divulgación: los niveles graduados permiten demostrar en clase cómo una política de imitación mejora con más entrenamiento y cómo el RL puede superar el techo de la imitación.
- Análisis de robustez: evaluar la degradación de éxito bajo perturbaciones de inicialización (Stack D1 con inicialización amplia sirve de contraste con D0).

## Benchmarks y rendimiento

Los datos publicados son tasas de éxito en simulador, no benchmarks de lenguaje.

| Tarea | 10 % | 25 % | 50 % | 75 % | 90 % |
|---|---|---|---|---|---|
| MimicGen Stack D0 | 13,0 % (n=200) | 22,5 % (n=200) | 47,0 % (n=500) | 72,0 % (n=200) | 89,0 % (n=200) |
| MimicGen Stack D1 | — | — | 55,0 % (n=200) | — | — |
| robosuite Tool Hang | 11,5 % (n=200) | 25,0 % (n=200) | 49,5 % (n=200) | 73,5 % (n=200) | no alcanzado (mejor = 75 %) |
| FurnitureBench one_leg | 12,5 % (n=200) | 25,0 % (n=200) | 50,0 % (n=200) | no alcanzado (mejor 56,0 %, n=200) | no alcanzado |
| Adroit Pen | 10,0 % (n=500) | 26,2 % (n=500) | 51,8 % (n=500) | 75,6 % (n=500) | no alcanzado (mejor 83,6 %, n=500) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de los pesos no se detalla, aunque el repo completo (19 políticas) ocupa 1,7 GB, por lo que una sola política es de decenas de MB y cabe en cualquier GPU consumer.
- GPU recomendadas: no especificadas; por el tamaño aparente, una GPU consumer (RTX 3060 o superior) es suficiente para inferencia de una política.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repo.
- Opciones de despliegue: carga directa del `state_dict` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no compara con otras políticas de imitación ni con alternativas como Diffusion Policy o ACT, y la búsqueda web no aporta referencias relevantes (los resultados corresponden a la librería C++ Boost, sin relación).

## Limitaciones y advertencias

- Licencia "other": los términos exactos no se detallan en la model card, por lo que el uso comercial requiere consultar al autor antes de desplegar.
- Ámbito estrictamente simulado: todas las tasas de éxito se midieron en simuladores (MimicGen, robosuite, FurnitureBench, Adroit); no hay evidencia de transferencia a robots reales.
- Niveles 90 % no alcanzados en Tool Hang, FurnitureBench one_leg y Adroit Pen; en esos casos se ofrece `srmax` como mejor checkpoint confirmado.
- Regla de conjuntos de demostraciones: el RL que parta de estas bases debe usar el mismo conjunto de demostraciones con el que se entrenó la base, salvo experimento justificado; ignorarla invalida comparaciones.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican a un modelo de control, pero tampoco se documenta el comportamiento fuera de distribución.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa por parte de la comunidad.
- Arquitectura, parámetros y requisitos de hardware no documentados: dificulta la reproducibilidad sin inspeccionar el codebase `rfm_rl`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/boost-tri-uw/boost-bc-flow-policies
- Descarga directa de un checkpoint (ejemplo Stack D0 sr50): https://huggingface.co/boost-tri-uw/boost-bc-flow-policies/resolve/main/stack_d0/sr50/ema_actor.pt
- Carpeta Stack D0 sr10: https://huggingface.co/boost-tri-uw/boost-bc-flow-policies/tree/main/stack_d0/sr10
- Dataset de demostraciones MimicGen: https://huggingface.co/datasets/amandlek/mimicgen_datasets
- Codebase de entrenamiento `rfm_rl` (referenciado en la model card; URL no incluida en la información disponible)
