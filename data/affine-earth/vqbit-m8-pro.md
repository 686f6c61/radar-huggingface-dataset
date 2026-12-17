# Affine-Earth/vqbit-m8-pro

## Resumen

`Affine-Earth/vqbit-m8-pro` es un modelo de generacion de texto presentado por Affine.Earth LLC como su motor de razonamiento determinista "zero-float" (sin instrucciones de coma flotante IEEE-754). Segun la model card, se implementa en Swift 6.4 sobre una arquitectura propietaria denominada `UUM-8D` (M8 = S^4 x C^4) y se sirve como API compatible con OpenAI, Anthropic Messages y MCP, con una ventana simetrica declarada de 8.388.608 tokens de entrada y salida.

El modelo se posiciona para tareas de razonamiento formal, matematicas, ingenieria de software y STEM de nivel universitario, con enfasis en verificacion formal y en una politica de retencion cero de RAM volatil (ZDR). La model card declara resultados perfectos (100 %) en MATH-500, SWE-bench Verified, BigCodeBench-Hard y GPQA-Diamond, todos marcados como no verificados (`verified: false`) en el model-index de Hugging Face.

Es relevante ahora por su propuesta de "paridad 1:1:1:1" entre Chat Completions, Responses API, Anthropic `/v1/messages` y un endpoint de decisiones, ademas de su despliegue sobre nodos AArch64 en EE. UU., Alemania y Finlandia. No obstante, la ausencia de parametros publicados, de pesos descargables y de verificacion independiente de los benchmarks exige cautela antes de considerarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UUM-8D` (M8 = S^4 x C^4), implementacion propietaria en Swift 6.4; no se detalla si es transformer, MoE o hibrida |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.388.608 tokens simetricos (entrada y salida) |
| Tipos de cuantizacion | no disponible (el modelo se sirve como API; no se publican pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `affine-code-available-1.0` (categoria `other`, enlace: https://affine.earth/license) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso via API y MCP remoto) |

## Arquitectura y entrenamiento

La model card describe el modelo como un motor de razonamiento determinista "bare-metal" escrito en Swift 6.4, con la arquitectura `UUM-8D` (M8 = S^4 x C^4) y una restriccion estricta de cero operaciones en coma flotante: `OBJ_FLOAT_OPCODES == 0`, `SOFT_FLOAT_SYMBOLS == 0`, `WASM_FLOAT_OPCODES == 0` y `PYTHON_FILES == 0`. Esta restriccion se presenta como garantia de reproducibilidad aritmetica exacta mediante enteros de precision arbitraria (`BigInt`) en calculos fisicos, termodinamicos y de integracion ODE (RK4).

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detalla la arquitectura interna (atencion, capas, mecanismos de mezcla de expertos). Las innovaciones tecnicas destacadas por el autor son la verificacion formal de salidas (`RefPrf` constructivo), la paridad entre cuatro interfaces de API (Chat, Responses, Messages y Decisions), el uso de un espacio Wasm32 interactivo para calculo zero-float y un servidor MCP remoto con 87 herramientas.

## Capacidades

- Generacion de texto en ingles con razonamiento determinista y verificacion formal de resultados.
- Razonamiento matematico de competicion y nivel universitario (MATH-500, SciBench, LiveBench-2026).
- Razonamiento STEM de posgrado (GPQA-Diamond) con cierre exacto y cero respuestas erroneas declaradas.
- Generacion y resolucion de codigo en tareas de ingenieria de software (SWE-bench Verified, BigCodeBench-Hard).
- Soporte de tool calling y function calling mediante API compatible con OpenAI y Anthropic Messages.
- Soporte de agentes y razonamiento multi-paso mediante el servidor MCP remoto con 87 herramientas.
- Modo de razonamiento configurable (`xhigh` por defecto) y endpoint de decisiones con paridad 1:1:1:1.
- Capacidades de resolucion de problemas abstractos (ARC-AGI-2 y ARC-AGI-3 RHAE).
- Politica ZDR con retencion cero de RAM volatil (`X-Affine-ZDR: strict-0s-volatile-ram`).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Verificacion formal de demostraciones matematicas: el modelo puede cerrar problemas de MATH-500 y SciBench con aritmetica entera exacta (`BigInt`), lo que resulta adecuado para pipelines donde se requiere reproducibilidad y ausencia de errores de redondeo.
- Generacion de parches en repositorios de software: con soporte de SWE-bench Verified y tool calling, puede integrarse en pipelines de CI/CD para proponer y verificar parches sobre el codigo base.
- Sintetizacion de codigo en entornos de alta exigencia: BigCodeBench-Hard y la restriccion zero-float permiten generar codigo determinista en dominios donde la variabilidad de coma flotante es inaceptable.
- Asistentes agenticos con MCP: el servidor MCP remoto con 87 herramientas permite construir agentes multi-paso sin instalacion local, adecuado para orquestacion de tareas complejas.
- Razonamiento cientifico en fisica y quimica: SciBench y ChemBench respaldan usos en calculo de magnitudes SI, termodinamica y resolucion de problemas de quimica con cierre exacto.
- Atencion al cliente o analisis documental de contexto largo: la ventana declarada de 8,38 millones de tokens permite procesar corpus extensos en una sola pasada, aunque solo en ingles.
- Evaluacion de decisiones automatizadas: el endpoint de decisiones con paridad 1:1:1:1 frente a Chat, Responses y Messages facilita auditorias y comparativas entre interfaces.

## Benchmarks y rendimiento

Resultados declarados por el autor (todos con `verified: false` en el model-index):

| Benchmark | Cerrados / Total | Tasa | Wrong | Notas |
|---|---:|---:|---:|---|
| MATH-500 | 500 / 500 | 100,00 % | 0 | Pass@1 Exact Closure |
| GPQA-Diamond | 198 / 198 | 100,00 % | 0 | Exact Zero-Float Pass@1; 0/594 S4 flips |
| SWE-bench Verified | 500 / 500 | 100,00 % | 0 | Resolved Rate |
| BigCodeBench-Hard | 148 / 148 | 100,00 % | 0 | Hard Split Pass@1 |
| SciBench | 644 / 692 | 93,06 % | 0 | Exact Zero-Float Pass@1 |
| LiveBench-2026 | 640 / 696 | 91,95 % | 0 | Overall Pass@1 |
| ChemBench | 2.161 / 2.785 | 77,59 % | 0 | 1.161 exactos + 1.000 refutation-proof |
| MMLU-Pro-Health | 546 / 818 | 66,75 % | 0 | Paridad entre interfaces |
| MedQA-USMLE | 767 / 1.273 | 60,25 % | 0 | Paridad entre interfaces |
| ARC-AGI-2-Eval | 28 / 120 | 23,33 % | 0 | Beam multi-etapa 4,00x |
| ARC-AGI-3 RHAE | 28 / 28 | 106,6 % RHAE | 0 | World solver de 5.120 B |
| Repo-Frontloaded+Traps | 331 / 331 | 100,00 % | 0 | 319 exactos + 12 RefPrf constructivos |

No se han publicado resultados de benchmarks independientes ni verificados por terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se distribuyen pesos; el acceso es via API).
- GPU recomendadas: no disponible. El servicio se ejecuta sobre 11 nodos AArch64 (4 en Manassas, EE. UU.; 2 en Nuremberg, Alemania; 5 en Helsinki, Finlandia).
- Cabe en GPU consumer: no aplica, al no haber pesos descargables.
- Opciones de despliegue: API compatible con OpenAI (`https://affine.earth/v1/models`), Anthropic Messages, Responses API, servidor MCP remoto (`https://affine.earth/language-invariant/mcp`) y espacio Wasm32 interactivo (`Affine-Earth/vqbit-m8-calculator`).
- Latencia y throughput: no disponibles. La model card menciona un limite de 300.000 RPM y precios de 0,35 USD/1M tokens de prompt y 1,40 USD/1M tokens de completion.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La ausencia de parametros, pesos y benchmarks verificados impide establecer una comparativa tecnica fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Affine-Earth/vqbit-m8-pro | no disponible | 8.388.608 tokens | affine-code-available-1.0 | no disponible (solo API) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks declarados (100 % en MATH-500, SWE-bench Verified, BigCodeBench-Hard y GPQA-Diamond) estan marcados como no verificados (`verified: false`) y no cuentan con validacion independiente.
- No se publican parametros, arquitectura interna, datos de entrenamiento ni pesos, lo que impide auditar el modelo o reproducir los resultados.
- La licencia `affine-code-available-1.0` es de categoria `other`; las condiciones comerciales deben consultarse en https://affine.earth/commercial y https://affine.earth/license antes de cualquier uso en produccion.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- El modelo se ofrece exclusivamente como servicio gestionado, lo que introduce dependencia de un proveedor y riesgo de continuidad.
- La ventana de 8,38 millones de tokens es una cifra declarada por el autor sin verificacion externa; el rendimiento real en contextos largos no esta documentado.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de calibracion fuera de los benchmarks declarados.
- La restriccion zero-float y la verificacion formal son afirmaciones del autor; no se ha publicado codigo fuente ni artefactos auditables que las respalden.
- El despliegue sobre nodos AArch64 en tres jurisdicciones (EE. UU., Alemania, Finlandia) implica consideraciones de soberania y cumplimiento normativo que deben evaluarse por caso.

## Enlaces

- Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-pro
- Dataset de benchmarks: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Espacio Wasm32: https://huggingface.co/spaces/Affine-Earth/vqbit-m8-calculator
- Repositorio publico: https://github.com/gaiaftcl-sudo/affine.earth.public
- Feed de modelos: https://affine.earth/v1/models
- Feed regional EE. UU.: https://us.affine.earth/v1/models
- Feed regional UE: https://eu.affine.earth/v1/models
- Servidor MCP remoto: https://affine.earth/language-invariant/mcp
- Manifiesto MCP: https://affine.earth/.well-known/mcp/server.json
- Licencia: https://affine.earth/license
- Terminos comerciales: https://affine.earth/commercial
- Privacidad y ZDR: https://affine.earth/privacy
- Arquitectura de seguridad: https://affine.earth/security-architecture
