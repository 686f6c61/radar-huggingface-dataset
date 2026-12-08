# MAIN-Lab/smollm2-135m-rocket

## Resumen

SmolLM2 135M Rocket es un ajuste fino de HuggingFaceTB/SmolLM2-135M-Instruct realizado por MAIN-Lab para una tarea muy concreta: pilotar un cohete en un videojuego arcade 2D ficticio. En cada paso el modelo recibe ocho enteros de telemetria (posicion, altura, velocidad, inclinacion, giro, viento y combustible) y debe elegir una de seis acciones (A-F) para aterrizar centrado y nivelado. No es un modelo de proposito general: es una demostracion de que un transformer de 135 millones de parametros puede aprender un bucle de control por imitacion.

El entrenamiento se hizo por imitacion de un autopiloto escrito a mano (profesor) y se completo con un ciclo tipo DAgger: 6.518 decisiones de vuelos exitosos del profesor mas 2.300 decisiones donde el propio modelo volaba y el profesor le indicaba la accion correcta. El ajuste consistio en un LoRA de rango 32 sobre la ultima capa decodificadora, fusionado despues en los pesos finales. Todo el proceso de entrenamiento se ejecuto en unos 10 minutos sobre una CPU de 2 nucleos.

Es relevante como caso practico de adaptacion de un modelo pequeno a control secuencial: demuestra que un LLM conversacional de 135M puede sustituir a una politica de control clasica en un dominio acotado, manteniendo ademas su capacidad de responder a un test de conocimiento general (ARC-Easy) sin degradacion significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 (134,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en fp32/bf16) |
| Idiomas soportados | no disponible (hereda el multilingue parcial de SmolLM2, no verificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA crudo en `adapter/decoder-selected-adapter.pt` |

## Arquitectura y entrenamiento

La base es SmolLM2-135M-Instruct, un transformer decoder-only de 135 M de parametros. Sobre esa base se aplico un LoRA de rango 32 sobre las 7 proyecciones de la ultima capa decodificadora; el adaptador se fusiono en los pesos finales, de modo que el modelo se distribuye como pesos completos estandar. Segun la model card, solo se modifico el 2,3 % de los pesos.

Los datos de entrenamiento provienen de un autopiloto escrito a mano de unas 15 lineas (fichero `rocket/expert.py` en el repositorio de MAIN-Lab), usado exclusivamente para generar datos, nunca en evaluacion. Se recogieron 6.518 decisiones de vuelos exitosos del profesor y 2.300 decisiones adicionales en estilo DAgger (el modelo vuela, el profesor etiqueta la accion correcta). La seleccion del checkpoint se hizo con 48 vuelos de validacion independientes; los 102 vuelos de test nunca se usaron para elegir nada. El entrenamiento completo tardo unos 10 minutos en una CPU de 2 nucleos. No se aplico RLHF ni DPO; es aprendizaje por imitacion supervisado.

## Capacidades

- Seleccion de accion discreta en un bucle de control: dado un vector de 8 enteros de telemetria, elige una letra entre A y F (coast, empuje principal, izquierda, derecha, empuje+izquierda, empuje+derecha).
- Razonamiento de corto plazo dentro de un episodio: la accion se decide paso a paso con la telemetria actual.
- Mantiene parcialmente la capacidad conversacional y de conocimiento general de SmolLM2-135M-Instruct (ARC-Easy pasa de 54,7 % a 51,6 %, diferencia no significativa).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes generales.
- No tiene vision, audio ni modo thinking.
- Multilingue: no verificado; hereda lo que tenga el modelo base.

## Casos de uso

- Demostracion educativa de aprendizaje por imitacion: usar el repositorio (`play.py`, `policy.py`, `simulator.py`) para mostrar como un LLM pequeno aprende una politica de control a partir de un profesor programatico.
- Prototipado rapido de politicas de control en dominios discretos: sustituir temporalmente una politica escrita a mano por este modelo para validar pipelines de simulacion antes de invertir en un modelo mayor.
- Benchmark de referencia para tecnicas de ajuste eficiente (LoRA de rango bajo, DAgger) sobre modelos de menos de 200 M de parametros.
- Prueba de regresion de infraestructura de inferencia: al ser un modelo de 135 M con prompt fijo, sirve para validar despliegues de transformers, TGI o endpoints compatibles con poco coste.
- Investigacion sobre retencion de capacidades: comparar ARC-Easy antes y despues del ajuste para estudiar el olvido catastrofico en tareas de control.
- Generacion de trayectorias sinteticas en el simulador incluido: el modelo puede volar los 102 vuelos de test y producir datos de aterrizaje para analisis o para entrenar otras politicas.

## Benchmarks y rendimiento

Resultados del Benchmark #007 sobre 102 vuelos de test no vistos (34 faciles, 34 medios, 34 dificiles), mismos vuelos para todos los sistemas:

| Metrica | Antes | Botones aleatorios | Profesor (autopiloto) | Este modelo |
|---|---|---|---|---|
| Aterrizajes | 0 / 102 | 2 / 102 | 100 / 102 | 100 / 102 |
| Vuelos dificiles aterrizados | 0 / 34 | 1 / 34 | 32 / 34 | 32 / 34 |
| Choques | 102 / 102 | 93 / 102 | 2 / 102 | 2 / 102 |
| Distancia al centro de la pista (unidades, menor es mejor) | 1,51 | 5,49 | 0,12 | 0,21 |
| ARC-Easy, 64 preguntas | 54,7 % | – | – | 51,6 % (no significativo) |

El modelo iguala al profesor en aterrizajes y en vuelos dificiles, y queda ligeramente peor en precision de centrado (0,21 frente a 0,12). La verificacion por Claude Code confirmo que los pesos son byte-identicos a los de Codex (sha256 `01655f8a…`) y que una repeticion de los 102 vuelos dio el mismo 100 / 102.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (134,5 M de parametros, ~0,5 GB de pesos) y del orden de 300 MB en cuantizacion de 8 bits; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU (el propio entrenamiento se hizo en una CPU de 2 nucleos).
- Cabe en GPU consumer: si, desde GTX 1050 / RTX 3050 en adelante; incluso en Raspberry Pi o portatiles modestos.
- Opciones de despliegue: transformers (version fijada a 4.52.4 en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama solo si se generan pesos GGUF, no incluidos en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y tarea (una decision por paso de juego) se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M Rocket (este) | 134,5 M | no disponible | Control en juego arcade 2D | Apache-2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135 M | no disponible | Chat general | Apache-2.0 | Hugging Face |
| Modelos de control clasicos (p. ej. autopiloto del repo) | no aplica | no aplica | Control del mismo juego | no disponible | codigo en MAIN-Lab |

La comparacion con otros LLM de control es limitada porque no se han publicado modelos equivalentes en la informacion disponible. Frente a su base, la diferencia es la especializacion en la tarea de aterrizaje, con una perdida pequena y no significativa en ARC-Easy.

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona con el prompt exacto y el formato de 8 numeros descrito; fuera de ese formato no es fiable.
- El juego es ficticio y 2D; no modela fisica real de cohetes ni sirve para control aereo o robotica real.
- El profesor es simple, por lo que la tarea es facil de copiar; el valor esta en demostrar que un modelo de 135 M puede aprender un bucle de control, no en el rendimiento absoluto.
- Sigue chocando en 2 de los 34 vuelos dificiles y aterriza algo mas lejos del centro que el profesor (0,21 frente a 0,12).
- La version 3D del juego (98 / 102 aterrizajes) no esta incluida en este repositorio.
- Riesgo de alucinacion fuera del dominio: al ser un modelo conversacional pequeno, puede generar texto incoherente si se usa como chatbot general.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad practica fuera del juego es practicamente nula.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MAIN-Lab/smollm2-135m-rocket
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio MAIN-Lab (autopiloto `rocket/expert.py`): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: video `before-after.mp4` incluido en el repositorio del modelo (https://huggingface.co/MAIN-Lab/smollm2-135m-rocket/resolve/main/before-after.mp4)
