# Haverbex/TRON2-SoleFoot-P150

## Resumen

TRON2-SoleFoot-P150 es un port independiente del checkpoint SF_TRON2A de LimX Dynamics, perteneciente a la familia de políticas de locomoción por refuerzo TRON 2, adaptado para ejecutarse sobre la arquitectura Tenstorrent Blackhole P150 mediante TT-NN. Lo publica el usuario Haverbex bajo licencia Apache 2.0 y resuelve un problema muy concreto: disponer de una implementación verificada numéricamente de una política de control de locomoción que pueda ejecutarse en un acelerador Tenstorrent, no solo en CPU o GPU.

El modelo no es un modelo de lenguaje ni de generación de texto: es un par de redes neuronales (un codificador de historia y una política) que predice 10 valores de acción a partir de 10 observaciones de 42 dimensiones y 3 comandos escalados. Su relevancia es acotada pero técnica: demuestra el flujo de portado de pesos ONNX originales a TT-NN con verificación de errores frente a una referencia de ONNX Runtime, algo útil para quienes trabajan en inferencia de robótica sobre hardware no convencional.

Importante: la model card indica explícitamente que la verificación se ha realizado únicamente en simulación (ttsim), con redes neuronales ejecutadas de extremo a extremo en un Blackhole P150 simulado. No se ha evaluado silicio físico, control en tiempo real, locomoción en bucle cerrado ni seguridad del robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales multicapa con capas afines y activaciones ELU (codificador + política); descripción de grafos en bytes de instrucción (`EEA` y `EEEA`) |
| Parametros totales | No disponible de forma explícita; los ficheros de parámetros FP32 suman 1.326.788 bytes (564.304 del codificador + 762.484 de la política) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; el codificador consume una historia de 10 observaciones de 42 dimensiones (`[10, 42]`) y la política consume 3 + 42 + 3 características |
| Tipos de cuantizacion | FP32 almacenado sin cuantizar; en TT-NN se descompone cada matriz/activación FP32 en valor BF16 más residuo BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de parámetros FP32 propios (`.tbw`), reconstruibles desde los ONNX originales (`encoder.onnx`, `policy.onnx`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El port reproduce el checkpoint SF_TRON2A de LimX Dynamics, que pertenece a un sistema de políticas de locomoción entrenado por refuerzo (reinforcement learning) para un robot bípedo. La arquitectura funcional está descrita por dos grafos: `EEA` para el codificador (dos mapas afines con ELU y un mapa afín final) y `EEEA` para la política. El codificador toma 10 × 42 observaciones aplanadas y produce 3 características; el host concatena la salida del codificador, la observación actual (42) y los comandos escalados (3), y la política devuelve 10 valores. La secuencia de comandos por defecto es 3 + 42 + 3 → 10 valores.

No se ha realizado reentrenamiento ni cuantización de los ficheros: se almacenan los parámetros FP32 originales del checkpoint. La optimización reside en el runner TT-NN, que rellena bordes de tile, reutiliza pesos residentes en dispositivo y descompone cada operación FP32 en valor BF16 y residuo BF16. Al eliminar el término de residuo por residuo, las multiplicaciones matriciales de TT-NN por evaluación de codificador y política bajan de 28 a 21. Todas las operaciones afines y ELU se ejecutan en dispositivo con fallback automático desactivado. La model card aclara que estos conteos no miden latencia ni speedup.

## Capacidades

- Predicción de 10 valores de acción de política de locomoción a partir de una historia de observaciones y comandos escalados.
- Codificación de una ventana de historia de 10 pasos con observaciones de 42 dimensiones.
- Ejecución en CPU con NumPy y en TT-NN sobre el simulador de Blackhole (ttsim); existe una ruta experimental `--backend hardware` para dispositivo Tenstorrent físico.
- Verificación numérica integrada: comando `--verify` para comprobar todos los ejemplos incluidos y comparación frente a ONNX Runtime.
- No soporta tool calling ni function calling, no es un modelo de agentes y no tiene capacidades de generación de texto, visión o audio.
- Capacidades multilingües: no disponibles (no aplica).

## Casos de uso

- Integración en un pipeline de portado a TT-NN: usar `run.py --backend sim --verify` para comprobar que una política de locomoción existente produce salidas numéricamente equivalentes a la referencia ONNX Runtime antes de invertir en despliegue en hardware Tenstorrent.
- Investigación en aceleradores Tenstorrent: ejecutar una política de control real sobre un Blackhole P150 simulado para caracterizar la viabilidad del flujo TT-NN con grafos pequeños y pesos FP32 descompuestos en BF16 más residuo.
- Referencia de control off-line: alimentar el modelo con arrays de observaciones y comandos previamente normalizados y recortados (`sample.json` con `history` de forma `[10, 42]` y `scaled_commands` de forma `[3]`) para generar trayectorias de acción que se analicen estáticamente.
- Validación de contratos de entrada: comprobar en un entorno de laboratorio que un pipeline de preprocesado de sensores produce observaciones del orden y escala correctos, comparando las salidas del port frente a las del checkpoint original de LimX Dynamics.
- Estudio de cuantización BF16+residuo: usar las métricas de verificación numérica publicadas (L2 relativa máxima 0,0039273 en codificador, 0,0025408 en cadena codificador → política; Pearson mínima 0,99998931 y 0,99999754) como base para evaluar si la descomposición en BF16 es suficiente en otras redes pequeñas.
- Formación y prototipado en robótica: servir como ejemplo reproducible de extremo a extremo (de ONNX a ficheros `.tbw` mediante `robot_fixture.py`, con comparación byte a byte) para equipos que quieran replicar el procedimiento con otras políticas de locomoción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla de verificación numérica frente a ONNX Runtime 1.32.0 en CPU con optimizaciones de grafo desactivadas, sobre 64 entradas sintéticas deterministas:

| Ruta | Entradas | L2 relativa máxima | Pearson mínima | Error absoluto máximo |
|---|---:|---:|---:|---:|
| Codificador de historia | 64 | 0,0039273 | 0,99998931 | 0,0097011 |
| Red de política | 64 | 0,0006318 | 0,99999977 | 0,0776825 |
| Codificador → política | 64 | 0,0025408 | 0,99999754 | 0,0955353 |

Los umbrales aplicados fueron L2 relativa ≤ 0,01 y Pearson ≥ 0,999 por vector, con tolerancia absoluta de 0,00001 para referencias cercanas a cero o constantes. Se realizaron además comprobaciones de vector único, entrada repetida y cuatro productos de referencia. La model card advierte que estas cifras miden concordancia numérica sobre entradas sintéticas y no prueban equilibrio, temporización ni generalización.

## Requisitos de hardware

- CPU: ruta `--backend cpu` con Python 3.10+ y NumPy; no requiere ONNX Runtime ni conversión de modelo.
- TT-NN: entorno Linux compatible con PyTorch y TT-NN 0.85.0, más el simulador Blackhole (`libttsim_bh.so` de tenstorrent/ttsim) como dependencia externa; variables `TT_METAL_SIMULATOR`, `TT_METAL_SLOW_DISPATCH_MODE=1` y `TT_METAL_DISABLE_SFPLOADMACRO=1`.
- Hardware: ruta experimental `--backend hardware` para dispositivo Tenstorrent Blackhole P150 físico accesible, sin variables de simulador.
- VRAM estimada: no disponible. Los ficheros de parámetros FP32 ocupan 1.326.788 bytes, pero no se publica el consumo de memoria en dispositivo ni el tamaño del buffer de activaciones.
- GPU recomendadas: no disponible; el port no está orientado a GPU convencionales.
- Consideración de rendimiento: el port reduce las multiplicaciones matriciales de TT-NN de 28 a 21 por evaluación, pero la model card indica explícitamente que esos conteos no miden latencia ni speedup. No se publican cifras de latencia ni throughput.
- Despliegue: scripts propios (`verify_bundle.py`, `run.py`) con modos cpu, sim y hardware. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRON2-SoleFoot-P150 (este port) | 1.326.788 bytes de parámetros FP32 | Historia 10 × 42 + comandos 3 | Solo verificación numérica en simulador; sin benchmarks de control ni latencia | Apache 2.0 | Hugging Face, repo de Haverbex |
| TRON2 SF_TRON2A (LimX Dynamics, original) | Mismos pesos que el port | Mismo contrato de entrada | Entrenado para locomoción en el robot TRON 2; resultados de control no disponibles en la información proporcionada | No disponible en la información proporcionada | Hugging Face, `limxdynamics/tron2-rl-locomotion-policies`, revisión `c902f48b5fa0` |
| Otras políticas de locomoción de LimX Dynamics en la misma familia | No disponible | No disponible | No disponible | No disponible | Mismo repositorio que el checkpoint base |

La comparativa con alternativas de terceros no está disponible en la información proporcionada. La única diferencia documentada con el original es la ejecución sobre TT-NN y la verificación numérica asociada, no una mejora de rendimiento o de calidad de política.

## Limitaciones y advertencias

- Verificación solo en simulación: ambas redes se ejecutaron en TT-NN sobre un Blackhole P150 simulado; no hay evaluación en silicio físico, ni de control en tiempo real, ni de locomoción en bucle cerrado, ni de seguridad del robot.
- El repositorio no contiene interfaz de hardware y no envía comandos. Una inferencia correcta no implica que la política sea segura para control.
- No reconstruye sensores, no escala datos de joystick, no aplica recorte de acciones ni control de motores; esas tareas quedan fuera del port y las convenciones de características las definen los parámetros originales.
- Los datos de entrada deben estar normalizados y recortados aguas arriba; un preprocesado incorrecto produce salidas sin validez física.
- Sesgos: no disponibles. Al ser un modelo de control entrenado por refuerzo, su comportamiento fuera de la distribución de observaciones y comandos vista en entrenamiento es una fuente potencial de fallos no caracterizada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo análogo es la extrapolación no verificada ante entradas fuera de distribución.
- Limitaciones de contexto: la ventana está fija en 10 observaciones de 42 dimensiones; no hay mecanismo documentado para ampliarla.
- Idiomas: no disponible; la model card no declara idiomas y la tarea no está relacionada con el lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint base de LimX Dynamics puede tener condiciones propias no detalladas en la información disponible; conviene revisar la licencia del repositorio upstream antes de producción.
- Las cifras de verificación numérica se obtuvieron sobre 64 entradas sintéticas deterministas y no constituyen una garantía de generalización.
- La ruta `--backend hardware` es experimental y requiere un dispositivo Tenstorrent accesible.
- El repo tiene tamaño 0,0 GB según Hugging Face y cero descargas, lo que sugiere una publicación muy reciente y poco contrastada por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Haverbex/TRON2-SoleFoot-P150
- Checkpoint base de LimX Dynamics: https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies/tree/c902f48b5fa0162df910ff5eb371d88918b004f8/SF_TRON2A
- Commit de pesos originales: https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies/commit/3f0f581fcba60914b6e1da529de9070310e5e11b
- Código del controlador de referencia (SolefootController): https://github.com/limxdynamics/tron2_rl_deploy_python/blob/e3b3c2ffee734f7242c260d5896131b1904ca16c/controllers/SolefootController.py#L399
- Simulador Blackhole de Tenstorrent: https://github.com/tenstorrent/ttsim
- Ficheros incluidos en el repo (referenciados en la model card): `source.json`, `reference.json`, `verification/simulation.json`, `manifest.json`, `provenance.json`, `robot_fixture.py`, `verify_bundle.py`, `run.py` y `assets/tenstorrent-boot-light-60fps.webp`
