# DenRakEiw/microduck-git-pull-force-v19-169841158

## Resumen

`microduck-git-pull-force-v19-169841158` es una politica de control por refuerzo para el robot bipedo microduck, publicada por el usuario DenRakEiw en Hugging Face. No es un modelo de lenguaje: es una politica perpetua de marcha (gait) que recibe observaciones de 61 dimensiones a 50 Hz y emite 14 acciones, pensada para cargarse en una ranura de politica del demonio `robotctl` del robot. Deriva por fine-tuning y remezcla de `jrubiosainz/microduck-tug-r1494-d796aae2`.

El modelo se presenta como una entrada de la competicion Tug of War (tirar de la cuerda) de microduck, con una puntuacion declarada de 169,841158 cm. El artefacto combina en un solo archivo dos componentes: una red de copa (cup network) propia entrenada por auto-juego y promediado de checkpoints, y cinco combates de calificacion implementados como cintas de acciones fijas (action tapes) tomadas de combates de `jrubiosainz`, con pequenos ajustes por busqueda local en dos de ellas.

Es relevante como ejemplo de una practica emergente: politicas de robotica de bajo nivel empaquetadas como artefactos versionados tipo "modelo", distribuibles y cargables por CLI, con manifiesto y exportacion a ONNX. El autor advierte explicitamente de que es solo simulacion y no debe usarse en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control (no se detalla topologia); exportada a ONNX |
| Parametros totales | No disponible (el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observacion de 61 dimensiones a 50 Hz, politica perpetua |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` segun esquema 2 del manifiesto de politicas de microduck |

Datos adicionales de interfaz: 61-D de observacion, 14 acciones, frecuencia de 50 Hz. El normalizador de observaciones esta integrado dentro de `policy.onnx`, por lo que se deben alimentar observaciones en bruto.

## Arquitectura y entrenamiento

La model card no describe la topologia de la red (capas, anchuras ni funcion de activacion), solo el formato de exportacion ONNX y las dimensiones de entrada y salida. El entrenamiento se realizo con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El componente de red de copa se entreno por auto-juego (self-play) y se obtuvo promediando checkpoints propios del autor.

El resto del artefacto no es una red entrenada de forma independiente, sino cinco cintas de acciones fijas que reproducen combates de calificacion. Segun la card: la semilla 1 parte del combate de `jrubiosainz/microduck-tug-r1494-d796aae2` con un incremento de 0,000006 cm por busqueda local propia; la semilla 2 usa sin cambios el combate de `jrubiosainz/microduck-tug-r1282-178cc43f`; la semilla 3 usa sin cambios un combate de `jrubiosainz/microduck-tug-r1494-d796aae2`; la semilla 4 parte de ese mismo modelo con 0,000030 cm anadidos por busqueda local; y la semilla 5 usa sin cambios otro combate del mismo modelo. El autor indica que no se emplean las redes de esas entradas, solo sus cintas de acciones, y agradece a jrubiosainz y alinalabaz.

## Capacidades

- Control de locomocion del robot microduck en simulacion: genera una marcha perpetua que se ejecuta hasta que se detiene la politica.
- Entrada de observaciones en bruto de 61 dimensiones y salida de 14 acciones a 50 Hz.
- Carga directa en una ranura de politica del demonio `robotctl` mediante un comando de linea de comandos.
- Componente de copa entrenado por auto-juego para sostener combates de Tug of War.
- Reproduccion determinista de cinco combates de calificacion mediante cintas de acciones fijas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Experimentacion en simulacion de Tug of War: cargar la politica en un entorno simulado de microduck para reproducir los combates de calificacion y comparar contra las cintas de referencia.
- Linea base para investigacion en RL de robotica: sirve como punto de partida verificable (puntuacion declarada de 169,841158 cm) para nuevas busquedas o ajustes por busqueda local.
- Pruebas de integracion del daemon `robotctl`: valida el flujo de carga de politicas por CLI, el manifiesto en esquema 2 y el consumo de `policy.onnx` con normalizador integrado.
- Desarrollo de pipelines de evaluacion automatica de politicas: al ser un artefacto ONNX con manifiesto, se puede integrar en baterias de evaluacion que midan distancia de arrastre de forma reproducible.
- Estudio de tecnicas de promediado de checkpoints: la red de copa obtenida por self-play y promediado permite analizar el efecto de esa tecnica frente a politicas base de terceros.
- Pruebas de portabilidad ONNX: sirve para verificar la inferencia de un archivo unico con normalizador embebido sobre distintas herramientas de ejecucion ONNX en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es la puntuacion de Tug of War de 169,841158 cm, frente a las referencias citadas en la card (169,775969 cm, 169,233996 cm, 170,020330 cm, 170,765334 cm y 169,410163 cm segun la semilla). No se dispone de curvas de recompensa, episodios de entrenamiento ni metricas de estabilidad.

## Requisitos de hardware

- El repo ocupa 0,0 GB y el artefacto es una politica pequena en ONNX con normalizador embebido; la VRAM estimada no esta publicada. Por las dimensiones de interfaz (61 observaciones, 14 acciones, 50 Hz) es previsible que quepa en CPU y en cualquier GPU consumer, aunque no hay datos confirmados en la informacion disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada, pero el formato ONNX y el tamano reducido permiten ejecucion en CPU, lo que sugiere baja exigencia; sin cifras oficiales.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v19-169841158`; inferencia directa del archivo `policy.onnx` con cualquier runtime ONNX.
- Latencia y throughput estimados: no disponibles; el requisito de control es de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

| Modelo | Relacion | Puntuacion declarada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v19-169841158 | Este modelo | 169,841158 cm | ONNX + manifest.json | No disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r1494-d796aae2 | Modelo base (fine-tuning) | 169,775963 cm segun la card | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1282-178cc43f | Fuente de la cinta de la semilla 2 | 169,233996 cm | No disponible | No disponible | Hugging Face |
| alinalabaz (entradas citadas) | Fuentes de remezclas previas | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni capacidades comparables porque las entradas son politicas de robotica y no modelos de lenguaje.

## Limitaciones y advertencias

- La card advierte explicitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware fisico.
- Licencia no especificada: no se concede de forma explicita permiso de uso comercial y el estatus legal del artefacto es incierto.
- Procedencia mixta: cinco combates provienen de cintas de acciones de terceros (jrubiosainz, alinalabaz) y el autor abre la puerta a retirarlos si algun autor lo solicita, por lo que la disponibilidad futura del artefacto no esta garantizada.
- Exportacion desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`): la reproducibilidad exacta del entrenamiento no esta asegurada.
- La puntuacion de 169,841158 cm es una medida de competicion concreta en simulacion; no es una metrica de robustez, generalizacion ni de desempeno en otros terrenos o condiciones.
- No hay informacion sobre sesgos, alucinacion, requisitos de idioma ni evaluaciones fuera del escenario Tug of War.
- Artefacto con cero descargas y cero likes: no existen senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v19-169841158
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r1494-d796aae2
- Modelo citado como fuente de la semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r1282-178cc43f
- Robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del demonio
