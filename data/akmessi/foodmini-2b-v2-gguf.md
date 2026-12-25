# AKMESSI/FoodMini-2B-v2-GGUF

## Resumen
FoodMini-2B v2 es un sistema de visión-lenguaje orientado a dispositivo ("on-device") desarrollado por AKMESSI sobre el modelo base Qwen/Qwen3.5-2B. Su objetivo es resolver tres tareas concretas en el dominio alimentario: comprobar si una imagen contiene comida (gating food/non-food), descomponer los alimentos visibles en una imagen y estimar la masa de cada porción con intervalos de incertidumbre calibrados.

El punto diferencial del modelo es que no intenta que un modelo de 2.000 millones de parámetros "alucine" cifras nutricionales: el VLM emite un JSON estricto (Contract v2) con el nombre de cada alimento, un bucket de masa y una estimación en gramos, y una capa determinista de aplicación (un entity linker contra las 13.545 entradas de USDA FoodData Central) calcula calorías y macronutrientes auditables, además de intervalos conformales al 90% sin supuestos de distribución. Se distribuye en formato GGUF cuantizado (Q4_K_M ~1,3 GB, Q5_K_M ~1,5 GB) junto a un proyector multimodal F16 obligatorio.

La relevancia actual del lanzamiento radica en que el autor publica resultados de evaluación intactos sobre 768 imágenes (468 de Nutrition5k y 300 negativas reales no alimentarias), demostrando que el ajuste con SFT y RLVR (GRPO/DAPO) elimina el colapso de modo de la v1 y reduce el error absoluto medio de masa por componente visible de 45,1 g a 16,50 g en BF16 y a 16,96 g en Q4_K_M, con una tasa de falsos positivos alimentarios del 1,67%–2,33%. La licencia es Apache-2.0 y los pesos completos suman aproximadamente 1.882 millones de parámetros según los metadatos del Hub.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje (base Qwen/Qwen3.5-2B, que combina proyección visual y LLM; el autor no detalla más la arquitectura interna) |
| Parámetros totales | 1.881.825.088 pesos (metadatos del Hub) |
| Parámetros activos | No es MoE; no procede |
| Longitud de contexto | No disponible como cifra oficial; la receta de llama-server recomienda `-c 4096` y el entrenamiento usa `max_pixels=393216` |
| Tipos de cuantización | Q4_K_M (~1,3 GB), Q5_K_M (~1,5 GB), Q8_0 (~2,1 GB), BF16 (~4,0 GB) y proyector multimodal F16 (~0,67 GB); calibración con imatrix específica del dominio (`foodmini_v2_imatrix.dat`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp/llama-server); el repositorio declara también `transformers` como librería y tiene 9,2 GB en total |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`, Apache-2.0) y lo adapta a la tarea de descomposición visual de alimentos mediante un entrenamiento en dos fases. La fase 1 es un SFT con LoRA BF16 de rango 32 y alpha 64 durante 2 épocas, aplicado a las proyecciones de lenguaje y al proyector visión-lenguaje (`visual.merger`), con `max_pixels=393216`, un peso de pérdida 2,5× sobre los tokens de `mass_bucket` y de gramos numéricos, y orden de claves de grueso a fino para estabilizar la generación del JSON.

La fase 2 es RLVR verificable con GRPO/DAPO durante 400 pasos (8 rollouts por prompt, `max_new_tokens=384`, `lr=2e-6`, clipping asimétrico [0,20, 0,28] y salto dinámico de grupos con varianza cero). La recompensa optimiza directamente la validez estricta del esquema v2, el rechazo de negativos difíciles con peso 2×, el F1/recall de componentes visibles penalizando el spam de conteo y los condimentos no visibles, la masa por porción en escala logarítmica desplazada y una recompensa suave de calorías en vivo contra USDA FoodData Central. La cuantización se hizo con un imatrix calibrado con datos del dominio exportado mediante llama.cpp, manteniendo el proyector multimodal en F16. El cómputo total de entrenamiento y evaluación se cifra por el autor en unos 65–70 Compute Units de Colab (equivalente aproximado de 7–10 USD).

## Capacidades
- Gating binario food/non-food sobre imágenes reales, con 98,95% de balanced accuracy y 1,67% de falsos positivos alimentarios en BF16 (98,35% y 2,33% en Q4_K_M).
- Descomposición de alimentos visibles en un JSON compacto con esquema Contract v2: `is_food -> ambiguity -> foods[name -> mass_bucket -> estimated_mass_g]`.
- Estimación calibrada de masa por porción, con buckets logarítmicos y valores en gramos (MAE por componente visible de 16,50 g en BF16 y 16,96 g en Q4_K_M).
- Intervalos de incertidumbre conformales al 90% para la masa (cobertura observada 90,42% BF16, 89,71% Q4_K_M, 88,89% Q5_K_M) y ancho medio aproximado de 72–79 g.
- Enriquecimiento nutricional determinista: el modelo no emite calorías ni macros; la capa de aplicación (UsdaEntityLinker + `enrich_v2_prediction()`) resuelve entidades contra las 13.545 entradas de USDA FoodData Central; cobertura USDA del 99,43%–99,50%.
- Salida JSON validable: el 100% de las muestras evaluadas produjo JSON válido y 99,48%–99,74% cumplió el esquema estricto v2.
- Capacidad multilingüe limitada al inglés en los pesos publicados.
- Compatibilidad con llama.cpp (`llama-server` con `--mmproj` y `--jinja`) y con la pipeline `image-text-to-text` de transformers.
- No consta soporte de tool calling, agentes ni modos de razonamiento explícitos; de hecho, la receta recomienda desactivar el thinking con `chat_template_kwargs: {"enable_thinking": false}` y temperatura 0 para obtener salidas estables.

## Casos de uso
- Registro dietético móvil sin conexión: el modelo cabe en un dispositivo con la cuantización Q4_K_M (~1,3 GB) y devuelve la lista de alimentos visibles con gramos estimados e intervalos conformales; la aplicación enlaza con USDA para calcular calorías sin necesidad de enviar fotos a la nube.
- Control de calidad en aplicaciones de conteo de calorías: el pipeline aprovecha la alta precisión del gating food/non-food (98,95% balanced accuracy) para descartar imágenes irrelevantes antes de invocar el modelo de estimación de porciones o la búsqueda en base de datos.
- Triage en plataformas de pedidos de comida: con una latencia de 0,35 s de media y 0,68–0,69 s de p95 en A100 con Q4_K_M/Q5_K_M, el modelo puede filtrar fotos de usuarios para verificar que contienen comida y extraer un inventario aproximado de componentes antes de revisión humana.
- Investigación nutricional reproducible: la combinación de Contract v2 + entity linker + intervalos conformales permite generar registros auditables de consumo alimentario con cuantificación de incertidumbre, útil en estudios observacionales con miles de fotos.
- Auditoría de menús y buffets: dado el MAE de plato completo de 34,67 g (BF16) y la cobertura USDA del 99,4%, el sistema puede estimar el peso total servido por plato para análisis de desperdicio o control de raciones.
- Aplicaciones de accesibilidad: lectores de pantalla o asistentes para personas con discapacidad visual pueden describir verbalmente la comida presente en una foto, indicando cada componente visible y su masa aproximada con rango de confianza.
- Despliegue embebido en hardware edge: el tamaño cuantizado (~1,3–1,5 GB) y la ausencia de dependencias de servidor facilitan su integración en dispositivos sin GPU, usando llama.cpp en CPU o GPU integrada.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre n = 768 (468 imágenes de test de Nutrition5k + 300 imágenes reales negativas de no-comida). Se reproduce la tabla tal cual la aporta el autor:

| Variante | JSON válido | Esquema v2 estricto | Bal. Acc / falsos food | F1 / recall visible | MAE masa visible | MAE plato completo | MAE calorías (≤20%) | MAE P / C / F (g) | Cobertura USDA | Cobertura conformal 90% (ancho) | Latencia media / p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1 Qwen3.5-2B (v1) | 78,9% | 10,8% | — | 0,230 / 0,139 | 45,1 g (colapsado) | — | 188,1 kcal | — | 27,0% | roto | — |
| v0.1 Salvage Q4_K_M | 100% | 100% (compacto) | — | 0,319 F1 | 552% MAPE | — | 188,1 kcal | — | 27,0% | — | — |
| v2.1 BF16 (RGB) | 100% | 99,74% (100%) | 98,95% / 1,67% | 0,611 / 0,622 | 16,50 g | 34,67 g | 61,90 kcal (44,6%) | 4,06 / 5,41 / 4,90 | 99,43% | 90,42% (78,8 g) | 2,67 s / 6,97 s (A100) |
| v2.1 Q4_K_M (+imatrix) | 100% | 99,48% (100%) | 98,35% / 2,33% | 0,631 / 0,643 | 16,96 g | 38,83 g | 64,17 kcal (43,4%) | 4,16 / 5,71 / 4,98 | 99,50% | 89,71% (73,5 g) | 0,35 s / 0,68 s (A100) |
| v2.1 Q5_K_M (+imatrix) | 100% | 99,74% (100%) | 98,29% / 3,00% | 0,628 / 0,636 | 16,65 g (39,4% MAPE) | 39,22 g | 63,04 kcal (44,7%) | 4,13 / 5,62 / 4,84 | 99,49% | 88,89% (72,0 g) | 0,35 s / 0,69 s (A100) |

Datos adicionales del autor: 0 bloqueos en 768 imágenes consecutivas con llama-server en Q4_K_M y Q5_K_M; paridad binaria del 99,61% (765/768) frente a BF16 y acuerdo de F1 por componente del 75,1%–76,9%; tasa de alucinación de condimentos no visibles del 0,00% en Q4_K_M/Q5_K_M y 0,06% en BF16; 121–129 valores únicos de gramos (máxima cuota de un solo valor <5,8%), 63,3%–65,0% de exactitud en el bucket logarítmico y 96,2%–97,2% a ±1 bucket.

## Requisitos de hardware
- Tamaño de pesos: ~1,3 GB (Q4_K_M), ~1,5 GB (Q5_K_M), ~2,1 GB (Q8_0), ~4,0 GB (BF16), más el proyector multimodal F16 obligatorio de ~0,67 GB.
- VRAM estimada para inferencia: el autor no publica cifra explícita; como referencia, los pesos en Q4_K_M más el proyector suman ~2,0 GB, y en BF16 más el proyector ~4,7 GB, sin contar la caché KV para un contexto de 4096 tokens.
- GPU recomendadas: el autor ha medido latencias en NVIDIA A100 (0,35 s media / 0,68 s p95 en Q4_K_M y Q5_K_M; 2,67 s / 6,97 s en BF16). No constan medidas en RTX 4090, L4, T4 ni otras GPUs.
- Compatibilidad con GPU de consumo: por tamaño, cabe holgadamente en GPUs de consumo con 6–8 GB o más (RTX 3060, RTX 4060 Ti, RTX 4090), aunque no hay mediciones publicadas en esas tarjetas.
- Despliegue: llama.cpp mediante `llama-server` es la vía documentada por el autor (`-ngl 99 -c 4096 --parallel 1 --mmproj FoodMini-2B-v2-mmproj-F16.gguf`). El repo declara también compatibilidad con transformers (pipeline `image-text-to-text`). No consta soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: en A100 con `llama-server`, Q4_K_M y Q5_K_M rinden ~0,35 s de media y ~0,68–0,69 s de p95 por imagen, aproximadamente 8 veces más rápido que el BF16 (2,67 s media). No se publica throughput agregado en tokens/s ni datos en CPU.
- Nota: el requisito obligatorio de `max_pixels=393216` fija el coste visual por imagen; reducir esa resolución no está recomendado por el autor en los prompts de referencia.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Tarea | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FoodMini-2B v2 (Q4_K_M) | 1,88B | no definido (receta `-c 4096`) | Visión-lenguaje para comida + enlace USDA + intervalos conformales | MAE masa visible 16,96 g; balanced acc 98,35%; cobertura conformal 89,71% | Apache-2.0 | GGUF en HF; también BF16/Q8_0/Q5_K_M y proyector F16 |
| Qwen/Qwen3.5-2B (base) | ~2B (según base declarada) | no disponible en la información proporcionada | Visión-lenguaje generalista | No dispone de Contract v2, gating ni enlace USDA | Apache-2.0 | HF |
| FoodMini-2B v1 (v0.1) | misma base Qwen3.5-2B | no disponible | Predecesor con el mismo objetivo | JSON válido 78,9%, esquema 10,8%, MAE masa 45,1 g (colapsado) | no indicada en la información | no disponible como artefacto público |
| v0.1 Salvage Q4_K_M | libro | no disponible | Variante reparada de v1 | JSON 100% pero F1 0,319 y 552% MAPE en masa | no indicada | GGUF dentro del mismo repositorio |

No se dispone en la información proporcionada de comparativas frente a otros modelos de dominio alimentario (p. ej., variantes de LLaVA o Qwen-VL afinadas para nutrición) ni de cifras propias de Qwen3.5-2B sin ajustar.

## Limitaciones y advertencias
- Sesgos: no hay análisis publicado de sesgos por etnia, tipo de cocina o iluminación, aunque el conjunto de test combina Nutrition5k con 300 fotos reales; la cobertura de cocinas no occidentales no se documenta.
- Alucinación: la estrategia mitiga la alucinación de calorías delegando el cálculo en USDA, pero el propio VLM aún estima nombres y masas; el autor reporta 0,00%–0,06% de condimentos ocultos inventados, sin datos sobre condimentos realmente presentes pero no visibles ni sobre componentes omitidos.
- Precisión acotada: el MAE del plato completo es de ~35–39 g y el MAE de calorías de ~62–64 kcal (solo el 43%–45% de las estimaciones quedan dentro del ≤20% de error); no es apta como sustituto de medición clínica ni de registro dietético certificado.
- Contexto e idiomas: los pesos publicados solo admiten inglés; el contrato JSON está pensado para inglés y no hay validación multilingüe.
- Dependencia del prompt: el autor exige prompts de sistema/usuario de Contract v2 del repositorio, `temperature: 0`, `max_tokens=384`, el proyector F16 obligatorio y `enable_thinking: false`; otras configuraciones pueden degradar la validez del JSON.
- Restricción de canal: el `mmproj` debe ser exactamente el F16 publicado; no se documentan versiones cuantizadas del proyector.
- Licencia: Apache-2.0 permite uso comercial, pero la capa de datos USDA FoodData Central tiene su propia licencia y atribución; el propio autor menciona un "firewall comercial" en la sección de datos de la model card, aunque el detalle quedó truncado en la información disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; solo se ha validado en llama-server sobre A100 (y en el conjunto de 768 imágenes), sin pruebas publicadas en GPUs de consumo, otros backends ni cargas concurrentes más allá de `--parallel 1`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AKMESSI/FoodMini-2B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Informe de evaluación v2 (ruta interna del repo): `reports/v2/EVALUATION_REPORT_V2.md`
- Análisis de errores y paridad v2 (ruta interna del repo): `reports/v2/ERROR_ANALYSIS_AND_PARITY_V2.md`
- Código de prompts y formateo (ruta interna): `src/foodmini/training/formatting.py`
- Código del entity linker USDA (ruta interna): `src/foodmini/nutrition/linker.py`
- Artifactos GGUF: `FoodMini-2B-v2-Q4_K_M.gguf`, `FoodMini-2B-v2-Q5_K_M.gguf`, `FoodMini-2B-v2-Q8_0.gguf`, `FoodMini-2B-v2-BF16.gguf`, `FoodMini-2B-v2-mmproj-F16.gguf`
- Matriz de importancia: `foodmini_v2_imatrix.dat`
- No se han encontrado otros enlaces externos (paper, blog, demo) en la información proporcionada.
