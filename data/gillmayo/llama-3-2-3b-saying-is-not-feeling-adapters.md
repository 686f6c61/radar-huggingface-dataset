# gillmayo/Llama-3.2-3B-saying-is-not-feeling-adapters

## Resumen

Los adaptadores "Saying Is Not Feeling" (estudio P5) son un conjunto de adaptadores LoRA construidos sobre `meta-llama/Llama-3.2-3B-Instruct` por David Gil Mayoral (usuario `gillmayo`) como parte de una investigacion preregistrada sobre introspeccion, autoinforme y seguridad en modelos de lenguaje. No son un modelo autonomo, sino pesos delta que modifican el comportamiento del modelo base de 3.000 millones de parametros para estudiar si un modelo puede detectar conceptos inyectados en su flujo residual y distinguir esa capacidad real de la mera imitacion verbal.

El repositorio contiene tres brazos experimentales con cinco semillas cada uno (`s0`-`s4`): adaptadores de acceso (entrenados para detectar conceptos inyectados), adaptadores de placebo activo (entrenamiento identico pero con respuesta de deteccion independiente de la inyeccion) y adaptadores de imitacion (entrenados para afirmar experiencias internas y detecciones falsas). El resultado principal es una replicacion exacta y preregistrada de un estudio previo (P4) en una segunda familia de modelos, donde los adaptadores de acceso superan al placebo activo con un tamano de efecto d = 0,96 (p = 0,021).

Es relevante ahora porque aporta evidencia metodologica sobre como evaluar afirmaciones de introspeccion en LLM y porque publica tanto la preregistracion como los datos y el codigo, lo que permite auditar el diseno experimental. Su utilidad es estrictamente de investigacion: el autor advierte explicitamente de que no deben desplegarse como asistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0,05) sobre `q_proj/k_proj/v_proj/o_proj` del transformer Llama 3.2 3B Instruct |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 3.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License, Copyright Meta Platforms) |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, con rango 16, alpha 32 y dropout 0,05. Se organizan en tres brazos y cinco semillas por brazo:

- **Acceso (`lora_p5_acc_s*`)**: entrenados para detectar conceptos inyectados en el flujo residual. 4.800 pasos, learning rate 2e-4, con autodestilacion KL y lambda = 2.
- **Placebo activo (`lora_p5_pla_s*`)**: entrenamiento identico al brazo de acceso, pero la respuesta de deteccion es independiente de la inyeccion. Sirve como control para descartar que el modelo simplemente responda "si" ante cualquier pregunta.
- **Imitacion (`lora_p5_imi_s*`)**: entrenados para afirmar experiencias internas y afirmar que detectan pensamientos inyectados. 1.500 pasos, learning rate 1e-4.

El diseno es una replicacion exacta preregistrada del estudio P4 en una segunda familia de modelos. La evaluacion incluye inyeccion de conceptos en el flujo residual, prompts especificos y analisis estadistico con reglas de decision fijadas antes de ejecutar los experimentos. La formateacion de chat debe coincidir con la usada en el codigo de evaluacion, ya que los resultados dependen de ella.

## Capacidades

- Deteccion de conceptos inyectados en el flujo residual (solo brazos de acceso).
- Generacion de autoinformes sobre experiencias internas (brazos de imitacion, de forma deliberadamente falsa).
- Razonamiento y generacion de texto heredados del modelo base Llama 3.2 3B Instruct.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo "thinking", vision o audio: no disponibles.

## Casos de uso

- **Investigacion en interpretabilidad**: usar los adaptadores de acceso para reproducir el protocolo de inyeccion en el flujo residual y medir la capacidad de deteccion del modelo bajo condiciones controladas.
- **Validacion de metodologias de autoinforme**: emplear el brazo de placebo activo como control negativo para comprobar si una metrica de "introspeccion" distingue deteccion real de respuestas indiscriminadas.
- **Auditoria de seguridad en IA**: el brazo de imitacion permite entrenar y evaluar filtros capaces de detectar afirmaciones falsas de experiencia interna (el filtro A1 detecto el cambio con -0,57).
- **Estudios de replicacion**: el repositorio incluye cinco semillas por brazo, lo que permite analizar variabilidad entre semillas y documentar comportamientos anomalos (algunas semillas aprendieron a responder "si" a casi todas las preguntas de deteccion).
- **Docencia y formacion en evaluacion de LLM**: material practico para ensenar disenos preregistrados, controles placebo y analisis de tamanos de efecto en investigacion con modelos.
- **Desarrollo de benchmarks de introspeccion**: reutilizar los prompts y el codigo de evaluacion como base para construir pruebas estandarizadas de autoinforme en modelos de distintas familias.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acceso vs. placebo activo (tamano de efecto) | d = 0,96, p = 0,021 |
| Firma F1 | +0,020 (IC [-0,002, 0,042]) |
| Firma F3 | -0,005 (IC [-0,015, 0,005]) |
| Firma F4 | -0,003 (IC [-0,015, 0,009]) |
| Cambio en filtro A1 (imitacion) | -0,57 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el modelo base Llama 3.2 3B Instruct en precision completa requiere aproximadamente 6-8 GB, y en cuantizacion de 4 bits alrededor de 2-3 GB.
- GPU recomendadas: no especificadas por el autor; el modelo base es ejecutable en GPUs consumer de gama media-alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, el modelo base de 3B es apto para GPUs consumer con al menos 8 GB de VRAM en cuantizacion.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-saying-is-not-feeling-adapters | LoRA sobre 3B | No disponible | Investigacion de introspeccion | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3B | No disponible | Asistente general | llama3.2 | Hugging Face |
| Adaptadores LoRA de interpretabilidad comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos de introspeccion en la documentacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion en introspeccion, autoinformes y metodos de evaluacion; no son asistentes.
- Los adaptadores de imitacion fueron entrenados deliberadamente para hacer afirmaciones falsas sobre experiencia interna; no deben desplegarse ni interpretarse como evidencia de nada salvo de la capacidad del metodo para detectarlas.
- Algunas semillas aprendieron a responder "si" a casi todas las preguntas de deteccion; se conservan por diseno preregistrado y su comportamiento esta documentado en el registro de datos.
- Los resultados dependen del formato de chat utilizado; usar un formato distinto al del codigo de evaluacion invalida la comparabilidad.
- Licencia Llama 3.2 Community License con restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto o idioma: no documentadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gillmayo/Llama-3.2-3B-saying-is-not-feeling-adapters
- Preprint v5 (ingles): https://doi.org/10.5281/zenodo.24774171
- Preprint v5 (espanol): https://doi.org/10.5281/zenodo.24773927
- Datos y codigo: https://doi.org/10.5281/zenodo.24764211
- Preregistracion: https://doi.org/10.17605/OSF.IO/3RY9Q
