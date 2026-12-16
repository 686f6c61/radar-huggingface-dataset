# matterstate/flexure-1.0-18k

## Resumen

Flexure 1.0 18K es un modelo neuronal de simulacion fisica desarrollado por matterstate que actua como optimizador implicito de un solver de tela y cuerpos blandos. Con solo 18.102 parametros, predice correcciones de vertices en cada iteracion de Euler implicito, sustituyendo parte del coste computacional de un solver fisico clasico por inferencia neuronal sobre CPU. El modelo va acompanado de Fractal, un segundo modelo de 4.771 parametros que anade detalle de superficie tras el paso fisico.

La propuesta es relevante porque demuestra que una red de muy baja capacidad (76,9 KB en FP32) puede acelerar simulaciones de tela y solidos deformables sin necesidad de GPU, integrándose en un wheel de Python con el solver en Rust. La arquitectura combina un grafo V-cycle de tres niveles, memoria delta con compuertas y actualizaciones O(3)-equivariantes, lo que permite generalizar a distintas mallas y condiciones de contorno.

No es un modelo de lenguaje ni un modelo generativo multimodal: es un operador neuronal especifico de dominio para simulacion fisica en tiempo real sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network con V-cycle de tres niveles, memoria delta con compuertas y actualizaciones O(3)-equivariantes |
| Parametros totales | 18.102 (modelo Flexure); 4.771 (modelo Fractal de refinamiento de superficie) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia textual) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 |
| Idiomas soportados | No aplica (modelo de simulacion fisica) |
| Licencia | MIT o Apache 2.0, a eleccion |
| Formato de pesos | safetensors (76,9 KB Flexure; 19,9 KB Fractal) |

## Arquitectura y entrenamiento

Flexure predice correcciones de vertices en cada iteracion de Euler implicito mediante un grafo V-cycle de tres niveles. Incorpora memoria delta con compuertas (gated delta memory) y actualizaciones O(3)-equivariantes, lo que le permite respetar invarianzas rotacionales y traslacionales propias de la fisica. El solver subyacente es un solver de tela y solidos deformables implementado en Rust, ejecutado sobre CPU, con soporte de contacto contra suelo y esfera, y sin resolucion de autocolision de tela. Cada paso avanza 1/60 de segundo con cinco iteraciones de solver.

Fractal es un segundo modelo, mas pequeno (4.771 parametros), que refina la superficie tras el paso fisico: cada nivel de refinamiento divide cada triangulo en cuatro sin alterar la simulacion subyacente. No se han publicado datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO; al tratarse de un modelo de simulacion, estos conceptos no aplican directamente. Tampoco se detalla el procedimiento de entrenamiento ni el dataset fisico empleado.

## Capacidades

- Simulacion de tela (cloth) y cuerpos blandos (soft body) sobre CPU.
- Optimizacion implicita de Euler: predice correcciones de vertices en cada iteracion.
- Soporte de mallas propias mediante `flexure.Simulation.cloth` y `flexure.Simulation.solid`, con indices base cero y coordenadas XYZ en metros con Y hacia arriba.
- Contacto con suelo y esfera; no resuelve autocolision de tela.
- Refinamiento de superficie opcional con Fractal (niveles configurables).
- Exportacion a OBJ con niveles de detalle variables.
- Ejecucion en Python (wheel para Linux x86-64, glibc 2.35+, CPython 3.10+) y en Rust (`cargo run --locked --release --example flexure`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de simulacion de tela en videojuegos: el modelo permite iterar rapidamente sobre el comportamiento de telas y banderas en CPU, sin depender de GPU ni de motores fisicos pesados, gracias a sus 18.102 parametros y a la ejecucion en tiempo real a 60 Hz.
- Animacion de solidos deformables en herramientas de modelado: integracion en pipelines de Blender mediante exportacion OBJ, con refinamiento de superficie opcional por Fractal para obtener detalle visual sin recalcular la fisica.
- Simulacion en entornos con recursos limitados: al ejecutarse en CPU con un wheel de Python y sin descargas adicionales de modelos, encaja en estaciones de trabajo sin GPU dedicada o en contenedores de CI.
- Educacion e investigacion en fisica computacional: el codigo fuente en Rust y el modelo de 76,9 KB permiten inspeccionar y modificar el solver y la red, util para estudiar optimizadores neuronales implicitos.
- Generacion de activos para render offline: exportacion de mallas OBJ con distintos niveles de subdivision para su uso en Blender u otros DCC.
- Benchmarking de metodos neuronales para simulacion: el conjunto `nedo_bench_v1` y las escenas de evaluacion permiten comparar el checkpoint frente a otros solvers o redes.
- Demos interactivas en navegador: el script `scenes.py` genera un `replay.html` con reproduccion y scrubbing de tres simulaciones, util para presentaciones tecnicas.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre cinco escenas de `nedo_bench_v1`, con rollouts de 20 fotogramas en CPU, cinco iteraciones por fotograma, warm starts e historial arrastrado. La metrica es el error de coordenadas en el fotograma final frente a la referencia, sobre vertices no fijados.

| Escena | RMSE (mm) |
|---|---:|
| Beam, mass ratio | 0,027 |
| Beam, stiffness ratio | 4,719 |
| Tilted soft body | 0,443 |
| Cloth on sphere | 19,571 |
| Twisted cloth | 0,679 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU; el modelo y el solver se ejecutan sobre CPU con el wheel de Python o el binario de Rust.
- Pesos: 76,9 KB (Flexure) y 19,9 KB (Fractal) en FP32, con huella de memoria despreciable.
- GPU recomendadas: no aplica; no se documenta soporte de aceleracion GPU.
- Cabe en cualquier GPU consumer, aunque no es necesario su uso.
- Opciones de despliegue: wheel de Python para Linux x86-64 (glibc 2.35+, CPython 3.10+), compilacion desde fuente con Rust estable (`python -m pip install .`) y ejecucion directa con Cargo (`cargo run --locked --release --example flexure`).
- Latencia y throughput: cada paso avanza 1/60 s con cinco iteraciones de solver; no se publican cifras de throughput ni latencia por iteracion.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de simulacion fisica neuronal con parametros, contexto, rendimiento y licencia documentados. Como referencia cualitativa, los solvers fisicos clasicos (XPBD, PBD) no son modelos neuronales y no publican parametros comparables; los modelos de simulacion neuronal de mayor tamano no aparecen en la busqueda realizada.

## Limitaciones y advertencias

- El solver no resuelve autocolision de tela; las simulaciones con pliegues o contacto entre capas pueden ser imprecisas.
- El contacto se limita a suelo y esfera; no hay soporte documentado para colisiones arbitrarias entre cuerpos.
- El error en la escena "Cloth on sphere" es notablemente alto (19,571 mm RMSE), lo que sugiere menor fidelidad en ese tipo de configuracion.
- Solo se distribuye wheel precompilado para Linux x86-64 (glibc 2.35+, CPython 3.10+); otras plataformas requieren compilar desde fuente con Rust.
- No se documentan sesgos, pero al ser un modelo entrenado sobre un conjunto fisico limitado, puede degradarse fuera de la distribucion de mallas y condiciones de contorno vistas en entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la deriva fisica en configuraciones no representadas.
- Licencia dual MIT o Apache 2.0, a eleccion del usuario; ambas permiten uso comercial sin restricciones relevantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB; conviene verificar la integridad de los artefactos antes de usarlos en produccion.
- No se publican detalles del dataset de entrenamiento ni del procedimiento de optimizacion, lo que dificulta evaluar la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/matterstate/flexure-1.0-18k
- Comparativas y stress tests: https://matterstateresearch.com/flexure
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
