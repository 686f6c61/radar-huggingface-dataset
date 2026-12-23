# essobi/KeyStone-0.8B-CB-Derivation

## Resumen
KeyStone-0.8B-CB-Derivation es un checkpoint especializado derivado de Qwen/Qwen3.5-0.8B que implementa un verificador de tipo Question-Answer-Gate (QAG) compilado para la banca `qag_cb_derivation` v1.0.0, con 16 slots binarios denominados `noul`. El modelo evalua de forma single-pass todos los criterios compilados de aplicabilidad, hard-gate y shaping mediante la expresion `slot_h @ (w_yes - w_no)`, usando los IDs de vocabulario sin modificar y calibracion de temperatura NLL por slot.

En lugar de generar criticas libres de cientos de tokens o parsear esquemas de rubrica dinamicos en contexto en cada consulta, el checkpoint evalua todo el conjunto de criterios en una unica pasada causal forward, lo que reduce la latencia y permite usar el modelo como juez de rubrica o verificador determinista en pipelines de RLVR, GRPO o control de derivaciones simbolicas. La arquitectura subyacente corresponde a Qwen3.5-0.8B con 852.985.920 parametros totales declarados en los metadatos del Hub, y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que ofrece una alternativa compacta y rapida (39,64 ms de latencia media en el split de evaluacion retenido) para tareas de verificacion de derivaciones matematicas y simbolicas, donde un modelo de 0,8B puede sustituir a generadores criticos mucho mayores cuando el rubrica esta precompilada en slots binarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B, con evaluacion single-pass sobre 16 slots binarios |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento
El modelo se construye como un fine-tuning de Qwen/Qwen3.5-0.8B compilado para la banca `qag_cb_derivation` v1.0.0. Los 16 slots compilados se agrupan en cuatro roles: aplicabilidad (`app`), hard-gate (`gate`), shaping (`shape`) y telemetria (`telemetry`), mas un slot final `PASS` que resume la solidez global de la derivacion simbolica y el rigor de la respuesta final. Cada slot dispone de su propia temperatura de calibracion NLL (`T_k`), con valores que oscilan entre 1,0302 y 1,3873, y algunos slots `gate` presentan cutoff de compuerta (0,40 o 0,45) y polaridad `pass` o `fail`.

La decision por slot se calcula como `slot_h @ (w_yes - w_no)` sobre representaciones ocultas, sin modificar los IDs del vocabulario, lo que permite evaluar aplicabilidad, compuertas duras y criterios condicionales en una unica pasada forward. Los gates condicionales (`G_proof_completeness`, `G_domain_and_extraneous`, `G_final_value_consistent`) se activan solo si ciertos slots de aplicabilidad (`a_proof_task`, `a_closed_form_target`, `a_domain_boundary`) estan presentes. El modelo se evalua sobre un split retenido de `n = 242` y supera la Promotion Gate con estado `PASSED`; los priors de vigilancia por desplazamiento de distribucion se exportan en `watchdog_baseline.json` con `qag_cb_derivation = 0.1770`. No se detalla en la informacion disponible el tamano del corpus de entrenamiento, su composicion ni si se empleo RLHF o DPO, aunque las etiquetas del modelo mencionan `rlvr` y `grpo`, lo que sugiere un entrenamiento con verificacion de recompensa en lazo.

## Capacidades
- Verificacion single-pass de derivaciones simbolicas y matematicas mediante 16 slots binarios precompilados.
- Evaluacion de aplicabilidad: deteccion de tareas de prueba formal, objetivos en forma cerrada y dominios con fronteras (denominadores, radicales, logaritmos, inversos modulares, limites, casos base de induccion).
- Hard gates: comprobacion de formalizacion del problema, errores de paso, saltos de handwave, completitud de prueba, rigor de dominio y precondiciones de teoremas.
- Shaping de calidad: higiene de notacion, verificacion por back-substitution o caso limite y economia de la derivacion.
- Telemetria de defectos: deteccion de circularidad y ramas descartadas.
- Evaluacion de consistencia del valor o expresion final reportado frente a la linea derivada.
- Soporte de llamada a funciones y agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad de vision: el tag del Hub declara `image-text-to-text`, pero la model card no detalla ninguna funcionalidad multimodal adicional.
- Capacidad de modo pensamiento o audio: no disponible.

## Casos de uso
- Verificacion de derivaciones en pipelines de RLVR y GRPO: el modelo actua como juez de recompensa binario por slot sobre soluciones de matematica simbolica generadas por un modelo politico, con latencia media de 39,64 ms en el split retenido, lo que permite ciclos de entrenamiento de alta frecuencia.
- Filtrado de datos sinteticos: dado un par `(problem, solution)` con campos `problem` (hasta 1200 caracteres) y `solution` (hasta 2200 caracteres), el modelo discrimina derivaciones con defectos de paso, handwaves o ramas descartadas antes de incorporarlas a un corpus de entrenamiento.
- Rúbrica automatizada en evaluacion de modelos: uso como rubric judge que sustituye a criticos generativos de cientos de tokens por una pasada causal, manteniendo AUROC 0,8858 y Pearson 0,7835 sobre el conjunto retenido.
- Auditoria de tareas de prueba formal: cuando el slot `a_proof_task` se activa, el modelo comprueba completitud de ambas direcciones de una equivalencia iff, exhaustividad de los case splits o validez del contraejemplo.
- Revision de rigor de dominio: en derivaciones con denominadores, radicales, logaritmos o inversos modulares, el modelo verifica condiciones de no anulacion, cambios de signo, casos base y raices extraneas.
- Control de calidad en tutoria matematica: el modelo evalua el valor o expresion final reportada frente a la linea derivada, detectando inconsistencias entre derivacion y conclusion antes de entregar la respuesta al estudiante.
- Deteccion de circularidad y ramas perdidas: la telemetria `D_circular_assumption` y `D_dropped_branch` se puede usar para priorizar derivaciones sospechosas en revision humana.
- Servicio de evaluacion de bajo coste: el modelo cabe en un repositorio de 1,7 GB y se puede exponer como endpoint compatible con el Hub (`endpoints_compatible`) para jueces de rubrica en produccion.

## Benchmarks y rendimiento

Resultados del split de evaluacion retenido (`n = 242`) registrados durante la destilacion y el ajuste de temperaturas:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latency |
|---|---|---|---|---|---|---|---|
| Base `Qwen/Qwen3.5-0.8B` | 0,5869 | 0,1286 | 0,0262 | 0,00 % | 70,00 % | 0,2195 | 54,76 ms |
| Distilled `qag_cb_derivation` | 0,8858 | 0,7835 | 0,0100 | 0,96 % | 90,00 % | 0,8348 | 39,64 ms |

- Promotion Gate Status: `PASSED`.
- Prior de tasa positiva en `watchdog_baseline.json`: `qag_cb_derivation = 0,1770`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB en safetensors, lo que orienta un consumo en torno a 1,7-2,2 GB en precision nativa; con cuantizacion a 8 bits o 4 bits el consumo se reduciria proporcionalmente, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible. Con 852.985.920 parametros y un tamano de 1,7 GB, el modelo debe caber en GPU consumer con al menos 4 GB de VRAM, pero la model card no confirma configuraciones validadas.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 4 GB o mas de VRAM; no hay lista oficial de GPU probadas.
- Opciones de despliegue: libreria `transformers` y `endpoints_compatible` declarados en el Hub; la model card muestra un `DecisionEngine` con `device="cuda"` importado desde `inference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia media de 39,64 ms en el split retenido para el modelo destilado, frente a 54,76 ms del base Qwen/Qwen3.5-0.8B. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el split retenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-CB-Derivation | 852.985.920 | no disponible | AUROC 0,8858; Pearson 0,7835; Brier 0,0100; latencia 39,64 ms | Apache-2.0 | Hugging Face `essobi/KeyStone-0.8B-CB-Derivation` |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible | AUROC 0,5869; Pearson 0,1286; Brier 0,0262; latencia 54,76 ms | no disponible en la informacion | Hugging Face `Qwen/Qwen3.5-0.8B` |
| Otros verificadores de derivacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo esta compilado para la banca `qag_cb_derivation` v1.0.0; sus 16 slots son especificos de esa rubrica y no generalizan a otros dominios sin recompilacion o re-entrenamiento.
- Los idiomas soportados no estan declarados; no hay garantia de comportamiento multilingue.
- La longitud de contexto no esta disponible; los campos `problem` y `solution` tienen maximos documentados de 1200 y 2200 caracteres respectivamente, por lo que entradas mas largas pueden truncarse.
- La evaluacion se limita a un split retenido de `n = 242`, lo que supone una muestra pequena y no debe extrapolarse sin validacion adicional.
- El Hard-Gate FPR del 0,96 % implica falsos positivos ocasionales en las compuertas duras, relevantes si el modelo se usa como juez de recompensa en RL.
- Los priors de vigilancia (`qag_cb_derivation = 0,1770`) deben monitorizarse: variaciones en la tasa positiva indican desplazamiento de distribucion.
- El tag `image-text-to-text` del Hub no se describe en la model card; no se debe asumir capacidad multimodal sin validacion.
- Riesgo de sesgo y alucinacion: no se documentan sesgos conocidos ni analisis de alucinacion especificos para este checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero el archivo `NOTICE` debe conservarse por las atribuciones del modelo base Qwen/Qwen3.5-0.8B.
- Se requiere el codigo `inference.DecisionEngine` del repositorio del autor; no se documenta una API alternativa de despliegue estandar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-CB-Derivation
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
