# jacob-valdez/dynagraph-physmem-v2

## Resumen

Dynagraph PhysMemV2 es un modelo de mundo (world model) para robótica de manipulación desarrollado por Jacob Valdez, orientado a representar de forma explícita la física de los objetos mediante memoria física tipada. El release agrupa varios componentes: el modelo de memoria física `PhysMemV2-v17-XL` (28,13 M de parámetros, dimensión `d=512`, refinador de creencia recurrente con `K=4` pasadas), una política de imitación `PhysMem-ACT` (9,55 M de parámetros) que consume el posterior del modelo de mundo, ablaciones de componentes y adaptadores sobre un modelo base congelado. No es un modelo de lenguaje: es un sistema de aprendizaje por refuerzo e imitación para control robótico en simulación MuJoCo 4.0.1.

El modelo resuelve el problema de estimar propiedades físicas no observables directamente (masa, fricción, rigidez, holgura, límite de par, entre otras) a partir de señales táctiles y de fuerza, manteniendo una creencia tipada sobre 13 slots SI y 48 márgenes físicos analíticos. Sobre esa creencia se condiciona una política de chunking de acciones que opera a 10 Hz con RGB de muñeca de 64×64, wrench de 6 ejes y tactile de punta de dedo.

Es relevante porque demuestra, con evaluación cerrada y ablaciones pareadas, que la memoria física tipada mejora la seguridad (menor tasa de daño) y la transferencia zero-shot a robots no vistos frente a memorias genéricas u opacas. Todo el trabajo está verificado exclusivamente en simulación y HIL simulado, sin validación en robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de mundo con memoria física tipada (13 slots SI) + refinador de creencia recurrente `K=4`; política ACT (Action Chunking Transformer) con FiLM + Transformer sobre posterior de 26 dimensiones |
| Parámetros totales | `PhysMemV2-v17-XL`: 28.128.051; `PhysMem-ACT`: 9,55 M; ablación Generic Memory: 23.780.605; ablación NoMem: 11.735.267; adaptadores Inkling: 9.188.585 entrenables |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la memoria es estado recurrente de creencia, no ventana de tokens) |
| Tipos de cuantización | No disponible; pesos en PyTorch (`state_dict` `.pt`) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); checkpoints de adaptadores de ~36 MB |

## Arquitectura y entrenamiento

`PhysMemV2-v17-XL` es un modelo de mundo compacto que mantiene un estado de creencia sobre 13 propiedades físicas en unidades SI (masa, fricción, fricción de agarre, rigidez, amortiguación, holgura, breakaway, crush, offsets, umbral de deslizamiento, límite de par y fricción de rosca), junto con 32 canales continuos de tactile/wrench y 48 márgenes físicos analíticos. La creencia se refina mediante un `BeliefRefiner` recurrente de 4 pasadas (`K=4`) sobre una anchura `d=512`. El esquema se identifica como `physmem-v2-model-15`. Existen ablaciones iso-ancho que sustituyen los slots tipados por memoria genérica opaca (`23,78 M`) o eliminan la memoria (`11,70 M`).

`PhysMem-ACT` es un Action Chunking Transformer a 10 Hz que procesa RGB de muñeca 64×64, wrench de 6 ejes y tactile de punta de dedo, condicionado mediante FiLM y Transformer sobre el posterior actor-legal de 26 dimensiones de `PhysMemV2`. Incorpora ensamblado temporal de cuaterniones alineado por hemisferio sin deriva. Los adaptadores `Inkling-2-Mini` combinan un LoRA de núcleo con gating posicional (`rank=8`) y cross-attention de memoria con inicialización a cero, entrenados sobre el front-end congelado de `PhysMemV2-XL` y un `Inkling-2-Mini` congelado en NVFP4 (20,9 GiB CUDA). No se detalla el volumen de tokens ni la composición exacta del dataset de entrenamiento más allá de las 35 familias multi-física y 37 habilidades del benchmark MuJoCo.

## Capacidades

- Estimación de propiedades físicas latentes (masa, fricción, rigidez, holgura, límite de par, etc.) a partir de observaciones táctiles y de fuerza.
- Modelado de mundo con creencia recurrente refinada en 4 pasadas.
- Política de manipulación por chunking de acciones a 10 Hz con entrada multimodal (RGB 64×64, wrench 6 ejes, tactile).
- Condicionamiento de política sobre posterior físico actor-legal de 26 dimensiones.
- Evaluación de márgenes físicos analíticos (48 márgenes) para planificación conservadora.
- Transferencia zero-shot a robots no vistos (Panda, TidyBot, Z1) en simulación.
- Adaptación a modelo base congelado mediante LoRA y cross-attention de memoria.
- Inferencia rápida: ~7 ms por pasada en GPU/CPU según la model card.
- No soporta tool calling, function calling, agentes de lenguaje ni capacidades multilingües.

## Casos de uso

- Manipulación robótica en simulación: usar `PhysMemV2-XL` como estimador de propiedades físicas para planificadores que necesitan masa, fricción o rigidez antes de ejecutar un agarre, reduciendo la tasa de daño frente a planificadores adaptativos.
- Política de agarre y colocación: desplegar `PhysMem-ACT` en tareas de `fixture_place` con UR5e y pinza 2F85, donde el condicionamiento sobre el posterior físico reduce el MAE de fuerza de agarre de 11,29 N a 4,85 N en semillas de test no vistas.
- Transferencia de política: evaluar la robustez de una política entrenada en un robot concreto sobre plataformas no vistas (Panda, TidyBot, Z1) usando el checkpoint zero-shot antes de fine-tuning real.
- Investigación en memoria física: usar las ablaciones (Typed, Generic, NoMem) para estudiar el impacto de la representación tipada en la seguridad y el rendimiento en entornos multi-física.
- Benchmarking de manipulación deformable: emplear la tarea `pouch_transfer` con `flexcomp` 3D para medir el rendimiento en objetos deformables con señal táctil.
- Adaptación sobre modelo base: entrenar adaptadores LoRA + cross-attention sobre el front-end congelado para nuevas familias de física, partiendo de los checkpoints `step1500`/`step1600`.
- Validación de seguridad en simulación: usar los márgenes físicos analíticos y el regulador táctil S1 para filtrar acciones que excedan límites de fuerza o par antes de ejecutarlas.

## Benchmarks y rendimiento

Resultados de la model card (evaluación cerrada en MuJoCo 4.0.1, semillas TEST disjuntas `8.500.000+`):

| Suite | Scripted | Adaptive | `PhysMemV2` v17 (11,69 M) | `PhysMemV2-v17-XL` (28,13 M) |
|---|---:|---:|---:|---:|
| 46 celdas TEST (368 jobs) | 0,208 | 0,695 | 0,669 | 0,684 |
| Tasa media de scrap/daño | 67,4 % | 10,6 % | 10,1 % | 9,2 % |
| Ablación cerrada 24 celdas (Typed/Generic/NoMem) | — | — | 0,766 / 0,771 / 0,747 | 0,783 / 0,757 / 0,757 |
| Zero-shot robots no vistos (6 celdas) | 0,354 | 0,604 | 0,708 | 0,688 |
| Fallbacks / E-STOPs | 0 / 0 | 0 / 0 | 0 / 0 (1.038 llamadas) | 0 / 0 (1.037 llamadas) |

Ablación de componentes (24 celdas × 16 semillas = 384 jobs por rung):

| Rung | Params | VAL AUC | TEST | Δ vs Full XL | Scrap |
|---|---:|---:|---:|---:|---:|
| Full `PhysMemV2-XL` | 28,13 M | 0,8998 | 0,672 | referencia | 14,3 % |
| − S1 Tactile Regulator | 28,13 M | 0,8998 | 0,677 | +0,005 | 14,1 % |
| − Analytical Physics Margins | 28,09 M | 0,8906 | 0,675 | +0,003 | 14,8 % |
| − Recurrent BeliefRefiner | 24,18 M | 0,8789 | 0,661 | −0,010 | 14,3 % |
| − Typed Physical Slots | 23,78 M | 0,8926 | 0,661 | −0,010 | 14,6 % |
| Vanilla Transformer | 11,70 M | 0,8833 | 0,652 | −0,020 | 15,6 % |
| Scripted baseline | 0 | — | 0,059 | −0,613 | 84,6 % |

`PhysMem-ACT` frente a `Blind-ACT` iso-parámetro (9,55 M):

| Tarea | Métrica | Blind-ACT | PhysMem-ACT |
|---|---|---:|---:|
| `fixture_place / ur5e_2f85` | Grip-Force MAE | 11,29 N | 4,85 N (−57,0 %) |
| `fixture_place / ur5e_2f85` | Daño cerrado | 0,333 | 0,167 (−50,0 %) |
| `fixture_place / ur5e_2f85` | Counterfactual RGB congelado (mass / crush) | +0,00 N | +38,94 N / +16,24 N |
| `fixture_place / ur5e_2f85` | `env.solved()` binario CNC 2 mm / 3° | 0,000 | 0,042 |
| `pouch_transfer / ur5e_2f85` | Grip-Force MAE | 0,74 N | 0,58 N (−21,6 %) |
| `pouch_transfer / ur5e_2f85` | `env.solved()` binario | 0,042 | 0,083 (daño 0,000) |

Adaptadores Inkling sobre `PhysMemV2-XL` (35 familias): VAL AUC 0,5400 → 0,8509 pico (@1500) / 0,8469 (@1600); VAL Brier 0,2577 → 0,1583 (−38,6 % error).

## Requisitos de hardware

- VRAM estimada: el checkpoint `PhysMemV2-XL` de 28,13 M parámetros ocupa del orden de decenas de MB en FP32; el repo completo pesa 0,7 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060 en adelante) o incluso CPU; la model card reporta ~7 ms por inferencia en GPU/CPU.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Despliegue: PyTorch nativo; el entorno de evaluación usa MuJoCo 4.0.1 y `proxsuite 0.8.2`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican, no es un LLM).
- Latencia/throughput: ~7 ms por pasada según la model card; el adaptador Inkling requiere un `Inkling-2-Mini` congelado en NVFP4 que consume 20,9 GiB de CUDA, lo que exige GPU de gama alta (A100/H100 o similar) para esa variante concreta.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `PhysMemV2-v17-XL` | 28,13 M | estado recurrente, no aplica | TEST 0,684; scrap 9,2 % | MIT | Hugging Face |
| `PhysMemV2` v17 | 11,69 M | estado recurrente, no aplica | TEST 0,669; scrap 10,1 % | MIT | Hugging Face |
| Generic Memory (ablación) | 23,78 M | estado recurrente, no aplica | TEST 0,661; scrap 14,6 % | MIT | Hugging Face |
| NoMem / Vanilla (ablación) | 11,70 M | sin memoria | TEST 0,652; scrap 15,6 % | MIT | Hugging Face |

No se dispone de comparación con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Validación exclusivamente en simulación MuJoCo 4.0.1 y HIL simulado; no hay validación en robot físico, fab de semiconductores ni entorno clínico.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes conversacionales.
- Las métricas de transferencia zero-shot y ablaciones dependen del benchmark propietario de 35 familias; la generalización fuera de ese conjunto no está demostrada.
- El adaptador Inkling requiere un modelo base externo (`Inkling-2-Mini`) en NVFP4 con 20,9 GiB de CUDA, lo que limita su despliegue a hardware de gama alta.
- Riesgo de alucinación de propiedades físicas no observable: la creencia tipada puede converger a valores plausibles pero incorrectos si la señal táctil es ambigua; los márgenes analíticos mitigan pero no eliminan este riesgo.
- La licencia MIT permite uso comercial, pero el autor no reclama validez fuera de simulación; cualquier despliegue físico requiere validación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso independiente ni replicación externa.
- No se documentan sesgos demográficos ni lingüísticos por no operar sobre texto ni datos humanos.

## Enlaces

- Hugging Face: https://huggingface.co/jacob-valdez/dynagraph-physmem-v2
- Sitio del proyecto (15 vídeos de rollout en MuJoCo 4.0.1): https://jacobfv.github.io/dynagraph/
- Código fuente y suite de benchmark de 37 familias MuJoCo: https://github.com/JacobFV/dynagraph
- Autor: https://jvboid.dev
