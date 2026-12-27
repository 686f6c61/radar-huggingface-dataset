# m97j/aw-qwen3-8b-v1

## Resumen

aw-qwen3-8b-v1 es un adaptador LoRA publicado por el usuario m97j como artefacto de investigación del protocolo Axiom-World v1, un experimento pre-registrado de comparación de recetas de post-entrenamiento para planificación guiada por reglas en un mundo sintético y completamente verificable denominado PlayWorld. El modelo parte de Qwen/Qwen3-8B-Base (revisión fijada por SHA) y aplica una receta de dos fases: SFT de razonamiento general (GSM8K y MATH-algebra, 8.000 registros) seguida de SFT específico sobre 2.000 episodios de PlayWorld derivados de un oráculo.

Técnicamente es un LoRA sobre las proyecciones de atención y MLP con `modules_to_save: [lm_head, embed_tokens]`, un contrato de adaptador v2 que el autor justifica porque el LoRA limitado a atención/MLP no logra emitir de forma fiable el token terminal de la plantilla de chat (`<|im_end|>`), provocando truncamiento en el 100 % de las salidas. El repositorio incluye el export FP32 independiente en safetensors (tamaño total de 35,4 GB) más el adaptador PEFT original en la subcarpeta `adapter/`.

Su relevancia es metodológica, no de producto: documenta que el SFT en dos fases (razonamiento general seguido de una tarea específica) supera al ajuste directo de la tarea en las cinco suites congeladas de PlayWorld, con deltas positivos en 15 combinaciones suite×semilla y p ≤ 0,0003. No es un asistente de propósito general ni un planificador maduro: las tasas absolutas de las suites de construcción se sitúan entre .30 y .39.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B-Base) con LoRA en proyecciones de atención y MLP; `modules_to_save: [lm_head, embed_tokens]` |
| Parametros totales | 8B (modelo base Qwen3-8B); recuento de parámetros no verificado en la información proporcionada |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información del repositorio; el export publicado está en FP32 y el adaptador se cargó originalmente en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos Qwen y export); el código Axiom-World es MIT |
| Formato de pesos | safetensors (export autónomo FP32, shards de 5 GB máximo) y pesos PEFT en `adapter/` |

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B-Base (revisión `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`) ajustado mediante LoRA sobre las proyecciones de atención y MLP. La particularidad del contrato v2 es incluir `lm_head` y `embed_tokens` en `modules_to_save`, lo que da lugar a 506 tensores de adaptador. El autor documenta el fallo del LoRA estándar (504 tensores, sin `modules_to_save`): con ese ajuste los modelos no emiten de forma fiable `<|im_end|>` y el 100 % de las salidas resultan truncadas.

El entrenamiento es de dos etapas. La fase 1 (padre `b1-general-sft-v2--s42--e6e83b`) es SFT de razonamiento general con 8.000 registros compuestos por GSM8K (0,6) y MATH-algebra (0,4). La fase 2 añade 2.000 episodios de PlayWorld derivados del oráculo (huella `sha256:54fcb1d3…`). La ejecución de referencia es `20260814-023603--b4v2-playworld-sft-from-p1--s42--c56ed2` y el adaptador tiene sha256 `d4fcacddf21f758cdab904845ebdfee1eefde309c0edb6205bac64d5f07c76c8`. El export publicado es la semilla 42 de una campaña con tres semillas.

Un punto técnico importante: la promoción a FP32 se hizo cargando base y adaptador en BF16, fusionando y manteniendo FP32 durante el guardado y la recarga autónoma. El autor advierte explícitamente de que las puntuaciones de la campaña histórica no son mediciones de este export FP32.

## Capacidades

- Generación de texto conversacional en inglés, con salida en JSON estructurado para episodios de PlayWorld cuando se aplica la plantilla de chat incluida.
- Razonamiento matemático básico incorporado por la fase 1 (GSM8K y álgebra de MATH).
- Planificación guiada por reglas en el entorno verificable PlayWorld.
- Cumplimiento del protocolo de terminación de la plantilla de chat (emisión fiable de `<|im_end|>`) gracias a `modules_to_save`.
- Generalización fuera de distribución evaluada en tres ejes: plantilla, composicional y reglas, además de una suite adversarial de navegación.
- Capacidad multilingüe: únicamente inglés; no se declara soporte para otros idiomas.
- Tool calling, function calling, agentes multimodales y visión: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre recetas de post-entrenamiento: sirve como punto de comparación reproducible frente al control de ajuste directo (A2v2) y frente a las dos réplicas de semilla 43 y 44 en `m97j/aw-runs-seeds`, con datos y protocolo congelados.
- Reproducción de resultados del protocolo Axiom-World: el repositorio conserva el adaptador PEFT exacto, el config, el tokenizador, la plantilla de chat y `provenance/manifest.json`, lo que permite reejecutar la verificación numérica y la carga autónoma sin depender de un servicio externo.
- Análisis del contrato de adaptador y terminación: el fallo documentado de truncamiento al 100 % con LoRA sin `modules_to_save` es directamente reutilizable por equipos que entrenen adaptadores sobre bases que usan tokens terminales de plantilla de chat.
- Estudio de generalización composicional: las suites compositional-OOD y las ahora reclasificadas rule-OOD permiten medir la degradación de un planificador cuando cambian las reglas o la estructura de las tareas sin cambiar el dominio.
- Evaluación adversarial de navegación: la suite adversarial (sin recursos y sin trampas escritas a mano) se usa para medir la disciplina de navegación `reach_location` con una tasa de acierto de .851 ± .002 en este modelo.
- Docencia y auditoría metodológica: el informe técnico v1.3 y la enmienda A-5 documentan una corrección honesta de etiquetas de suite y un factor de confusión entre rutas de entrenamiento, lo que lo convierte en material útil para discutir evaluación rigurosa en IA.

## Benchmarks y rendimiento

Evaluación sobre suites congeladas de PlayWorld, 300 episodios por suite, decodificación greedy, tasa de acierto en media ± desviación estándar sobre las semillas de entrenamiento {42, 43, 44}. El control es el ajuste directo de la tarea (A2v2) sobre datos congelados idénticos.

| Suite | aw-qwen3-8b-v1 (dos fases) | Control de ajuste directo |
|---|---|---|
| in-distribution | .393 ± .013 | .186 ± .002 |
| template-OOD | .349 ± .005 | .207 ± .003 |
| compositional-OOD | .329 ± .022 | .139 ± .004 |
| rule-OOD | .302 ± .005 | .192 ± .005 |
| adversarial (navegación) | .851 ± .002 | .651 ± .011 |

Los 15 deltas suite×semilla son positivos, con p ≤ 0,0003 en permutación pareada para cada uno. No se han publicado resultados en la información disponible de benchmarks estándar como MMLU, HumanEval o GSM8K para esta variante, ni puntuaciones del export FP32: el autor indica que la equivalencia con los benchmarks históricos no se ha establecido.

Advertencia del autor (informe técnico v1.3, enmienda A-5): ninguna episodio congelado, ejecución ni puntuación grabada cambió, pero tres etiquetas de suite sobrestimaban sus ejes de generalización. `template-OOD` toma instancias adicionales ID del mismo generador y primitivas que `eval_id`; `rule-OOD` añade un flag `energy_budget` inerte ya presente en entrenamiento (por lo que es un segundo muestreo compositional-OOD); y `adversarial` omite recursos y prueba navegación `reach_location` sin trampas escritas a mano. Además, el checkpoint B4v2 lleva `modules_to_save` (506 tensores) mientras que el control A2v2 no lo llevaba (504 tensores), lo que confunde las diferencias de disciplina de terminación entre ambas rutas.

## Requisitos de hardware

- El tamaño del repositorio es de 35,4 GB, pero el autor advierte que el recuento de parámetros y el tamaño de los pesos no deben inferirse a partir de él. El export publicado es FP32, lo que en un modelo de 8B implica del orden de 32 GB de pesos si el recuento es correcto; no obstante, esta cifra no aparece en la información proporcionada y debe tratarse como no verificada.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible. El protocolo se describe como comparación en una sola GPU, pero no se especifica el modelo de GPU empleado.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` (biblioteca declarada), con `text-generation-inference` (etiqueta TGI) y con `endpoints_compatible`. No hay mención a GGUF, llama.cpp, Ollama, vLLM ni cuantizaciones locales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PlayWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aw-qwen3-8b-v1 | 8B (base) | no disponible | .393 ID / .349 template-OOD / .329 comp-OOD / .302 rule-OOD / .851 adversarial | Apache-2.0 | https://huggingface.co/m97j/aw-qwen3-8b-v1 |
| Control directo A2v2 | 8B (base) | no disponible | .186 ID / .207 template-OOD / .139 comp-OOD / .192 rule-OOD / .651 adversarial | Apache-2.0 | artefactos en m97j/aw-runs-b4 |
| Qwen/Qwen3-8B-Base | 8B | no disponible | no evaluado con los mismos benchmarks | Apache-2.0 | https://huggingface.co/Qwen/Qwen3-8B-Base |

No hay en la información proporcionada modelos externos de la misma categoría (planificadores sobre entornos verificables) con los que comparar. Las cifras de las dos primeras filas son la campaña de tres semillas, no mediciones del export FP32 publicado.

## Limitaciones y advertencias

- Es un artefacto de investigación que respalda una afirmación comparativa sobre recetas de post-entrenamiento; no es un asistente de propósito general ni un planificador maduro. Las tasas absolutas en las suites de construcción son de .30 a .39.
- PlayWorld es sintético; la transferencia a tareas de agente reales no está evaluada.
- Las salidas son planes JSON estructurados para episodios de PlayWorld renderizados con la plantilla de chat incluida; el uso fuera de ese formato no está respaldado.
- Solo inglés.
- El export FP32 no replica necesariamente las puntuaciones de la campaña histórica; el autor declara que la equivalencia no se ha establecido.
- Enmienda A-5: tres nombres de suite sobrestiman su eje de generalización (`template-OOD`, `rule-OOD` y `adversarial`), y el control A2v2 no usó `modules_to_save`, lo que confunde la comparación de terminación.
- Licencia Apache-2.0 en los pesos, MIT en el código de Axiom-World. El uso comercial está permitido por la licencia, pero el modelo no está diseñado ni validado para producción.
- Los consumidores antiguos que apuntaban al adaptador en la raíz del repositorio deben fijar la revisión `f33d2d16125e89eb38d4b668a2c20a6929ad3784` (etiqueta `protocol-v1-adapter`) o usar `subfolder="adapter"`.
- Sesgos conocidos y riesgo de alucinación: no se documentan de forma específica en la información disponible, más allá de la advertencia general sobre transferencia y alcance de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m97j/aw-qwen3-8b-v1
- Repositorio de código y protocolo: https://github.com/m97j/axiom-world (etiqueta v1.0.0; main con Technical Report v1.3)
- Informe técnico: `docs/reports/v1/axiom-world-tech-report-v1.md`
- DOI de versión: https://doi.org/10.5281/zenodo.25619727
- DOI conceptual: https://doi.org/10.5281/zenodo.22052148
- Análisis del fallo del contrato de adaptador: https://github.com/m97j/axiom-world/blob/main/docs/experiments/v1/adapter_contract_termination.md
- Enmiendas al protocolo: `docs/protocols/v1/amendments.md` (A-5)
- Dataset de PlayWorld: https://huggingface.co/datasets/m97j/aw-playworld
- Dataset de post-entrenamiento general: https://huggingface.co/datasets/m97j/axiom-general-posttrain
- Artefactos de ejecución: `m97j/aw-runs-b4` y `m97j/aw-runs-seeds`
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
