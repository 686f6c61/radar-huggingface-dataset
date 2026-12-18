# Giordana/ecopercept

## Resumen

EcoPercept es un repositorio de políticas de control robótico y benchmarks de eficiencia energética desarrollado por el usuario Giordana (código fuente en el repositorio de GitHub de bettybeay-JC). No es un modelo de lenguaje: se trata de un conjunto de pequeñas redes neuronales (MLP, CNN y LSTM) entrenadas mediante clonación de comportamiento (behavior cloning) en simulación PyBullet para tareas de manipulación robótica, concretamente alcance (reaching) con un brazo KUKA iiwa de 7 grados de libertad y pick-and-place.

Su relevancia radica en la propuesta de una métrica específica, J/STR (julios por tarea exitosa), para medir el coste energético de la inferencia en hardware restringido. El resultado principal es que ONNX Runtime en float32 reduce el consumo energético por tarea exitosa entre un 44 y un 49 % frente a cinemática inversa programada y entre un 49 y un 50 % frente a PyTorch, manteniendo un 100 % de tasa de éxito en la tarea de reaching. Las redes son muy pequeñas (menos de 10 000 parámetros), lo que condiciona las conclusiones sobre cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (política principal), CNN (visión 64×64 RGB) y LSTM (pick-and-place) |
| Parametros totales | Menos de 10 000 (redes pequeñas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Float32 y int8 dinámico (exportación ONNX) |
| Idiomas soportados | No disponible (modelo de robótica; la model card declara `en` como idioma de documentación) |
| Licencia | MIT |
| Formato de pesos | ONNX (float32 e int8) y pesos PyTorch |

## Arquitectura y entrenamiento

El repositorio agrupa tres políticas entrenadas por clonación de comportamiento en el simulador PyBullet: una MLP para una tarea de alcance con un brazo KUKA iiwa de 7 DoF, una CNN que recibe imágenes RGB de 64×64 píxeles y una LSTM para una tarea de pick-and-place. Las políticas se exportan a ONNX en precisión float32 y con cuantización dinámica int8 para comparar runtimes (ONNX Runtime frente a PyTorch) y perfiles de hardware (laptop y Jetson).

No se detallan en la información disponible el número de tokens, la composición del dataset de demostraciones ni si se emplearon técnicas de refuerzo o ajuste fino posteriores al behavior cloning. La evaluación se realiza sobre 20 episodios por configuración, considerando éxito cuando el efector final queda a menos de 5 cm del objetivo, y midiendo la energía consumida solo en episodios exitosos (J/STR). La potencia se estima a partir de perfiles TDP, no con un medidor externo.

## Capacidades

- Control robótico de alcance (reaching) con brazo de 7 DoF en simulación PyBullet.
- Política basada en visión con entrada RGB de 64×64 píxeles (CNN).
- Política secuencial para pick-and-place (LSTM), aunque con resultados negativos reportados.
- Exportación a ONNX en float32 e int8 dinámico para despliegue en edge.
- Benchmark de eficiencia energética mediante la métrica J/STR.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso

- Benchmarking de runtimes de inferencia: comparar ONNX Runtime frente a PyTorch en redes pequeñas midiendo J/STR en perfiles de laptop y Jetson, tal como hace el propio repositorio.
- Reproducción de experimentos de eficiencia energética: ejecutar los scripts `run_baseline.py`, `train_mlp.py` y `eval_onnx.py` para validar los resultados de 0,084 J/STR en Jetson y 0,215 J/STR en laptop con ONNX float32.
- Estudio de clonación de comportamiento en tareas continuas: la tarea de reaching alcanza un 100 % de éxito, lo que la convierte en un caso de referencia para analizar el comportamiento de MLP pequeñas en control continuo.
- Análisis de límites del behavior cloning en tareas discontinuas: el fallo documentado en pick-and-place (5 % con MLP, 0 % con LSTM) sirve como caso de estudio de discontinuidades de fase.
- Evaluación de cuantización en redes muy pequeñas: el resultado negativo con int8 dinámico (no mejora la eficiencia en redes de menos de 10 000 parámetros) es útil para decidir estrategias de cuantización en edge AI.
- Prototipado de políticas de percepción visual de bajo coste: la CNN de 64×64 permite estudiar el compromiso entre éxito (60 %) y coste energético (55 veces el de la MLP basada en estado).

## Benchmarks y rendimiento

| Política | Perfil | J/STR (J) | Éxito |
|---|---|---|---|
| onnx_f32 | jetson | 0,084 | 100 % |
| pytorch_f32 | jetson | 0,147 | 100 % |
| scripted | jetson | 0,163 | 100 % |
| onnx_f32 | laptop | 0,215 | 100 % |
| pytorch_f32 | laptop | 0,428 | 100 % |

Resultados negativos reportados por el autor: behavior cloning falla en pick-and-place (5 % con MLP, 0 % con LSTM) por discontinuidad de fase; la CNN de visión 64×64 logra un 60 % de éxito con un coste energético 55 veces superior al de la MLP basada en estado. Todas las cifras son medias de 20 episodios por configuración.

## Requisitos de hardware

- VRAM estimada: no disponible; las redes tienen menos de 10 000 parámetros, por lo que la huella de memoria es mínima y cabe en cualquier GPU o CPU.
- GPU recomendadas: no se especifican modelos concretos; los perfiles evaluados son Jetson (edge) y laptop.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido de las redes.
- Opciones de despliegue: ONNX Runtime (float32 e int8) y PyTorch; el repositorio incluye scripts de evaluación para ambos.
- Latencia y throughput: no disponibles; la métrica reportada es energética (J/STR), no temporal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoPercept (onnx_f32) | <10 000 | No aplica | 100 % éxito en reaching; 0,084 J/STR en Jetson | MIT | Hugging Face y GitHub |
| PyTorch float32 (misma política) | <10 000 | No aplica | 100 % éxito; 0,147 J/STR en Jetson | MIT | Incluido en el repositorio |
| Cinemática inversa programada | No aplica | No aplica | 100 % éxito; 0,163 J/STR en Jetson | No aplica | Baseline del proyecto |

No se dispone de comparativas con otros modelos de robótica o políticas de control de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación (PyBullet); no hay validación en hardware real.
- La potencia se estima a partir de perfiles TDP, no medida con un medidor externo.
- Redes muy pequeñas (menos de 10 000 parámetros); los hallazgos sobre int8 pueden no generalizarse a modelos mayores.
- Una sola familia de tareas evaluada (reaching, pick-and-place y visión); no se cubren navegación ni manipulación diestra.
- Behavior cloning falla en pick-and-place por discontinuidad de fase (5 % con MLP, 0 % con LSTM).
- El éxito de la política de visión es del 60 % con un coste energético 55 veces mayor que la MLP basada en estado.
- Uso fuera de alcance según el autor: control en tiempo real de robots físicos sin validación de seguridad, aplicaciones críticas (médicas, automoción) y manipulación de alta precisión (el simulador usa una pinza simplificada).
- Licencia MIT: permite uso comercial, pero el autor advierte explícitamente contra aplicaciones de seguridad crítica.

## Enlaces

- Hugging Face: https://huggingface.co/Giordana/ecopercept
- GitHub (código fuente, informe y figuras): https://github.com/bettybeay-JC/ecopercept
