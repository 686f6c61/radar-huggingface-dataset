# Nathan226/Boussole-Agentic-1.5B

## Resumen
Boussole-Agentic-1.5B es un adaptador LoRA de rango 32 entrenado mediante SFT sobre Qwen/Qwen2.5-1.5B-Instruct (commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`) por Kabore Wendenda Nathanael (usuario Nathan226). Resuelve un problema muy concreto: la resolucion de tareas de text-to-SQL mediante uso de herramientas en multiples pasos, dentro del proyecto Boussole Assistant Ventes, un asistente orientado a ventas.

No es un modelo independiente: es un conjunto de pesos de adaptador PEFT que debe cargarse sobre el checkpoint base exacto y con el formato de prompt original del proyecto. El autor lo describe explicitamente como una politica experimental, no como un agente listo para produccion. Su interes radica en documentar un caso de SFT agentico de bajo coste sobre un modelo de 1.5B parametros, con evidencia de evaluacion publicada en su portfolio.

El repo ocupa aproximadamente 0.1 GB y se distribuye bajo licencia Apache-2.0, tanto para el adaptador como para los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA de rango 32 |
| Parametros totales | 1.5B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El entrenamiento emplea LoRA de rango 32 con SFT de uso de herramientas en multiples pasos (multi-step tool-use SFT). No se ha publicado el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La evaluacion final en BF16 sobre 139 episodios reporta 28 respuestas correctas (20.14% del total de episodios), 28 de 33 aciertos entre respuestas finales que incluian SQL y una consulta de referencia, 92 de 139 agotamientos de presupuesto (budget exhaustions) y 4 de 96 recuperaciones tras error. El adaptador requiere el checkpoint base fijado por commit y el formato de prompt original del proyecto.

## Capacidades
- Generacion de texto en el dominio del asistente de ventas Boussole.
- Text-to-SQL: produccion de consultas SQL como parte de una politica agentica.
- Uso de herramientas en multiples pasos (tool-use SFT) con presupuesto de herramientas.
- Soporte de agentes con razonamiento multi-paso limitado por el presupuesto configurado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente interno de consultas de ventas: el modelo puede traducir preguntas en lenguaje natural a SQL sobre el esquema de Boussole, integrándose en un backend que ejecute las consultas generadas y devuelva resultados.
- Prototipado de agentes text-to-SQL en entornos de investigacion: util como punto de partida para experimentar con politicas de tool-use sobre modelos pequenos de 1.5B antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas LoRA agenticas: sirve como referencia reproducible (adaptador de rango 32, 139 episodios de test) para medir el efecto de SFT multi-paso frente a fine-tuning clasico.
- Generacion asistida de consultas en herramientas de analitica: el modelo puede proponer SQL que un analista revise antes de ejecutar, aprovechando su entrenamiento especifico en el dominio de ventas.
- Pipeline de formacion de agentes: al ser un adaptador ligero (0.1 GB), permite iterar rapidamente sobre el prompt de politica y el presupuesto de herramientas sin reentrenar el modelo base.
- Investigacion sobre recuperacion tras error: los datos publicados (4/96 recuperaciones) permiten estudiar estrategias de auto-correccion en agentes pequenos dentro de un bucle controlado.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card (test final en BF16, 139 episodios):

| Metrica | Valor |
|---|---|
| Episodios totales | 139 |
| Respuestas correctas | 28 (20.14%) |
| Aciertos entre respuestas finales con SQL y consulta de referencia | 28/33 |
| Agotamientos de presupuesto | 92/139 |
| Recuperaciones tras error | 4/96 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo de 1.5B, el requisito viene determinado por el modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, por el tamano del modelo base (1.5B), aunque no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el checkpoint base Qwen/Qwen2.5-1.5B-Instruct; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias
- El autor declara explicitamente que es una politica experimental, no un agente listo para produccion.
- Tasa de acierto baja: 20.14% de episodios correctos y 92/139 agotamientos de presupuesto indican que la politica consume el presupuesto de herramientas sin resolver la tarea en la mayoria de casos.
- Recuperacion tras error muy limitada: solo 4 de 96 intentos.
- Dependencia estricta del checkpoint base fijado por commit y del formato de prompt original; no debe servirse con un prompt solo de SQL.
- Riesgo de alucinacion en la generacion de SQL no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador requiere el modelo base sujeto a su propia licencia Apache-2.0.
- Idiomas soportados no documentados; el dominio de entrenamiento parece restringido al asistente de ventas Boussole.

## Enlaces
- Hugging Face: https://huggingface.co/Nathan226/Boussole-Agentic-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto original: https://github.com/kabNath/boussole-assistant-ventes
- Portfolio de entrenamiento y despliegue: https://github.com/kabNath/boussole-assistant-ventes/tree/master/results/portfolio
