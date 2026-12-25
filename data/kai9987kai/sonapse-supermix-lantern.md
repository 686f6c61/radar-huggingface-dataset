# Kai9987kai/SONAPSE-SUPERMIX-LANTERN

## Resumen

LANTERN v1.0.0 es un conjunto de controladores enteros de muy bajo consumo (del orden de cientos de bytes) publicados por Kai9987kai para estudiar aprendizaje por refuerzo e imitación en entornos parcialmente observables con observaciones sintéticas. No es un modelo de lenguaje: es un artefacto de investigación orientado a tareas de control secuencial, empaquetado en ficheros `.bin` con cabecera LNT1 y coeficientes en bytes con signo, acompañado de un runtime en C99, un módulo WebAssembly y un lector de referencia en Python.

El paquete evalúa 18 variantes (brazos) sobre cinco ajustes (113, 227, 331, 449 y 557), cada uno entrenado con 512 episodios sintéticos con un profesor de tipo latch basado solo en observaciones. La arquitectura es una mezcla de controladores ligeros: lineales con cuentas con fuga y eventos recientes (B5, referencia seleccionada en validación), un controlador Elman (B3), ocho unidades ternarias (B4 y B4p), FIFO (C0) y un controlador experimental de tres ranuras (C1).

Su relevancia no está en el rendimiento bruto, sino en la reproducibilidad y en el resultado negativo que documenta: la hipótesis de transferencia no se sostiene. En dos mecanismos sintéticos retenidos, LANTERN obtuvo 62,55 % frente al 84,61 % del baseline de resumen seleccionado en validación, y en confirmación fresca 63,53 % frente a 86,10 %. Los ficheros compactos no son tensores de PyTorch ni pesos para llama.cpp, y toda la ejecución se realizó en un único dispositivo físico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de controladores enteros: lineal con cuentas con fuga y eventos recientes (B5), Elman (B3), unidades ternarias (B4/B4p), FIFO (C0) y controlador de tres ranuras (C1) |
| Parametros totales | No disponible en términos de parámetros neuronales; el modelo C1 ocupa 70 bytes más 12 bytes de estado (B5 emplea 575 bytes en la compilación nativa medida) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; el estado interno de C1 se limita a 12 bytes y el límite de memoria del modelo es de 6.144 bytes |
| Tipos de cuantizacion | Cuantización entera nativa: coeficientes en bytes con signo y unidades ternarias en B4/B4p |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.bin` con cabecera LNT1 y coeficientes enteros; incompatibles con safetensors, GGUF y PyTorch |

## Arquitectura y entrenamiento

LANTERN agrupa 18 brazos por cada uno de cinco ajustes (113, 227, 331, 449 y 557). Cada ajuste se entrenó con 512 episodios sintéticos generados con un profesor latch que solo observa el entorno. Los brazos cubren enfoques distintos: B3 es un controlador Elman con recurrencia simple; B4 y B4p usan ocho unidades ternarias; C0 implementa una cola FIFO; B5 mantiene cuatro cuentas con fuga y dos eventos recientes; y C1 es un controlador experimental de tres ranuras con un modelo de 70 bytes y 12 bytes de estado. El paquete incluye además controles aleatorios y codificados a mano.

La implementación es radicalmente compacta: C1 suma 70 bytes de modelo, 12 de estado, 632 bytes de reserva de pila, 36 de constantes y 17 de entrada/salida, para un total de 767 bytes dentro del límite de 6.144 bytes (el límite excluye el código del programa y el simulador). El módulo WebAssembly dispone de una memoria lineal fija de 128 KiB. Los ficheros `.bin` se leen mediante el lector Python incluido o el runtime C99, con una especificación entera documentada en `RUNTIME.md`.

## Capacidades

- Control secuencial en entornos parcialmente observables con marcos públicos de 8 bytes por tick.
- Razonamiento con estado limitado: cuentas con fuga, eventos recientes, ranuras de memoria y colas FIFO.
- Aprendizaje por imitación a partir de un profesor latch de solo observación.
- Ejecución determinista y verificable en C99 y WebAssembly, con memoria lineal acotada.
- Lectura de pesos mediante lector Python de referencia (`lantern.model.Policy`) y `lantern.abi.frame`.
- Reproducción completa de los experimentos con `reproduce.py` y paquetes con suma de verificación.
- No soporta generación de texto, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en replicación de resultados: el paquete permite reproducir los cinco ajustes y las 18 variantes con `reproduce.py smoke` y `reproduce.py case`, lo que resulta adecuado para estudios de reproducibilidad en entornos controlados.
- Estudio de transferencia y generalización: los paneles retenidos y la comparación contra el baseline de resumen (62,55 % frente a 84,61 %) sirven para analizar cuándo un controlador compacto no transfiere a mecanismos nuevos.
- Análisis de memoria y presupuesto de estado: comparar B5 (575 bytes) frente a C1 (767 bytes con pila y constantes) es útil para investigar controladores con presupuesto de bytes y latencia de tick acotados.
- Validación de controladores enteros en entornos embebidos: la combinación de C99, binutils y WebAssembly permite integrar los `.bin` en simuladores o firmware experimental.
- Docencia de aprendizaje por refuerzo parcialmente observable: el ejemplo del marco de 8 bytes (cue negativo seguido de una petición de decisión retardada) sirve como caso práctico de memoria a corto plazo.
- Auditoría de procedencia y protocolos de congelación: el protocolo pre-ajuste y el manifiesto `freeze.json` permiten verificar que no se usaron pesos externos ni observaciones de usuarios.

## Benchmarks y rendimiento

| Evaluación | LANTERN | Baseline de resumen seleccionado en validación |
|---|---|---|
| Dos mecanismos sintéticos retenidos | 62,55 % | 84,61 % |
| Confirmación fresca | 63,53 % | 86,10 % |
| Panel limpio totalmente observable | Preservado | Preservado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación re-muestreó tareas y ajustes con un nivel de familia separado para las estimaciones macro y solo se probaron dos familias retenidas.

## Requisitos de hardware

- VRAM estimada: no aplica; los controladores ocupan entre 70 y 575 bytes, con un límite de modelo de 6.144 bytes y una memoria lineal WebAssembly fija de 128 KiB.
- GPU recomendadas: no aplica; toda la ejecución se realizó en un único dispositivo físico sin aceleración descrita.
- Ejecución en GPU de consumo: no aplica ni es necesaria.
- Despliegue: runtime C99 con GCC y binutils, módulo WebAssembly con Node, y lector de referencia en Python 3.12.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| LANTERN v1.0.0 | Controladores enteros para RL/imitation con observación parcial | 70–575 bytes por controlador | MIT | Hugging Face y GitHub con réplica exacta |
| B5 (incluido en el paquete) | Controlador lineal con fugas y eventos recientes | 575 bytes | MIT | Incluido como referencia seleccionada en validación |
| C1 (incluido en el paquete) | Controlador de tres ranuras | 767 bytes totales (70 de modelo) | MIT | Incluido como variante experimental |
| Modelos de lenguaje comparables | No disponible | No disponible | No disponible | No disponible |

No se conocen alternativas públicas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La hipótesis de transferencia no se sostiene: el rendimiento cae del 84,61–86,10 % del baseline al 62,55–63,53 % en mecanismos retenidos.
- Solo se probaron dos familias retenidas y los paneles congelados de evaluación ya están consumidos, por lo que no se puede reutilizar la misma evaluación.
- C1 a veces expulsa el objeto necesario para recordar un comando previo, lo que indica pérdida de información en el estado de 12 bytes.
- Las tareas simuladas son cortas y no validan control en el mundo real.
- No hay replicación conductual independiente; el autor la deja explícitamente abierta.
- Los `.bin` no son compatibles con cargadores estándar de PyTorch, safetensors, GGUF ni llama.cpp.
- El límite de 6.144 bytes excluye el código del programa y el simulador, por lo que el presupuesto real de despliegue es mayor.
- La licencia MIT permite uso comercial, pero no existe documentación de sesgo ni de alucinación aplicable a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN
- Dataset: https://huggingface.co/datasets/Kai9987kai/SONAPSE-SUPERMIX-LANTERN
- Demo en Spaces: https://huggingface.co/spaces/Kai9987kai/SONAPSE-SUPERMIX-LANTERN
- Release v1.0.0 con el paquete de reproducción: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/releases/tag/v1.0.0
- Informe completo (CLAIMS.md): https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v1.0.0/CLAIMS.md
- Protocolo pre-ajuste: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v1.0.0/PROTOCOL.md
- Manifiesto de congelación: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/blob/v1.0.0/manifests/freeze.json
- Revisión de código fuente: https://github.com/kai9987kai/SONAPSE-SUPERMIX-LANTERN/tree/7dcc5c18b1aa2abe5f643ab247ca7e52cdecec5c
- Paquete ZIP completo: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-LANTERN/resolve/v1.0.0/LANTERN-v1-7dcc5c18.zip
