# Dimios45/Ora-YAM-Two-Bottle-GRPO

## Resumen

Ora-YAM-Two-Bottle-GRPO es un adaptador LoRA publicado por Dimios45 que afina el modelo base Amazon-FAR/Ora-BF16 (un modelo vision-language-action de la familia Qwen3.5, según se desprende del código de carga) mediante aprendizaje por refuerzo con GRPO en el simulador MuJoCo. El objetivo concreto de la tarea es una manipulación robótica bimanual: colocar dos botellas en posición vertical dentro de una caja de cartón, una tras otra, usando dos brazos robóticos I2RT YAM y tres vistas de cámara (una cenital y dos de muñeca).

El interés del repositorio es fundamentalmente metodológico y experimental: documenta con detalle un intento de entrenamiento por RL donde la política obtuvo crédito completo una sola vez en 116 intentos muestreados durante el entrenamiento, y ninguna de las diez evaluaciones greedy sobre dos escenarios retenidos tuvo éxito. El autor publica los checkpoints intermedios (batch 11, 12 y 23), las curvas de recompensa, el CSV de episodios y el vídeo del único intento exitoso, lo que lo convierte en un caso de estudio útil sobre las dificultades de GRPO en tareas de manipulación de horizonte largo con recompensas dispersas.

No es un modelo listo para producción: se distribuye como adaptador PEFT sobre pesos base separados, solo se ha evaluado en simulación y el propio autor advierte de que no debe conectarse a actuadores físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base vision-language-action Amazon-FAR/Ora-BF16, de la familia Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | No disponible (el repositorio pesa 1,6 GB e incluye adaptadores y artefactos de entrenamiento; no se detalla el número de parámetros del adaptador ni del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; el base se carga en bfloat16) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_config.json` y `adapter_model.safetensors`); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Amazon-FAR/Ora-BF16, un modelo vision-language-action que consume observaciones visuales (vista cenital y dos vistas de muñeca del simulador I2RT YAM Box) y emite comandos de acción relativos para dos brazos robóticos. El entrenamiento se realizó en MuJoCo con el stack Transformers 5.19.0 y PEFT 0.22.0, sin fine-tuning supervisado específico de la tarea ni currículum: se parte directamente de la tarea completa con pequeñas variaciones de disposición entre grupos.

La recompensa es por eventos y por botella, asignando el mayor crédito aplicable: 0,02 por aproximarse a una botella vertical, 0,05 por mantener un agarre de dos dedos durante seis fotogramas, 0,08 por levantar al menos 5 cm en vertical, 0,12 por transportarla sobre la abertura de la caja, 0,30 por soltarla vertical dentro y 0,40 por mantener la colocación 30 fotogramas a 30 Hz. Si ambas botellas quedan colocadas se suma 0,20 adicional, hasta un máximo de 1,00. El entrenamiento abarcó 23 batches con 116 intentos muestreados en total: 4 colocaron exactamente una botella y solo 1 colocó ambas, con recompensa media global de 0,1217. El único éxito se produjo en el batch 12 (episodio 3, semilla de escena 11, semilla de política 110011003, recompensa 1,00), generado por la política guardada en el checkpoint batch 11.

## Capacidades

- Generación de comandos de acción para manipulación robótica bimanual en simulación (dos brazos, tres vistas de cámara).
- Percepción visual multi-cámara: vista cenital más dos vistas de muñeca.
- Política de visión-lenguaje-acción: consume instrucción textual ("colocar dos botellas en la caja") y observaciones visuales.
- Aprendizaje por refuerzo con GRPO y adaptadores LoRA; el repositorio incluye configuración de optimizador y de GRPO para reanudar entrenamiento.
- Muestreo de trayectorias estocástico y decodificación greedy (el autor señala diferencias entre ambos como línea de trabajo pendiente).
- No dispone de tool calling, modo de razonamiento explícito, capacidades de audio ni soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación en RL para robótica: reproducir o extender el experimento de GRPO con LoRA sobre un VLA en MuJoCo, usando los checkpoints intermedios y el CSV de episodios para analizar la dinámica de recompensas y el colapso de política observado.
- Estudio de recompensas dispersas y crédito por eventos: el esquema de recompensa por hitos (aproximación, agarre, elevación, transporte, liberación, estabilidad) sirve como plantilla para diseñar funciones de recompensa en tareas de pick-and-place.
- Análisis de modos de fallo en políticas VLA: el fallo documentado (repetición de un mismo chunk de cinco acciones durante 35,5 s y 13,5 s en las dos semillas de evaluación) es un caso concreto para investigar estancamiento y comparar decodificación muestreada frente a greedy.
- Banco de pruebas de infraestructura de entrenamiento RL: el repositorio documenta versiones exactas (Transformers 5.19.0, PEFT 0.22.0), formato de checkpoints y procedimiento de reanudación, útil para validar pipelines de RL distribuido con PEFT.
- Evaluación de protocolos de observación y decodificación de acciones: el autor indica que para producir acciones hace falta el protocolo de observación de Ora, el preprocesado de cámaras y el decodificador de acciones del runtime correspondiente, lo que permite probar la integración completa en un entorno simulado.
- Docencia y divulgación sobre RL aplicado a manipulación: el material publicado (vídeo de 24 s del único éxito, gráfica de recompensas, tabla de batches) es un ejemplo didáctico realista de lo difícil que resulta que GRPO converja en tareas de horizonte largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son las recompensas del propio entrenamiento y de la evaluación greedy en dos escenas retenidas:

| Metrica | Valor |
|---|---|
| Intentos de entrenamiento totales | 116 |
| Intentos con exactamente una botella colocada | 4 |
| Intentos con ambas botellas colocadas | 1 |
| Recompensa media global de entrenamiento | 0,1217 |
| Evaluaciones greedy con éxito (5 checkpoints x 2 escenas) | 0 de 10 |

Recompensa final en evaluación greedy (hasta 45 s simulados):

| Semilla de escena | Batch 3 | Batch 6 | Batch 12 | Batch 18 | Batch 23 |
|---|---:|---:|---:|---:|---:|
| 101 | 0,07 | 0,02 | 0,05 | 0,05 | 0,05 |
| 102 | 0,05 | 0,02 | 0,05 | 0,02 | 0,02 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 1,6 GB e incluye adaptadores y artefactos de entrenamiento; el modelo base se carga en bfloat16 con `device_map="cuda"`, por lo que se necesita una GPU con memoria suficiente para los pesos base completos más el adaptador (el tamaño exacto del base no se detalla en la información proporcionada).
- GPU recomendadas: no disponible. El código de carga usa CUDA en bfloat16; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; depende del tamaño del modelo base Amazon-FAR/Ora-BF16, que no se indica.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers` (clase `Qwen3_5ForConditionalGeneration`), con `huggingface_hub.snapshot_download` para descargar el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el modelo no es un LLM de texto sino una política robótica que requiere el runtime de Ora y el simulador MuJoCo.
- Latencia y throughput: no disponibles. La evaluación se mide en tiempo simulado (hasta 45 s por episodio, con control a 30 Hz), no en latencia de inferencia real.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VLA con adaptadores LoRA entrenados por GRPO en manipulación bimanual). El único punto de referencia directo es el modelo base Amazon-FAR/Ora-BF16, sobre el que se aplica este adaptador; no se ofrecen datos de otros adaptadores o políticas comparables.

## Limitaciones y advertencias

- Rendimiento muy bajo: 0 de 10 evaluaciones greedy exitosas en dos escenas retenidas; el único éxito se produjo una vez en 116 intentos de entrenamiento y no se reprodujo en evaluación determinista.
- Modo de fallo documentado: la política repite un chunk idéntico de cinco acciones durante 35,5 s (semilla 101) y 13,5 s (semilla 102); al ser comandos relativos, los brazos pueden seguir moviéndose aunque la política esté estancada.
- Solo evaluado en simulación: el autor advierte explícitamente de que la política no debe conectarse a actuadores físicos.
- Dependencias externas no incluidas: los pesos base, el tokenizador de acciones de Ora, el simulador y el controlador del robot se distribuyen por separado; sin el runtime de Ora no se pueden generar acciones.
- Requiere autenticación en Hugging Face con una cuenta con acceso al repositorio.
- Sesgos conocidos: no disponibles; no se documentan sesgos de datos ni de idioma.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de trayectorias no válidas o repetitivas en la política.
- Limitaciones de idioma: solo inglés.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Caveat de reproducibilidad: el autor indica que volver a muestrear puede producir trayectorias distintas y que el vídeo del éxito corresponde al batch 12 mientras la política que lo generó se guarda en el batch 11.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dimios45/Ora-YAM-Two-Bottle-GRPO
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Vídeo del intento exitoso: ./media/ora.mp4 (relativo al repositorio)
- Puntuaciones de episodios: ./episodes.csv (relativo al repositorio)
- Checkpoints intermedios: ./checkpoints/batch-11 y ./checkpoints/batch-12 (relativos al repositorio)
