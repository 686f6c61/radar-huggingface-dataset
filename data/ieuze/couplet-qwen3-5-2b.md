# ieuze/couplet-qwen3.5-2b

## Resumen

couplet-qwen3.5-2b es un modelo de generación de texto especializado en la composición de pareados chinos (对联, duilian), desarrollado por el usuario ieuze. Parte del backbone puramente textual de Qwen/Qwen3.5-2B-Base (arquitectura Qwen3_5ForCausalLM, 1.881.825.088 parámetros, con el codificador visual eliminado) y se afina mediante un pipeline de post-entrenamiento en tres fases sobre el dataset wb14123/couplet, previamente limpiado para evitar fugas entre entrenamiento y evaluación.

El modelo resuelve un problema muy concreto: generar el segundo verso de un pareado chino respetando restricciones métricas estrictas de la poesía clásica, como la alternancia de tonos planos y oblicuos (平仄), la correspondencia de categorías semánticas entre posiciones homólogas, la ausencia de repetición de caracteres en la misma posición y la igualdad de longitud silábica entre ambos versos. Es relevante porque demuestra que un modelo de menos de 2.000 millones de parámetros, con un post-entrenamiento bien diseñado (SFT con LoRA, SFT continuado con auto-destilación y GRPO con recompensas verificables), puede superar a sistemas anteriores en una tarea con reglas formales duras.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; los datos de benchmarks proceden de la evaluación interna del autor y no de una comparación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), backbone de texto sin codificador visual |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); el autor reporta evaluaciones con Q4_K_M (GGUF) |
| Idiomas soportados | chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (BF16); repositorio de 7,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForCausalLM del backbone Qwen3.5-2B-Base, un transformer decoder-only de 1,88 mil millones de parámetros del que se ha eliminado el codificador visual para quedarse con el tronco puramente textual. Sobre esa base se aplica un post-entrenamiento en tres fases descrito por el autor: una fase 1 de SFT con LoRA de rango 64 sobre las 12 proyecciones; una fase 1.5 de SFT continuado que combina reproducción de ejemplos clásicos, 35.000 pareados reales con corrección de tono plano a oblicuo, auto-destilación con token-split y un 15 % de BPE-dropout; y una fase 2 de GRPO (1.000 pasos) con recompensas basadas en reglas métricas verificables.

La innovación principal no está en la arquitectura sino en el esquema de recompensas y en el tratamiento del tokenizador: el uso de BPE-dropout y de token-split busca que el modelo sea robusto ante segmentaciones alternativas de caracteres chinos, incluidas combinaciones de tres caracteres con el carácter 的 que no aparecen en el vocabulario de entrenamiento. El resultado son pesos BF16 listos para inferencia con transformers, y el autor reporta además un GGUF cuantizado Q4_K_M con un mecanismo de respaldo basado en reglas.

## Capacidades

- Generación de pareados chinos: dado un primer verso (上联), produce el segundo verso (下联) respetando longitud, tonos y categorías semánticas.
- Razonamiento formal sobre métrica poética: alineación de número de caracteres, alternancia de tonos planos y oblicuos y correspondencia posicional.
- Cumplimiento de restricciones verificables: el modelo está optimizado para reglas que pueden comprobarse automáticamente, lo que permite usarlo dentro de bucles de validación.
- Manejo de registros diversos: la evaluación del autor cubre pareados clásicos, modernos, largos y de temática anime/二次元.
- Robustez ante tokenización: entrenado con BPE-dropout y token-split para reducir fallos por segmentación del tokenizador.
- Generación determinista con decodificación greedy (do_sample=False) como modo de referencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al chino según los metadatos del modelo.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; el codificador visual fue eliminado del backbone.

## Casos de uso

- Generación asistida de pareados para calendario y eventos: el modelo produce el segundo verso a partir del primero en contextos de Año Nuevo chino o bodas, respetando la métrica clásica; encaja porque su entrenamiento está orientado a las reglas de tono y longitud.
- Herramienta educativa de poesía clásica: permite a estudiantes proponer un verso y recibir una continuación válida, con la posibilidad de validar automáticamente las reglas métricas mediante el mismo esquema de recompensas usado en el entrenamiento.
- Filtrado y corrección de pareados existentes: dado un par de versos, el modelo puede generar alternativas y un validador de reglas seleccionar las que cumplen estricta y formalmente; útil en corpus de poesía.
- Generación de contenido cultural para aplicaciones móviles: con cuantización Q4_K_M el modelo puede ejecutarse en hardware modesto y ofrecer sugerencias de pareados en tiempo real dentro de una app.
- Investigación en RL con recompensas verificables: el pipeline SFT + GRPO documentado sirve como caso de estudio reproducible para entrenar modelos pequeños en tareas con restricciones formales duras.
- Prototipado de sistemas de generación poética con validación en cascada: combinando el modelo con una capa de reglas (el autor menciona un servicio FastAPI con respaldo de reglas) se alcanzan tasas de cumplimiento estricto superiores al 96 % en sus evaluaciones.
- Benchmark de tokenización para chino: el conjunto de pruebas con caracteres 的 no vistos permite evaluar la robustez de tokenizadores y estrategias de BPE-dropout en modelos pequeños.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluación interna, no independiente):

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Conjunto clásico reservado (N=2.000) | Strict Pass | 93,55 % (v1: 92,80 %); 97,0 % con Q4_K_M + respaldo de reglas |
| Conjunto clásico reservado (N=2.000) | Alineación de caracteres | 99,7 % |
| Conjunto clásico reservado (N=2.000) | Espejo de caracteres repetidos | 81,3 % (+2,6 %) |
| Conjunto clásico reservado (N=2.000) | Sin repetición en posición homóloga | 98,3 % |
| Conjunto clásico reservado (N=2.000) | Tono plano/oblicuo en posición par | 0,940 |
| Conjunto moderno de 5 categorías (N=100) | Strict Pass | 68,0 % (v1: 47,0 %); 86,0 % con Q4_K_M + respaldo |
| Conjunto moderno de 5 categorías (N=100) | Oposición de tono en el pie del pareado | 83,0 % (v1: 59,0 %) |
| Conjunto moderno de 5 categorías (N=100) | Strict en pareados largos | 85,0 % (+65 %) |
| Conjunto moderno de 5 categorías (N=100) | Strict en temática anime | 80,0 % (+25 %) |
| Conjunto reservado con 的 y BPE (N=50) | Alineación de caracteres | 100,0 % (50/50) |
| Conjunto reservado con 的 y BPE (N=50) | Sin repetición en posición homóloga | 100,0 % |
| Conjunto reservado con 的 y BPE (N=50) | Strict Pass | 90,0 % (45/50); 96 %/82 % con Q4_K_M; 100 %/92 % con FastAPI |
| Evaluación ciega con 3 jueces (2.400 comparaciones) | Victorias frente a binwang-2017, estilo clásico | 68,5 % |
| Evaluación ciega con 3 jueces (2.400 comparaciones) | Victorias frente a binwang-2017, estilo moderno | 86,0 % |
| Evaluación ciega con 3 jueces (2.400 comparaciones) | Victorias frente a t5-2022, estilo clásico | 70,5 % |
| Evaluación ciega con 3 jueces (2.400 comparaciones) | Victorias frente a t5-2022, estilo moderno | 80,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,8 GB solo para pesos, más memoria para activaciones y caché KV (depende de la longitud de contexto, no especificada).
- VRAM estimada en Q4_K_M: alrededor de 1,1-1,5 GB para pesos, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090); para Q4_K_M basta con 4 GB o incluso CPU.
- Cabe en GPU de consumo: sí, tanto en BF16 en tarjetas de gama media como en Q4_K_M en gamas bajas.
- Opciones de despliegue: transformers (dtype bfloat16), llama.cpp/Ollama con el GGUF Q4_K_M reportado por el autor, y servicio FastAPI con capa de reglas según la model card; vLLM o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta calidad, no métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| couplet-qwen3.5-2b | 1,88 B | no disponible | Pareados chinos con GRPO y reglas verificables | AGPL-3.0 | Hugging Face |
| binwang-2017 | no disponible | no disponible | Generación de pareados (referencia clásica) | no disponible | no disponible |
| t5-2022 | no disponible | no disponible | Generación de pareados basada en T5 | no disponible | no disponible |
| Qwen3.5-2B-Base | 1,88 B (aprox.) | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |

El autor compara su modelo frente a binwang-2017 y t5-2022 mediante evaluación ciega con tres jueces, con tasas de victoria del 68,5-86,0 % y 70,5-80,5 % respectivamente. No se dispone de comparaciones con otros modelos especializados en pareados ni con modelos generalistas de tamaño similar en tareas de poesía formal.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita al chino y a un corpus concreto de pareados, por lo que puede reproducir estilos y temáticas sobrerrepresentados en wb14123/couplet.
- Riesgo de alucinación: aunque el modelo está optimizado para reglas métricas, la evaluación reporta un 6,45 % de fallo estricto en el conjunto clásico y un 32 % en el conjunto moderno sin capa de reglas; no hay garantía formal de corrección.
- Limitaciones de contexto e idioma: solo chino; la longitud de contexto no está documentada, lo que dificulta planificar usos con entradas largas.
- Restricciones de licencia: AGPL-3.0, licencia copyleft fuerte que obliga a liberar el código de servicios en red que usen el modelo; puede ser incompatible con productos comerciales cerrados. El backbone base es Apache-2.0, pero el modelo derivado queda bajo AGPL-3.0 según el autor.
- Dependencia de capas de reglas: los mejores resultados (hasta 97 % y 100 % de Strict Pass) se obtienen combinando el modelo con respaldo de reglas y FastAPI, no con el modelo en solitario.
- Robustez de tokenización: aunque se mitiga con BPE-dropout y token-split, los caracteres 的 fuera de vocabulario siguen siendo un punto débil documentado.
- Madurez: repositorio con 59 descargas y 0 likes en el momento de la consulta; sin evaluación independiente ni comunidad consolidada.
- Uso en producción: conviene validar las salidas con un comprobador de métrica antes de mostrarlas al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ieuze/couplet-qwen3.5-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/wb14123/couplet
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
