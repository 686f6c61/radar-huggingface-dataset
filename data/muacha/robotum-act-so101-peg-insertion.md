# muacha/robotum-act-so101-peg-insertion

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica manipulativa, desarrollada originalmente por el equipo de LeRobot (Hugging Face) y entrenada aquí por el usuario muacha sobre el dataset `muacha/robotum-sim-so101-peg-insertion`. El modelo resuelve una tarea concreta de inserción de clavija (peg insertion) en simulación, pero su interés técnico reside en el enfoque "embodiment-free": solo consume las tres cámaras del sistema de máscaras de embodiment (embomask) a 320×240 y un estado TCP canónico de 20 dimensiones, y predice acciones TCP canónicas (posición + rotación 6D + cierre por brazo) que cada robot ejecuta mediante su propia cinemática inversa.

La relevancia de esta ficha no está en el rendimiento —ambos modos de evaluación reportan 0 % de éxito— sino en documentar un experimento fallido de transferencia entre encarnaciones (cross-embodiment). El modelo tiene 51.646.100 parámetros, ocupa 0,2 GB en safetensors y se entrenó con solo 50 episodios. Es un artefacto de investigación útil como línea base negativa y como ejemplo de pipeline reproducible, no como componente listo para producción.

La licencia Apache 2.0 permite reutilización comercial, pero la ausencia de resultados positivos y de datos de benchmark estándar obliga a tratarlo como material de partida para experimentación, no como solución desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer, LeRobot) |
| Parametros totales | 51.646.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según LeRobot) |
| Idiomas soportados | no disponible (modelo robótico, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | 3 cámaras embomask 320×240 + estado TCP canónico 20-D |
| Salidas | acciones TCP canónicas (posición + rotación 6D + cierre por brazo) |
| Frecuencia de inferencia | ≥10 Hz con 3 cámaras en RTX A3000 (según model card) |
| Dataset de entrenamiento | muacha/robotum-sim-so101-peg-insertion (50 episodios) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: codifica observaciones visuales mediante un backbone convolucional y un transformer, y decodifica un chunk de acciones futuras en lugar de una sola acción por paso. Esta formulación reduce el error de compounding y permite control a mayor frecuencia efectiva. El modelo aquí presentado sustituye las entradas específicas de embodiment por tres flujos de cámara embomask y un estado TCP canónico de 20 dimensiones, de modo que la política es agnóstica al robot físico.

El entrenamiento se realizó sobre 50 episodios de simulación del dataset `robotum-sim-so101-peg-insertion`, sin que la model card documente número de tokens, composición del dataset, ni uso de RLHF/DPO (no aplicable a políticas de imitación). No se reporta ninguna innovación técnica adicional más allá del esquema embodiment-free. La evaluación se hizo en bucle cerrado sobre 10 escenas de test retenidas por robot.

## Capacidades

- Control manipulativo de inserción de clavija (peg insertion) en simulación mediante imitación.
- Entrada multimodal: tres cámaras embomask 320×240 más estado TCP canónico 20-D.
- Salida de acciones TCP canónicas ejecutables por distintos robots vía IK propia.
- Diseño cross-embodiment: el mismo modelo puede ejecutarse en DK-1 o SO-101.
- Inferencia en bucle cerrado a ≥10 Hz con 3 cámaras en GPU de portátil (RTX A3000).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Línea base negativa en investigación cross-embodiment: sirve para documentar que un esquema embodiment-free con 50 episodios no generaliza; útil para comparar frente a futuros métodos con más datos o regularización.
- Reproducción de pipelines LeRobot: el modelo y su dataset permiten validar infraestructura de entrenamiento, evaluación en bucle cerrado y runners de robot real sin depender de resultados positivos.
- Prueba de concepto de ejecución vía IK: valida el flujo embomask + ACT + IK en DK-1 y SO-101, midiendo latencia y throughput en hardware consumer.
- Benchmark de simulación de peg insertion: escenario controlado para medir tasas de éxito de nuevas políticas sobre las mismas 10 escenas de test.
- Docencia y formación en robótica de imitación: ejemplo compacto (0,2 GB, 51,6 M parámetros) para explicar ACT, chunking de acciones y evaluación en bucle cerrado.
- Integración en pipelines de CI para robótica: el runner del repositorio permite automatizar evaluaciones de regresión de políticas antes de desplegar cambios.

## Benchmarks y rendimiento

Resultados reportados en la model card (simulación, 10 escenas de test retenidas por robot):

| Ejecutado en | Configuración | Éxito |
|---|---|---|
| dk1 | zero-shot cross-embodiment | 0 % |
| so101 | in-embodiment | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M parámetros y 0,2 GB de pesos, el modelo cabe holgadamente en cualquier GPU consumer con al menos 4 GB.
- GPU recomendadas: RTX A3000 (validada por el autor a ≥10 Hz con 3 cámaras); cualquier GPU con ≥4 GB debería ser suficiente.
- Cabe en GPU consumer: sí, en GTX 1660, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: LeRobot (librería nativa), runner de robot real del repositorio del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: ≥10 Hz con 3 cámaras en RTX A3000 según la model card; no se reportan más cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muacha/robotum-act-so101-peg-insertion | 51,6 M | no aplica | 0 % en dk1 y so101 | Apache 2.0 | Hugging Face |
| ACT original (LeRobot) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | Hugging Face / GitHub |
| Diffusion Policy (referencia) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento nulo: 0 % de éxito tanto en zero-shot cross-embodiment (dk1) como en in-embodiment (so101) sobre 10 escenas de test; no es utilizable en producción.
- Entrenamiento con solo 50 episodios: insuficiente para generalización, incluso dentro de la misma encarnación.
- Sin datos de sesgos: al no procesar lenguaje ni datos personales, no aplican sesgos lingüísticos, pero no se documenta sesgo de dominio (posiciones, iluminación, objetos de simulación).
- Riesgo de sobreajuste a la simulación: la brecha sim-a-real no se ha evaluado en la información disponible.
- Ámbito restringido a peg insertion en SO-101 simulado; no hay evidencia de transferencia a otras tareas ni a robots reales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rendimiento útil desaconseja cualquier despliegue.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso fuera del control robótico es inválido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-so101-peg-insertion
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-so101-peg-insertion
- Código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
