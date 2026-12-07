# Hakorr/pena-coach-qwen3

## Resumen

PenaChessCoach LoRA-v3 es un adaptador LoRA en formato GGUF desarrollado por Hakorr para el proyecto de código abierto PenaChessCoach / A.C.A.S, un asistente de ajedrez que funciona localmente tanto en navegador mediante WebGPU (wllama) como en escritorio con llama.cpp. El adaptador se aplica sobre los modelos base Qwen3-4B-Instruct-2507 y Qwen3-8B de Unsloth y resuelve un problema muy concreto: el modelo base Qwen3-4B falla aproximadamente la mitad de las veces (49,5 % de tasa de aprobación en el primer intento) al reescribir borradores de coaching de ajedrez verificados por tablero, inventando jugadas, omitiendo casillas o cayendo en relleno conversacional.

El adaptador se entrenó sobre 641 ejemplos verificados (472 reescrituras de coaching con diff comprobado, destiladas de Qwen3-14B, más 120 pares de mentoría ajedrecística abierta y 59 de validación) para realizar dos tareas estrechas: copy-editing de voz hablada sin inventar jugadas y mentoría abierta de ajedrez adaptada al nivel Elo del estudiante (0-1600). Con solo 67 MB (versión 4B) u 88,5 MB (versión 8B) en cuantización q8_0, eleva la fiabilidad del 4B al nivel del 14B base con menor latencia y una fracción de la VRAM.

Es relevante porque demuestra que un adaptador LoRA minúsculo y especializado puede igualar o superar a modelos base mucho mayores en una tarea de dominio acotado, manteniendo el despliegue en hardware de consumo y en el navegador. El modelo se publica bajo licencia Apache-2.0, compatible con el proyecto GPL-3.0 que lo aloja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3 denso |
| Parametros totales | 66.060.288 (adaptador); el modelo base Qwen3-4B/8B se carga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3, no especificada en la model card) |
| Tipos de cuantizacion | q8_0 (GGUF) para el adaptador; el base se usa en Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base en GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre modelos Qwen3 densos (4B-Instruct-2507 y 8B) en formato GGUF q8_0, pensado para cargarse dinámicamente junto al modelo base cuantizado en Q4_K_M mediante llama.cpp o wllama. Los pesos LoRA son específicos de cada tamaño de modelo base: el adaptador 4B-2507 solo es compatible con Qwen3-4B-Instruct-2507 y el 8B solo con Qwen3-8B.

El entrenamiento usó 641 ejemplos verificados: 472 reescrituras de coaching con diff comprobado, destiladas a partir de Qwen3-14B, más 120 pares de mentoría ajedrecística abierta, con 59 ejemplos de validación. Las 62 posiciones de test ciego (extraídas de 10 libros de ajedrez) y los turnos de benchmark en partida real quedaron completamente fuera del entrenamiento. La pérdida de validación reportada es de 0,4574 para el adaptador 4B y 0,3822 para el 8B. No se detalla en la información disponible si hubo RLHF o DPO; el enfoque es destilación supervisada sobre datos verificados. La innovación principal es el uso de un verificador determinista (reviewCopyEdit) que comprueba invención de SANs/casillas, omisión de jugadas ancla, inversión de propiedad o polaridad, markdown y fugas de etiquetas think.

## Capacidades

- Copy-editing de voz hablada para coaching de ajedrez: suaviza borradores deterministas verificados por tablero sin inventar jugadas ni omitir casillas.
- Mentoría abierta de ajedrez: responde preguntas de estudio, mentalidad y conceptos adaptadas al nivel Elo del estudiante (0-1600).
- Mantenimiento de integridad de ajedrez: no invierte la propiedad de jugadas ni la polaridad de advertencias.
- Supresión de fugas de etiquetas think y de ruido markdown en las respuestas.
- Ejecución local en navegador vía WebGPU (wllama) y en escritorio vía llama.cpp.
- Compatibilidad con el pipeline PenaChessCoach / A.C.A.S para asistencia de ajedrez en vivo.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni matemáticas generales en la información disponible.

## Casos de uso

- Asistente de coaching de ajedrez en navegador: el adaptador se carga automáticamente en A.C.A.S/PenaChessCoach con wllama y escala 1.0, permitiendo reescribir borradores de coaching verificados sin salir del navegador y sin servidor.
- Mentoría de estudio para estudiantes de 0-1600 Elo: responde preguntas abiertas sobre conceptos, mentalidad y hábitos de estudio adaptando el nivel, sin fugas de etiquetas think ni markdown.
- Reescritura de comentarios de partida en producción: integrado en un pipeline que genera borradores deterministas y luego pasa por reviewCopyEdit, el adaptador reduce la tasa de fallo del 4B del 49,5 % al 24,2 % en el primer intento (75,8 % de aprobación).
- Despliegue en escritorio con llama.cpp: `llama-server -m Qwen3-8B-Q4_K_M.gguf --lora pena-coach-qwen3-8b-v3-q8_0.gguf` ofrece coaching de mayor calidad (84,6 % de aprobación) con 5,03 GB de VRAM más 88,5 MB del adaptador.
- Aplicaciones educativas de ajedrez con presupuesto de hardware limitado: el adaptador 4B de 67 MB lleva al 4B al nivel del 14B base con ~35 % menos latencia, adecuado para portátiles y equipos sin GPU dedicada.
- Evaluación de calidad de coaching en investigación: el conjunto de 62 posiciones ciegas de 10 libros y las 9 dimensiones de precisión y enseñanza sirven como banco de pruebas reproducible para comparar sistemas de coaching asistido.
- Filtrado de alucinaciones en asistentes de dominio: el patrón de gate determinista más LoRA pequeña es replicable en otros dominios donde la verificación factual es barata.

## Benchmarks y rendimiento

Tasa de aprobación del gate de copy-editing (reviewCopyEdit):

| Modelo | Primer intento | Con 1 reintento | Latencia |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 49,5 % | 61,5 % | 1.040 ms |
| Qwen3-4B-Instruct-2507 + LoRA-v3 | 75,8 % (+26,3) | 84,6 % (+23,1) | 970 ms |
| Qwen3-14B (base, sin LoRA) | 76,9 % | 83,5 % | 1.507 ms |
| Qwen3-8B + LoRA-v3 | 84,6 % | 90,1 % | 1.180 ms |

Evaluación ciega sobre 62 posiciones no vistas (puntuación /100, Hard Fails = jugada alucinada, línea ilegal o veredicto táctico erróneo):

| Sistema | Huella | Puntuación | Hard Fails | Latencia |
|---|---|---|---|---|
| Qwen3 puro (sin Pena) | 2,5 - 9,0 GB | 34,10 | 68 % (34/50) | ~1.100 ms |
| Pena Instant (solo determinista) | 0 MB | 82,38 | 0/62 | < 10 ms |
| Pena + Qwen3-4B + LoRA-v3 | 2,50 GB + 67 MB | 82,63 | 1/62 | 970 ms |
| 10 libros de ajedrez publicados (referencia) | N/A | 82,84 | 8/62 | N/A |
| Pena + Qwen3-14B (base) | 9,00 GB | 83,19 | 1/62 | 1.507 ms |
| Pena + Qwen3-8B + LoRA-v3 | 5,03 GB + 88,5 MB | 84,08 | 0/62 | 1.180 ms |

El único fallo duro del 4B (fl_14) provino de un bug de pronombre en la plantilla, corregido después (repuntuado a 90/100).

## Requisitos de hardware

- VRAM estimada: 2,50 GB para el base 4B en Q4_K_M más 67 MB del adaptador; 5,03 GB para el base 8B en Q4_K_M más 88,5 MB del adaptador.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para el 4B y 6 GB para el 8B; funciona en consumer GPU (RTX 3060, RTX 4060, RTX 4090) y en navegador con WebGPU.
- Cabe en GPU de consumo: sí, tanto el 4B como el 8B en cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server con --lora), wllama en navegador vía WebGPU, integración automática en A.C.A.S/PenaChessCoach.
- Latencia: 970 ms (4B + LoRA-v3), 1.180 ms (8B + LoRA-v3), 1.507 ms (14B base), < 10 ms (Pena Instant determinista). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Gate primer intento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenaChessCoach LoRA-v3 (4B) | 66 M adaptador + base 4B | no disponible | 75,8 % | Apache-2.0 | Hugging Face, GGUF |
| PenaChessCoach LoRA-v3 (8B) | 66 M adaptador + base 8B | no disponible | 84,6 % | Apache-2.0 | Hugging Face, GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 49,5 % | Apache-2.0 | Hugging Face |
| Qwen3-14B (base) | 14B | no disponible | 76,9 % | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo para copy-editing de coaching de ajedrez y mentoría abierta; no es un modelo generalista.
- Idiomas: solo inglés; no se documenta soporte multilingüe.
- Compatibilidad estricta: los adaptadores son específicos de cada tamaño de base (4B-2507 con Qwen3-4B-Instruct-2507; 8B con Qwen3-8B); mezclarlos produce resultados inválidos.
- Riesgo de alucinación: aunque el gate determinista lo mitiga, el 4B + LoRA-v3 aún registra 1 fallo duro en 62 posiciones ciegas; el 8B + LoRA-v3 registra 0.
- Dependencia del pipeline: el adaptador asume la existencia de borradores deterministas verificados por tablero y del gate reviewCopyEdit; sin ellos su valor se reduce.
- Licencia Apache-2.0 para el adaptador, compatible con el proyecto GPL-3.0, pero el uso comercial debe respetar ambas licencias.
- Datos de contexto y throughput no disponibles en la model card; conviene verificarlos con el base Qwen3 antes de producción.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen3.

## Enlaces

- Hugging Face: https://huggingface.co/Hakorr/pena-coach-qwen3
- Repositorio PenaChessCoach: https://github.com/Hakorr/PenaChessCoach
- Repositorio A.C.A.S: https://github.com/psyyke/A.C.A.S
- Modelo base Qwen3-4B-Instruct-2507 (Unsloth): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Modelo base Qwen3-8B (Unsloth): https://huggingface.co/unsloth/Qwen3-8B-GGUF
