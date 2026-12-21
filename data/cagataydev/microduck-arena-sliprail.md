# cagataydev/microduck-arena-sliprail

## Resumen

Sliprail es una política de control (policy) para robótica simulada, publicada por el usuario cagataydev dentro del entorno MicroDuck Arena. Se trata de un modelo derivado por merge y ajuste fino a partir de `jrubiosainz/microduck-game-roller`, especializado en la prueba de 2 metros Roller Sprint sobre las cinco salidas de puntuación estándar. No es un modelo de lenguaje: es un controlador exportado en ONNX que genera comandos motores a 50 Hz para un robot simulado en MuJoCo.

El modelo resuelve un problema muy concreto de robótica simulada: recorrer el circuito estándar lo más rápido posible manteniendo el equilibrio. Combina secuencias de movimiento optimizadas offline con un controlador PPO de respaldo que actúa en estados no familiares. Su resultado oficial en la Arena es de 1,012 s con 5/5 llegadas a meta, y en validación independiente sobre 256 salidas registró 254/256 llegadas con una mediana de 1,450 s.

Es relevante ahora porque ilustra un patrón habitual en robótica simulada: políticas híbridas que mezclan trayectorias optimizadas con control reactivo aprendido, empaquetadas en un grafo ONNX reproducible y verificable mediante checksums. El repositorio incluye los archivos de reconstrucción (`source/rebuild.py`), manifiestos y datos de evaluación, lo que facilita la auditoría y la reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política híbrida: secuencias de movimiento optimizadas + controlador PPO de respaldo, exportada como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; observaciones por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (según LICENSE y NOTICE del repositorio) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política parte del modelo base `jrubiosainz/microduck-game-roller` (Apache 2.0), del que hereda el enfoque y los primeros pasos de locomoción. Sobre esas trayectorias iniciales se optimizaron las secuencias motoras restantes en MuJoCo, ejecutando el entrenamiento en Hugging Face Jobs. La optimización varía 14 objetivos articulares (joint targets) a través de ventanas solapadas, con selección basada en tiempo de llegada, orientación del tronco y holgura respecto al suelo sobre las cinco salidas estándar.

El grafo ONNX exportado combina las nuevas secuencias con un controlador de realimentación para el roller, adaptado de una ejecución previa de PPO del autor (Burst PPO). El controlador compara gravedad proyectada, ángulos articulares y acción previa frente a observaciones registradas: si la distancia ponderada es inferior a 0,003, aplica la acción motora correspondiente; en cualquier otro estado recurre a PPO. El controlador opera a 50 Hz y fija 14 objetivos por paso. La política no recibe semilla como entrada. Las salidas estándar formaron parte del entrenamiento, mientras que la media de validación se calcula sobre un conjunto separado e incluye todas las penalizaciones por tiempo agotado.

## Capacidades

- Control motor en simulación MuJoCo para el robot MicroDuck en la prueba Roller Sprint de 2 m.
- Generación de 14 objetivos articulares por paso a 50 Hz.
- Control reactivo de respaldo mediante PPO en estados no cubiertos por las trayectorias optimizadas.
- Ejecución determinista sin entrada de semilla.
- Exportación a ONNX con reconstrucción reproducible mediante `source/rebuild.py` (NumPy 2.4.1 y ONNX 1.23.0) y verificación de SHA-256.
- No soporta tool calling, agentes, capacidades multilingües ni visión: es una política de control, no un modelo de propósito general.

## Casos de uso

- Evaluación comparativa en MicroDuck Arena: la política puede enviarse directamente a la Arena para medir su tiempo oficial sobre las cinco salidas estándar (1,012 s, 5/5 llegadas), lo que permite compararla con otras políticas del mismo evento.
- Investigación en control híbrido: sirve como referencia para estudiar la combinación de trayectorias optimizadas offline con un controlador PPO de respaldo y analizar cómo se reparte la autoridad entre ambos componentes.
- Reproducción y auditoría de políticas: el repositorio incluye `rebuild.py`, `manifest.json`, `evaluation.json` y `SHA256SUMS`, lo que permite reconstruir el grafo ONNX y verificar su integridad, un caso de uso útil en pipelines de validación de artefactos.
- Benchmark de locomoción simulada: puede usarse como línea base en experimentos de optimización de trayectorias en MuJoCo, comparando tiempos de llegada, orientación del tronco y holgura respecto al suelo.
- Validación estadística de políticas: los datos de `leader-check.json` y `comparison.json` (1.024 y 256 salidas nuevas, bootstrap apareado con 10.000 remuestreos) sirven como ejemplo de metodología para comparar políticas con intervalos de confianza.
- Formación y docencia en robótica simulada: el caso ilustra el ciclo completo de una política de competición, desde el modelo base hasta la exportación ONNX, la evaluación y la comparación con el líder del evento.

## Benchmarks y rendimiento

| Política | Resultado oficial | Llegadas (1.024 salidas) | Mediana en éxitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| Sliprail (cagataydev) | 1,012 s | 1.018/1.024 | 1,450 s | 1,682 s |
| Líder del evento (jrubiosainz) | 0,882 s | 1.010/1.024 | 1,260 s | 1,793 s |

| Política | Puntuación estándar | Llegadas (256 salidas) | Mediana | Todas las salidas |
|---|---:|---:|---:|---:|
| Slingshot | 1,420 s | 255/256 | 2,305 s | 2,455 s |
| Sliprail | 1,012 s | 254/256 | 1,450 s | 1,757 s |

Datos adicionales de rendimiento:

- Validación previa al envío en Linux: 1,012 s sobre las cinco salidas estándar, 5/5 llegadas; comando forward seleccionado de 0,30 m/s.
- Validación separada: 256/256 llegadas con media de 1,456 s.
- En Apple silicon: 64/64 salidas adicionales completadas.
- Comparación independiente frente al líder: diferencia media estimada de +0,111 s a favor de Sliprail, con intervalo bootstrap apareado del 95 % de -0,226 a +0,452 s (incluye cero, por lo que la diferencia media es inconcluyente).
- Cada fallo cuenta como 40 s en las métricas con penalizaciones.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es un grafo ONNX pequeño, por lo que la inferencia no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo está pensado para ejecutarse en CPU dentro del simulador. Se documentan ejecuciones en Linux x86-64 y en Apple silicon.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se especifican requisitos mínimos.
- Opciones de despliegue: ejecución del grafo ONNX con ONNX Runtime dentro del runner de la Arena (Arena runner 5 en Linux), o reconstrucción local con `python source/rebuild.py` usando NumPy 2.4.1 y ONNX 1.23.0.
- Latencia y throughput: el controlador opera a 50 Hz y fija 14 objetivos por paso; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial | Llegadas (256 salidas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Sliprail | Política híbrida (secuencias + PPO) | 1,012 s | 254/256 | Apache 2.0 | Hugging Face |
| Slingshot | Política de la misma familia | 1,420 s | 255/256 | no disponible | Hugging Face |
| microduck-game-roller (base) | Política base | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Líder del evento (jrubiosainz) | Política de competición | 0,882 s | 1.010/1.024 (en 1.024 salidas) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en el sentido de modelos de lenguaje; la política está sobreajustada a las cinco salidas estándar, que formaron parte del entrenamiento.
- Riesgo de alucinación: no aplica; el riesgo equivalente es el fallo de control en estados no familiares, mitigado parcialmente por el controlador PPO de respaldo.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. La política no recibe semilla como entrada.
- Restricciones de licencia: Apache 2.0 según el repositorio, pero la información de Hugging Face marca la licencia como "no disponible"; conviene verificar el archivo LICENSE antes de uso comercial.
- Caveats para producción: es una política "simulation only"; el autor advierte de que la política puede volcar inmediatamente después de cruzar la línea en el circuito estándar. La comparación con el líder del evento es no oficial y su intervalo de confianza incluye cero. La puntuación oficial solo la fija la Arena.
- El modelo base debe atribuirse según NOTICE; el repositorio incluye la atribución completa y los cambios realizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-sliprail
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller
- Arena de MicroDuck: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABERGKVGA4Q07E7C94E
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-sliprail/tree/c1439bd03110a322b7d5ee1a2787d167a13c1b08
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-sliprail/blob/main/policy.onnx
- Archivos de reconstrucción: https://huggingface.co/cagataydev/microduck-arena-sliprail/tree/main/source
- Política Slingshot: https://huggingface.co/cagataydev/microduck-arena-slingshot
