# eschatialabs/Deixis-0.8B-Games

## Resumen

Deixis-0.8B-Games es un modelo de vision-lenguaje de pequeno tamano (852.985.920 parametros) especializado en "grounding" visual: localizar elementos en pantallas de aplicaciones y en tableros de juegos, devolviendo coordenadas de clic, cajas delimitadoras, arrastres o una negativa explicita cuando el objetivo no existe. Lo desarrolla Eschatia Labs (Mert Kaya, con Berk Demirci de TED University) y es un ajuste fino de Deixis-0.8B/0.5, que a su vez deriva de Hcompany/Holo-3.1-0.8B. La arquitectura es Qwen3.5 con atencion lineal, disenada para ejecutarse en una sola GPU de consumo e incluso en el navegador.

El modelo resuelve un problema concreto de los agentes de computer-use: no basta con describir una pantalla, hay que senalar donde pulsar y saber abstenerse cuando el elemento solicitado no esta presente. Deixis-0.8B-Games anade a esa capacidad base un ajuste sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield), lo que eleva la precision de punto del 47,2% al 83,0% y la negativa correcta ante objetivos ausentes del 12,3% al 91,7% respecto a su modelo padre.

Es relevante ahora porque ofrece, bajo licencia Apache-2.0, un pipeline completo (pesos, generadores de juegos, solvers exactos y benchmark) para construir agentes GUI ligeros y multilingues sin depender de modelos de decenas de miles de millones de parametros. Su ventana de contexto no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer con atencion lineal (Qwen3.5) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, un transformer de vision-lenguaje con mecanismos de atencion lineal que, segun la model card, requieren kernels especificos (flash-linear-attention) y una GPU posterior a la T4. Se obtiene por ajuste fino supervisado de Deixis-0.8B/0.5 (rama `alpha-0.5` de Deixis-0.8B) sobre un conjunto de cuatro juegos de tablero: Fourfall (cuatro en raya, 7x6), Stickrows (Nim con filas de 1, 3, 5 y 7 palos), Threefold (tres en raya, 3x3) y Minefield (buscaminas logico, 9x9 y 16x16). Cada tablero se renderiza con el mismo estilo que las pantallas de aplicaciones y se empareja con un solver exacto, de modo que las etiquetas de entrenamiento son verificables de forma determinista.

La innovacion principal no es arquitectonica sino de formato de salida y de datos: todas las respuestas son un unico objeto JSON sobre una rejilla normalizada de 0 a 1000 (multiplicando x por ancho/1000 e y por alto/1000 se obtienen pixeles), con cuatro formas de respuesta (clic, caja, arrastre y negativa `{"not_found": true}`) y el mismo prompt que el modelo base. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Grounding de pantalla: clic, caja delimitadora y arrastre sobre elementos de interfaces de aplicaciones.
- Grounding de tableros de juego: localizacion de celdas, palos, columnas y casillas en los cuatro juegos entrenados.
- Negativa explicita ante objetivos ausentes, con control de falsos rechazos.
- Salida estructurada JSON sobre rejilla 0-1000, facil de parsear en pipelines de agentes.
- Multilingue en instrucciones: ingles, turco, aleman, japones, coreano y chino simplificado.
- Comprension de imagen y texto conjunta (pipeline image-text-to-text).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo recibe una captura y una instruccion en lenguaje natural ("pulsa el icono de Tests") y devuelve coordenadas de clic, lo que permite generar scripts de test end-to-end sin selectores DOM.
- Agentes de computer-use ligeros: integrado en un bucle de agente, proporciona la accion de apuntar o arrastrar en cada paso; su tamano permite ejecutarlo en la misma GPU que el resto del pipeline.
- Asistencia a personas con discapacidad motriz: traducir ordenes verbales a coordenadas de clic o arrastre sobre la pantalla capturada.
- Automatizacion de tareas de escritorio: arrastrar archivos entre carpetas o mover elementos en un editor a partir de instrucciones como "mueve model_base.py encima de .gitignore".
- Agentes de juego y entornos de evaluacion: senalar celdas en Fourfall, Threefold o Minefield para construir bots que interactuan con la interfaz grafica del juego en lugar de con su API interna.
- Moderacion de fiabilidad en agentes: usar la negativa `{"not_found": true}` para evitar acciones erroneas cuando el elemento solicitado no esta en pantalla, con una tasa de rechazo correcto del 91,7% en tableros.
- Despliegue en navegador o en el borde: al caber en una GPU de consumo y estar pensado para ejecucion en navegador, sirve para demos interactivas de grounding sin backend pesado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| GUI grounding (DeixisBench test v2) | Click accuracy (refusal prompt) | 36,6% |
| GUI grounding (DeixisBench test v2) | Box IoU50 | 31,8% |
| GUI grounding (DeixisBench test v2) | Drag accuracy | 31,7% |
| GUI grounding (DeixisBench test v2) | Absent targets refused | 83,9% |
| GUI grounding (DeixisBench test v2) | Present targets refused (menor es mejor) | 20,0% |
| Game board grounding (DeixisBench games) | Point accuracy | 83,0% |
| Game board grounding (DeixisBench games) | Box IoU50 | 41,3% |
| Game board grounding (DeixisBench games) | Absent targets refused | 91,7% |

Comparacion con el modelo padre segun la model card: la precision de punto en tableros sube del 47,2% al 83,0%, el box IoU50 del 9,2% al 41,3% y la negativa ante objetivos ausentes del 12,3% al 91,7%. Para el modelo hermano Deixis-4B se citan 46,2% de box IoU50 y 37,0% de drag accuracy en un subconjunto de DeixisBench, pero no se aportan cifras equivalentes para esta variante de 0,8B en esa comparativa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 852.985.920 parametros en bfloat16 los pesos ocupan aproximadamente 1,7 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: la model card indica que los kernels de atencion lineal de Qwen3.5 requieren una GPU posterior a la T4; las evaluaciones se hicieron en L4 y A100.
- GPU de consumo: el modelo esta disenado para ejecutarse en una sola GPU de consumo y en el navegador, aunque no se especifican modelos concretos.
- Despliegue: vLLM (>=0.34, probado con 0.34.0) y Transformers (5.22.2 en evaluacion, pesos guardados con 5.26.0), junto con flash-linear-attention 0.6.1. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-Games | 852.985.920 | no disponible | Grounding GUI y de tableros, multilingue | Apache-2.0 | Hugging Face |
| Deixis-0.8B/0.5 (padre) | no disponible | no disponible | Grounding GUI, sin ajuste de juegos | Apache-2.0 | Hugging Face |
| Deixis-4B (hermano) | no disponible | no disponible | Grounding GUI de mayor precision | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | no disponible | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

Segun la model card, Deixis-4B alcanza 46,2% de box IoU50 y 37,0% de drag accuracy en un subconjunto de DeixisBench, frente a Qwen3-VL-4B, que rechaza el 73,9% de objetivos ausentes pero con un 34,2% de falsos rechazos. Dos modelos UI-Venus-1.5 superan a Deixis en precision de clic. No hay datos comparativos especificos para la variante de 0,8B frente a estos modelos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados; no deben tomarse como resultados independientes.
- La precision de clic en pantallas de aplicaciones es baja (36,6%) y el box IoU50 en GUI es del 31,8%, muy por debajo de lo que exige un agente autonomo en produccion.
- Tasa de falsos rechazos del 20,0% en GUI: uno de cada cinco objetivos presentes se rechaza, lo que rompe flujos automatizados.
- El ajuste de juegos es especifico de cuatro titulos; no se garantiza generalizacion a otros tableros o interfaces.
- No se documentan sesgos conocidos, riesgo de alucinacion medido ni comportamiento fuera de los seis idiomas declarados.
- La longitud de contexto no esta especificada, lo que impide planificar tareas con muchas capturas o historial largo.
- Requiere kernels de atencion lineal y versiones concretas de transformers, flash-linear-attention y vLLM; la incompatibilidad de versiones es un riesgo real de despliegue.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Holo-3.1-0.8B antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo de origen: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset de evaluacion DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (sometido a ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
