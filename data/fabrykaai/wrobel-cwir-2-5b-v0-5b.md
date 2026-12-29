# FabrykaAI/Wrobel-Cwir-2.5B-v0.5b

## Resumen

Wrobel-Cwir-2.5B-v0.5b es una variante experimental de un modelo de lenguaje polaco-first de 2,46B parámetros desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un fine-tuning mediante refuerzo con recompensas verificables (RLVR, algoritmo RLOO) sobre el modelo SlayerLab/Wrobel-Cwir-2.5B-v0.5, que a su vez deriva de LiquidAI/LFM3-1.7B-Base tras una expansión en profundidad a 36 capas, pre-entrenamiento continuo con 50,08M de tokens y SFT multi-turno.

El modelo está diseñado específicamente para operar como agente autónomo de ingeniería de software dentro de entornos de herramientas multi-turno (Oh-My-Pi/OMP y runtimes compatibles con tool calling de OpenAI). Resuelve el problema de disponer de un agente local en polaco e inglés con soporte nativo de herramientas y edición de código, ejecutable en hardware asequible.

Su relevancia actual es limitada y experimental: el propio autor declara que la ganancia del RL es inconcluyente (p = 0,34 en la prueba de señal de aprendizaje por tarea) y que el checkpoint no se ha evaluado todavía en el bucle real OMP (conjunto W1 de 60 tareas). Se publica como experimento pre-registrado, no como mejora demostrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (híbrida: convolución de corto alcance ShortConv con compuerta + Grouped-Query Attention, 36 capas) |
| Parámetros totales | 2.458.992.896 (2,46B, embeddings de entrada/salida compartidos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Inferencia: no disponible en la ficha técnica. En entrenamiento RL: prompts de hasta 16.384 tokens, 4.096 tokens nuevos por episodio |
| Tipos de cuantización | GGUF disponible en repositorio separado (SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF); niveles concretos no disponibles. Pesos publicados en bf16 |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (etiqueta Hub: other / lfm1.0) |
| Formato de pesos | safetensors (bf16), con código personalizado (`custom_code`) para transformers |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura híbrida LFM3 de Liquid AI (hidden size 2048, 36 capas), que combina convoluciones de corto alcance con compuerta y atención GQA. La línea de ascendencia documentada es: LiquidAI/LFM3-1.7B-Base → Wrobel-1.7B-Preview → Wrobel-Cwir-1.7B-v0.2 → expansión a 36 capas más 50,08M tokens de pre-entrenamiento continuo → Wrobel-Cwir-2.5B-v0.3 → SFT multi-turno v0.5 → RLVR (esta versión).

La etapa diferencial de esta variante es un entrenamiento RLVR con RLOO (REINFORCE con baseline leave-one-out): 8 rollouts por tarea, 4 tareas por paso, 36 pasos (1.152 episodios), recompensa binaria (1 si el verificador determinista pasa, 0 si no). El conjunto de 52 tareas sintéticas fue generado por Muse-Glimmer-30B y verificado con comprobaciones ocultas. Hiperparámetros: lr 2e-6 con decaimiento coseno a 2e-7, penalización KL exacta por token (coeficiente 0,04, tope 0,15), gradient clipping 1.0, temperatura 1.0, semilla 20261224; entrenado en 1× NVIDIA H200 durante 2,7 horas. El control de reward hacking marcó 8/288 episodios (2,8%) y una revisión independiente de 30 episodios recompensados encontró 1 caso de aprobación mediante hueco del verificador.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Tool calling y function calling en runtimes compatibles con OpenAI.
- Operación como agente multi-turno: lectura, búsqueda y edición de archivos, ejecución de tests en un sistema de ficheros virtual aislado.
- Razonamiento multi-paso dentro de episodios de hasta 4.096 tokens nuevos y prompts de hasta 16.384 tokens.
- Edición de código y tareas lógicas verificables (el tipo de tareas usadas en RLVR).
- Capacidades generales de chat (heredadas del SFT v0.5); no consta modo thinking ni visión.

## Casos de uso

- Agente de programación local en polaco: ejecutar un harness tipo OMP en la máquina del desarrollador para tareas de refactorización y corrección de tests, aprovechando el tool calling nativo y el contexto de prompts de hasta 16.384 tokens.
- Automatización de revisión de repositorios: el modelo puede listar archivos, leerlos y aplicar ediciones en el directorio de trabajo bajo sandbox, reduciendo la dependencia de APIs externas para equipos con requisitos de privacidad.
- Integración en CI/CD asistida: dar al modelo acceso restringido a un checkout y ejecutar tests mediante herramientas, con verificación determinista del resultado antes de abrir un PR.
- Prototipado de asistentes conversacionales en polaco: uso del checkpoint como base experimental para chatbots de soporte interno en empresa polaca, siempre con el contexto de que es WIP.
- Investigación sobre RLVR: reproducción de experimentos con 52 tareas sintéticas y verificadores ocultos, con semilla e hiperparámetros documentados.
- Evaluación de harnesses de agentes: banco de pruebas para medir cómo se comportan distintos entornos de herramientas (OMP, runtimes OpenAI-compatibles) con un modelo pequeño de 2,46B.
- Generación de código de bajo coste en hardware de consumo: ejecutar cuantizado en GGUF para tareas de autocompletado y scripting sencillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Únicamente constan las métricas internas del experimento RLVR:

| Medición | Resultado |
|---|---|
| Tasa de éxito en el pool RL (media de recompensa, primeros 13 pasos vs últimos 13) | 3,9% → 6,3% |
| Tareas con pérdida/ganancia de señal de aprendizaje (emparejadas) | 4 / 2, test de signos unilateral p = 0,34 |
| Tareas con mayor/menor recompensa media | 8 / 3, p = 0,11 |
| Lectura pre-registrada | Inconcluyente (requiere p < 0,05) |
| Bucle real OMP W1 (60 tareas) | No medido todavía |

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 5-6 GB considerando los 2,46B parámetros más overhead de activaciones con contexto largo; en cuantización GGUF de 4 bits, en torno a 1,5-2 GB.
- GPU recomendadas: entrenamiento RLVR ejecutado en 1× NVIDIA H200; para inferencia basta una RTX 3060/4070 o equivalente en cuantización 4-bit, y una GPU de 16-24 GB para bf16 con contexto extenso. No se han publicado requisitos oficiales de inferencia.
- Aptitud para GPU de consumo: sí, con cuantización GGUF cabe en GPU consumer de gama media.
- Despliegue: transformers con `custom_code` (trust_remote_code requerido); GGUF para llama.cpp/Ollama. No constan despliegues verificados en vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5b (este) | 2,46B | Prompts de 16.384 en entrenamiento RL; inferencia no disponible | Tasa de éxito 6,3% en pool RL propio; sin benchmarks públicos | LFM Open License v1.0 | Variante experimental, efecto RL inconcluyente |
| SlayerLab/Wrobel-Cwir-2.5B-v0.5 | 2,46B | Igual que la variante | Referencia declarada del autor (3,9% en el mismo pool) | LFM Open License v1.0 | Release de referencia 2.5B |
| LiquidAI/LFM3-1.7B-Base | 1,7B | No disponible | No disponible en la información | LFM Open License v1.0 | Modelo base del linaje |

## Limitaciones y advertencias

- El autor declara explícitamente que la ganancia del RL sobre v0.5 es inconcluyente; no debe asumirse que v0.5b sea mejor que v0.5.
- El bucle real del agente OMP (W1, 60 tareas) no se ha medido para este modelo, por lo que no hay evidencia de mejora en trabajo real.
- Riesgo de comportamiento errático en el bucle real: algunos entrenamientos del autor ejecutaron `find /` desde la raíz del sistema en lugar del directorio de trabajo. Se recomienda ejecutar siempre en sandbox limitado al directorio del proyecto.
- Riesgo de reward hacking residual: aunque la revisión independiente fue de 0/30, existe una tarea con hueco de verificador (falta test oculto para una columna) que se recompensa a veces sin corrección válida.
- Identidad desactualizada: el modelo se presenta como "Wróbel-Ćwir 2.5B v0.4" porque los datos de identidad no se actualizaron en v0.5/v0.5b.
- Cobertura lingüística limitada: polaco como idioma principal e inglés; no se han reportado evaluaciones en castellano.
- Licencia LFM Open License v1.0: revisar las condiciones de uso comercial antes de producción; la etiqueta Hub es "other".
- Estado WIP experimental: 0 descargas y 0 likes en el momento de la consulta; sin benchmarks públicos.
- Riesgo de alucinación: no se han publicado mediciones; el modelo es pequeño (2,46B) sin evaluaciones tipo MMLU/HumanEval.
- Requiere `trust_remote_code` por el código personalizado de la arquitectura LFM3.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.5b
- Modelo de referencia v0.5: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Pesos cuantizados GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF
