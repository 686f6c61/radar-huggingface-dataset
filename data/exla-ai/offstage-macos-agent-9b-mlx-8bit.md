# exla-ai/offstage-macos-agent-9b-mlx-8bit

## Resumen

Offstage macOS Agent 9B es un modelo vision-lenguaje (image-text-to-text) de 9.409 millones de parámetros, especializado en automatización de escritorio macOS (computer use) y en localización visual de elementos de interfaz (GUI grounding). Lo desarrolla exla-ai (offstage cloud) partiendo del modelo base Tongyi-MAI/MAI-Gym-9B, de la familia qwen3_5. Esta ficha concreta es la versión cuantizada a 8 bits en formato MLX, pensada para ejecutarse en Apple Silicon.

El modelo resuelve un problema específico: los modelos frontera generalistas rinden mal cuando deben operar interfaces reales de macOS (navegador, apps nativas, simulador de iOS, terminal). Offstage lo aborda con un corpus quirúrgico, sin ruido y sin fuga de datos, compuesto por controles nativos de macOS 27, recortes Retina al 40% de zoom, capturas de escritorio 2880×1800 y trayectorias híbridas multi-turno. El resultado es un agente que combina grounding visual de menos de un segundo con ejecución de tareas de varios pasos.

Es relevante ahora porque demuestra que un modelo de 9.4B puede acercarse a un modelo de 27B en tareas live de macOS (10/12 frente a 11/12) con una ventana de contexto y un coste de cómputo mucho menores, y porque se distribuye con licencia Apache 2.0 y pesos MLX ejecutables en un Mac con 16 GB o más de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (image-text-to-text), familia qwen3_5, con grounding visual integrado |
| Parametros totales | 9.409.813.744 (9.4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group_size=64, 8.864 bits por peso); el modelo base admite BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamano del repositorio | 10.4 GB |
| Pipeline | image-text-to-text |
| Hardware de entrenamiento | 4× NVIDIA H100 80GB SXM5 en BF16 puro |

## Arquitectura y entrenamiento

El modelo parte de Tongyi-MAI/MAI-Gym-9B (arquitectura qwen3_5) y se ajusta como agente híbrido de computer use con capacidad de grounding visual. El entrenamiento se realizó en BF16 puro sobre 4 GPU NVIDIA H100 80GB SXM5, con un corpus macOS estrictamente controlado: controles nativos de macOS 27, recortes Retina con 40% de zoom, capturas de escritorio Retina 2880×1800 limpias (excluyendo las filas de screenspot) y 12 trayectorias híbridas multi-turno verificadas y disjuntas del conjunto de evaluación (Offstage Mac-Gym). Tras el ajuste, los pesos se fusionaron en BF16 completo (sin doble cuantización) y se cuantizaron en una sola pasada a 8 bits MLX.

La innovación metodológica documentada es la receta de datos: los autores reportan que añadir grandes datasets auto-scrapeados de accesibilidad de escritorio (OS-Atlas 8K–18K, Aria-UI 13K) degrada el grounding de iconos de apps pro (54.67% → 52.67% en ScreenSpot-Pro macOS) por cajas ruidosas y sobreajuste a etiquetas literales del árbol de accesibilidad. Sustituirlo por datos quirúrgicos y sin ruido aporta +13.3 puntos según sus ablaciones. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a ejecución de tareas en escritorio.
- Grounding visual de elementos de interfaz: devuelve coordenadas normalizadas (espacio 0..1000) para clicar sobre controles identificados por descripción en lenguaje natural.
- Computer use sobre macOS: operación de navegador (Chrome, Safari), apps nativas, terminal y simulador de iOS.
- Ejecución híbrida: combina acciones de GUI puramente por píxeles con comandos de shell (CLI de Swift y Node).
- Soporte de tool calling / function calling: la API de sandbox expone operaciones como clic y endpoint de grounding.
- Capacidad de agente multi-turno con estado, verificada en tareas deterministas de extremo a extremo.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de flujos en navegador: el modelo puede completar secuencias de autenticación, modales con tablas dinámicas, scroll largo con consentimiento y navegación multi-paso en Safari, con 4/4 tareas superadas en el benchmark live. Es adecuado porque su grounding por píxeles evita depender del árbol de accesibilidad.
- Depuración y compilación de proyectos Swift y Node desde terminal: tareas como corregir y compilar, depurar un servidor o aplicar un parche a partir de un diff, con 3/3 superadas. Encaja por su capacidad de alternar acciones de GUI y comandos de shell.
- Organización de archivos en Finder: reorganización de árboles de directorios mediante clics reales sobre la interfaz, una de las tareas nativas resueltas. Útil para scripts de mantenimiento de escritorio sin acceso directo al sistema de archivos.
- Configuración del sistema vía defaults y Spotlight: ajuste de preferencias de macOS y búsqueda de aplicaciones por interfaz, adecuado para aprovisionamiento de máquinas de desarrollo.
- Inspección de apps en el simulador de iOS: uso de simctl o inspección visual de la app dentro del simulador, útil en pipelines de QA móvil.
- Grounding como servicio para agentes de terceros: el endpoint /v1/sandboxes/:id/ground permite resolver una descripción en lenguaje natural a coordenadas de pantalla en menos de un segundo (672 ms en macOS-Ground-27), integrándose en cualquier orquestador de agentes.
- Asistencia local en Mac para tareas repetitivas: al ejecutarse en MLX sobre Apple Silicon con 16 GB o más de memoria unificada, permite automatizaciones privadas sin enviar capturas de pantalla a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en un Mac Studio M5 Max (36 GB, 8-bit MLX) con conjuntos estrictamente reservados. Error L2 en espacio normalizado 0..1000.

| Benchmark | offstage-macos-agent-9b | MAI-Gym-9B (base) | offstage-macos-cua-v2 (8.8B) | offstage-macos-ground-v2 (4.4B) | qwen3.8-27b (27.8B) |
|---|---|---|---|---|---|
| Offstage macOS-Bench v2 (12 tareas live) | 83.3% (10/12), 4.35 s/turno | 50.0% (6/12), 6.72 s/turno | 91.7% (con planificador 27B) | no aplica (solo grounding) | 91.7% (11/12) |
| macOS-Ground-27 (73 controles) | 95.89% (70/73), L2 4.76, 672 ms | 87.67% (64/73), L2 41.34, 759 ms | 91.78%, L2 9.70, 1.390 ms | 97.26%, L2 4.45, 880 ms | 100.0%, L2 11.45, 2.790 ms |
| ScreenSpot-v2 Desktop (334) | 94.01% (314/334), L2 33.57, 736 ms | 91.02% (304/334), L2 61.60, 806 ms | 92.00% @150, L2 38.93 | 91.33% @150, L2 36.96 | no disponible |
| ScreenSpot-Pro macOS (150) | 62.00% 8-bit (66.00% BF16), 2.813 ms | 55.33% 8-bit (54.67% BF16) | 68.75% @80, 3.960 ms | 62.50% @80, 2.500 ms | 70.00% @80, 8.710 ms |
| GUIrilla-Gold (200 apps) | 85.50% (171/200), L2 36.92, 819 ms | 85.50% (171/200), L2 48.77 | 87.33% @150, L2 29.17 | 83.33% @150 | 88.00% @150, L2 32.40 |

Desglose de la mejora en ejecución live frente al modelo base: navegador GUI de 0/4 a 4/4, CLI de desarrollo 3/3, apps nativas 2/3, simulador y multi-app de 0/2 a 1/2. Media de 10.58 pasos por tarea (frente a 11.92 del base) y 4.352 ms por turno (1.54× más rápido que los 6.716 ms del base).

## Requisitos de hardware

- VRAM/memoria unificada: 10.4 GB de pesos en 8 bits MLX; el autor indica que funciona en cualquier Mac Apple Silicon con 16 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series); los benchmarks se ejecutaron en un Mac Studio M5 Max de 36 GB. El entrenamiento se hizo en 4× NVIDIA H100 80GB SXM5, pero esta versión MLX está orientada a Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o más; no se distribuye en este repositorio un formato para GPU NVIDIA de consumo.
- Opciones de despliegue: librería MLX (formato nativo del repo), API compatible con OpenAI en inference.offstage.cloud (modelo "offstage/macos-agent-9b") y sandboxes de offstage cloud con endpoint de grounding.
- Latencia y throughput: 672 ms por grounding en macOS-Ground-27, 736 ms en ScreenSpot-v2 Desktop, 819 ms en GUIrilla-Gold y 2.813 ms en ScreenSpot-Pro macOS (8 bits); 4.352 ms por turno en tareas live.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| offstage-macos-agent-9b | 9.4B | no disponible | 83.3% en macOS-Bench v2; 95.89% en macOS-Ground-27 | Apache 2.0 | Pesos MLX en HF y API en offstage cloud |
| MAI-Gym-9B (base) | 9.4B | no disponible | 50.0% en macOS-Bench v2; 87.67% en macOS-Ground-27 | Apache 2.0 | HF |
| offstage-macos-cua-v2 | 8.8B | no disponible | 91.7% en macOS-Bench v2 solo con planificador 27B | MIT | no disponible en la información |
| offstage-macos-ground-v2 | 4.4B | no disponible | 97.26% en macOS-Ground-27, L2 4.45 | MIT | no disponible en la información |
| qwen3.8-27b | 27.8B | no disponible | 91.7% en macOS-Bench v2; 70.00% en ScreenSpot-Pro | Apache 2.0 | no disponible en la información |

## Limitaciones y advertencias

- Sesgos: el corpus está centrado exclusivamente en macOS 27 y en inglés; el comportamiento en otras versiones de macOS, otros sistemas operativos o interfaces en otros idiomas no está validado.
- Alucinación: como modelo de grounding y agente, puede generar coordenadas plausibles pero incorrectas sobre elementos no vistos; en ScreenSpot-Pro macOS el acierto baja al 62% en 8 bits, por lo que las acciones sobre apps pro deben verificarse.
- Contexto e idioma: la longitud de contexto no está documentada y el modelo solo declara soporte de inglés.
- Cuantización: la versión 8-bit MLX pierde rendimiento frente a BF16 en ScreenSpot-Pro macOS (62.00% frente a 66.00%), por lo que en tareas de grounding fino conviene valorar la variante BF16.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Tongyi-MAI/MAI-Gym-9B; conviene revisar su model card.
- Producción: los benchmarks son autoinformados por el autor y evaluados en un único equipo (Mac Studio M5 Max); no hay validación independiente en la información disponible. El modelo está pensado para sandboxes controlados, y operar un escritorio real requiere salvaguardas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/exla-ai/offstage-macos-agent-9b-mlx-8bit
- Modelo base: https://huggingface.co/Tongyi-MAI/MAI-Gym-9B
- Offstage cloud: https://offstage.cloud
- Documentación de computer use: https://offstage.cloud/docs/computer-use
- API de sandboxes: https://offstage.cloud/docs/api/sandboxes
- Inferencia y precios: https://offstage.cloud/inference
- Artículo técnico y ablaciones: https://offstage.cloud/blog/open-weight-macos-cua-2026
- Benchmarks en vivo: https://offstage.cloud/benchmarks#cua
