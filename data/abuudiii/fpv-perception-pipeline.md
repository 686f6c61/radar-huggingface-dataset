# Abuudiii/fpv-perception-pipeline

## Resumen

`fpv-perception-pipeline` es un pipeline completo de percepción y control para drones de carreras FPV, desarrollado por el usuario Abuudiii y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje generativo, sino un sistema compuesto por tres módulos encadenados: un detector de puertas basado en CNN, un estimador de estado escrito en código y una política de control entrenada con PPO (Proximal Policy Optimization) que produce los cuatro comandos clásicos de un piloto humano (empuje y velocidades de alabeo, cabeceo y guiñada).

El sistema opera únicamente a partir de la cámara FPV y una IMU simulada, sin marcadores visuales ni puertas coloreadas artificialmente. La física se simula en Crazyflow, las imágenes provienen de un renderizador sintético rápido y de Unreal Engine 5 (Project AirSim), y el entrenamiento de la política se realiza en JAX. El repositorio ocupa 0,9 GB y la pipeline declarada en Hugging Face es `object-detection`.

Es relevante porque demuestra una cadena de percepción a control completamente simulada que transfiere a Unreal Engine con tasas de éxito superiores al 90 % en circuitos con puertas desplazadas y dinámicas aleatorizadas, lo que lo convierte en una referencia útil para investigación en navegación autónoma de cuadricópteros y sim-to-sim transfer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: CNN detectora de puertas + estimador de estado por código + política PPO (red neuronal) para control |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio pesa 0,9 GB; el formato concreto de los checkpoints no se detalla) |

## Arquitectura y entrenamiento

El pipeline se compone de tres etapas secuenciales. Primero, una CNN procesa fotogramas FPV de 320×180 píxeles y localiza las puertas del circuito. Segundo, un módulo de código determinista transforma esas detecciones en una estimación de estado del cuadricóptero. Tercero, una política entrenada con PPO genera los cuatro comandos de control (empuje, velocidad de alabeo, velocidad de cabeceo y velocidad de guiñada) a partir de esa estimación.

El entrenamiento se realiza en simulación: la física corre en Crazyflow y las imágenes se generan con un renderizador sintético rápido y con Unreal Engine 5 mediante Project AirSim. La política se entrena con JAX. Durante las pruebas, las puertas se desplazan hasta 0,3 m por eje y 0,2 rad, y se aleatorizan masa, empuje, arrastre y retardo de comandos en cada vuelo, lo que exige robustez frente a variaciones del entorno. El detector se ajusta finamente (fine-tuning) sobre imágenes de Unreal para la transferencia sim-to-sim. Existe un "teacher" basado en el estado verdadero que sirve como referencia de rendimiento (100 % de vueltas completadas en los mismos vuelos sintéticos).

## Capacidades

- Detección de puertas de circuito FPV a partir de imágenes de cámara en bruto, sin marcadores ni colores artificiales.
- Estimación de estado del cuadricóptero a partir de detecciones visuales e IMU simulada.
- Control de vuelo mediante política PPO que emite empuje y velocidades angulares de alabeo, cabeceo y guiñada.
- Navegación autónoma en circuitos con puertas desplazadas y dinámicas aleatorizadas (masa, empuje, arrastre, retardo de comandos).
- Transferencia sim-to-sim desde renderizador sintético a Unreal Engine 5 (Project AirSim).
- Ejecución de maniobras acrobáticas como Split-S con inclinaciones superiores a 150°.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes conversacionales ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en navegación autónoma de cuadricópteros: el pipeline sirve como línea base reproducible para estudiar percepción visual a control en carreras de drones, con física en Crazyflow y evaluación en Unreal Engine 5.
- Transferencia sim-to-sim: permite validar cómo un detector y una política entrenados en un renderizador sintético se transfieren a un motor fotorrealista como Unreal Engine 5, con tasas de éxito del 93,1 % en circuitos con nombre.
- Desarrollo de detectores de puertas para drones FPV: la CNN puede reutilizarse o ajustarse finamente para localizar puertas en imágenes de 320×180 píxeles en escenarios de carrera.
- Evaluación de robustez frente a perturbaciones: los vuelos con puertas desplazadas (hasta 0,3 m por eje y 0,2 rad) y dinámicas aleatorizadas permiten medir la tolerancia de políticas de control a variaciones del entorno.
- Benchmarking de políticas de control: el "teacher" basado en estado verdadero (100 % de vueltas completadas, 5,92 s de tiempo medio de vuelta en pistas aleatorias) proporciona una referencia cuantitativa para comparar políticas basadas en percepción.
- Educación y demostración en robótica aérea: los vídeos y hojas de contacto publicados (slalom, Split-S, circuit, clockwise) documentan el comportamiento del pipeline en circuitos concretos y sirven como material didáctico.
- Prototipado de maniobras acrobáticas: el circuito Split-S con 41 puertas y una inclinación máxima de 158° demuestra la viabilidad de maniobras agresivas controladas por percepción visual.

## Benchmarks y rendimiento

| Test | Vuelos | Tres vueltas completadas | Choques | Tiempo medio de vuelta |
|---|---|---|---|---|
| Unreal, seis pistas con nombre (una política, un detector) | 24 por pista, 144 | 134 de 144 (93,1 %); 20 a 24 de 24 por pista | 4 de 144 | 5,73 s |
| Unreal, Split-S (política y detector propios) | 24 | 23 de 24 | 1 de 24 | 4,67 s |
| Renderizador sintético, pistas aleatorias no vistas | 2.048 | 93,8 % | 4,6 % | 6,14 s |
| Renderizador sintético, seis pistas con nombre | 2.048 por pista | 92,5 % de media (85,2 % a 98,7 %) | 5,9 % de media | 5,72 s |
| Teacher desde estado verdadero, mismos vuelos sintéticos | 2.048 por conjunto | 100 % | 0 % | 5,92 s (aleatorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el código está disponible en el repositorio de GitHub del autor (`https://github.com/Abuudiii/rl-experiments/tree/main/fpv-racing`); no se detallan frameworks de servicio como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Abuudiii/fpv-perception-pipeline | Pipeline de percepción y control para drones FPV | Detector CNN + estimador de estado + política PPO; sin marcadores visuales | MIT | Hugging Face y GitHub del autor |
| Abuudiii/fpv-gate-racing | Política CNN de vuelo desde píxeles | Una CNN vuela desde píxeles y requiere la siguiente puerta pintada de verde en pistas no vistas | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Todo el sistema está entrenado y evaluado en simulación (Crazyflow, renderizador sintético y Unreal Engine 5); no se aportan resultados en vuelo real.
- El detector se ajusta finamente sobre imágenes de Unreal; su generalización a cámaras reales, condiciones de iluminación variables o texturas no simuladas no está documentada.
- En el circuito figure-8 el vuelo de ejemplo choca a los 2,76 s, lo que indica que existen pistas con nombre donde el pipeline falla.
- La tasa de éxito en pistas sintéticas con nombre varía entre el 85,2 % y el 98,7 %, con una media del 92,5 %; no es un sistema libre de fallos.
- El pipeline depende de una IMU simulada; el comportamiento con ruido de sensores reales no se detalla.
- No se especifican los parámetros de la CNN ni de la política PPO, ni el formato exacto de los checkpoints, lo que dificulta la reproducibilidad directa.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales ni avisos sobre sesgos o alucinaciones, que no aplican a este tipo de sistema.
- No se han publicado resultados de benchmarks en la información disponible más allá de las tablas de vuelos recogidas en la sección anterior.

## Enlaces

- Hugging Face: https://huggingface.co/Abuudiii/fpv-perception-pipeline
- Repositorio de código: https://github.com/Abuudiii/rl-experiments/tree/main/fpv-racing
- Modelo relacionado: https://huggingface.co/Abuudiii/fpv-gate-racing
- Vídeo Slalom en Unreal: https://huggingface.co/Abuudiii/fpv-perception-pipeline/resolve/main/media/slalom_unreal.mp4
- Vídeo Split-S en Unreal: https://huggingface.co/Abuudiii/fpv-perception-pipeline/resolve/main/media/split_s_unreal.mp4
- Imagen de arquitectura: https://huggingface.co/Abuudiii/fpv-perception-pipeline/resolve/main/media/architecture.png
