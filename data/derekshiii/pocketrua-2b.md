# Derekshiii/PocketRUA-2B

## Resumen

PocketRUA-2B es un checkpoint de 2.213.241.664 parámetros (~2,2 B) especializado como agente de uso de robots (Robot-Use Agent, RUA), desarrollado por Derekshiii mediante ajuste fino de Qwen/Qwen3.5-2B (arquitectura Qwen3_5ForConditionalGeneration en bf16). Su objetivo es resolver la tarea de control robótico de extremo a extremo mediante un bucle nativo de llamadas a herramientas ("code-as-action") sobre un marco de percepción 3D denominado `rua_harness`, derivado de Fast-RUA.

El modelo se entrena en dos fases: una fase de SFT de razonamiento-acción y una fase posterior de RL limpia y equilibrada por suites, con GRPO y regularización KL. La evaluación se realizó en el benchmark LIBERO-PRO (16 suites, 780 episodios) sin fuga de datos, obteniendo un 73,08 % de éxito global (570/780) con cero fallos de parseo.

Su relevancia actual radica en que demuestra que un modelo de 2,2 B puede actuar como VLM de agente robótico con calidad competitiva y entrenado en hardware de consumo (2 × RTX 4090, 48 GiB), con licencia Apache-2.0, lo que facilita su reproducción y despliegue en entornos de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration, base Qwen/Qwen3.5-2B) |
| Parámetros totales | 2.213.241.664 (~2,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en SFT; tope de 65.536 tokens en RL (`FAST_RUA_MAX_TOTAL_TOKENS=65536`) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PocketRUA-2B parte de Qwen/Qwen3.5-2B, un modelo de lenguaje-visión con visión congelada durante el ajuste fino (`frozen vision encoder`). El entrenamiento se estructura en dos etapas:

- **Etapa 1 (SFT de razonamiento-acción):** ajuste fino supervisado sobre un subconjunto de hasta 32.768 tokens de `Fast-RUA-SFT-Action-Reasoning`, con horario de optimizador fresco en dos fases (1e-5 → 4e-6), `enable_thinking=False` y pérdida de entropía cruzada solo en los turnos del asistente (assistant-only CE).
- **Etapa 2 (RL anti-olvido, equilibrada por suites):** 50 pasos de RL con GRPO sobre `trial_id 0–39`, historial estrictamente `append_only`, cuota mínima por suite (`suite_min_share=0.15`), KL `low_var_kl β=0.001` y LR coseno 2.5e-6 → 5e-7 (pasos 0–30 con un config y 30–50 con otro, con tope duro de 65.536 tokens).

No se reporta el número total de tokens de entrenamiento ni la composición completa del dataset. La innovación técnica principal es el uso del marco `code-as-action` con llamadas a herramientas nativas en modo no-thinking, sin razonamiento explícito, y con contexto `append_only` para evitar contaminación entre episodios.

## Capacidades

- Generación de acciones robóticas mediante código y llamadas a herramientas nativas (tool calling) en un bucle multi-turno.
- Percepción visual 3D acoplada al marco `rua_harness` (que integra SAM3 para segmentación).
- Razonamiento secuencial multi-paso en episodios de manipulación (media de 10,61 turnos por episodio).
- Operación en modo no-thinking (`enable_thinking=false`) para reducir tokens generados.
- Capacidades multilingües: no disponibles / no especificadas.
- Capacidad específica: agente de uso de robots (RUA) entrenado con refuerzo (GRPO) y anti-olvido.

## Casos de uso

- **Evaluación reproducible de agentes robóticos en LIBERO-PRO:** el modelo y su pipeline (`rl/scripts/eval_2b_recipeb_rl.sh`) permiten reproducir las 780 episodios del benchmark con separación estricta de `trial_id` entre entrenamiento y test, útil para validar metodologías de RL en robótica.
- **Despliegue en laboratorio con hardware de consumo:** al entrenarse en 2 × RTX 4090 (48 GiB) y tener 2,2 B de parámetros, es viable ejecutarlo en una única GPU de gama alta para prototipos de manipulación.
- **Investigación en RL para VLMs:** el checkpoint sirve como base para experimentos de GRPO, regularización KL y currículos equilibrados por suites en dominios de acción.
- **Integración code-as-action con Segment Anything 3:** combinando `rua_harness` y SAM3, el modelo puede traducir instrucciones de imagen-texto en secuencias de acciones segmentadas, útil en tareas de pick-and-place.
- **Desarrollo de agentes con tool calling nativo en contexto largo:** con hasta 65.536 tokens de historial append-only, permite pipelines de acciones encadenadas con estado acumulado, adecuado para simulaciones extensas.
- **Base para destilación o ajuste fino adicional:** su licencia Apache-2.0 y tamaño reducido lo hacen idóneo como punto de partida para otros dominios robóticos o de visión-acción.

## Benchmarks y rendimiento

Evaluación zero-leakage en LIBERO-PRO 16-Suite (780 episodios; `trial_id 45–49`, 156 tareas válidas × 5 ensayos, disjunto de `trial_id 0–39`), bucle de llamadas a herramientas nativas en modo no-thinking:

| Métrica | Valor |
|---|---:|
| Overall (780) | 73,08 % (570/780) |
| Swap (200) | 67,50 % (135/200) |
| Object (195) | 71,28 % (139/195) |
| Lan (200) | 80,00 % (160/200) |
| Task (185) | 73,51 % (136/185) |
| Media de tokens generados/episodio | 1.183,16 |
| Media de turnos/episodio | 10,61 |
| Fallos de parseo | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas frente a modelos similares.

## Requisitos de hardware

- **Entrenamiento reportado:** 2 × RTX 4090 (48 GiB totales), en bf16.
- **VRAM estimada para inferencia:** no disponible explícitamente; con 2,2 B de parámetros en bf16 los pesos rondan ~4,4 GB, más overhead de visión y contexto.
- **GPU recomendadas:** RTX 4090 (probada en entrenamiento), A100, H100; no se detallan benchmarks de latencia por GPU.
- **¿Cabe en GPU de consumo?** Sí, el entrenamiento se realizó en RTX 4090; en inferencia es previsible que quepa en una RTX 4090 o superiores (no se da cifra exacta).
- **Opciones de despliegue:** el repositorio PocketRUA (script `rl/scripts/eval_2b_recipeb_rl.sh`) y el marco `rua_harness`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles; solo se reporta media de 1.183,16 tokens generados por episodio y 10,61 turnos por episodio.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible, por lo que no se puede construir una comparativa numérica fiable.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en LIBERO-PRO | Disponibilidad |
|---|---|---|---|---|---|
| PocketRUA-2B | ~2,2 B | 32k (SFT) / 65k (RL) | Apache-2.0 | 73,08 % (780 eps) | Hub HF + repo PocketRUA |
| Otros RUA/VLM comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Datos de idiomas no disponibles:** no se especifican los idiomas soportados; no asumir multilingüismo.
- **Sesgos:** no se documentan sesgos conocidos en la model card; al ser un modelo de robótica, el riesgo se centra en sesgos de percepción visual y dataset de entrenamiento no detallado.
- **Riesgo de alucinación:** no se reporta tasa de alucinación; los fallos de parseo fueron 0 en la evaluación, pero no se cubren escenarios fuera de LIBERO-PRO.
- **Restricciones de licencia:** Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B y de Fast-RUA por separado.
- **Generalización limitada:** evaluación solo en LIBERO-PRO 16-Suite; no hay evidencia de rendimiento en otros benchmarks ni en robots reales.
- **Dependencias del entorno:** requiere `rua_harness`, SAM3 y la configuración del repo PocketRUA; no es un modelo autónomo sin ese marco.
- **Contexto y modo:** entrenado con `enable_thinking=false`; su comportamiento en modo thinking no está validado.
- **Caveat de producción:** es un checkpoint de investigación de reciente publicación (creado 2026-12-24, 0 descargas en el momento de la ficha) sin soporte comunitario verificado.

## Enlaces

- [Hugging Face: Derekshiii/PocketRUA-2B](https://huggingface.co/Derekshiii/PocketRUA-2B)
- [Repositorio PocketRUA (GitHub)](https://github.com/derekshiii/PocketRUA)
- [Fast-RUA (GitHub)](https://github.com/roboterax/Fast-RUA)
- [Paper Fast-RUA (arXiv:2612.06021)](https://arxiv.org/abs/2612.06021)
- [Modelo base Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
