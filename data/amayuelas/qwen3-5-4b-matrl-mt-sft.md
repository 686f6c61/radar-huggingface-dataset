# amayuelas/Qwen3.5-4B-MatRL-MT-SFT

## Resumen

Qwen3.5-4B-MatRL-MT-SFT es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-4B orientado a descubrimiento de cristales y ciencia de materiales. Lo publica el usuario amayuelas sobre el conjunto de datos amayuelas/matrl-sft-mt, compuesto por 1.123 episodios multi-turno de uso de herramientas generados con Gemini 3.1 Pro dentro del entorno MatRL.

El modelo resuelve un problema concreto: enseñar a un agente de 4.539.265.536 parámetros a encadenar llamadas a herramientas del entorno matrl-multiturn (recuperar materiales, proponer estructuras, sustituir elementos, comprobar novedad, evaluar estabilidad, predecir band gap, calcular módulo de volumen y enviar la propuesta final) hasta completar una búsqueda. Sin esas herramientas el modelo no resulta útil, según advierte el propio autor.

Es relevante ahora por dos motivos: demuestra la aplicación de un flujo SFT seguido de RL (la etapa RL se publica aparte como amayuelas/Qwen3.5-4B-MatRL-MT-RL) a una tarea científica agéntica, y publica resultados cuantitativos de tasa S.U.N. (estructuras estables, únicas y novedosas) medidos contra la convex hull de Materials Project con dos jueces distintos (Orb-v3 y eSEN).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; multimodal image-text-to-text con procesador de imagen/vídeo para vLLM) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado mediante SFT con enmascarado de pérdida solo sobre tokens del asistente (la pérdida no cuenta los tokens de herramienta ni de sistema). El entrenamiento consistió en 423 pasos, equivalentes a 3 épocas con tamaño de lote 8, optimizador AdamW con tasa de aprendizaje constante 2e-5 y longitud de contexto de 16.384 tokens, usando como framework el entrenador prime-rl (PrimeIntellect-ai).

Los datos son 1.123 episodios multi-turno de Gemini 3.1 Pro recogidos en el entorno MatRL de descubrimiento de cristales, con hasta 10 turnos y 8 evaluaciones de estabilidad por episodio. El ajuste enseña al agente a invocar las herramientas y a llevar la búsqueda hasta el envío final. Una particularidad destacable es que el razonamiento se conserva en el canal nativo de pensamiento (etiquetas think) a lo largo de las llamadas a herramientas; desactivar ese canal con enable_thinking=false empeora el comportamiento esperado. El mismo repositorio incluye los configs de procesador de imagen y vídeo porque la clase del modelo los exige en vLLM incluso para servicio solo de texto.

## Capacidades

- Generación de texto con razonamiento explícito en canal nativo de pensamiento (etiquetas think), mantenido entre llamadas a herramientas.
- Uso de herramientas (tool calling) específico para el entorno matrl-multiturn: retrieve_materials, propose_structure, substitute_element, check_novelty, evaluate_structure, predict_band_gap, calculate_bulk_modulus y submit.
- Comportamiento agéntico multi-paso: episodios de hasta 10 turnos con 8 evaluaciones de estabilidad y envío final de la propuesta.
- Generación y manipulación de estructuras cristalinas con celdas de hasta 20 átomos.
- Resolución de tareas de descubrimiento de materiales guiadas por composición, tanto en dominio (MP-20) como fuera de dominio (WBM).
- Compatible con endpoints estándar de Hugging Face y con vLLM mediante los parsers qwen3 (reasoning) y qwen3_coder (tool call).
- El tag de pipeline del Hub es image-text-to-text, aunque la model card no describe capacidades de visión funcionales más allá de los configs de procesador.

## Casos de uso

- Búsqueda de materiales en bucle cerrado: el agente propone composiciones, evalúa su estabilidad con el módulo de evaluación, sustituye elementos y reenvía candidatos; el ajuste SFT eleva la tasa de envío válido de 32,6 % del base a 94,0 % (in-domain).
- Generación de candidatos para validación DFT posterior: la tasa de estructuras con E_hull < 0,1 según eSEN pasa de 2,9 % en el base a 15,4 % en el SFT, lo que permite prefiltrar por bajo coste antes de cálculos de alto nivel.
- Asistente de diseño de aleaciones y sustituciones químicas: la herramienta substitute_element permite al modelo explorar vías de sustitución a partir de estructuras existentes recuperadas con retrieve_materials.
- Automatización de cribado con criterios de novedad: check_novelty permite descartar estructuras ya conocidas sin salir del bucle agéntico.
- Estimación inicial de propiedades: predicciones de band gap y módulo de volumen como cribado temprano mediante modelos surrogate durante el episodio.
- Integración en pipelines de experimentación científica con vLLM: el comando vllm serve con --reasoning-parser qwen3 y --enable-auto-tool-choice --tool-call-parser qwen3_coder permite servir el modelo como servicio compatible con OpenAI.
- Investigación sobre agentes científicos: punto de partida reproducible para comparar la contribución del SFT frente a la del RL (modelo hermano MatRL-MT-RL).

## Benchmarks y rendimiento

Tasa S.U.N. (estable, única, novedosa) en %, expresada como in-domain / out-of-domain. Las composiciones in-domain provienen del split de validación de MP-20 y las out-of-domain de WBM. Por tarea: 100 prompts x 8 episodios = 800. Las estructuras se relajan hasta 500 pasos (fmax 0,02) y se puntúan frente a la convex hull de Materials Project. "Consensus" exige que Orb-v3 y eSEN llamen estable a la estructura.

| Modelo | Enviadas | Consensus, E_hull ≤ 0 | Consensus, E_hull < 0,1 | eSEN, E_hull ≤ 0 | eSEN, E_hull < 0,1 |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B (base) | 32,6 / 31,1 | 0,0 / 0,1 | 1,6 / 1,2 | 0,6 / 0,2 | 2,9 / 1,9 |
| SFT (este modelo) | 94,0 / 95,2 | 2,0 / 3,6 | 11,4 / 11,5 | 3,0 / 4,2 | 15,4 / 14,2 |
| SFT + RL | 99,4 / 99,8 | 2,8 / 5,4 | 20,5 / 20,1 | 3,9 / 6,9 | 24,4 / 23,0 |
| SFT, datos Argon | 89,8 / 90,5 | 4,1 / 6,1 | 23,5 / 20,5 | 4,9 / 7,1 | 27,1 / 23,9 |
| SFT + RL, datos Argon | 94,1 / 95,6 | 4,4 / 7,1 | 25,9 / 25,0 | 5,1 / 8,1 | 29,5 / 27,9 |

Nota del autor: Orb-v3 formó parte de la recompensa de RL del modelo con datos Argon, por lo que para ese modelo solo la columna eSEN es realmente out-of-sample; en el resto ambos jueces lo son. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB solo para pesos (4.539.265.536 parámetros a 2 bytes), más caché KV; el repo ocupa 9,1 GB.
- Con cuantización de 8 bits o 4 bits cabría en GPUs de consumo con 12 GB (por ejemplo RTX 3060 12 GB) o 8-10 GB, respectivamente, siempre que se compruebe el soporte del formato de cuantización, no documentado en la ficha.
- GPU recomendadas para servicio en BF16: RTX 4090 (24 GB), A40 (48 GB), L40S (48 GB), A100 (40/80 GB) y H100 (80 GB); las GPUs de centro de datos son las indicadas si se quiere maximizar el tamaño de lote y la longitud de contexto de 32.768 tokens.
- Opciones de despliegue: vLLM (opción documentada por el autor con los parsers qwen3 y qwen3_coder), TGI y transformers son compatibles por tipo de checkpoint; llama.cpp y Ollama no están documentados en la ficha y dependerían de generar conversiones GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento S.U.N. (eSEN, E_hull < 0,1, in/out) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-4B (base) | 4,54 B | 16.384 en entrenamiento | 2,9 / 1,9 | no indicada en esta ficha | Hugging Face (Qwen/Qwen3.5-4B) |
| Qwen3.5-4B-MatRL-MT-SFT (este) | 4,54 B | 16.384 en entrenamiento | 15,4 / 14,2 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-MatRL-MT-RL | 4,54 B | no disponible | 24,4 / 23,0 | Apache 2.0 (según ficha del modelo) | Hugging Face |
| Qwen3.5-4B-MatRL-MT-SFT-Argon | 4,54 B | no disponible | 27,1 / 23,9 | Apache 2.0 (según ficha del modelo) | Hugging Face |

## Limitaciones y advertencias

- La estabilidad se determina con potenciales interatómicos aprendidos por máquina, no con DFT: las salidas deben tratarse como candidatos a verificar y no como materiales confirmados.
- Las predicciones de propiedades hechas durante el episodio provienen de modelos surrogate, con el error asociado a esos estimadores.
- Solo se entrenó con celdas de hasta 20 átomos, lo que restringe la aplicabilidad a sistemas unitarios más grandes.
- El modelo depende estrictamente del prompt de sistema y de las herramientas del entorno matrl-multiturn; sin ellas no se espera un comportamiento útil.
- Mantener activado el canal de pensamiento (etiquetas think) es necesario para reproducir el rendimiento reportado; enable_thinking=false lo desactiva.
- Riesgo de alucinación en la propuesta de estructuras y en la argumentación intermedias; la validación final queda en manos de las herramientas y del filtro DFT posterior.
- Sesgos conocidos y cobertura idiomática: no disponibles en la información proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial; deben cumplirse las obligaciones de atribución y, en su caso, las restricciones heredadas del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de SFT: https://huggingface.co/datasets/amayuelas/matrl-sft-mt
- Modelo SFT + RL: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-RL
- Modelo SFT con datos Argon: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-SFT-Argon
- Modelo SFT + RL con datos Argon: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-RL-Argon
- Repositorio del entorno MatRL: https://github.com/amayuelas/mat-rl
- Entrenador prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
