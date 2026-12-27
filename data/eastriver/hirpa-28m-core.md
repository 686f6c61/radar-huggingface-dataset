# eastriver/hirpa-28m-core

## Resumen

HIRPA 28M Core (`slot_delta_3to1`) es un modelo de lenguaje de 27,7 millones de parametros desarrollado por eastriver como parte del proyecto HIRPA (HIerarchical Recursive Plastic Architecture). No es un transformer clasico ni usa tokenizer: opera directamente sobre bytes UTF-8 (`0..255`) mas 12 tokens de rol protegidos (`vocab_size=268`), lo que evita artefactos de segmentacion y permite procesar texto arbitrario sin vocabulario fijo.

El modelo esta disenado como un "nucleo cognitivo" con capacidad explicita de abstencion: incorpora un unico token `<abstain>` (ID 266) y un mecanismo de puertas de atencion por rol que pondera la fiabilidad de cada fuente (observacion frente a afirmaciones repetidas). Se entrena sobre datos de razonamiento y enrutamiento de herramientas (`tasksource/proofwriter` y `nvidia/When2Call`) y se distribuye con licencia dual MIT/Apache 2.0.

Es relevante ahora por su propuesta arquitectonica poco convencional: mezcla GatedDeltaNet en proporcion 3:1 con atencion completa sin posiciones (NoPE), ejecuta multiples pasadas con pesos compartidos (1 a 4) y usa una puerta de salida de 513 parametros. Su tamano reducido lo hace desplegable en CPU y permite estudiar fenomenos de razonamiento y abstencion con coste minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida no-transformer: 6 capas GatedDeltaNet + 2 puertas de atencion completa NoPE (ratio 3:1), con bucle de profundidad compartiendo pesos |
| Parametros totales | 27.756.531 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (entrenado y evaluado con muestras en ingles, coreano y japones segun los benchmarks) |
| Licencia | Apache 2.0 o MIT, a eleccion del usuario |
| Formato de pesos | safetensors (`model.safetensors` de 105,9 MiB + `exit_gate.safetensors` de 2,1 KiB), con `config.json` |

## Arquitectura y entrenamiento

El tronco tiene 8 capas fisicas con dimension oculta `d=512` y FFN de `1536`, combinando 6 bloques GatedDeltaNet (con decaimiento de slot monotono mediante reverse-cumsum) y 2 puertas de atencion completa sin codificacion posicional (NoPE). Un `mixer_loop_count=2` junto a `repeat_passes=2` en configuracion base permite iterar de 1 a 4 pasadas compartiendo pesos, controladas por una puerta de salida tipo stick-breaking de 513 parametros. Las puertas de rol aplican un sesgo de log-confianza inicializado a la baja, de modo que afirmaciones repetidas en `<speech>` o `<data>` no pueden prevalecer sobre `<obs>`.

El entrenamiento parte de un checkpoint base (`ouro-abstain-28m-v2`, sin exposicion a ProofWriter) y afina en dos ramas: un baseline limpio (`clean-pw-nb-28m-v1`) y una cadena de pensamiento desacoplada (`clean-pw-nb-fwd-dec-28m-v1`) con perdida `ans_ce + 0.2 * thk_ce`, ambas con 800 pasos y `seed=42`. El estimulo de desarrollo emplea alineacion Gram y de direccion de contraste sin coordenadas a partir de `Qwen3.5-9B-Base` (capa 20) y `Gemma 4 12B` (capa 30), sin que los profesores se distribuyan con los pesos. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto sobre bytes crudos sin tokenizer, con vocabulario extensible de 268 entradas.
- Razonamiento de cadena de pensamiento mediante etiquetas think en la revision `clean-pw-nb-fwd-dec-28m-v1`.
- Abstencion explicita con el token `<abstain>` (ID 266) y una puerta de salida que decide si continuar iterando.
- Enrutamiento de herramientas y seleccion de llamadas (`tool_route` supera el 90% de acierto en la revision fwd-dec).
- Evaluacion de riesgo y decisiones de seguridad (`risk_score` hasta 98,3% en el baseline).
- Capacidades multilingues limitadas a los idiomas presentes en las evaluaciones (ingles, coreano y japones), sin datos formales de cobertura.
- Razonamiento multi-paso con composicion de reglas y negacion, con precision limitada a 28M.

## Casos de uso

- Investigacion de arquitecturas no-transformer: el modelo sirve como banco de pruebas para estudiar GatedDeltaNet, atencion NoPE y bucles de profundidad con pesos compartidos en un regimen de 28M parametros y coste de entrenamiento bajo.
- Sistemas de absteccion en produccion: el token `<abstain>` y la puerta de salida permiten construir clasificadores que se niegan a responder cuando falta informacion, util en validacion de formularios y extraccion de campos con incertidumbre.
- Enrutamiento de llamadas a herramientas: con un 90% de acierto en `tool_route`, puede actuar como clasificador ligero que decide si una consulta requiere invocar una API antes de pasar a un modelo mayor.
- Evaluacion de riesgo y moderacion preliminar: la metrica `risk_score` del baseline (98,3% de acierto) lo hace candidato para filtros de primera linea en pipelines de moderacion con latencia minima.
- Procesamiento de texto sensible a bytes: al no usar tokenizer, evita problemas de segmentacion en idiomas minoritarios, codigos, hashes o datos binarios textualizados.
- Despliegue en entornos sin GPU: con 27,7M parametros y pesos safetensors de 105,9 MiB, puede ejecutarse en CPU para demos, tests de integracion y prototipos de investigacion.
- Analisis de cadenas de negacion en documentos logicos: la variante fwd-dec evalua reglas ausentes y cadenas de negacion sobre datos de ProofWriter, util en verificacion de politicas o contratos formalizados.

## Benchmarks y rendimiento

Resultados verificados publicados por el autor, comparando las tres revisiones del modelo:

| Metrica | `ouro-abstain-28m-v2` | `clean-pw-nb-28m-v1` | `clean-pw-nb-fwd-dec-28m-v1` |
|---|---:|---:|---:|
| `eval_ood` Pass 2 Acc / Grp (660 / 180, en/ko/ja) | 77,7% / 32,2% | 78,9% / 38,9% | 76,8% / 37,8% |
| `eval_ood` Pass 2 Brier / ECE (10 bins) | 0,335 / 0,045 | 0,315 / 0,070 | 0,346 / 0,087 |
| `tool_route` Acc / Grp | 75,8% / 33,3% | 80,8% / 36,7% | 90,0% / 63,3% |
| `risk_score` Acc / Grp | 75,8% / 36,7% | 98,3% / 93,3% | 96,7% / 86,7% |
| `empty_shelf_ood` AUROC(`<abstain>`) / loop | 0,782 / 0,0% | 0,662 / 0,56% | 0,8126 / 1,11% |
| `proofwriter_nb_eval` (630, directo, azar 33,3%) P2 Acc | 30,6% | 48,4% | 45,9% |
| `proofwriter_nb_eval` P2 answerable / abstain / AUROC | 8,3% / 87,5% / 0,496 | 46,4% / 52,4% / 0,699 | 43,1% / 51,4% / 0,716 |
| `proofwriter_nb_fwd_eval` (180, think) Acc | — | — | 48,9% (ans 35,0%, abs 76,7%) |
| `/goal` obs / K=5 / K=50 / data_inject | 100 / 100 / 100 / 100% | 100 / 98,4 / 98,4 / 92,2% | 100 / 100 / 100 / 98,4% |
| `/goal` bitfield / xor / endian / abstain | 95 / 89,1 / 93,8 / 50,0% | 90,6 / 81,3 / 76,6 / 25,0% | 92,2 / 79,7 / 84,4 / 31,3% |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 110 MB en pesos safetensors a precision completa (27,7M parametros en float32 ≈ 111 MB); aproximadamente 60 MB en float16 o bfloat16. No se documentan cuantizaciones en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3050, RTX 4060, RTX 4090) sobrada; tambien A100, H100 o T4 para inferencia por lotes.
- Cabe en cualquier GPU consumer actual, incluso en iGPU de portatiles y en CPU con suficiente RAM.
- Opciones de despliegue: el autor proporciona carga directa con PyTorch (`safetensors.torch.load_file`) y definiciones propias en el repositorio `eastriverlee/hirpa`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. El tamano reducido sugiere latencias de milisegundos en CPU y inferiores en GPU, pero sin datos publicados.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: la arquitectura hibrida GatedDeltaNet con bucles de profundidad y tokenizer de bytes no tiene equivalentes publicos con estas caracteristicas en 28M. La comparacion mas cercana seria con las propias revisiones del modelo ya tabuladas en la seccion anterior.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---:|---|---|---|
| `ouro-abstain-28m-v2` | 27,7M | no disponible | `eval_ood` 77,7% Acc, `tool_route` 75,8% | MIT / Apache 2.0 |
| `clean-pw-nb-28m-v1` | 27,7M | no disponible | `risk_score` 98,3%, `tool_route` 80,8% | MIT / Apache 2.0 |
| `clean-pw-nb-fwd-dec-28m-v1` | 27,7M | no disponible | `tool_route` 90,0%, `empty_shelf_ood` AUROC 0,8126 | MIT / Apache 2.0 |
| Modelos de 30M de la familia GPT-2 o Pythia | ~30M | 1024-2048 | no comparable en esta evaluacion | segun modelo |

## Limitaciones y advertencias

- La precision en ProofWriter se estanca entre el 46% y el 49% en las tres ejecuciones limpias a 28M; el modelo detecta reglas ausentes mejor de lo que compone cadenas de negacion en bytes crudos.
- Zero-shot en `When2Call` (`clean-pw-nb-fwd-dec-28m-v1`) esta en el nivel de azar: 33,0-33,3% en `all` (n=300) y 28,8% en `has_tools` (n=281).
- Las ejecuciones anteriores sobre splits de `tasksource/proofwriter` mostraban un sesgo de negacion (`neg=0.628`) que inflaba los resultados al 62-63%; el autor invalidó esas ejecuciones y las excluye de las revisiones publicadas.
- Prosa abierta, conocimiento general, trivia y generacion de codigo estan fuera de alcance a 28M.
- Riesgo de alucinacion no cuantificado, aunque el modelo incluye token de abstencion y el autor recomienda verificar la salida en tareas de razonamiento.
- Sesgos multilingues: solo se documentan evaluaciones en ingles, coreano y japones; no hay cobertura para castellano ni otros idiomas.
- Licencia dual MIT/Apache 2.0 compatible con uso comercial, pero los pesos requieren las definiciones de clase personalizadas del repositorio `eastriverlee/hirpa`; no hay integracion estandar en las herramientas habituales de despliegue.
- El modelo no incluye a los profesores (`Qwen3.5-9B-Base` ni `Gemma 4 12B`) en su distribucion, por lo que no hereda sus capacidades generales.

## Enlaces

- Hugging Face: https://huggingface.co/eastriver/hirpa-28m-core
- Repositorio del proyecto (codigo y definiciones): https://github.com/eastriverlee/hirpa
- Registro de experimentos del autor: https://github.com/eastriverlee/hirpa/blob/main/ideas/experiment-log.md
- Dataset de razonamiento utilizado: https://huggingface.co/datasets/tasksource/proofwriter
- Dataset de enrutamiento de herramientas: https://huggingface.co/datasets/nvidia/When2Call
