# Haverbex/TRON1-PointFoot-P150

## Resumen

TRON1-PointFoot-P150 es un port de политик de locomoción por refuerzo (RL) para el robot bípedo TRON 1 de LimX Dynamics, adaptado por el usuario Haverbex para ejecutarse sobre el acelerador Tenstorrent Blackhole P150 mediante TT-NN. El modelo original procede del checkpoint PF_TRON1A (entorno Isaac Gym) publicado por LimX Dynamics dentro de su familia de políticas de locomoción entrenadas con reinforcement learning.

Incluye dos redes neuronales independientes: un codificador de historial que comprime 10 observaciones de 30 dimensiones en 3 características, y una política que combina esas 3 características, la observación actual (30 dimensiones) y 3 comandos escalados para producir 6 valores de acción. No es un modelo de lenguaje: no maneja texto, visión ni razonamiento simbólico, sino control motor de bajo nivel.

Su relevancia es de nicho pero técnicamente interesante: demuestra la ejecución de grafos de RL pequeños sobre la pila TT-NN en el simulador de Blackhole P150, con verificación numérica frente a ONNX Runtime. La model card advierte explícitamente de que es una verificación en simulador, sin validación en silicio físico ni control en lazo cerrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes totalmente conectadas (MLP) con activación ELU: codificador EEA (10×30 → 3) y política EEEA (3+30+3 → 6) |
| Parámetros totales | No disponible en número de parámetros; ficheros de parámetros FP32 de 441.424 bytes (encoder) y 735.844 bytes (policy), 1.177.268 bytes en total |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de historial de 10 pasos × 30 observaciones |
| Tipos de cuantización | No disponible (parámetros FP32 originales; en TT-NN se descomponen matrices y activaciones en BF16 más residuo BF16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Parámetros FP32 propios (.tbw) y ficheros originales ONNX; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo reproduce las dos redes del checkpoint PF_TRON1A/isaacgym de LimX Dynamics. Cada instrucción «E» corresponde a una transformación afín seguida de ELU, y «A» es la transformación afín final. El codificador procesa una secuencia aplanada de 10×30 observaciones y devuelve 3 características; la política recibe la concatenación de esas características, la observación más reciente (30 dimensiones) y 3 comandos escalados, y emite 6 valores. El host concatena los tensores en el orden del controlador PointfootController original.

El entrenamiento original se realizó con aprendizaje por refuerzo en Isaac Gym por parte de LimX Dynamics; los detalles concretos de algoritmo (PPO u otros), número de pasos, recompensas y currículo no están documentados en la información disponible. Haverbex no reentrenó ni cuantizó los pesos: los almacena en FP32 tal como estaban.

La innovación del port está en la optimización TT-NN: padding de bordes de tile, reutilización de pesos residentes en dispositivo y descomposición FP32/BF16 con eliminación del término residual, lo que reduce las multiplicaciones de matrices en TT-NN por evaluación de 28 a 21. Todas las operaciones afines y ELU se ejecutan en el dispositivo, con fallback automático desactivado.

## Capacidades

- Predicción de acciones de locomoción: emite 6 valores de salida que corresponden a la política de control del robot TRON 1 con configuración point-foot.
- Codificación de historial: comprime 10 observaciones consecutivas de 30 dimensiones en un vector de 3 características.
- Consumo de comandos escalados: integra 3 features de comando ya normalizadas y recortadas por el host.
- Ejecución en tres backends: CPU con NumPy (referencia), simulador TT-NN (Blackhole P150 vía ttsim) y un camino experimental `--backend hardware`.
- Verificación numérica integrada: scripts `verify_bundle.py` y `--verify` comprueban todas las muestras empaquetadas.
- Inferencia determinista: la implementación optimizada produjo bytes de salida idénticos en dos ejecuciones sobre ttsim.
- No soporta tool calling, generación de texto, visión, audio ni razonamiento multimodal.
- No incluye interfaz de hardware ni envío de comandos al robot.

## Casos de uso

- Validación de portabilidad de políticas RL a TT-NN: permite comprobar que una política entrenada en Isaac Gym se reproduce con un error relativo L2 máximo de 0,0024 frente a ONNX Runtime antes de invertir en despliegue real.
- Banco de pruebas de operadores TT-NN: al ser dos grafos pequeños y deterministas, sirve para medir el comportamiento del compilador TT-NN (padding de tiles, BF16 con residual) con operandos conocidos.
- Integración en simuladores de control: el runner CPU puede conectarse a un simulador de robot externo que alimente arrays de historial [10, 30] y comandos [3], sustituyendo temporalmente al controlador oficial para pruebas de replicación.
- Investigación sobre cuantización mixta FP32/BF16: la estrategia de descomponer pesos FP32 en BF16 más residuo BF16 es reutilizable para otras políticas de tamaño reducido que se ejecuten en silicio de Tenstorrent.
- Formación y divulgación: un ejemplo completo de extremo a extremo (ONNX original → parámetros TB → ejecución en simulador) con verificación numérica reproducible y un script de reconstrucción desde los ONNX de origen.
- Pruebas de regresión en CI: el script de verificación sobre 64 entradas sintéticas deterministas detecta degradaciones en el operador o en la cadena de compilación sin necesitar GPU ni robot.
- Evaluación previa a control real: actúa como puerta numérica antes de conectar cualquier política portada a un lazo cerrado, ya que el repositorio no implementa seguridad de robot.

## Benchmarks y rendimiento

La model card publica únicamente errores de verificación numérica frente a ONNX Runtime 1.32.0 en CPU (optimizaciones desactivadas) sobre 64 entradas sintéticas deterministas:

| Ruta | Entradas | L2 relativo máximo | Pearson mínimo | Error absoluto máximo |
|---|---:|---:|---:|---:|
| Codificador de historial | 64 | 0,0063170 | 0,99997677 | 0,0013188 |
| Red de política | 64 | 0,0020033 | 0,99999736 | 0,0572987 |
| Codificador → política | 64 | 0,0024319 | 0,99999769 | 0,0556669 |

Umbrales: L2 relativo ≤ 0,01 y Pearson ≥ 0,999 por vector; referencias casi nulas o constantes con tolerancia absoluta de 0,00001. No se han publicado resultados de benchmarks de rendimiento de locomoción (recompensa, velocidad, estabilidad) en la información disponible.

## Requisitos de hardware

- CPU: ruta `--backend cpu` con Python 3.10+ y NumPy; no requiere ONNX Runtime ni conversión adicional.
- Simulador Tenstorrent: entorno Linux con PyTorch y TT-NN 0.85.0, más libttsim_bh.so del repositorio ttsim como dependencia externa, con `TT_METAL_SIMULATOR` apuntando a ella.
- Silicio Tenstorrent: el camino `--backend hardware` requiere un dispositivo accesible y desactivar previamente las variables del simulador.
- Variables de entorno recomendadas en simulación: `TT_METAL_SLOW_DISPATCH_MODE=1` y `TT_METAL_DISABLE_SFPLOADMACRO=1`.
- Huella de memoria del modelo: 1.177.268 bytes de ficheros de parámetros más el runtime; es despreciable en cualquier GPU o acelerador.
- VRAM estimada: no disponible; el modelo cabe en cualquier dispositivo moderno por su tamaño, pero la información no cuantifica el uso de memoria del runtime TT-NN.
- Latencia y throughput: no disponibles; la model card indica que los recuentos de multiplicaciones de matrices (28 → 21 por evaluación) no miden latencia ni speedup.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada / salida | Ejecución | Licencia |
|---|---|---|---|---|---|
| TRON1-PointFoot-P150 (este) | Port TT-NN de política RL TRON 1 | Ficheros FP32 de 1,18 MB | [10, 30] + comandos [3] → 6 valores | CPU, ttsim (Blackhole P150), hardware Tenstorrent | Apache 2.0 |
| limxdynamics/tron1-rl-locomotion-policies (PF_TRON1A) | Fuente original de la política | No disponible en detalle | Mismo contrato de entrada/salida | Controlador Python de LimX Dynamics | No indicada en la información disponible |
| Otras políticas RL de locomoción bípeda de Isaac Gym | Modelo base | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento de locomoción entre estas opciones, solo del error numérico del port frente a la referencia ONNX.

## Limitaciones y advertencias

- La model card declara explícitamente que la verificación es solo en simulador: no se ha evaluado silicio físico, control en tiempo real, locomoción en lazo cerrado ni seguridad del robot.
- El repositorio no contiene interfaz de hardware ni envía comandos al robot; tampoco reconstruye sensores, escala datos de joystick, recorta acciones ni aplica control motor.
- La ruta `--backend hardware` es experimental y no está validada; un inferencia correcta no implica que la política sea segura para control.
- Las features de entrada deben llegar ya normalizadas y recortadas aguas arriba; las convenciones exactas dependen de los parámetros originales de LimX Dynamics.
- Las pruebas numéricas usan entradas sintéticas deterministas y no evalúan equilibrio, temporización ni generalización.
- La información no documenta sesgos ni comportamiento fuera de la distribución de entrenamiento del robot TRON 1.
- Al ser un port fijo, no admite cambios de ventana de historial ni de dimensión de observación sin rediseño.
- Licencia Apache 2.0: permite uso comercial, pero no existe validación de seguridad para despliegue real del robot con este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Haverbex/TRON1-PointFoot-P150
- Modelo base: https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies
- Commit de pesos originales: https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies/commit/812757e07e7a1a4f45cf7
- Checkpoint PF_TRON1A/isaacgym (revisión fijada): https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies/tree/263a6da1fb7242f3b0c500bd797308315fb36424/PF_TRON1A/policy/isaacgym
- Controlador Python de referencia: https://github.com/limxdynamics/tron1-rl-deploy-python/blob/f15f78343a6ac0e908720a26b3dc4d8a5efc6843/controllers/PointfootController.py
- Simulador Tenstorrent: https://github.com/tenstorrent/ttsim
