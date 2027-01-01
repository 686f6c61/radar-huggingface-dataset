# jrubiosainz/microduck-sock-heist-relay125-remix-4e239269

## Resumen
microduck-sock-heist-relay125-remix es una política de control robótico en simulación publicada por jrubiosainz como participación en el evento Microduck Arena 6 m Sock Heist. Se distribuye en formato ONNX dentro del ecosistema `microduck` y está pensada para su uso con el runner oficial de la Arena, no como controlador de un robot físico. La model card advierte explícitamente de que solo funciona con los cinco arranques oficiales del evento y no es un "walker" general.

La política es un remix construido a partir de cinco entradas propias anteriores (relay105 a relay109) y de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`. La primera pierna de cada semilla procede de esas entradas previas con ajustes propios; la segunda pierna la ejecuta una política entrenada por el autor con PPO en una réplica exacta del simulador de la Arena, primero entrenada en velocidad sobre el Sprint de 2 m y después en el propio evento.

El resultado declarado es un tiempo medio de 4,305 s en las cinco semillas oficiales, entre 20 ms y 70 ms más rápido que las entradas de las que parte. La relevancia es acotada: no aporta arquitectura ni datos de entrenamiento públicos, y los propios autores indican que las fuentes no declaran licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control entrenada con PPO; se distribuye como grafo ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no aplica) |
| Licencia | No disponible (las fuentes no declaran licencia y el autor no relicencia) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la política | 4e239269b7837a0edea4dffc90fac11835ff8fbee2d91f39a0bd1a5e7d0aced1 |

## Arquitectura y entrenamiento
La model card no describe la arquitectura de red (capas, dimensiones ni número de parámetros). Sí detalla el proceso de entrenamiento de la segunda pierna: aprendizaje por refuerzo con PPO en una copia exacta del simulador de la Arena. El entrenamiento partió de la red de locomoción incluida por dafrost22 en `rosscomp-sprint-get-your-own-policy`, se optimizó primero para velocidad en el Sprint de 2 m y después se afinó para el evento completo, desde el círculo de luz roja hasta la meta.

La primera pierna de cada semilla proviene de entradas anteriores del autor (`sock-heist-relay105` a `relay109`), con cambios menores introducidos por su propia búsqueda. Además, la idea de la consulta por fila más cercana (nearest-row lookup) se atribuye a `a1rb4Ck/microduck-heist`. No hay información sobre composición del dataset, número de pasos de entrenamiento, hiperparámetros ni uso de técnicas como RLHF o DPO, que no aplican a este tipo de política.

## Capacidades
- Replay de acciones grabadas sobre los cinco arranques oficiales del evento Sock Heist.
- Ejecución de la primera y segunda pierna de cada semilla con los tiempos declarados en la tabla de resultados.
- Locomoción entrenada específicamente para el Sprint de 2 m y para el recorrido del evento.
- Inferencia mediante ONNX Runtime en Linux x86_64.
- Unidad de las fuentes: cada entrada de la que deriva la primera pierna.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso
- Replicación de resultados en la Arena: ejecutar la política con el runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para reproducir el tiempo medio de 4,305 s y verificar el SHA-256 publicado.
- Banco de pruebas de pipelines de evaluación en robótica simulada: usar la política como entrada fija y medir la variabilidad de tiempos y trazas en infraestructura propia.
- Punto de partida para entrenamiento con PPO: la política puede servir como semilla inicial para quien quiera afinar en el simulador de la Arena con los mismos cinco arranques.
- Estudio de técnicas de búsqueda de hiperparámetros: la model card indica que los ajustes de la primera pierna proceden de búsqueda propia, lo que la convierte en un ejemplo trazable de mejora incremental entre relés.
- Comparación de tiempos entre versiones del linaje: las cinco semillas permiten contrastar las mejoras de 20 ms a 70 ms frente a relay105-109 en condiciones idénticas.
- Integración como componente en un benchmark de políticas de locomoción simulada: el formato ONNX facilita la carga desde Python con ONNX Runtime sin dependencias del framework original.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Entrada de la que parte | Mejora declarada |
|---|---:|---|---:|
| 1 | 4,135 | sock-heist-relay108-remix-0905fbb0 | 20 ms |
| 2 | 4,605 | sock-heist-relay107-remix-38ba9b35 | 60 ms |
| 3 | 4,200 | sock-heist-relay108-remix-0905fbb0 | 70 ms |
| 4 | 4,275 | sock-heist-relay106-remix-787c8f8a | 55 ms |
| 5 | 4,310 | sock-heist-relay105-remix-13d5f32a | 60 ms |
| Media | 4,305 | — | — |

Medición declarada dos veces en Linux x86_64 con el runner 5 de la Arena, obteniendo los mismos tiempos y la misma traza. Existe el fichero `x86-replay-receipt.json` como comprobante. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de modelo).

## Requisitos de hardware
- El repositorio ocupa 0,0 GB según Hugging Face, lo que indica un artefacto ONNX muy pequeño; no se publica el tamaño exacto.
- No se especifica VRAM ni requisitos de memoria; el entorno de referencia documentado es Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Al ejecutarse con ONNX Runtime sobre CPU, es compatible con prácticamente cualquier máquina, incluidas GPU de consumo; no hay recomendación explícita de A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime dentro del runner de la Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control.
- La latencia por paso no está publicada; el tiempo de 4,305 s corresponde al recorrido completo del episodio, no a inferencia por paso.
- Para simular el entorno hace falta MuJoCo 3.10.0 y el modelo de la Arena, no incluidos como dependencia explícita en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sock-heist-relay125-remix (este) | Política de control, remix | ONNX | Media 4,305 s en 5 semillas | No disponible | Hugging Face (repo vacío, 0 descargas) |
| sock-heist-relay105 a relay109 | Políticas de control, entradas previas | ONNX | 4,155 s a 4,665 s por semilla | No disponible | Hugging Face |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política base de locomoción para Sprint 2 m | No disponible | No disponible | No disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Implementación de referencia de nearest-row lookup | No disponible | No disponible | No disponible | Referenciado en la model card |

Las comparaciones de arquitectura, parámetros y contexto no están disponibles porque ninguna de las fichas enlazadas publica esos datos.

## Limitaciones y advertencias
- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Solo funciona con los cinco arranques oficiales del evento y sobre acciones grabadas; no es un "walker" general ni generaliza a otros puntos de inicio.
- Incertidumbre de licencia: las fuentes no declaran licencia; el autor no relicencia su trabajo y admite no haber pedido permiso a los autores previos. Cualquier uso comercial presenta riesgo legal.
- Sin métricas de robustez: no se publican tolerancias a cambios de envoltura, ruido, física distinta o versiones nuevas del simulador.
- El entorno de referencia está fijado a versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones pueden alterar tiempos o trazas.
- El repositorio aparece con tamaño 0,0 GB y sin descargas ni likes, lo que impide verificar en la ficha la presencia de pesos y ficheros de comprobación citados (`x86-replay-receipt.json`, `NOTICE`, `CREDITS`).
- Sin datos de sesgos ni de alucinación: no aplican al tratarse de una política de control.
- Los benchmarks publicados se miden solo sobre las cinco semillas oficiales; la generalización más allá de esas semillas no se ha evaluado.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay125-remix-4e239269
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay108-remix-0905fbb0
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay107-remix-38ba9b35
- Modelo base 3: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay106-remix-787c8f8a
- Modelo base 4: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay105-remix-13d5f32a
- Modelo base 5: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay109-remix-de9131fb
- Modelo base 6: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia técnica (nearest-row lookup): https://huggingface.co/a1rb4Ck/microduck-heist
- Los resultados de búsqueda web devueltos (poki.com y sus variantes) no guardan relación con el modelo y se descartan.
