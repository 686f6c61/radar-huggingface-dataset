# andreasburger/hip

## Resumen

HIP (Hessian Interatomic Potentials) es una familia de modelos de potenciales interatómicos para química computacional que predicen directamente la matriz Hessiana (segundas derivadas de la energía respecto a las coordenadas atómicas) sin calcular derivadas por diferenciación automática. Lo desarrolla Andreas Burger junto con un grupo de investigadores de la Universidad de Copenhague y del Vector Institute / Universidad de Toronto (entre ellos Tejs Vegge, Arghya Bhowmik y Alan Aspuru-Guzik). El problema que resuelve es el coste prohibitivo de obtener Hessianos para moléculas grandes, necesarios para optimización de geometrías, búsqueda de estados de transición, cálculo de frecuencias vibracionales y termoquímica.

Los checkpoints publicados en este repositorio (`hip_v2`, `hip_v3`, `hip_v3-1`, `hip_v2-1`, `hesspred_v1`, `hip_mace`) son variantes de EquiformerV2, una red neuronal equivariante a rotaciones, entrenadas sobre moléculas pequeñas neutras de H, C, N y O. El trabajo posterior del autor extiende la idea a modelos fundacionales congelados como UMA-S-1.2 y OrbMol-v2 (paquetes HIP-UMA, HIP-Orb y HIPO). Es relevante ahora porque propone sustituir la diferenciación de la predicción de fuerzas por una cabeza que predice el Hessiano de forma directa, lo que reduce el coste computacional en moléculas medianas y grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EquiformerV2 (transformer equivariante E(3)/SE(3), grafo de átomos con cutoff) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de grafo molecular); grafo de backbone de 5 Å y grafo Hessiano recomendado de 5-7 Å sin límite de vecinos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numérico sobre estructuras moleculares) |
| Licencia | no disponible |
| Formato de pesos | checkpoint `.ckpt` (PyTorch Lightning); tamaño del repo 9.4 GB |

Checkpoints incluidos:

| Checkpoint | Descripción | SHA-256 |
|---|---|---|
| `ckpt/hip_v3-1.ckpt` | Recomendado; mismos pesos que `hip_v3` con ajustes de grafo fijados (grafo Hessiano 6 Å, `max_neighbors` 1000) | `040126d64c134c56e93839fa334853a42eb5a3b3b4b9de5db6ede5b66e2364e9` |
| `ckpt/hip_v2-1.ckpt` | Mismos pesos que `hip_v2` con grafo Hessiano de 5 Å y `max_neighbors` 1000 | `6beda9642a018b37fa743335f8654297dc7c0ca1ae555a311cb7826b55b21843` |
| `hip_v3` | Entrenado end-to-end con optimizador Muon y fuerzas directas | no disponible |
| `hip_v2` | Versión usada en el paper original | no disponible |
| `hesspred_v1` | Usado en el paper; ajuste fino desde HORM EquiformerV2 para predecir Hessianos | no disponible |
| `hip_mace` | No publicado; usado en el repositorio `hip-mace` | no disponible |

## Arquitectura y entrenamiento

Los modelos son variantes de EquiformerV2, un transformer equivariante a rotaciones que opera sobre un grafo de átomos con aristas definidas por un cutoff radial. El backbone se entrena con un grafo de 5 Å y la cabeza Hessiana ve pares de átomos hasta aproximadamente 5-12 Å (la mayor distancia de par en el conjunto de entrenamiento es 12.21 Å). La innovación principal es que la matriz Hessiana se predice directamente mediante una cabeza dedicada en lugar de obtenerse por diferenciación automática de la energía o de las fuerzas, lo que evita el coste cuadrático asociado a segundas derivadas sobre redes profundas.

`hip_v3` se entrenó end-to-end con el optimizador Muon y supervisión directa de fuerzas. `hip_v2` también se entrenó end-to-end y es la versión reportada en el paper. `hesspred_v1` parte de un HORM EquiformerV2 y se ajusta para predecir Hessianos. El conjunto de entrenamiento del paper original se restringe a moléculas pequeñas neutras compuestas por H, C, N y O. No se detalla en la ficha el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo numérico de este tipo).

Un punto crítico documentado por el autor: usar un grafo Hessiano completamente conectado en inferencia (el valor por defecto antiguo del código) degrada los Hessianos de moléculas grandes en torno a un factor de 40 en moléculas de PubChem de 30 a 100 átomos. La configuración recomendada es un grafo Hessiano de 5-7 Å sin límite de vecinos; para modelos nuevos, backbone de 5 Å, grafo Hessiano de 5 Å sin límite de vecinos y un suavizado de aristas (`configs/train_envelope.yaml`). `hip_v2-1.ckpt` y `hip_v3-1.ckpt` incorporan estos ajustes; requieren el código del repositorio principal posterior al 11/11/2026 (parámetro `hessian_graph_cutoff`).

## Capacidades

- Predicción directa de la matriz Hessiana (segundas derivadas de la energía respecto a coordenadas nucleares) para moléculas pequeñas de H, C, N y O.
- Predicción de fuerzas atómicas y energías como parte del backbone EquiformerV2.
- Cálculo de frecuencias vibracionales, modos normales y propiedades termoquímicas derivadas del Hessiano.
- Optimización de geometrías moleculares y búsqueda de estados de transición (la búsqueda de TS se implementa en el paquete posterior HIPO).
- Soporte de cálculo de caminos de reacción (IRC) y relajación por lotes en GPU mediante el paquete HIPO.
- Modelos heredados disponibles para Hessianos en moléculas con átomos más allá de H, C, N, O mediante los modelos fundacionales UMA-S-1.2 y OrbMol-v2 congelados (paquetes HIP-UMA y HIP-Orb).
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo numérico para química computacional.

## Casos de uso

- Cálculo de frecuencias vibracionales en cribado de materiales: HIP permite obtener el Hessiano directamente, evitando diferenciar la red, lo que facilita calcular espectros IR y frecuencias de vibración de moléculas pequeñas de H/C/N/O en pipelines de descubrimiento de fármacos o catalizadores.
- Optimización de geometrías moleculares en química cuántica: con el Hessiano disponible se pueden aplicar métodos de Newton-Raphson o quasi-Newton (BFGS) para converger geometrías de equilibrio en pocos pasos, acelerando estudios conformacionales.
- Búsqueda de estados de transición: los Hessianos de alta calidad son el ingrediente principal de métodos de búsqueda de TS; el paquete HIPO del autor integra esta funcionalidad junto con relajación por lotes en GPU.
- Cálculo de caminos de reacción (IRC): combinando HIP con HIPO puede trazarse el camino de mínima energía desde un estado de transición hacia reactivos y productos, útil en estudios de mecanismos de reacción.
- Termoquímica computacional: las frecuencias vibracionales derivadas del Hessiano alimentan cálculos de energía libre de Gibbs y entropía, aplicables a cribado de reacciones.
- Cribado de moléculas en PubChem o bases públicas: HIP se ha evaluado en moléculas de 30 a 100 átomos de PubChem; con la configuración correcta de grafo Hessiano es utilizable en lotes sobre este tipo de bases.
- Investigación metodológica en potenciales interatómicos: el código y los checkpoints permiten reproducir y extender el método a otros backbones (ya iniciado con MACE en `hip-mace`) o a modelos fundacionales (HIP-UMA, HIP-Orb).
- Estimación de propiedades vibracionales en líquidos y sólidos moleculares: dentro del alcance restringido de H, C, N, O del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un experimento de ablación de cutoff (`results_cutoff_ablation` en la rama `natcompsci-rebuttal` del repositorio) donde un grafo Hessiano completamente conectado empeora el error en Hessianos de moléculas de PubChem de 30-100 átomos en torno a un factor de 40 respecto al grafo Hessiano de cutoff fijado.

## Requisitos de hardware

- El repositorio ocupa 9.4 GB, lo que sugiere checkpoints de EquiformerV2 de tamaño medio; no se concreta el número exacto de parámetros en la ficha.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo se esperan varios GB por checkpoint, en línea con otras variantes de EquiformerV2 de pequeño y mediano tamaño.
- GPU recomendadas: no disponible. El paquete HIPO del autor menciona relajación "batched GPU", lo que sugiere ejecución en GPU con capacidad de memoria para lotes de moléculas; una A100, H100 o RTX 4090 con 24 GB o más es un perfil razonable, aunque no está confirmado en la documentación.
- Compatibilidad con GPU de consumo: presumiblemente sí en tarjetas con ≥ 8-16 GB según el lote y el tamaño molecular; no confirmado.
- Opciones de despliegue: el código propio de HIP y HIPO (PyTorch + PyTorch Lightning, checkpoints `.ckpt`); no se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo autoregresivo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / grafo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP (EquiformerV2) | Potencial interatómico con Hessiano directo | no disponible | Backbone 5 Å; Hessiano 5-7 Å | no disponible | Hugging Face `andreasburger/hip`, código en GitHub |
| HIP-UMA | Cabeza Hessiana sobre UMA-S-1.2 congelado | usa UMA-S-1.2 | no disponible en la ficha | no disponible | Dataset `andreasburger/HIP-UMA-OMol25` |
| HIP-Orb | Cabeza Hessiana sobre OrbMol-v2 congelado | usa OrbMol-v2 | no disponible en la ficha | no disponible | Dataset `andreasburger/HIP-OrbMol-OMol25` |
| HORM EquiformerV2 | Predecesor base para `hesspred_v1` | no disponible | no disponible | no disponible | no disponible en la ficha |
| MACE (`hip-mace`) | Variante no publicada sobre MACE | no disponible | no disponible | no disponible | Repositorio `hip-mace` |

## Limitaciones y advertencias

- Alcance químico limitado en los checkpoints publicados: entrenados sobre moléculas pequeñas neutras de H, C, N y O. No cubren metales, iones, moléculas cargadas ni elementos pesados en los checkpoints de este repo.
- El uso de un grafo Hessiano completamente conectado en inferencia degrada significativamente los resultados (factor de ~40 en moléculas de 30-100 átomos). Es imprescindible usar `hip_v3-1.ckpt` / `hip_v2-1.ckpt` o configurar `hessian_graph_cutoff` en el código.
- Compatibilidad de código: `hip_v2-1.ckpt` y `hip_v3-1.ckpt` requieren el código principal posterior al 11/11/2026. Con versiones anteriores pueden aparecer errores o resultados distintos.
- Licencia no declarada en la ficha: no es posible confirmar si el uso comercial está permitido. Antes de integrarlo en un producto conviene consultar el repositorio de GitHub y el paper.
- Comparativas en benchmarks con otros potenciales interatómicos (MACE-OFF, OrbMol, UMA) no figuran en la información disponible; no se pueden reportar métricas de error energético o de fuerzas aquí.
- Los checkpoints `hip_mace` no están publicados o documentados en la ficha; no se recomienda su uso en producción.
- Sesgos y riesgo de alucinación: al ser un modelo numérico supervisado, no genera texto; el riesgo relevante es la extrapolación fuera de la distribución química de entrenamiento (elementos, cargas y tamaños no vistos).
- Algunos paquetes más modernos (HIP-UMA, HIP-Orb, HIPO) están en repositorios separados y pueden tener licencias y dependencias distintas; conviene revisarlos por separado.

## Enlaces

- Hugging Face: https://huggingface.co/andreasburger/hip
- Checkpoints: https://huggingface.co/andreasburger/hip/tree/main/ckpt
- Paper (arXiv): https://arxiv.org/abs/2509.21624
- Paper (Nature Computational Science, 2026): https://doi.org/10.1038/s43588-026-01066-x
- Código HIP: https://github.com/BurgerAndreas/hip
- Resultados de ablación de cutoff: https://github.com/BurgerAndreas/hip/tree/natcompsci-rebuttal/results_cutoff_ablation
- HIP-UMA (código): https://github.com/BurgerAndreas/hip-uma
- HIP-UMA (checkpoints): https://huggingface.co/datasets/andreasburger/HIP-UMA-OMol25/tree/main/checkpoints
- HIP-UMA (dataset): https://huggingface.co/datasets/andreasburger/HIP-UMA-OMol25
- HIP-Orb (código): https://github.com/BurgerAndreas/hip-orb
- HIP-Orb (checkpoints): https://huggingface.co/datasets/andreasburger/HIP-OrbMol-OMol25/tree/main/checkpoints
- HIP-Orb (dataset): https://huggingface.co/datasets/andreasburger/HIP-OrbMol-OMol25
- HIPO (relajación y TS): https://github.com/BurgerAndreas/HIPO
- hip-mace: https://github.com/BurgerAndreas/hip-mace
