# msteele3/smash-counterplay-pose

## Resumen

`msteele3/smash-counterplay-pose` es una politica de aprendizaje por refuerzo (RL) para un bot de *Super Smash Bros. Ultimate* centrada en la prediccion de movimiento y el contrajuego en un entorno offline limitado a un stock y con retardo de observacion de seis ticks (100 ms a 60 Hz). El modelo detecta y compensa ese retardo observando las posiciones y velocidades de ambos luchadores y proyectandolas seis ticks hacia adelante mediante dos MLP residuales, antes de ejecutar las reglas y predictores originales de la variante `pass21`. Lo publica el autor independiente msteele3 (`Matt Steele`, copyright 2026) bajo licencia MIT.

Tecnicamente no es un transformer: la inferencia se ejecuta en NumPy puro sobre 16 ficheros NPZ con arrays numericos y *pickle* deshabilitado, lo que permite reproducir la politica sin framework de deep learning. La rama propia (self) recibe 269 entradas, incluidas las ultimas seis ordenes solicitadas, y la rama del oponente recibe 227; ambas tienen anchos ocultos 128, 128 y 64 con cuatro salidas. El resto del estado permanece retardado. Es relevante porque demuestra un enfoque ligero y auditable para mitigar la latencia de observacion en agentes de juego con RL.

El modelo pertenece a una familia de cinco bots (`smash-rl-counterplay`) y se evalua frente a CPUs de nivel 9 en Battlefield con un stock. El autor advierte explicitamente que las cifras proceden de pruebas historicas separadas y no establecen rendimiento contra humanos. El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RL con dos MLP residuales (self y oponente) para proyeccion de estado; inferencia NumPy sobre NPZ |
| Parametros totales | No disponible (no se publican recuentos; los NPZ contienen arrays numericos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: ventana de observacion de 6 ticks (100 ms a 60 Hz; excluye latencia de controlador y pantalla) |
| Tipos de cuantizacion | No disponible (inferencia en NumPy; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (`en`) en documentacion; el modelo no procesa lenguaje |
| Licencia | MIT (`Copyright © 2026 Matt Steele`) |
| Formato de pesos | 16 ficheros NPZ con arrays numericos y *pickle* deshabilitado (`architecture.json` documenta formas, tipos y digests) |

## Arquitectura y entrenamiento

La politica se compone de dos MLP residuales que proyectan posiciones y velocidades de ambos luchadores seis ticks hacia adelante antes de aplicar las reglas y predictores originales de `pass21`. La rama self toma 269 entradas (incluyendo las ultimas seis ordenes pedidas), la rama del oponente 227, ambas con anchos ocultos 128-128-64 y cuatro salidas. El resto del estado se mantiene retardado. Las primeras seis peticiones son neutrales y las decisiones posteriores usan entradas del tick t-6.

El autor documenta ademas tres redes de entorno (world networks) que pronostican movimiento y eventos de combate con 52 salidas cada una, y tres redes de accion que puntuan 16 movimientos con seis salidas por movimiento; ambos ensembles tienen anchos ocultos 192, 192, 96. Estimaciones aprendidas adicionales y reglas escritas a mano eligen y temporizan las acciones. La implementacion de inferencia esta en `bot/counterplay`.

El ajuste del observador uso 1.200 partidas CPU de entrenamiento, 144 de desarrollo, 144 de test y 144 de transferencia, separadas por sesion de grabacion. El entrenamiento adicional empleo stocks automatizados Mario contra CPU. Las variantes comparten componentes originales de `pass21` y pueden compartir partidas de entrenamiento. El paquete reproducido igualo las 9.031 peticiones de boton y palanca registradas en tres stocks cerrados de evaluacion, como control de fidelidad de implementacion; no se publican grabaciones crudas ni datasets de entrenamiento.

## Capacidades

- Generacion de comandos de control (boton y palanca) para un luchador en *Super Smash Bros. Ultimate* offline.
- Proyeccion de posiciones y velocidades de ambos luchadores seis ticks hacia adelante para compensar retardo de observacion.
- CLasificacion de 16 movimientos con puntuaciones por accion y seleccion/temporizacion mediante estimaciones aprendidas y reglas.
- Pronostico de eventos de combate por tres world networks (52 salidas cada una).
- Observacion aislada del oponente: la verificacion incluida modifica campos privados del controlador del oponente para comprobar aislamiento de entradas.
- Modo de reproduccion offline (`replay`) sobre un journal continuo FMAP v121 para simular comandos sobre observaciones fijas.
- Modo de juego en directo (`play`) contra un bridge `libultimate` local, limitado a offline y a un stock.
- Sin capacidades de lenguaje, vision, audio ni tool calling: no es un modelo de proposito general.

## Casos de uso

- Investigacion de RL con retardo de observacion: permite reproducir una politica que proyecta el estado seis ticks hacia adelante y comparar variantes con y sin compensacion de latencia sobre journals FMAP v121.
- Evaluacion automatizada de bots: el subcomando `replay` simula comandos sobre observaciones fijas para medir fidelidad de implementacion sin conectar a una partida y sin intervencion manual.
- Control en directo en un entorno de laboratorio autorizado: el subcomando `play` envia entradas al puerto P1 mediante el bridge `libultimate` en partidas offline de un stock, util para pruebas comparativas controladas.
- Auditar aislamiento de informacion del oponente: el test `verify` altera campos privados del contrario y confirma que la politica no filtra informacion no permitida; util como caso practico de validacion de agentes.
- Despliegue ligero y auditable: la inferencia en NumPy con NPZ y *pickle* deshabilitado permite ejecutar el bot en un entorno Python sin dependencias de deep learning, apropiado para entornos restringidos.
- Reproducibilidad de agentes RL: los digests de `architecture.json` permiten verificar integridad de pesos y formas antes de lanzar experimentos.
- Estudio de robustez ante latencia: la ventana de seis ticks (100 ms a 60 Hz) sirve como caso de estudio de degradacion de politicas cuando solo parte del estado esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta resultados de partidas, no de benchmarks estandar:

| Prueba | Resultado | Contexto |
|---|---|---|
| Pilot blocks a cuatro bandas (completo) | 4 victorias de 10 bloques completos | Control congelado de seis ticks: 4 de 10; se programaron 12 bloques |
| Replicacion de peticiones registradas | 9.031 peticiones de boton y palanca reproducidas | Tres stocks cerrados de evaluacion |
| Bots de la familia (referencia) | Counterplay Mario `pass21`: 36/39 (92,3%) vs. CPU nivel 9; Tuned: 31/41 (75,6%) vs. CPU nivel 9 | Pruebas separadas de un stock contra CPUs nivel 9 en Battlefield |

Estas fracciones de victoria proceden de estudios con muestras distintas y no constituyen una clasificacion comun, segun el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la inferencia es NumPy sobre arrays NPZ de un repositorio de 0,0 GB, por lo que no requiere GPU.
- GPU recomendadas: no aplica; no se documenta requisito de GPU.
- Cabe en GPU de consumo: si, al no requerir aceleracion; no se especifican modelos concretos.
- Opciones de despliegue: ejecucion directa con Python 3.12 (`python -m pip install -r requirements.txt`, `python -B -m bot verify`, `python -B -m bot replay`, `python -B -m bot play`), con bridge `libultimate` para juego en directo y journal FMAP v121 continuo. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la ventana de seis ticks equivale a 100 ms a 60 Hz como ajuste de simulacion y excluye latencia de controlador, pantalla y otras fuentes. El autor indica que cuerpos ausentes y cambios de personaje pueden interrumpir la inferencia retardada.

## Comparativa con modelos similares

| Modelo | Enfoque | Retardo de observacion | Licencia | Resultado documentado |
|---|---|---|---|---|
| `msteele3/smash-counterplay-pose` (este modelo) | Dos MLP residuales de proyeccion, inferencia NumPy | Seis ticks (100 ms) | MIT | 4/10 bloques piloto completos; 4/10 en control congelado |
| `msteele3/smash-counterplay` (Counterplay Mario, `pass21`) | Bot original, sin retardo anadido | Ninguno | No indicada en la informacion disponible | 36/39 (92,3%) vs. CPU nivel 9 |
| `msteele3/smash-counterplay-tuned` (Tuned) | Variante para 100 ms de retardo | 100 ms | No indicada en la informacion disponible | 31/41 (75,6%) vs. CPU nivel 9 |

Los tres pertenecen a la coleccion `smash-rl-counterplay` del mismo autor y comparten componentes; no se han identificado alternativas externas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; las pruebas se limitan a CPUs nivel 9 en Battlefield y a combates de un stock.
- Riesgo de alucinacion: no aplica en sentido generativo; el riesgo equivalente es de prediccion erronea de movimiento o eventos de combate, no cuantificado.
- Limitaciones de contexto o idioma: solo hay ventana de seis ticks; el resto del estado permanece retardado. El modelo esta orientado al idioma `en` en documentacion. Cuerpos ausentes y cambios de personaje pueden interrumpir la inferencia retardada.
- Requisitos de entorno: solo funciona con un setup offline autorizado de Ultimate 1.0.0 y datos continuos FMAP v121; una ventana de emulador aislada o un JSONL compacto no bastan. Requiere bridge `libultimate` operativo y un unico escritor en la carpeta con `current-run.bin` activo.
- Restricciones de licencia: el codigo, pesos y parametros se publican bajo MIT, pero el software del juego y otros derechos de terceros quedan fuera de la licencia. Proyecto independiente sin afiliacion con Nintendo. Las atribuciones de etiquetas de movimiento figuran en `THIRD_PARTY_NOTICES.md`.
- Caveats de produccion: las metricas son historicas, de estudios separados y no comparables; no establecen rendimiento frente a humanos. No se publican grabaciones crudas ni datasets. El subcomando `play` intenta liberar las entradas al finalizar, pero si el bridge deja de responder hay que detener la sesion y comprobar si quedan entradas retenidas. Uso exclusivamente offline.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de estabilidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/msteele3/smash-counterplay-pose
- Counterplay Mario (`pass21`): https://huggingface.co/msteele3/smash-counterplay
- Counterplay Tuned: https://huggingface.co/msteele3/smash-counterplay-tuned
- Coleccion `smash-rl-counterplay`: https://huggingface.co/collections/msteele3/smash-rl-counterplay-6b2d8a7770350b9df5cc33e0
- Inventario de tensores (relativo al repo): `architecture.json`
- Implementacion de inferencia (relativa al repo): `bot/counterplay`
- Licencia (relativa al repo): `LICENSE` (MIT)
- Avisos de terceros (relativo al repo): `THIRD_PARTY_NOTICES.md`
