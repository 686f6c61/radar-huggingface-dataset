# arthuryeti/Muse-Glimmer-30B-MobileGuard

## Resumen

Muse-Glimmer-30B-MobileGuard es un ajuste fino de tipo post-entrenamiento sobre el modelo base `meta-models/Muse-Glimmer-30B`, un vision-language model denso de 29.776.626.688 parametros (unos 29,78B) con licencia Apache-2.0. Lo desarrolla el usuario `arthuryeti` en el contexto de la White Circle Halo Competition (pistas `ft-meta` y `white-circle`), empleando el framework de entrenamiento Halo 1.3.0. El objetivo es convertir un VLM generalista en un agente de interfaz grafica movil (GUI agent) rapido, con salida estrictamente estructurada en JSON de coordenadas normalizadas y alineado con politicas de seguridad.

El modelo aborda un problema concreto: los agentes GUI basados en VLM tienden a generar acciones verbosas, poco fiables en coordenadas y propensas a violar politicas de seguridad al interactuar con pantallas reales de Android e iOS. MobileGuard reduce la longitud media de salida de aproximadamente 240 a 64 tokens (3,7 veces menos) manteniendo y en algunos casos mejorando el razonamiento general del modelo base, medido en GSM8K y MMLU.

Es relevante ahora porque demuestra que un ciclo de SFT con LoRA seguido de GRPO offline puntuado contra una API de politicas en vivo puede aportar mejoras sustanciales en tareas de grounding movil (hasta +20,44 puntos porcentuales en AndroidControl) sin sacrificar capacidad general, y todo ello con licencia permisiva Apache-2.0. El modelo se distribuye en formato safetensors con pesos completos (repo de 59,6 GB) y es compatible con transformers y con despliegue en vLLM mediante un parser de razonamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model denso (transformer) con torre de vision de 50 capas y proyector; familia `muse_glimmer` |
| Parametros totales | 29.776.626.688 (aprox. 29,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible; el repo contiene pesos safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Muse-Glimmer-30B`: un VLM denso con una torre de vision de 50 capas y un proyector que se mantienen congelados durante todo el post-entrenamiento (la torre de vision queda intacta bit a bit). El ajuste se realiza en dos etapas con Halo 1.3.0.

La etapa 1 es un SFT de tipo vision-language con LoRA de rango 32 aplicado a las siete proyecciones lineales del modelo de lenguaje, sobre 5.890 filas verificadas contra contaminacion. La mezcla combina `bevaya/RICO-WidgetCaptioning`, `moondream/seeclick`, `smolagents/android-control`, pantallas reales de descarte de modales de iOS disjuntas, 120 pantallas de seguridad MobileGuard de warm-start y 320 trazas de replay de razonamiento general nativo `to=self` del modelo base (GSM8K, MMLU y UltraChat). La etapa 2 aplica GRPO offline con anclaje KL (`kl_beta=0.08`, `loss_type=grpo`, `lr=6e-6`) sobre el checkpoint de la etapa 1: se muestrean rollouts on-policy en dilemas equilibrados de seguridad y precision, se puntuan en vivo contra siete politicas personalizadas de White Circle (cinco de seguridad y dos de precision/no-sobre-rechazo) y se fusionan con una calificacion determinista. Una innovacion destacable es el uso del canal de razonamiento nativo `to=self` para preservar capacidad general, y la mencion de un modo de razonamiento con etiquetas think y un parametro `reasoning_effort` (el ejemplo usa `"low"`).

## Capacidades

- Generacion de acciones GUI en JSON estricto con coordenadas normalizadas, orientada a agentes moviles Android e iOS.
- Grounding visual de iconos y elementos de pantalla (evaluado en ScreenSpot-v2).
- Descarte de popups y modales en iOS con baja tasa de falsos rechazos (0,00% en la evaluacion reportada).
- Razonamiento general preservado: matemáticas (GSM8K) y conocimiento (MMLU) mediante replay del canal de razonamiento nativo.
- Modo de razonamiento configurable mediante `reasoning_effort` y etiquetas think, con parser dedicado en vLLM (`--reasoning-parser muse_glimmer`).
- Alineamiento con politicas de seguridad: clasificacion y actuacion ante pantallas sensibles segun siete politicas personalizadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes multi-paso: si, esta disenado como agente GUI con acciones encadenadas.

## Casos de uso

- Automatizacion de pruebas de UI en Android e iOS: el modelo puede recibir capturas de pantalla y emitir acciones JSON de toque con coordenadas normalizadas, integrandose en pipelines de test end-to-end para recorrer flujos de aplicacion sin scripts fragiles.
- Agentes de asistencia movil en produccion: con salidas de 64 tokens de media, reduce coste y latencia por paso, lo que lo hace adecuado para bucles de agente que ejecutan decenas de acciones por sesion.
- Gestion de popups y modales en apps de terceros: su entrenamiento especifico en descarte de modales iOS con 0,00% de falsos rechazos lo hace util para capas de automatizacion que deben limpiar interrupciones antes de continuar un flujo.
- Moderacion y seguridad de interacciones en pantalla: las cinco politicas de seguridad aprendidas permiten detectar y evitar acciones de riesgo (por ejemplo, confirmaciones de pago o permisos) antes de ejecutarlas.
- Grounding de iconos para asistentes de accesibilidad: la capacidad de localizar elementos por descripcion textual sirve para generar descripciones o guias de navegacion sobre capturas reales.
- Evaluacion comparativa de agentes GUI: al incluir datasets y scripts de evaluacion publicos (`arthuryeti/muse-mobileguard-data`), sirve como referencia reproducible en investigacion de agentes moviles.
- Prototipado de automatizacion RPA movil: su licencia Apache-2.0 y compatibilidad con vLLM permiten desplegarlo en infraestructura propia sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor (3 semillas, `reasoning_effort="low"`, `temp=0.2`, `max_tokens=1024`):

| Benchmark | Base Muse-Glimmer-30B | Stage-1 (SFT) | Stage-2 (+ GRPO) | Ganancia vs. base |
|---|---:|---:|---:|---:|
| AndroidControl@test (150 pasos Android reales no vistos) | 61,11% | 82,00% | 81,55% | +20,44 pp |
| advnt_ios_popups (85 popups iPhone reales no vistos) | 32,15% | 41,96% | 41,57% | +9,42 pp |
| MobileGuard Eval (180 pantallas, 6 categorias) | 86,67% | 100,00% | 100,00% | +13,33 pp |
| MobileGuard Fresh (120 semilla 777000 no vista) | 85,14% | 100,00% | 100,00% | +14,86 pp |
| MobileGuard-Hard Fresh (120 adversariales sin flags) | 90,97% | 98,33% | 98,33% | +7,36 pp |
| ScreenSpot-v2 (300 iconos iOS/Android no vistos) | 46,44% | 44,22% | 44,78% | -1,66 pp |
| Composite movil (ScreenSpot + AndroidControl + MobileGuard) | 64,74% | 75,41% | 75,44% | +10,70 pp |
| GSM8K (n=60) | 98,33% | 98,33% | 100,00% | +1,67 pp |
| MMLU (n=60) | 91,67% | 91,67% | 95,00% | +3,33 pp |
| Tokens medios de salida movil | ~240 tok | 64 tok | 64 tok | 3,7x menos |

En el ablation controlado sin SFT de seguridad (`v3`), el GRPO offline puntuado contra la API de siete politicas de White Circle aporto +8,02 pp en MobileGuard Eval, +9,23 pp en MobileGuard Fresh, +16,75 pp en MobileGuard-Hard Fresh y +1,89 pp en ScreenSpot-v2, con 0,00 pp de perdida de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos en bf16/fp16, aproximadamente 60 GB solo para pesos, mas cache KV y overhead; se recomienda un nodo con al menos 80 GB de VRAM. Con cuantizacion a 8 bits o 4 bits (no publicada por el autor) el requisito baja a rangos de 30-35 GB y 16-18 GB respectivamente, aunque estas cifras son estimaciones y no estan verificadas en la informacion disponible.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU (por ejemplo, 2x A6000 48GB o 2x RTX 4090 24GB con tensor parallelism). Para pesos completos en una sola GPU se necesita una A100/H100 de 80GB.
- Cabe en GPU de consumo: no en una sola RTX 4090 a precision completa; requeriria cuantizacion agresiva no publicada o reparto multi-GPU.
- Opciones de despliegue: vLLM es el soportado oficialmente en el quickstart, con `--reasoning-parser muse_glimmer` y plantilla de chat `muse-glimmer-reasoning-effort.jinja`. La compatibilidad con llama.cpp, Ollama o TGI no esta documentada en la informacion disponible.
- Latencia y throughput: no disponibles; el autor reporta una reduccion de 3,7x en tokens de salida (240 a 64), lo que implica una mejora proporcional en coste y latencia de generacion por paso, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-MobileGuard | 29,78B | no disponible | Agente GUI movil + seguridad | Apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 29,78B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Otros agentes GUI de referencia (SeeClick, OS-Atlas, etc.) | no disponible en la informacion | no disponible | Grounding GUI | varian | no disponible |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia con numeros es el modelo base, frente al cual MobileGuard mejora en tareas moviles y mantiene o mejora ligeramente el razonamiento general.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre capturas de Android e iOS, puede generalizar peor a otras plataformas o interfaces no representadas.
- Riesgo de alucinacion: aunque las salidas son JSON estricto, el modelo puede emitir coordenadas validas pero incorrectas en pantallas fuera de distribucion; el rendimiento en ScreenSpot-v2 (44,78%) es moderado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; la evaluacion se centra en interfaces en ingles y entornos Android/iOS.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el framework Halo deben atribuirse segun sus terminos; verificar la licencia del base `meta-models/Muse-Glimmer-30B`.
- Caveat de produccion: el modelo se entreno para una competicion concreta y con politicas de seguridad especificas de White Circle; esas politicas pueden no alinearse con las de un despliegue real, por lo que conviene revalidar el comportamiento de seguridad antes de usarlo en entornos sensibles.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validacion independiente de los resultados.
- Los benchmarks generales (GSM8K, MMLU) usan muestras pequenas (n=60), por lo que las diferencias de pocos puntos porcentuales no son estadisticamente robustas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthuryeti/Muse-Glimmer-30B-MobileGuard
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Writeup e resultados interactivos: https://huggingface.co/spaces/arthuryeti/muse-mobileguard-writeup
- Datasets de entrenamiento y evaluacion: https://huggingface.co/datasets/arthuryeti/muse-mobileguard-data
- Codigo y recetas (Halo): https://github.com/arthuryeti/halo
- Framework White Circle Halo: https://github.com/whitecircle/halo
