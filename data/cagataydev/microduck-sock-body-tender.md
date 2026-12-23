# cagataydev/microduck-sock-body-tender

## Resumen

`cagataydev/microduck-sock-body-tender` (nombre corto: Tender) es una política de control robótico entrenada para una tarea concreta: recoger un calcetín simulado con el cuerpo completo de un robot MicroDuck. No es un modelo de lenguaje ni un modelo fundacional generativo, sino una red neuronal de control (policy) que mapea 65 observaciones a 50 Hz en 15 consignas articulares en radianes. Lo publica el usuario `cagataydev` en Hugging Face dentro del ecosistema de políticas MicroDuck de Pollen Robotics.

El modelo está pensado exclusivamente para simulación en MuJoCo: la model card advierte de forma explícita que no debe ejecutarse en un MicroDuck físico. Coordina las dos patas, el cuello, la cabeza y la mandíbula para alcanzar y levantar una tira articulada de 60 mm situada en un carril impreso, ajustando las consignas de mandíbula y cuello durante el contacto y la elevación. Asume un objetivo centrado y no incorpora cámara ni localización de calcetines sueltos.

Su relevancia es limitada y muy de nicho: sirve como ejemplo reproducible de una política de manipulación de cuerpo completo exportada a ONNX para un robot de bajo coste, y como caso de estudio de evaluación rigurosa de agarres en simulación (con comprobaciones de contacto, holgura, colisiones y retorno estable). Los resultados publicados son pobres: 0/9 agarres verificados en la geometría CAD detallada y en el dashboard, y 4/9 con almohadillas divididas, con 0/9 ciclos completos en las tres configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no se especifica la topología interna; adapta las redes Pollen Robotics Ground Pick y VelStand) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | no disponible en los metadatos del repo; la geometría adaptada de Pollen Robotics es CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |
| Entrada | 65 valores a 50 Hz: lecturas IMU, ángulos articulares, velocidades y acciones previas |
| Salida | 15 offsets respecto a la pose home, en radianes |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensión de las capas ocultas ni función de activación). Sí indica que el controlador adapta las redes Pollen Robotics Ground Pick y VelStand, y que se exporta a ONNX para inferencia offline con NumPy y ONNX Runtime. El modelo procesa 65 entradas a 50 Hz y produce 15 offsets articulares en radianes respecto a la pose home; ambos tensores de estado se inicializan a cero.

No se han publicado datos sobre el número de tokens o episodios de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO (no aplicables a una política de control). Tampoco se documenta el algoritmo de aprendizaje por refuerzo ni el proceso de ajuste. La model card menciona que el simulador parte de un controlador de pie estable y que un arranque en frío con acciones previas a cero suprime el alcance, lo que sugiere dependencia del estado inicial del controlador.

## Capacidades

- Control de cuerpo completo de 15 articulaciones: dos patas, cuello, cabeza y mandíbula coordinados.
- Ajuste de consignas de mandíbula y cuello durante el contacto y la elevación.
- Manipulación de una tira articulada de 60 mm en un carril impreso, con objetivo centrado.
- Ejecución en bucle cerrado a 50 Hz dentro de simulación MuJoCo.
- Exportación a ONNX para verificación offline de 270 fotogramas de acción.
- Sin capacidades de visión, cámara ni localización de objetos sueltos.
- Sin capacidades de lenguaje, razonamiento, código ni matemáticas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Investigación en manipulación de cuerpo completo en simulación**: usar Tender como política de referencia para estudiar cómo un robot de bajo coste coordina patas, cuello y mandíbula al recoger un objeto. Es adecuado porque el kit incluye `verify.py` y `replay.json` para reproducir los 270 fotogramas de acción frente a observaciones guardadas.
- **Evaluación de protocolos de agarre**: la model card define criterios verificables (holgura de 30 mm durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras de carga y revisión de colisiones en 67 mallas). Sirve para probar y calibrar pipelines de evaluación de agarres antes de trasladarlos a robots reales.
- **Pruebas de regresión de políticas ONNX**: el kit permite comprobar que una exportación ONNX reproduce exactamente las acciones de la simulación, útil en pipelines de CI para detectar cambios accidentales en el modelo o en el entorno.
- **Benchmark de geometrías de contacto**: los resultados comparan tres geometrías (CAD detallado, almohadillas divididas y dashboard), lo que permite usar el modelo para medir cómo afecta la geometría de contacto al éxito de agarre (0/9, 4/9 y 0/9 agarres verificados).
- **Docencia y demostración en un Space de Hugging Face**: el Space `cagataydev-microduck-sock-challenge.hf.space` permite cambiar la pose y la semilla y lanzar una simulación en bucle cerrado, lo que resulta útil para explicar políticas de control en robótica.
- **Base para adaptar políticas de Pollen Robotics**: al derivar de Ground Pick y VelStand, el modelo sirve como punto de partida para experimentar con variantes de la tarea de recogida de calcetines en el ecosistema MicroDuck.

## Benchmarks y rendimiento

Resultados publicados en la model card (nueve arranques por mandíbula: una pose fija a 65 mm con semilla 1015108 y ocho colocaciones aleatorias cerca del centro con semillas 5520000–5520007; todos con los pesos exportados):

| Geometria de contacto | Agarre verificado | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Almohadillas divididas | 4/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un agarre verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras de carga y una revisión de colisiones y liner en 67 mallas. El ciclo completo comprueba además la liberación, los contactos, la postura y el traspaso en pie de dos segundos. La model card indica que el clip tocó el cuerpo durante el alcance ilustrado y que la elevación medida falló la comprobación de contacto. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- Al ser una política de control de red pequeña exportada a ONNX, la inferencia es muy ligera; no se publica el número de parámetros ni una estimación de VRAM.
- No se especifican GPU recomendadas; la verificación offline (`python verify.py`) solo requiere NumPy y ONNX Runtime, por lo que puede ejecutarse en CPU.
- No se indica si cabe en GPU de consumo; por el tipo de modelo (política de control a 50 Hz) es previsible que sí, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue documentadas: ONNX Runtime para inferencia offline y el Space de Hugging Face para simulación en bucle cerrado con MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- No se publican latencias ni throughput estimados; el único dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-sock-body-tender | Política de control robótico (ONNX) | no disponible | no aplica | 0/9 a 4/9 agarres verificados; 0/9 ciclos completos | no disponible (geometría base CC BY-NC-SA 4.0) | Hugging Face |
| Pollen Robotics Ground Pick | Política de control robótico | no disponible | no aplica | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |
| Pollen Robotics VelStand | Política de control robótico | no disponible | no aplica | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |

Tender adapta las dos políticas de Pollen Robotics citadas; no se dispone de datos comparativos de parámetros, contexto ni rendimiento de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Solo simulación**: la model card advierte explícitamente de que no debe ejecutarse en un MicroDuck físico. La verificación con entradas grabadas no prueba la física ni certifica un agarre real.
- **Rendimiento bajo**: 0/9 agarres verificados en CAD detallado y dashboard, 4/9 con almohadillas divididas y 0/9 ciclos completos en las tres geometrías. El clip tocó el cuerpo durante el alcance ilustrado y la elevación falló la comprobación de contacto.
- **Sin percepción**: no tiene cámara ni localización de calcetines sueltos; asume un objetivo centrado.
- **Dependencia del estado inicial**: un arranque en frío con acciones previas a cero suprime el alcance; el simulador debe partir de un controlador de pie estable.
- **Licencia**: no disponible en los metadatos del repo; la geometría adaptada de Pollen Robotics está bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esa parte.
- **Sesgos y alucinación**: no aplican en el sentido habitual de un modelo de lenguaje, pero sí existe el riesgo de que la política generalice mal fuera de las condiciones de prueba (objetivo centrado, geometrías evaluadas).
- **Datos incompletos**: no se publican parámetros, arquitectura interna, datos de entrenamiento ni latencias, lo que dificulta evaluar su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-tender
- Space de simulación: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=tender
- Kit de simulación (descarga): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/tender.zip?download=true
- Resultados (`results.json`): https://huggingface.co/cagataydev/microduck-sock-body-tender/resolve/main/results.json
- Manifiesto (`manifest.json`): https://huggingface.co/cagataydev/microduck-sock-body-tender/resolve/main/manifest.json
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría MicroDuck RL (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
