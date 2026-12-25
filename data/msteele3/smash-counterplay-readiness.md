# msteele3/smash-counterplay-readiness

## Resumen

Smash Counterplay Readiness es un agente de refuerzo (reinforcement learning) para Super Smash Bros. Ultimate, desarrollado por Matt Steele (msteele3). Se distribuye como un paquete de inferencia en NumPy con 15 ficheros NPZ, sin dependencias de frameworks de deep learning, y se ejecuta sobre grabaciones offline del juego (FMAP v121) o mediante un puente controlador local (libultimate).

El modelo combina una política residual ("Residual") con un clasificador de disponibilidad de 285 entradas y anchuras ocultas 128, 128, 64 que predice 20 probabilidades. Cuando la confianza supera 0,70 en ticks elegibles, el clasificador puede revisar la vista basada en reglas de la disponibilidad de ataque o escudo, sin modificar el historial de características subyacentes.

Su relevancia es acotada: es un proyecto de investigación independiente y experimental. El propio autor documenta que, en su estudio de bloques de tres vías con un stock, esta variante ganó 21 de 39 bloques completos, igual que la política residual padre y por debajo del control congelado de seis ticks (29 victorias), por lo que la cabeza de readiness no mejoró los resultados de su política base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales de pronóstico (world networks) y puntuación de acciones (action networks) con política residual y clasificador de readiness; entrada de 227 características por observación |
| Parámetros totales | No disponible (15 ficheros NPZ; inventario de tensores en architecture.json) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación con retardo de 6 ticks (100 ms a 60 Hz) más peticiones pasadas de Mario |
| Tipos de cuantización | No disponible (inferencia en NumPy con arrays numéricos, pickle deshabilitado) |
| Idiomas soportados | Inglés (documentación y código) |
| Licencia | MIT (derechos del juego y de terceros fuera de la licencia) |
| Formato de pesos | NPZ (NumPy zipped, pickle deshabilitado) y JSON de inventario |

## Arquitectura y entrenamiento

Cada observación se convierte en 227 características. Tres redes "world" predicen movimiento y eventos de combate con 52 salidas cada una, y tres redes "action" puntúan 16 movimientos con seis salidas por movimiento; ambos ensembles usan anchuras ocultas 192, 192, 96. Estimaciones aprendidas adicionales y reglas escritas a mano eligen y temporizan las acciones. El clasificador de readiness añade 285 entradas y predice 20 probabilidades, con anchuras 128, 128, 64.

Las entradas de decisión provienen del tick t−6 (seis ticks equivalen a 100 ms a 60 Hz, sin contar latencia de controlador ni de pantalla). El backbone residual se entrenó con 210 partidas de entrenamiento, 42 de desarrollo, 49 de test y 49 de transferencia en CPU; la cabeza de readiness usó 1.200 partidas de entrenamiento y 144 en desarrollo, test y transferencia. El entrenamiento adicional empleó stocks automatizados de Mario contra CPU. Las particiones se separaron por sesión de grabación.

## Capacidades

- Control de Mario en combates offline de Super Smash Bros. Ultimate (un stock, Battlefield, velocidad normal, sin objetos).
- Inferencia offline reproducible sobre diarios continuos de FMAP v121.
- Simulación de comandos sobre observaciones fijas en modo replay.
- Modo de juego en vivo contra un puente libultimate local, con puerto P1 evaluado.
- Verificación integrada (`bot verify`) que genera secuencias sintéticas y comprueba el aislamiento de entradas del oponente.
- Clasificador interno de readiness que revisa disponibilidad de ataque o escudo con umbral de confianza 0,70.
- Control de aleatoriedad de la política mediante semilla configurable.

## Casos de uso

- Investigación de RL en juegos: evaluar políticas residuales y cabezas de clasificación auxiliares sobre grabaciones FMAP sin emulador abierto.
- Reproducción de resultados: ejecutar el modo replay con semilla fija para comparar comandos emitidos ante las mismas observaciones.
- Análisis de latencia de observación: comparar el comportamiento con retardo de seis ticks frente a políticas sin retardo en estudios controlados.
- Pruebas de integración con puentes de controlador: validar la comunicación con libultimate en sesiones offline de un solo escritor.
- Docencia de pipelines de inferencia: estudiar un despliegue de inferencia RL en NumPy puro, con inventario de tensores y digests.
- Auditoría de comportamiento: revisar las reglas escritas a mano frente a las predicciones del clasificador de readiness en ticks individuales.

## Benchmarks y rendimiento

| Estudio | Condición | Resultado |
|---|---|---|
| Estudio de readiness | Bloques completos de tres vías, un stock, CPU nivel 9, Battlefield | 21 victorias de 39 bloques completos (42 programados) |
| Política residual padre | Mismo estudio | 21 victorias |
| Control congelado de seis ticks | Mismo estudio | 29 victorias |
| Fidelidad de implementación | Tres stocks de evaluación cerrados | 7.928 de 7.928 peticiones de botón y palanca reproducidas |

Los datos son históricos, con un solo stock, contra CPU nivel 9 en Battlefield. Las fracciones de victoria de estudios distintos no son comparables entre sí y no miden rendimiento contra humanos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU; no se especifica VRAM ni uso de GPU.
- No hay datos de latencia ni throughput publicados.
- Despliegue: ejecución directa con Python 3.12 y NumPy (`python -B -m bot verify`, `replay`, `play`), sin vLLM, llama.cpp, Ollama ni TGI.
- Dependencias externas para juego en vivo: emulador y configuración autorizada de Ultimate 1.0.0, plugin de grabación y puente libultimate local, no incluidos en el repositorio.
- El repositorio ocupa 0,0 GB en Hugging Face.

## Comparativa con modelos similares

| Modelo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|
| Counterplay Readiness (este) | Política residual con clasificador de readiness, retardo de 6 ticks | MIT | Hugging Face, 0 descargas |
| Counterplay Mario (pass21) | Bot de demostración original sin retardo añadido; 36 de 39 partidas (92,3 %) contra CPU nivel 9 | MIT | Hugging Face, colección del mismo autor |
| Counterplay Tuned | Variante tuneada para retardo de observación de 100 ms; 31 de 41 partidas (75,6 %) contra CPU nivel 9 | MIT | Hugging Face, colección del mismo autor |

Las cifras citadas (36/39 y 31/41) provienen de tests separados de un stock contra CPU y no son comparables directamente con los bloques de readiness (21/39), que miden otra condición experimental.

## Limitaciones y advertencias

- El propio autor indica que la cabeza de readiness no mejoró las victorias respecto a su política padre en el estudio realizado.
- Los resultados son contra CPU nivel 9 y no establecen rendimiento frente a humanos.
- Requiere un entorno offline autorizado con Ultimate 1.0.0 y datos continuos de FMAP v121; un emulador aislado o un JSONL compacto no son suficientes.
- La ventana de seis ticks cubre solo 100 ms a 60 Hz y excluye latencia de controlador y pantalla.
- Cuerpos ausentes y cambios de personaje pueden interrumpir la inferencia retardada; se recomienda empezar con un solo cuerpo.
- El modo de juego en vivo necesita un puente libultimate funcional y un único escritor; si el puente deja de responder, hay riesgo de entradas mantenidas.
- La licencia MIT cubre código, pesos y parámetros; el software del juego y derechos de terceros quedan fuera.
- Repositorio sin descargas ni likes publicados y sin datasets crudos incluidos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/msteele3/smash-counterplay-readiness
- Counterplay Mario (pass21): https://huggingface.co/msteele3/smash-counterplay
- Counterplay Tuned: https://huggingface.co/msteele3/smash-counterplay-tuned
- Colección de los cinco bots: https://huggingface.co/collections/msteele3/smash-rl-counterplay-6b2d8a7770350b9df5cc33e0
