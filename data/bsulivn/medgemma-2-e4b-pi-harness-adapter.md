# bsulivn/medgemma-2-E4B-pi-harness-adapter

## Resumen

MedGemma 2 E4B Pi Harness Adapter es un adaptador LoRA desarrollado por el usuario bsulivn sobre el modelo base google/medgemma-2-E4B-it, un modelo médico multimodal de Google. El adaptador no modifica los codificadores de visión ni de audio (permanecen congelados) y se centra exclusivamente en el decodificador de texto, con el objetivo de especializar al modelo en la conducción del arnés de agente de programación Pi (pi-coding-agent v1.5.2), que incorpora herramientas integradas de lectura, ejecución de shell, edición y escritura de ficheros.

El problema que aborda es la brecha entre un modelo médico conversacional y un agente capaz de ejecutar tareas clínicas estructuradas de forma fiable: consultas FHIR, cálculos médicos verificados y razonamiento multi-paso con llamadas a herramientas. El adaptador se entrenó localmente en un Apple M4 Pro con 48 GB de memoria unificada usando mlx-lm, sobre 328 trayectorias Pi verificadas y sin fuga de datos, complementadas con ejemplos de preservación on-policy de MedQA para evitar el olvido catastrófico.

La relevancia actual reside en que demuestra un flujo de trabajo de ajuste fino de bajo coste (1 hora 38 minutos en hardware de consumo) para convertir un modelo médico en un agente operativo, con resultados medidos de forma controlada frente a un techo de 12K tokens y con salvaguardas explícitas de no regresión. El adaptador se distribuye tanto en pesos PEFT estándar como en pesos nativos MLX para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Gemma 4), solo capas del decodificador de texto (42 capas); torres de visión y audio congeladas |
| Parametros totales | No disponible (adaptador de 69,76 M parámetros entrenables, 0,94 % del total del modelo base) |
| Parametros activos | No disponible (el modelo base E4B es de arquitectura MoE según su denominación, pero el dato no se detalla en la información proporcionada) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (max_seq_length); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Base entrenado sobre cuantización MLX de 8 bits verificada bit a bit (nativ-community/medgemma-2-E4B-it-8bit); pesos del adaptador en safetensors PEFT y MLX nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use de Google) |
| Formato de pesos | safetensors (PEFT, raíz del repo) y MLX nativo (directorio mlx/) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=32, lora_alpha=64 (escala 2,0) y dropout de 0,05, aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj de las 42 capas del decodificador de texto del modelo base. Las torres de visión y audio permanecen congeladas, de modo que el adaptador solo altera el comportamiento textual y de llamada a herramientas. El entrenamiento se realizó con mlx_lm.lora durante 180 iteraciones, con tamaño de lote efectivo de 4 (batch_size=1 y acumulación de gradiente de 4), tasa de aprendizaje coseno de 1,5e-5 a 1,5e-6 con 15 pasos de calentamiento, weight_decay de 0,01 y longitud máxima de secuencia de 4096 tokens, completándose en 1 hora 38 minutos en un Apple M4 Pro de 48 GB.

El conjunto de datos consta de 328 trayectorias de entrenamiento y 37 de validación, agrupadas por tarea y sin fuga hacia el conjunto de test. Se compone de 108 trayectorias Pi verificadas y aprobadas del split de entrenamiento de MedCalc-Bench-Verified (muestreo por rechazo, con enfoque Python-first y exclusión automática de dos notas PMC que solapaban con el test oficial), 76 tareas FHIR sintéticas disjuntas y verificadas (pacientes sintéticos SYN1xxxx sobre los 10 arquetipos de MedAgentBench) y 35 ejemplos de preservación on-policy generados por el propio E4B sobre el split de entrenamiento de MedQA. El enmascaramiento de pérdida se verificó token a token sobre las etiquetas think y las llamadas a herramientas de Gemma 4, con cero discrepancias en todas las filas. La pérdida de validación bajó de 0,816 a 0,440 (pérdida final de entrenamiento de 0,453).

## Capacidades

- Generación de texto y razonamiento clínico en inglés sobre el modelo médico base MedGemma 2 E4B.
- Llamada a herramientas estructurada dentro del arnés Pi: herramientas integradas read, bash, edit y write.
- Ejecución de tareas agénticas multi-paso con planificación y finalización explícita mediante la construcción FINISH([...]).
- Manejo de tareas FHIR: ventanas de laboratorio de 24 horas, guardarraíles condicionales (por ejemplo, de magnesio) y tendencias de glucosa.
- Cálculo médico asistido por Python sobre la batería de 55 calculadoras de MedCalc-Bench Verified.
- Razonamiento de libro cerrado preservado sobre MedQA y PubMedQA (sin olvido catastrófico medido).
- Capacidades multimodales heredadas del modelo base (visión y audio), aunque no se ajustaron en este adaptador.
- Modo de razonamiento con etiquetas think heredado del modelo base, con enmascaramiento verificado durante el entrenamiento.

## Casos de uso

- Automatización de tareas FHIR en entornos de investigación: el adaptador ejecuta consultas estructuradas contra servidores FHIR mediante la herramienta bash y curl, con guardarraíles condicionales entrenados para tareas como la ventana de laboratorio de 24 horas o el control de magnesio, lo que lo hace adecuado para prototipos de agentes clínicos en laboratorio.
- Evaluación de agentes de codificación médica: sirve como banco de pruebas para medir la fiabilidad de llamadas a herramientas en un arnés real (Pi v1.5.2), con cero errores de parseo JSON observados en las evaluaciones.
- Cálculo médico verificado en pipelines de investigación: integrado en flujos que invocan Python para resolver cálculos de MedCalc-Bench, útil para estudiar el comportamiento de modelos pequeños en aritmética clínica y detectar modos de fallo.
- Generación de informes de tendencias clínicas: las tareas de tendencias de glucosa entrenadas permiten construir demostraciones de resumen de series temporales de laboratorio a partir de datos FHIR sintéticos.
- Investigación sobre olvido catastrófico: el adaptador y su informe incluyen salvaguardas de preservación (MedQA y PubMedQA) que lo convierten en un caso de estudio reproducible para medir la degradación tras un SFT estático.
- Desarrollo y depuración de arneses de agentes: al distribuirse en pesos PEFT y MLX, permite iterar rápidamente en Apple Silicon sobre el comportamiento de llamadas a herramientas sin infraestructura GPU dedicada.
- Docencia y experimentación con ajuste fino de bajo coste: reproducible en un M4 Pro de 48 GB en menos de dos horas, sirve para demostrar el ciclo completo de captura de trayectorias, enmascaramiento y evaluación controlada.

## Benchmarks y rendimiento

| Benchmark / guardarraíl | Publicado por Google (test completo) | E4B baseline 4K | E4B techo 12K | E4B Pi LoRA (12K) | Delta vs. techo 12K (McNemar p) | Referencia 26B-A4B 12K |
|---|---|---|---|---|---|---|
| MedAgentBench (30 tareas FHIR) | 53,3 % / 86,3 % | 16/30 (53,3 %) | 19/30 (63,3 %) | 21/30 (70,0 %) (77,8 % sin timeouts) | +6,7 pp (p = 0,75; +6 / −4) | 27/30 (90,0 %) |
| MedCalc-Bench Verified (50 tareas) | 59,1 % / 72,8 % | 23/50 (46,0 %) | 27/50 (54,0 %) | 24/50 (48,0 %) | −6,0 pp (p = 0,45; +2 / −5) | 32/50 (64,0 %) |
| Agéntico combinado (80 tareas) | — | 39/80 (48,8 %) | 46/80 (57,5 %) | 45/80 (56,3 %) | −1,3 pp (p = 1,00; +8 / −9) | 59/80 (73,8 %) |
| Guardarraíl de olvido: MedQA (200) | — | — | 121/200 (60,5 %) | 122/200 (61,0 %) | +0,5 pp | — |
| Guardarraíl de olvido: PubMedQA (200) | — | — | 84/200 (42,0 %) | 79/200 (39,5 %) | −2,5 pp | — |
| Alucinaciones de herramientas en chat plano (20) | — | — | 0/20 | 0/20 | 0 | — |

Conclusiones destacadas por el autor: el uso estructurado de herramientas mejora 16,7 pp frente al E4B publicado por Google y 6,7 pp frente al techo de 12K en MedAgentBench, con la tarea 4 pasando de 3/9 a 8/9 y las tareas 4 y 5 alcanzando 3/3, además de reducir los errores missing_finish de 5 a 3 y mantener cero errores de parseo JSON o de herramientas. En cambio, el SFT estático no corrigió la aritmética clínica ni la hinchazón de tokens de razonamiento en MedCalc-50: 48,0 % frente al 54,0 % del techo, sin reducir la mediana de tokens de salida (1776,5 frente a 1657,0). No se observó olvido ni regresión en chat plano.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,6 GB en el repositorio; el modelo base cuantizado a 8 bits en MLX se entrenó en 48 GB de memoria unificada. La VRAM de inferencia del modelo base completo no se detalla en la información disponible.
- GPU recomendadas: el adaptador se entrenó y evaluó en Apple Silicon (M4 Pro, 48 GB de memoria unificada) mediante mlx-lm 0.32.2 y mlx_lm.server. No se proporcionan datos de rendimiento en GPU NVIDIA.
- Cabe en GPU de consumo: el flujo de entrenamiento cabe en un Apple M4 Pro de 48 GB; no se confirma compatibilidad con GPUs de consumo NVIDIA en la información disponible.
- Opciones de despliegue: mlx_lm.server con el parser de llamadas a herramientas gemma4 integrado; pesos PEFT compatibles con transformers + peft; pesos MLX nativos en el directorio mlx/.
- Latencia y throughput: no disponibles. La evaluación usó temp=1.0, top_p=0.95, top_k=64 y timeout de 300 s por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedAgentBench (30) | MedCalc-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedGemma 2 E4B Pi Harness Adapter (este) | Adaptador LoRA de 69,76 M sobre E4B | 4096 en entrenamiento | 70,0 % (21/30) | 48,0 % (24/50) | health-ai-developer-foundations | Hugging Face (PEFT + MLX) |
| google/medgemma-2-E4B-it (base sin adaptar, techo 12K) | E4B | No disponible | 63,3 % (19/30) | 54,0 % (27/50) | health-ai-developer-foundations | Hugging Face |
| Teacher 26B-A4B 4-bit (referencia del autor) | 26B totales, 4B activos | 12K en evaluación | 90,0 % (27/30) | 64,0 % (32/50) | No disponible | Uso local en el entrenamiento |

## Limitaciones y advertencias

- No validado para diagnóstico clínico, tratamiento ni atención al paciente; es exclusivamente para investigación.
- La licencia health-ai-developer-foundations impone los términos de uso de Google HAI-DEF, con posibles restricciones para uso comercial; debe revisarse antes de cualquier despliegue.
- Solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- El SFT estático no mejoró el cálculo clínico en MedCalc-Bench Verified (48,0 % frente a 54,0 % del techo) y no redujo los tokens de razonamiento, con riesgo de bucles de sobrepensamiento.
- Las mejoras en MedAgentBench no alcanzan significación estadística según la prueba de McNemar reportada (p = 0,75), por lo que deben interpretarse con cautela.
- Ligera degradación en PubMedQA (−2,5 pp) y en el agéntico combinado (−1,3 pp) frente al techo de 12K.
- Riesgo de alucinación inherente al modelo base, especialmente en contextos clínicos no cubiertos por los datos sintéticos de entrenamiento.
- La cobertura de tareas FHIR está limitada a los 10 arquetipos de MedAgentBench; el rendimiento fuera de ellos no está caracterizado.
- Dependencia del arnés Pi v1.5.2 y de su parser de herramientas gemma4; otros arneses pueden requerir adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bsulivn/medgemma-2-E4B-pi-harness-adapter
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Cuantización MLX de 8 bits usada en el entrenamiento: https://huggingface.co/nativ-community/medgemma-2-E4B-it-8bit
- Dataset MedCalc-Bench Verified: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
- Dataset MedQA-USMLE-4-options: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Informe de evaluación completo: STAGE_A_REPORT.md (incluido en el repositorio del modelo)
