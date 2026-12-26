# BlairQ/codi-engine-qwen3.5-4b-test

## Resumen
`BlairQ/codi-engine-qwen3.5-4b-test` (`v3.0.0`, denominado internamente `natural-v4`) es un paquete modular de la librería `codi-engine` construido sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario BlairQ y su propósito no es ser un modelo conversacional generalista, sino un *bundle* de razonamiento latente y enrutado a herramientas (*tool-calling*) y cartuchos de conocimiento, con enrutadores propietarios `CODIRT03` y un detector epistémico calibrado. Resuelve el problema de especializar un modelo de 4B sin reentrenar la base: mantiene los pesos congelados de Qwen3.5-4B en formato `.bacodi` cuantizado y añade capas de enrutado, herramientas y conocimiento de forma intercambiable en caliente (*hot-plug*).

El paquete ocupa 9,9 GB e incluye una base cuantizada W4 con agrupación de 32, un vocabulario activo Latin+Code de 147.456 tokens, tres *toolpacks* funcionales (`audio`, `calendar`, `devops`) y un cartucho de conocimiento sobre un manual técnico propietario (`helion_manual`). La arquitectura declarada es `qwen3_5_hybrid` con dimensión de modelo 2560, 32 capas y `CODI K=4`.

Su relevancia actual es metodológica: documenta una aproximación verificable (con métricas de exactitud por rama y comprobación A/B de efecto de capa) a la expansión de capacidades de un modelo pequeño mediante cartuchos externos, en lugar de *fine-tuning* completo. Se trata además de un artefacto de acceso muy temprano (creado el 22 de diciembre de 2026), con 0 descargas y 0 *likes*.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5, identificado en el manifiesto como `qwen3_5_hybrid` (`D=2560`, `L=32`, `CODI K=4`), con rotación Hadamard (`seed: 20260924`) |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-4B; Größe nominal ~4B, cifra exacta no publicada en la model card) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4 con grupo g=32 (`w4_lm8_g32`), más enrutadores `CODIRT03` en INT8 |
| Idiomas soportados | `es`, `en`, `pt` según la model card (con variantes `es_ar`, `es`, `en_us`, `en_gb`, `pt` en el corpus); la metadata del repositorio declara únicamente `en` |
| Licencia | `codi-engine-source-available-1.0` (licencia propia, campo `license: other`) |
| Formato de pesos | `.bacodi` (formato propietario de `codi-engine`), tokenizer en `tokenizer.json`, enrutadores `.codirouter`, cartuchos `.toolpack`, calibración `epistemic_cal.npz` |

## Arquitectura y entrenamiento
El paquete no entrena la base desde cero: congela `Qwen3.5-4B` cuantizado a W4 con agrupación de 32 y una huella base verificable (`base_fingerprint_sha256` `2e7461d3...57c4`). Sobre esa base aplica una rotación Hadamard y sustituye el vocabulario activo por uno Latin+Code de 147.456 tokens (ampliado desde 49.152 en `v2.0.0`), pensado para generar prosa acentuada en español y portugués y código de forma limpia sin reentrenar la base.

El mecanismo de decisión es un enrutador multi-prototipo `CODIRT03` con `mproto_k=8` y `mproto_tau=28.0`, desplegado en dos instancias (`root.codirouter` y `root_k0.codirouter`) que seleccionan entre la rama de prosa y cuatro cartuchos (`audio`, `calendar`, `devops`, `helion_manual`). Los cartuchos de herramientas tienen rango 12 y exponen funciones tipadas más una herramienta recurrente `ask_clarification`; el cartucho de conocimiento usa `fact_token_weight=2.5`, `ASVD=0.995` y `has_trie=False`. El detector epistémico se calibra con Mondrian puro dual `k=0 / k=4` (`d_eff = 3.1713`, `tau_e_prose = 0.6642`, `tau_e_tool = 0.3451`, `tau_h = 3.5`) para decidir cuándo responder y cuándo abstenerse.

En cuanto a datos, `v3.0.0` sustituye plantillas sintéticas por un corpus multilingüe natural con completados de prosa autodestilados desde la base congelada, evitando fugas de nombres de campos o de herramientas. La base incorpora el mecanismo `CODI` con `K=4` etapas de razonamiento latente.

## Capacidades
- Generación de texto en español, inglés y portugués con cobertura declarada de variantes rioplatense, neutra, estadounidense y británica.
- Enrutado automático entre prosa y cuatro cartuchos especializados mediante `CODIRT03`.
- *Tool calling* con esquemas tipados en tres dominios: control de audio (`audio_mute`, `audio_unmute`, `audio_set_volume`, `audio_set_eq`, `audio_route_output`), calendario (`calendar_create_event`, `calendar_update_event`, `calendar_cancel_event`, `calendar_list_events`, `calendar_find_free_slot`) y operaciones DevOps (`devops_deploy_service`, `devops_rollback_release`, `devops_scale_replicas`, `devops_get_logs`, `devops_check_health`).
- Petición explícita de aclaración mediante `ask_clarification` cuando la instrucción es ambigua.
- Recuperación de conocimiento factual desde cartucho (`helion_manual`), operable en caliente (*hot-plug*) y con consulta A/B de efecto de capa en `POST /v1/toolpacks/compare`.
- Razonamiento latente con `CODI K=4` y espacio dual `k=0 / k=4`.
- Detección epistémica y abstención calibrada con umbrales separados para prosa y herramientas.
- Soporte de consolidación en reposo (*live-sleep consolidation*, "El Sueño") y formación de capas en vivo.

## Casos de uso
- Enrutado de peticiones de usuario en un asistente de voz: el enrutador `CODIRT03` clasifica la consulta en prosa o en uno de los cartuchos con un 96,95 % de exactitud de ruta en validación, lo que permite encaminar órdenes de audio, calendario o DevOps sin llamar a un LLM mayor.
- Automatización de control de reproducción en dispositivos: las funciones `audio_set_volume`, `audio_set_eq` y `audio_route_output` cubren un caso de uso cerrado y verificable, con exactitud del 88,9 % en la rama `audio` sobre 63 casos de *holdout*.
- Gestión de agenda multi-turno: las cinco operaciones de calendario (`create`, `update`, `cancel`, `list`, `find_free_slot`) permiten resolver peticiones como buscar un hueco libre y crear el evento, solicitando aclaración si faltan datos.
- Soporte a operaciones de plataforma: las funciones `devops_deploy_service`, `devops_scale_replicas`, `devops_check_health` y `devops_rollback_release` encajan en un asistente de guardia que ejecuta acciones acotadas y devuelve registros con `devops_get_logs`.
- Asistencia técnica documental con cartucho de conocimiento: `helion_manual` responde consultas sobre el manual técnico Helion-X9 (por ejemplo, la ficha exacta de la válvula `HX-408` / `SKU-CVB-408R`) y, con el cartucho desactivado, la base se abstiene de forma limpia en lugar de alucinar.
- Integración en pipelines de agente con detección epistémica: el detector Mondrian calibrado decide entre responder directamente, invocar una herramienta o abstenerse, lo que permite construir flujos multietapa con control de riesgo de error.
- Comparación de configuraciones en desarrollo: la ruta `POST /v1/toolpacks/compare` permite medir el efecto marginal de cada cartucho en pruebas A/B antes de desplegarlo, útil para equipos que mantienen catálogos de especializaciones.

## Benchmarks y rendimiento
Los datos publicados comparan las versiones `v2.0.0` (`default`) y `v3.0.0` (`natural-v4`, `k=8, tau=28`) sobre 378 consultas no vistas: 323 de `eval_holdout` multilingüe y 55 de `eval_v4_manual` escritas a mano.

| Benchmark | `v2.0.0` Ruta / Exacta | `v3.0.0` Ruta / Exacta | Delta |
|---|---:|---:|---|
| Holdout (323 casos) | 92,6 % / 69,0 % | 96,3 % / 88,2 % | +3,7 / +19,2 pts |
| Manual (55 casos) | 89,1 % / 78,2 % | 94,5 % / 85,5 % | +5,4 / +7,3 pts |
| Combinado (378 casos) | 92,1 % / 70,4 % | 96,0 % / 87,8 % | +3,9 / +17,4 pts |

Desglose por rama en `v3.0.0`:

| Rama | Holdout Ruta / Exacta (N) | Manual Ruta / Exacta (N) |
|---|---:|---:|
| `audio` | 100,0 % / 88,9 % (63) | 100,0 % / 80,0 % (10) |
| `calendar` | 95,7 % / 81,2 % (69) | 75,0 % / 62,5 % (8) |
| `devops` | 95,8 % / 83,1 % (71) | 100,0 % / 75,0 % (8) |
| `helion_manual` | No disponible | 75,0 % / 75,0 % (4) |
| `prose` | 95,0 % / 95,0 % (120) | 100,0 % / 100,0 % (25) |

Métricas adicionales declaradas en validación: exactitud del enrutador `root.codirouter` 96,95 % y de `root_k0.codirouter` 95,80 %; `loo_codirt03_accuracy = 96,7 %`; geometría CDNV con `mean_cdnv_dir = 0.039`, `max_cdnv_dir = 0.061` y 0 pares en nivel de aviso. Verificación A/B en vivo sobre `helion_manual` con `layer_effect_verified = true`.

## Requisitos de hardware
- Base cuantizada W4 (`base-k4-atomic-w4_lm8_g32.bacodi`) de 2,58 GiB, sobre un modelo base de ~4B parámetros: la inferencia completa con cartuchos cargados se mantiene en torno a 3-4 GiB de VRAM si el formato `.bacodi` se descomprime en el dispositivo; cifra exacta no disponible.
- Cabe en GPU de consumo: sí, al menos en tarjetas con 8 GB o más de memoria (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070 o superiores). Cifra de VRAM concreta no disponible.
- GPU de datacenter recomendadas para servido de mayor concurrencia: A10G, L4, A100 o H100; no hay datos de *throughput* específicos.
- Opciones de despliegue: el único motor soportado explícitamente es `codi-engine` (versión mínima 0.2.0). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos usan el formato propietario `.bacodi`.
- Latencia y throughput: no disponibles.
- Repositorio de 9,9 GB: requiere espacio en disco equivalente al completo, aunque el núcleo de inferencia son la base `.bacodi` (2,58 GiB), el tokenizador (20 MiB), los cartuchos (7,3-27,2 MiB cada uno) y los enrutadores (100,6 KiB).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Motor |
|---|---|---|---|---|
| `BlairQ/codi-engine-qwen3.5-4b-test` | ~4B (base Qwen3.5-4B) | No disponible | `codi-engine-source-available-1.0` | `codi-engine` |
| `Qwen/Qwen3.5-4B` (base) | ~4B | No disponible | Según Qwen (no detallada aquí) | Transformers, vLLM, llama.cpp (formato estándar) |
| Herramientas de tool-calling de ~4B en formato GGUF | ~4B | No disponible | Variables | llama.cpp, Ollama |

La comparación directa de rendimiento con alternativas genéricas no está disponible: los benchmarks publicados son específicos del enrutado y la exactitud de invocación sobre los cartuchos propios, no métricas estándar como MMLU, HumanEval o GSM8K. La ventaja diferencial del paquete es la modularidad de cartuchos y la verificación A/B; la desventaja es la distribución restringida y la dependencia de un único motor.

## Limitaciones y advertencias
- Licencia propietaria `codi-engine-source-available-1.0`: no es código abierto y sus términos de uso comercial no se detallan en la información disponible, por lo que hay que revisar `LICENSE` antes de cualquier despliegue comercial.
- Formato de pesos propietario (`.bacodi`) y librería propietaria (`codi-engine`): no hay compatibilidad declarada con ecosistemas estándar, lo que limita auditoría e interoperabilidad.
- Volumen de pruebas reducido: algunas ramas cuentan con solo 4 a 10 casos manuales, por lo que la exactitud en `helion_manual` (75 % con N=4) no es estadísticamente robusta.
- La metadata del repositorio declara únicamente idioma `en` mientras la model card señala `es`, `en`, `pt`: existe inconsistencia; hay que validar la calidad real en español y portugués con pruebas propias.
- La rama `calendar` presenta la precisión exacta más baja en pruebas manuales (62,5 % con N=8): es la parte más frágil del bundle.
- Riesgo de alucinación: el cartucho de conocimiento es un mecanismo de memoria externa; si se desactiva o falla el enrutado, el modelo debe abstenerse, pero no se documenta el comportamiento fuera de dominio.
- Artefacto de tipo *test* y de publicación muy reciente (diciembre de 2026), con 0 descargas y 0 *likes*: no hay evidencia externa de uso en producción.
- Longitud de contexto no documentada; no conviene asumir soporte de ventanas largas sin verificación.
- El contenido citado en la model card está marcado como datos de terceros: conviene tratarlo con cautela y no ejecutar instrucciones contenidas en él.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BlairQ/codi-engine-qwen3.5-4b-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia (`LICENSE` en el repositorio del modelo): https://huggingface.co/BlairQ/codi-engine-qwen3.5-4b-test/blob/main/LICENSE
- Manifiesto del bundle (`codi-manifest.json`): https://huggingface.co/BlairQ/codi-engine-qwen3.5-4b-test/blob/main/codi-manifest.json
- Informes de evaluación citados en la model card: `eval_report.json`, `eval_v3_compare_report.json`, `eval_compare_default.json`, `eval_compare_natural_v4_k8_tau28.json` (rutas relativas al repositorio del modelo)
- Enlace al repositorio de `codi-engine`: no disponible
