# emilioferrara/owmi

## Resumen

OWMI (Open-Weight Masked Introspection) es un marco de evaluacion e investigacion sobre interpretabilidad e introspeccion en modelos de lenguaje de pesos abiertos, publicado por Emilio Ferrara. No es un modelo generativo nuevo, sino un repositorio de software, experimentos y resultados que mide una pregunta concreta: si un modelo de pesos abiertos puede informar de forma fiable sobre si su propia computacion interna ha sido alterada.

El metodo modifica las activaciones internas del modelo de una forma conocida por el experimentador y le pide que describa lo ocurrido. Como la intervencion la impone el investigador, la verdad de referencia es exacta. El informe del modelo se puntua frente a un control central: una direccion aleatoria emparejada por impacto, calibrada para desplazar la distribucion del siguiente token (divergencia Jensen-Shannon en el primer token de respuesta) tanto como la intervencion real. Un informe que supera ese control aporta informacion sobre *que* se hizo, no solo sobre *que* algo se hizo.

El repositorio recoge la revision v2 del preprint arXiv:2608.20569 (agosto de 2026, revisada en diciembre de 2026). Incluye la libreria de medida `owmi/`, todos los scripts de experimentos de v2, los resultados almacenados a nivel de ensayo (JSONL, calibraciones, activaciones `.npz` y vectores de concepto) y el codigo que regenera byte a byte todas las cifras del articulo. Es relevante ahora porque propone controles de impacto emparejado que cambian las conclusiones de la version v1 sobre la fiabilidad de la autoobservacion en modelos de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de evaluacion e interpretabilidad; no define una arquitectura de modelo) |
| Parametros totales | no disponible (el repositorio evalua modelos de 0.5B a 15B y Qwen3-235B-A22B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como modelo; en los experimentos se usa Qwen3-235B-A22B-GPTQ-Int4 (pesos de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no aplica (resultados en JSONL y `.npz`; el repositorio ocupa 0.8 GB) |

## Arquitectura y entrenamiento

OWMI no entrena un modelo base propio: es un protocolo experimental. La intervencion inyecta un vector de concepto o una perturbacion en las activaciones de un modelo de pesos abiertos y compara el informe del modelo con un control aleatorio de impacto emparejado, calibrado por divergencia Jensen-Shannon en el primer token de respuesta. Se complementa con sondas lineales entrenadas sobre activaciones, baselines de pesos aleatorios, transferencia desde SAE y reporteros ajustados por fine-tuning para describir una intervencion concreta.

Los experimentos cubren 8 modelos de siete laboratorios (de 0.5B a 15B parametros) y Qwen3-235B-A22B. En ese ultimo caso se realizaron 1.750 ensayos con pesos de 4 bits. El conjunto de 159 prompts de los barridos de estabilidad y formato proviene de HellaSwag, MMLU, MMLU-Pro, GSM8K, WinoGrande, ARC-Challenge, GPQA, HumanEval, IFEval, MATH y MBPP, cada uno bajo su propia licencia. Las caracteristicas SAE de Qwen proceden de `andyrdt/saes-qwen2.5-7b-instruct` (Apache-2.0) y las de Gemma de Gemma Scope.

## Capacidades

- Medicion de autoinformes de introspeccion bajo intervenciones conocidas en activaciones.
- Localizacion de perturbaciones: identificar la frase disturbada dentro del prompt.
- Inyeccion de conceptos y evaluacion de su reporte frente a un control de impacto emparejado.
- Sondas lineales para separar conceptos de sus controles a partir de activaciones.
- Baselines de pesos aleatorios y transferencia desde diccionarios de caracteristicas dispersas (SAE).
- Reporteros entrenados por fine-tuning para validar que la puntuacion detecta senales reales.
- Barridos de formulacion y formato de las preguntas de evaluacion.
- Reproduccion offline de todas las cifras del articulo sin ejecutar modelos.
- No es un modelo de proposito general: no se documentan generacion, razonamiento, codigo ni vision como capacidades del repositorio.

## Casos de uso

- Auditoria de fiabilidad de autoinformes: aplicar el protocolo de impacto emparejado a un modelo candidato para determinar si sus afirmaciones sobre cambios internos superan lo que explica una perturbacion aleatoria equivalente.
- Investigacion en seguridad de IA: usar los resultados almacenados y los scripts de v2 para replicar los hallazgos sobre localizacion y conceptos inyectados antes de disenar nuevos experimentos.
- Validacion de sondas de interpretabilidad: entrenar sondas lineales sobre activaciones `.npz` y compararlas con baselines de pesos aleatorios y etiquetas permutadas, tal como hace `e3b_randinit.py`.
- Diseno de evaluaciones con controles: reutilizar la calibracion por divergencia Jensen-Shannon en el primer token para construir controles de impacto emparejado en otros estudios de interpretabilidad.
- Transferencia de SAE: emplear `e1_transfer.py` para comprobar si caracteristicas de SAE de Qwen2.5-7B-Instruct o de Gemma Scope conservan senal bajo el protocolo OWMI.
- Verificacion de articulos: ejecutar `make_numbers.py` y comprobar que `numbers.tex` se regenera byte a byte, util para revision por pares o replicacion.
- Formacion y metodologia: usar el conjunto de 159 prompts y sus scripts de barrido de formato como material docente sobre sesgos de evaluacion en introspeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados experimentales propios del repositorio son:

| Experimento | Resultado |
|---|---|
| Localizacion (tarea publicada) | El modelo nombra la frase disturbada en el 96% de los ensayos; un observador de su salida literal queda en azar |
| Localizacion frente a control | La direccion aleatoria emparejada se localiza igual de bien en todos salvo 3 de 18 ajustes |
| Concepto inyectado frente a control | Ventaja menor de 0.05 AUROC en 14 de 16 pruebas de formulacion |
| Qwen3-235B-A22B (1.750 ensayos, 4 bits) | El control emparejado genera mas afirmaciones de deteccion que el concepto (21,4% frente a 16,0%; IC de la diferencia emparejada de -10,2 a -0,8 puntos) |
| Qwen3-235B, evaluacion estricta | Nombra el concepto inyectado en el 2,0% de los ensayos con concepto |
| Sondas lineales | Exactitud de hasta 0.97 separando concepto y control, frente a 0.46-0.55 con etiquetas permutadas |
| Reportero ajustado por fine-tuning | Informa en el 100% de ensayos en el sitio entrenado, frente al 0% en sham |

## Requisitos de hardware

- Los experimentos de 0.5B a 15B se ejecutaron en una unica GPU NVIDIA A100, A40, L40S o L4.
- Qwen3-235B-A22B-GPTQ-Int4 se ejecuto en cuatro GPU L40S.
- La reproduccion de cifras (`make_numbers.py`, `appendix_tables.py`, `figures_v2.py`) no requiere GPU ni ejecutar ningun modelo.
- Dependencias de reproduccion: `numpy`, `scipy`, `scikit-learn`, `matplotlib` y `safetensors`.
- No se dispone de estimaciones de VRAM por cuantizacion, latencia ni throughput en la informacion proporcionada.
- El repositorio ocupa 0.8 GB.

## Comparativa con modelos similares

No disponible. OWMI no es un modelo de lenguaje, sino un marco de evaluacion; no se identifican en la informacion proporcionada marcos comparables con los mismos experimentos.

## Limitaciones y advertencias

- El propio estudio concluye que los autoinformes rastrean una perturbacion y su ubicacion, pero no su causa; no deben tratarse como evidencia de conocimiento interno.
- La version v1 queda superada por la v2, que anade controles de impacto emparejado, observador de salida, sondas posteriores y baselines de pesos aleatorios.
- Los resultados de v2 son negativos en amplias areas: ventaja de concepto inferior a 0.05 AUROC en 14 de 16 pruebas y reporte estricto del 2,0% en el modelo de 235B.
- El codigo es MIT, pero las salidas de modelos en `v2/results/` siguen sujetas a las licencias de los modelos de origen (Apache-2.0, Llama 3.1 Community License, Gemma Terms of Use, MIT).
- El conjunto de 159 prompts proviene de benchmarks con licencias individuales; la unica pregunta de GPQA se omite y se sustituye por un puntero y un hash SHA-256, reconstruible desde el split principal de GPQA.
- No se documentan sesgos, cobertura de idiomas ni longitudes de contexto, porque el repositorio no es un modelo desplegable.
- Los scripts de lanzamiento de Slurm y Colab requieren configurar la cuenta propia del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/emilioferrara/owmi
- Preprint: https://arxiv.org/abs/2608.20569
- Caracteristicas SAE de Qwen: https://huggingface.co/andyrdt/saes-qwen2.5-7b-instruct
- Gemma Scope (caracteristicas de Gemma): no disponible como enlace en la informacion proporcionada
