# cagataydev/microduck-arena-camber

## Resumen
Camber es una política de control entrenada para la competición MicroDuck Arena, especializada en la prueba de simulación de 2 m Roller Sprint. El modelo lo publica el usuario cagataydev como un merge derivado de jrubiosainz/microduck-game-roller y se distribuye como un grafo ONNX autocontenido, no como un modelo de lenguaje. Su función es generar comandos de control a 50 Hz para un robot simulado con patines pasivos, optimizando el tiempo de carrera en las cinco salidas estándar del circuito.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de robótica de simulación que documenta una mejora de rendimiento sobre su modelo base. En las cinco salidas oficiales registra una media de 1,007 s con 5/5 finalizaciones, frente a los valores de la política inicial (en torno a 1,02-1,055 s). Sin embargo, el propio autor advierte de que esa mejora no se transfiere a salidas no vistas: en un panel de 1.024 salidas adicionales obtiene 1,681 s de media y 1.018/1.024 finalizaciones, idéntico a su entrada anterior Keel.

El modelo incorpora un controlador PPO de reserva para estados fuera de distribución y un mecanismo de reconstrucción reproducible del grafo ONNX a partir de los archivos fuente incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica simulada: grafo ONNX basado en realimentación (gravedad proyectada, posición articular y acción previa) más controlador PPO de reserva ("Snap PPO") |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control; ventana de observación no especificada) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documentan niveles de cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), con archivos de reconstrucción en `source/` (NumPy 2.4.1, ONNX 1.23.0) |

Especificaciones adicionales documentadas: frecuencia de control de 50 Hz, 14 objetivos articulares por paso, comando de avance seleccionado de 0,30 m/s, pipeline `robotics`, librería `microduck`, tamaño del repositorio 0,0 GB, 53 descargas, 0 likes.

## Arquitectura y entrenamiento
Camber no es una red neuronal de gran tamaño documentada en profundidad, sino una política de control que combina un grafo ONNX que actúa como realimentación de cuerpo completo en estados próximos a las observaciones de entrenamiento, y un controlador PPO separado (denominado Snap PPO) para estados no familiares. La observación del grafo incluye gravedad proyectada, posición articular y acción previa. El controlador emite objetivos articulares a 50 Hz (14 objetivos por paso) dentro de los límites del servo.

El entrenamiento parte de las trayectorias de jrubiosainz/microduck-game-roller (Apache 2.0) y se ha refinado mediante optimización de la realimentación de contacto de cuerpo completo y del instante de saturación de motores, usando Keel y ramas de búsqueda previas como condiciones iniciales. El criterio de selección fue el tiempo total de carrera, y se emplearon las cinco salidas estándar en el entrenamiento. En patines pasivos se compararon dobles empujes con brazadas en tijera coordinadas a distintas cadencias. Las acciones entrenadas y el grafo se pueden reconstruir ejecutando `python source/rebuild.py`, que verifica el SHA-256 del ONNX frente a la evaluación. Las métricas de movimiento comparan la política inicial (Apple silicon) con la reentrenada (Linux): por ejemplo, la salida 1 pasa de 1,055 s a 1,015 s con 76 pasos de control actualizados y 1.016 objetivos, y la salida 3 de 1,020 s a 0,995 s con 74 pasos y 760 objetivos.

## Capacidades
- Control de locomoción en simulación para un robot con patines pasivos en la prueba Roller Sprint de 2 m.
- Generación de comandos de control a 50 Hz con 14 objetivos articulares por paso y comando de avance de 0,30 m/s.
- Realimentación de cuerpo completo basada en gravedad proyectada, posición articular y acción previa.
- Controlador PPO de reserva para estados fuera de distribución (evaluado sobre 256 salidas adicionales).
- Finalización fiable en las cinco salidas estándar: 5/5 finalizaciones, media de 1,007 s.
- Reproducibilidad bit a bit del grafo mediante script de reconstrucción con comprobación SHA-256.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües: es una política numérica de robótica.

## Casos de uso
- Investigación en control de locomoción con patines pasivos: Camber sirve como referencia reproducible para comparar estrategias de empuje (dobles empujes frente a brazadas en tijera) usando los archivos `evaluation.json` y `replication.json` incluidos.
- Evaluación de políticas en simulador Linux: el repositorio ofrece un conjunto ya ejecutado de 256 salidas de validación (256/256 finalizaciones, media de 1,457 s) útil como línea base para pruebas de generalización.
- Competición MicroDuck Arena: el modelo está preparado para presentarse al circuito de competición alojado en el Space de Pollen Robotics, con una puntuación oficial registrada y una revisión concreta congelada del repositorio.
- Estudio de fallos y estabilidad: los datos del autor muestran que, tras la línea de meta, la inclinación supera los 60° de forma sostenida en 5/5 ejecuciones con el comando mantenido y 5/5 tras soltarlo; ese comportamiento sirve para analizar fases posteriores a la carrera y diseñar criterios de parada.
- Reconstrucción y auditoría de grafos ONNX: el script `source/rebuild.py` permite reconstruir el grafo y verificar su integridad criptográfica, un flujo útil para pipelines de auditoría de artefactos de robótica.
- Integración en simuladores de terceros derivados de microduck_rl: al ser una política ONNX autocontenida y con manifest y checksums, se puede cargar en entornos de evaluación compatibles con la observación documentada.

## Benchmarks y rendimiento

| Metrica | Camber | Keel | Lider en test time |
|---|---:|---:|---:|
| Resultado oficial en Arena (s) | 1,0070 | 1,0090 | 0,8820 |
| Media en salidas adicionales (s) | 1,6808 | 1,6808 | 2,0221 |
| Mediana en salidas adicionales (s) | 1,4500 | 1,4500 | 1,2650 |
| Finalizaciones en salidas adicionales | 1.018 / 1.024 | 1.018 / 1.024 | 1.004 / 1.024 |

Datos adicionales de evaluación:
- Cinco salidas estándar en Linux: 1,007 s de media y 5/5 finalizaciones (fuente de la puntuación oficial).
- Validación separada: 256/256 finalizaciones con media de 1,457 s.
- En Apple silicon el grafo terminó 64/64 salidas adicionales.
- Comparativa por salida (política inicial en Apple silicon frente a reentrenada en Linux): salida 1 de 1,055 a 1,015 s; salida 2 de 1,055 a 1,020 s; salida 3 de 1,020 a 0,995 s; salida 4 de 1,035 a 0,995 s; salida 5 de 1,035 a 1,010 s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de lenguaje. Camber y Keel obtuvieron puntuaciones idénticas en todas las salidas adicionales.

## Requisitos de hardware
- Inferencia de CPU: el repositorio indica una ejecución de grafo ONNX completa en Apple silicon, sin GPU, por lo que es viable en CPU convencional.
- Las pruebas oficiales y la validación se realizaron en Linux; las referencias iniciales se midieron en Apple silicon.
- VRAM estimada: no disponible (sin datos de tamaño del grafo ni de dependencias aceleradas; el repositorio declara 0,0 GB).
- GPU recomendadas: no especificadas; el modelo no requiere GPU según la documentación.
- Despliegue: ejecución del grafo ONNX mediante librería `microduck`, con reconstrucción vía `source/rebuild.py` (NumPy 2.4.1 y ONNX 1.23.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no documentados como métricas de inferencia; se indica una frecuencia de control de 50 Hz, 14 objetivos por paso, 75-76 pasos de control por salida en la comparativa y tiempos de carrera de 1,007 s de media.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial (s) | Media en salidas extra (s) | Finalizaciones extra | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Camber | Política ONNX + PPO de reserva | 1,0070 | 1,6808 | 1.018 / 1.024 | Apache 2.0 | Hugging Face (cagataydev) |
| Keel | Política de la entrada anterior del mismo autor | 1,0090 | 1,6808 | 1.018 / 1.024 | No disponible en la información proporcionada | Hugging Face (cagataydev) |
| Lider en test time | Política participante en la Arena | 0,8820 | 2,0221 | 1.004 / 1.024 | No disponible | Space de Pollen Robotics |
| jrubiosainz/microduck-game-roller | Modelo base upstream | No aplica (es el punto de partida) | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Modelo exclusivo de simulación: el autor señala explícitamente que debe mantenerse fuera de hardware físico. Tras la línea de meta, la inclinación supera los 60° de forma sostenida en 5/5 ejecuciones, tanto manteniendo el comando como tras soltarlo.
- Sobreajuste a las salidas de competición: las cinco salidas estándar participaron en la optimización. En 1.024 salidas adicionales la media es de 1,681 s (frente a 1,007 s), y el rendimiento coincide exactamente con Keel, por lo que la mejora no se generaliza.
- Inestabilidad documentada: la model card indica que la política puede volcar inmediatamente después de cruzar la línea.
- El comando de avance seleccionado (0,30 m/s) es una entrada de control, no una velocidad real medida.
- Ausencia de idiomas, parámetros totales, cuantizaciones y benchmarks convencionales: no es un modelo de lenguaje ni de visión, y no debe evaluarse con las métricas habituales de esas categorías.
- Riesgo en competición: los datos de generalización proceden de paneles sin puntos de Arena; solo la Arena establece la puntuación oficial.
- Diferencias de plataforma: las mediciones iniciales son de Apple silicon y las reentrenadas de Linux, lo que introduce una variable de entorno en las comparativas de tiempo.
- Uso comercial: la licencia del modelo es Apache 2.0, pero el vídeo local está bajo CC BY-NC-SA 4.0 y el marco de entrenamiento y la geometría simulada pertenecen a Pollen Robotics; conviene revisar los términos de su reto antes de reutilizar esos materiales.
- Dependencias de reconstrucción muy concretas (NumPy 2.4.1 y ONNX 1.23.0); otras versiones pueden invalidar la comprobación SHA-256.

## Enlaces
- Repositorio del modelo: https://huggingface.co/cagataydev/microduck-arena-camber
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller/tree/4fd7158ff64d394d0765a47ed6bc18298298e195
- Entrada anterior (Keel): https://huggingface.co/cagataydev/microduck-arena-keel
- Revisión de competición congelada: https://huggingface.co/cagataydev/microduck-arena-camber/tree/876db2cf21064a6ae83833046af13519eeff56af
- Arena de MicroDuck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repetición oficial de Camber: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABSR713RNF25MAAW5ZW
- Repetición de Keel: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABRJPW6D3YKNYQ9A2YJ
- Repetición del líder en test time: https://pollen-robotics-microduck-arena.hf.space/#/r/01MA5R4BVYZQSJ7HPYGJKS
- Marco de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Licencia de uso: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Artefactos del repositorio: `policy.onnx`, `manifest.json`, `evaluation.json`, `official.json`, `replication.json`, `field-check.json`, `film.json`, `SHA256SUMS`, `NOTICE`, `LICENSE`, vídeos `preview.mp4`, `replay.mp4` y `race.mp4` (rutas relativas a la raíz del repositorio).
