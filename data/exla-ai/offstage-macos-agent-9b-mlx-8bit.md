# exla-ai/offstage-macos-agent-9b-mlx-8bit

## Resumen

Offstage macOS Agent 9B es un modelo vision-lenguaje (VLM) especializado en automatizacion de escritorio macOS, desarrollado por exla-ai sobre el modelo base Tongyi-MAI/MAI-Gym-9B (familia qwen3_5). Con 9.409.813.744 parametros, se distribuye en formato MLX cuantizado a 8 bits (group_size=64, 8,864 bits por peso) para su ejecucion local en Apple Silicon, con un tamano de repositorio de 10,4 GB.

El modelo resuelve dos problemas concretos: la actuacion como agente de computer-use en macOS (interpretar el estado de la pantalla y emitir acciones multi-paso) y el grounding visual sub-segundo (localizar controles de interfaz en coordenadas normalizadas 0..1000). Ha sido afinado en BF16 puro sobre 4 GPU NVIDIA H100 80GB SXM5 con un corpus quirurgico de macOS 27, sin ruido y con cero fuga de datos, y posteriormente fusionado y cuantizado en una sola pasada a 8 bits MLX.

Su relevancia actual radica en que ofrece, bajo licencia Apache 2.0 y con solo 9,4B parametros, un rendimiento en tareas live de macOS (83,3% en Offstage macOS-Bench v2) cercano al de modelos tres veces mayores como Qwen3.8-27B (91,7%), con latencias de grounding en torno a 670-736 ms en un Apple M5 Max. Esta pensado para integrarse en sandboxes GUI de macOS y para ejecucion local en Macs con 16 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (VLM), familia qwen3_5, con ViT congelado |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group_size=64, 8,864 bpw); el modelo base se entreno en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Modelo base | Tongyi-MAI/MAI-Gym-9B |
| Tamano del repositorio | 10,4 GB |
| Pipeline | image-text-to-text |
| Hardware de entrenamiento | 4x NVIDIA H100 80GB SXM5 (BF16 puro) |

## Arquitectura y entrenamiento

El modelo parte de MAI-Gym-9B, un VLM de la familia qwen3_5 con un codificador visual (ViT) y un decodificador de lenguaje. El ajuste fino se realizo en BF16 puro con un receta LoRA de rango 16 y un schedule de learning rate de 1,3e-5 a 1e-6 con decaimiento coseno completo, manteniendo el ViT congelado. Tras el entrenamiento, los pesos se fusionaron en BF16 completo (sin error de doble cuantizacion) y se cuantizaron en una sola pasada a 8 bits MLX.

El corpus de entrenamiento es deliberadamente reducido y de alta precision: 2.144 controles nativos de macOS 27 con anotacion pixel-perfect, recortes con zoom Retina al 40%, un escritorio Retina limpio de 2880x1800 (Wave-UI, excluyendo todas las filas de screenspot) y 12 trayectorias hibridas multi-turno verificadas y disjuntas de Offstage Mac-Gym. La ablacion realizada por los autores muestra que anadir datasets auto-scrapeados de accesibilidad (OS-Atlas 8K-18K, Aria-UI 13K) degradaba el grounding de iconos de apps pro (54,67% a 52,67% en ScreenSpot-Pro macOS) por bounding boxes ruidosas y sobreajuste a etiquetas del arbol de accesibilidad; la receta quirurgica sin ruido elevo ScreenSpot-Pro macOS a 66,00% en BF16 (+11,33 puntos sobre el base).

## Capacidades

- Grounding visual sub-segundo: localiza controles de interfaz macOS en coordenadas normalizadas 0..1000 con error L2 bajo (4,76 en macOS-Ground-27) y latencias de ~670 ms en M5 Max con thinking desactivado.
- Agente de computer-use multi-paso: ejecuta trayectorias de 10-12 pasos sobre escritorios macOS reales, incluyendo navegacion GUI pura por pixeles, CLI y apps nativas.
- Automatizacion de navegador: resuelve flujos de autenticacion, tablas dinamicas con modales, scroll largo con consentimiento y navegacion multi-paso en Safari y Chrome.
- Tareas de desarrollo y CLI: correccion y compilacion Swift, depuracion de servidores en terminal y aplicacion de parches con git diff.
- Control de apps nativas de macOS: organizacion de arboles de Finder y ajustes via defaults y Spotlight.
- Inspeccion de simulador iOS y escenarios multi-app.
- Procesamiento image-text-to-text: recibe capturas de pantalla y texto, y devuelve acciones o coordenadas.
- Soporte de modo thinking configurable (enable_thinking), con etiquetas think para razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Agentes de automatizacion de escritorio macOS: el modelo interpreta capturas Retina de 2880x1800 y emite clics y acciones sobre controles nativos, adecuado para RPA moderna que sustituye selectores por grounding visual.
- Grounding de controles en tiempo real: con ~670 ms por localizacion y error L2 de 4,76, sirve para asistentes que necesitan senalar o pulsar botones concretos en pantalla sin latencia perceptible.
- Pruebas end-to-end de aplicaciones de escritorio: ejecuta trayectorias deterministas sobre sandboxes macOS 27 (4,35 s por turno) para validar flujos de navegador, CLI y apps nativas en CI.
- Automatizacion de flujos web con GUI pura: resuelve autenticacion, modales y scroll en Chrome y Safari sin acceso al DOM ni shell, util cuando la web no expone API.
- Soporte a desarrolladores en terminal: depuracion de servidores, aplicacion de parches git y compilacion Swift dentro de un agente que observa la pantalla y actua.
- Inspeccion de simuladores iOS: el modelo puede abrir y examinar apps en el simulador para tareas de QA o exploracion.
- Ejecucion local en Macs Apple Silicon: con 10,4 GB de pesos y 16 GB o mas de memoria unificada, permite desplegar el agente en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion en un unico Apple Mac Studio M5 Max (36 GB, 8 bits MLX), con cero solapamiento respecto a las 586 imagenes de grounding y 12 tareas live reservadas. Error L2 en espacio normalizado 0..1000.

| Benchmark | Offstage 9B (9,4B, 10,4 GB) | MAI-Gym-9B base | offstage-cua-v2 (8,8B) | offstage-ground-v2 (4,4B) | Qwen3.8-27B (27,8B) |
|---|---|---|---|---|---|
| Live Offstage macOS-Bench v2 (12 tareas) | 83,3% (10/12, 4,35 s/turno) | 50,0% (6/12, 6,72 s/turno) | 91,7% (con planner 27B) | no aplica (grounder) | 91,7% |
| macOS-Ground-27 (73 controles) | 95,89% (L2 4,76, 672 ms) | 87,67% (L2 41,34, 759 ms) | 91,78% (L2 9,70, 1.390 ms) | 97,26% (L2 4,45, 880 ms) | 100,0% (L2 11,45, 2.790 ms) |
| ScreenSpot-v2 Desktop (334) | 94,01% (L2 33,57, 736 ms) | 91,02% (L2 61,60, 806 ms) | 92,00% @150 | 91,33% @150 | no disponible |
| ScreenSpot-Pro macOS (150) | 62,00% 8-bit / 66,00% BF16 (2.813 ms) | 55,33% 8-bit / 54,67% BF16 | 68,75% @80 | 62,50% @80 | 70,00% @80 |
| GUIrilla-Gold (200 apps) | 85,50% (L2 36,92, 819 ms) | 85,50% (L2 48,77, 894 ms) | 87,33% @150 | 83,33% @150 | 88,00% @150 |

Desglose en tareas live: navegador GUI 4/4 (frente a 0/4 del base), CLI 3/3, nativas macOS 2/3, simulador y multi-app 1/2. Media de 10,58 pasos por tarea frente a 11,92 del base.

## Requisitos de hardware

- VRAM/memoria unificada: 10,4 GB de pesos en 8 bits MLX; se recomienda un minimo de 16 GB de memoria unificada y 36 GB para margen comodo (configuracion de evaluacion).
- GPU recomendadas: Apple Silicon (M5 Max evaluado); el formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Macs Apple Silicon con 16 GB o mas; no aplica a GPU discretas por el formato MLX.
- Despliegue: servidor mlx-vlm (>=0.8.4) con `python -m mlx_vlm.server`, `--max-num-seqs 1` y `--vision-cache-size 4`; tambien integrado en los sandboxes GUI de offstage cloud via endpoints `/v1/sandboxes/:id/ground` y `/v1/sandboxes/:id/input`.
- Latencia: ~670 ms por grounding en M5 Max con thinking desactivado; 736 ms en ScreenSpot-v2 Desktop; 2.813 ms en ScreenSpot-Pro; 4.352 ms por turno en tareas live (1,54x mas rapido que el base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Offstage macOS Agent 9B | 9,4B | no disponible | 83,3% live macOS; 66,00% ScreenSpot-Pro BF16 | Apache 2.0 | Hugging Face (MLX 8-bit) |
| MAI-Gym-9B (base) | 9,4B | no disponible | 50,0% live macOS; 54,67% ScreenSpot-Pro BF16 | Apache 2.0 | Hugging Face |
| offstage-macos-cua-v2 | 8,8B | no disponible | 91,7% live con planner 27B; 68,75% ScreenSpot-Pro @80 | MIT | no disponible |
| offstage-macos-ground-v2 | 4,4B | no disponible | 97,26% macOS-Ground-27; 62,50% ScreenSpot-Pro @80 | MIT | no disponible |
| Qwen3.8-27B | 27,8B | no disponible | 91,7% live macOS; 70,00% ScreenSpot-Pro @80 | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente para macOS 27; el rendimiento en otras versiones de macOS, Linux o Windows no esta validado.
- Idioma limitado al ingles: las instrucciones en castellano u otros idiomas pueden degradar la precision del agente.
- La cuantizacion a 8 bits reduce el rendimiento en ScreenSpot-Pro macOS de 66,00% (BF16) a 62,00%, una perdida de 4 puntos.
- El corpus de entrenamiento es muy pequeno y quirurgico (2.144 controles y 12 trayectorias); puede generalizar peor a interfaces no representadas en el conjunto.
- Riesgo de alucinacion en la localizacion de controles: los autores documentan que los datasets de accesibilidad ruidosos degradan el grounding, por lo que entornos con bounding boxes poco fiables son un riesgo.
- La evaluacion se realizo en un unico Mac Studio M5 Max; el rendimiento en otros chips Apple Silicon puede variar.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni soporte por parte de los autores.
- Formato MLX: no es directamente portable a stacks CUDA (vLLM, TGI) sin conversion previa.
- Solo 0 descargas y 0 likes en el momento de la consulta; ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/exla-ai/offstage-macos-agent-9b-mlx-8bit
- Modelo base: https://huggingface.co/Tongyi-MAI/MAI-Gym-9B
- offstage cloud: https://offstage.cloud
