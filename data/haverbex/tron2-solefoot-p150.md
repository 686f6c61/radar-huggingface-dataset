# Haverbex/TRON2-SoleFoot-P150

## Resumen

TRON2-SoleFoot-P150 es un port de inferencia del checkpoint SF_TRON2A de LimX Dynamics, perteneciente a la familia de politicas de locomocion por aprendizaje por refuerzo TRON 2, adaptado para ejecutarse en el acelerador Tenstorrent Blackhole P150B. El modelo predice 10 valores de politica a partir de un historial de observaciones y comandos escalados, repartidos en dos redes (un encoder de historial y la politica propiamente dicha). Lo publica el usuario Haverbex bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un sistema de control cerrado. Es un paquete de verificacion numerica de inferencia offline, que compara la salida del hardware Tenstorrent con una referencia de ONNX Runtime en CPU y con el simulador ttsim. El repositorio no incluye interfaz de robot, no envia comandos a motores y no ha validado estabilidad, temporizacion ni comportamiento de seguridad.

El modelo se apoya en el checkpoint base limxdynamics/tron2-rl-locomotion-policies y conserva los parametros FP32 originales, sin reentrenamiento ni cuantizacion. Los pesos se presentan como ficheros propios con instrucciones de grafos y no como formato estandar (safetensors, GGUF u ONNX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP por capas afines con activacion ELU; dos grafos (encoder de historial y politica), descritos por siete bytes de instrucciones |
| Parametros totales | 1.326.788 bytes de ficheros de parametros externos (564.304 bytes en el encoder y 762.484 bytes en la politica); numero de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 10 observaciones de 42 dimensiones en el historial del encoder |
| Tipos de cuantizacion | No cuantizado: se almacenan los parametros FP32 originales; en Tenstorrent se descompone cada matriz FP32 en un valor BF16 y un residual BF16 |
| Idiomas soportados | No disponible (modelo de robotica; no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de parametros FP32 propios del paquete, sin formato estandar publicado (no safetensors ni GGUF); reconstruccion opcional desde los ONNX originales |

## Arquitectura y entrenamiento

Cada red es un perceptron multicapa descrito por una cadena de instrucciones: cada letra `E` corresponde a una transformada afina seguida de ELU y `A` a la transformada afina final. El encoder procesa una entrada aplanada de 10 x 42 observaciones y devuelve 3 caracteristicas (programa `EEA`). La politica recibe las 3 caracteristicas del encoder, la observacion actual de 42 valores y 3 comandos escalados (3 + 42 + 3) y devuelve 10 valores de politica (programa `EEEA`). Los siete bytes de instrucciones describen ambos grafos.

El port no reentrena el modelo: reproduce los parametros FP32 del checkpoint SF_TRON2A de LimX Dynamics y construye un runner para TT-NN. Para ejecutarlo en tenstorrent, el runner rellena los bordes de tiles y reutiliza los pesos residentes en dispositivo dentro de cada grafo preparado, ademas de descomponer matrices y activaciones FP32 en BF16 mas residual BF16. Al descartar el termino residual por residual, las multiplicaciones de matrices en TT-NN por evaluacion de encoder y de politica bajan de 28 a 21. El host prepara los arrays y lee una sola vez la salida de cada red; todas las operaciones afines y ELU se ejecutan en dispositivo con el fallback automatico desactivado. No constan datos sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO en esta informacion.

## Capacidades

- Inferencia offline de redes neuronales para un controlador de locomocion por refuerzo, con entrada de arrays preprocesados.
- Prediccion de 10 valores de politica a partir de 10 observaciones de 42 dimensiones y 3 comandos escalados.
- Extraccion de 3 caracteristicas mediante el encoder de historial de observaciones.
- Ejecucion en tres backends: CPU con Python 3.10+ y NumPy, hardware fisico Tenstorrent Blackhole P150B mediante TT-NN y simulador ttsim (libttsim_bh.so).
- Verificacion numerica reproductible frente a una referencia de ONNX Runtime 1.32.0 en CPU con optimizaciones de grafo desactivadas.
- Concatenacion en host de la salida del encoder, la observacion actual y los comandos escalados en el orden del controlador upstream.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Validacion de portes a hardware Tenstorrent: el paquete permite comprobar que un grafo de politica exportado a TT-NN reproduce la salida de la referencia en CPU con umbrales definidos (L2 relativa <= 0.01 y Pearson >= 0.999).
- Integracion en pipelines de CI para grafos TT-NN: los comandos `verify` de CPU, hardware y simulador comprueban los 64 ejemplos incluidos y comparan digests de salida, lo que permite detectar regresiones numericas en cada cambio.
- Experimentacion con el simulador Blackhole: el backend `sim` con TT-NN 0.85.0 permite probar el grafo sin disponer de una tarjeta P150B fisica.
- Investigacion sobre precision numerica BF16 con residual: el repositorio documenta el impacto de eliminar el termino residual por residual (de 28 a 21 multiplicaciones de matrices), util para estudios de cuantizacion de grafos de control.
- Base para evaluaciones de control en contexto offline: los arrays normalizados y recortados upstream pueden generarse desde registros de sensores para analizar la respuesta de la politica sin cerrar el lazo.
- Reproducibilidad de resultados: los digests de origen, la referencia CPU, los resultados de hardware y los del simulador estan publicados como JSON, lo que facilita auditorias independientes del porte.
- Referencia para desarrollos derivados: al conservar los parametros FP32 y enlazar el controlador upstream SolefootController.py, sirve de punto de partida para quien quiera portar el checkpoint a otras plataformas.

## Benchmarks y rendimiento

Los datos publicados corresponden a verificacion numerica, no a benchmarks de tareas. Se miden sobre 64 entradas sinteticas deterministas por ruta en una P150B fisica, con ONNX Runtime 1.32.0 en CPU como referencia:

| Ruta | Entradas | L2 relativa maxima | Pearson minima | Error absoluto maximo |
|---|---:|---:|---:|---:|
| Encoder de historial | 64 | 0.0039273 | 0.99998931 | 0.0097011 |
| Red de politica | 64 | 0.0006318 | 0.99999977 | 0.0776825 |
| Encoder -> politica | 64 | 0.0025408 | 0.99999754 | 0.0955353 |

Los umbrales aplicados fueron L2 relativa <= 0.01 y Pearson >= 0.999 por vector; para referencias cercanas a cero o constantes se uso una tolerancia absoluta de 0.00001. Los digests de salida del simulador y del hardware coinciden para cada ruta. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- CPU: Python 3.10+ y NumPy; no requiere ONNX Runtime ni conversion de modelo para la ruta CPU.
- Hardware Tenstorrent: dispositivo Blackhole P150B accesible; el runner desactiva el fallback automatico y exige ejecutarse en el entorno TT-Metal gestionado.
- Entorno de hardware verificado: Python 3.10.19, NumPy 1.26.4, PyTorch 2.11.0+cpu y TT-NN 0.81.1 sobre Linux.
- Simulacion: TT-NN 0.85.0 con `TT_METAL_SIMULATOR` apuntando a la ruta absoluta de `libttsim_bh.so`, con `TT_METAL_SLOW_DISPATCH_MODE=1` y `TT_METAL_DISABLE_SFPLOADMACRO=1`.
- Huella de parametros: 1.326.788 bytes en ficheros FP32, mas el tiempo de ejecucion; el tamano del repositorio indicado es 0.0 GB.
- VRAM estimada para GPU convencional: no disponible; el paquete no documenta ruta CUDA ni modelos de cuantizacion.
- GPU recomendadas: no disponible; el objetivo declarado es el acelerador Tenstorrent Blackhole P150B.
- Opciones de despliegue: runner propio (`run.py`) con backends `cpu`, `hardware` y `sim`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica expresamente que los recuentos de multiplicaciones no miden latencia ni speedup.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Verificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TRON2-SoleFoot-P150 (este) | Port TT-NN de politica de locomocion | 1.326.788 bytes en FP32 | Historial de 10 x 42 + comandos de 3 | 64 entradas por ruta en P150B, simulador y CPU | Apache 2.0 | Hugging Face |
| limxdynamics/tron2-rl-locomotion-policies | Checkpoints RL de locomocion (base) | No disponible | No disponible | No disponible en esta informacion | No disponible | Hugging Face |
| Otros portes de politicas RL a aceleradores | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la unica referencia documentada es el propio checkpoint base, del que este paquete hereda los pesos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones, y no tiene capacidades multilingues.
- No incluye interfaz de robot, controlador, bucle en tiempo real ni comportamiento de seguridad; no envia comandos a motores.
- Las verificaciones solo miden acuerdo numerico sobre entradas sinteticas; no prueban equilibrio, temporizacion ni generalizacion.
- Los resultados no establecen que la politica de control sea segura para desplegar en un robot real.
- La entrada debe estar normalizada y recortada upstream; el paquete no reconstruye sensores, no escala datos de joystick, no recorta acciones ni aplica control de motores.
- Solo se admiten arrays preprocesados offline; el uso con datos en bruto produce salidas sin validez.
- La ruta de hardware es especifica de Tenstorrent Blackhole P150B y TT-NN; no se documenta portabilidad a GPU de consumo.
- Requiere un entorno gestionado concreto (TT-Metal, TT-NN 0.81.1 para hardware y 0.85.0 para simulador) y variables de entorno especificas.
- No consta informacion sobre sesgos, ya que no hay datos de entrenamiento ni evaluacion de sesgos en el paquete.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de divergencia numerica si se modifica el grafo o se reduce precision; los errores medidos alcanzan 0.0955 en error absoluto en la ruta encoder -> politica.
- Licencia Apache 2.0: permite uso comercial, pero el paquete se distribuye como evaluacion offline y el autor no respalda su uso como controlador en produccion.
- El repositorio tiene un tamano declarado de 0.0 GB y 0 descargas, lo que sugiere un artefacto de investigacion sin soporte mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/Haverbex/TRON2-SoleFoot-P150
- Modelo base: https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies
- Checkpoint SF_TRON2A: https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies/tree/c902f48b5fa0162df910ff5eb371d88918b004f8/SF_TRON2A
- Controlador upstream SolefootController.py: https://github.com/limxdynamics/tron2_rl_deploy_python/blob/e3b3c2ffee734f7242c260d5896131b1904ca16c/controllers/SolefootController.py#L399
- Simulador Blackhole ttsim: https://github.com/tenstorrent/ttsim
- Ficheros de verificacion del repo: `source.json`, `reference.json`, `verification/hardware.json`, `verification/simulation.json`, `manifest.json`
