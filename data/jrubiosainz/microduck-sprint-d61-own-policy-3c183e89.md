# jrubiosainz/microduck-sprint-d61-own-policy-3c183e89

## Resumen

Este repositorio no aloja un modelo de lenguaje, sino una política de control para robótica simulada denominada «sprint-d61-own-policy», publicada por el usuario jrubiosainz como entrada para la competición Microduck Arena 2 m Sprint. Se trata de un derivado por ajuste fino (finetune) de la política dafrost22/microduck-rosscomp-sprint-get-your-own-policy, orientado a un robot con patas en un entorno MuJoCo simulado.

El autor entrenó su propia política con aprendizaje por refuerzo (PPO) en una réplica exacta del simulador de la Arena, sobre los cinco arranques oficiales, usando una red nueva más pequeña de dos capas ocultas de 256 unidades que además observa altura, velocidad y distancia. El fichero distribuido no contiene la política en sí, ya que esta necesita señales (velocidad y altura) que la Arena no entrega a las entradas: el artefacto registra y reproduce acciones mejoradas mediante búsqueda propia.

Su relevancia es acotada: documenta un flujo de trabajo reproducible de RL para locomoción cuadrúpeda en simulación, con marcas de 0,765 s y 0,770 s en los cinco arranques oficiales (media de 0,769 s), verificadas con el runner 5 de la Arena en Linux x86_64. No es un controlador para un robot real ni un modelo de lenguaje, y no tiene uso fuera del entorno competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de dos capas ocultas de 256 unidades (observa altura, velocidad y distancia), empaquetada como ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: control robótico) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponibles (no aplica: no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran no tener licencia; no se relicencia nada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña con dos capas ocultas de 256 unidades, entrenada con PPO mediante aprendizaje por refuerzo en una copia exacta del simulador de la Microduck Arena, sobre los cinco arranques oficiales. El autor partió de la política incluida por dafrost22 en `rosscomp-sprint-get-your-own-policy` (cuya ficha invita a seguir entrenando desde ella) y después la optimizó específicamente para velocidad. La red amplía las observaciones del entorno con altura, velocidad y distancia, señales que la Arena no facilita a las entradas de la competición.

Sobre las ejecuciones registradas de esa política, el autor aplicó una búsqueda propia que aceleró las trayectorias, incluido el arranque, y una idea de búsqueda por fila más cercana inspirada en a1rb4Ck/microduck-heist. El fichero publicado reproduce esas acciones y no incluye la política, porque esta requiere las señales adicionales mencionadas. El resultado son tiempos de 0,765 s (semilla 1) y 0,770 s (semillas 2 a 5), con media de 0,769 s, medidas dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El hash SHA-256 de la política adjunto en la ficha es `3c183e8901ee89667fbd81c1155e04593c37937563044fab6527eed1e0e5ac6f`.

## Capacidades

- Reproductor de acciones grabadas en los cinco arranques oficiales de la Microduck Arena 2 m Sprint.
- Locomoción de un robot cuadrúpedo simulado en MuJoCo, optimizada para velocidad y con el arranque también acelerado.
- Inferencia en formato ONNX con el runner 5 de la Arena (entorno numpy, MuJoCo y ONNX Runtime verificados).
- Generación de texto: no disponible (no es un modelo de lenguaje).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponible; el modelo es exclusivamente de simulación.

## Casos de uso

- Participación en la Microduck Arena 2 m Sprint: el artefacto sirve como entrada que reproduce las trayectorias optimizadas en los cinco arranques oficiales con un tiempo medio de 0,769 s.
- Reproducción de resultados de RL: permite validar en cualquier máquina x86_64 con el runner 5 y MuJoCo 3.10.0 las marcas declaradas, ya que las cifras se midieron dos veces con el mismo registro de trazas.
- Estudio de técnicas de aceleración de trayectorias: la búsqueda por fila más cercana aplicada a runs grabados puede reutilizarse como referencia para optimizar políticas de locomoción existentes.
- Línea base para ampliar entrenamiento con PPO: el autor documenta cómo parar de una política ya entrenada y continuar con una red más pequeña (256×2) añadiendo observaciones de altura, velocidad y distancia.
- Análisis de la brecha simulación-real: la ficha distingue explícitamente entre la política y el artefacto reproducido, útil para discutir por qué una política que depende de señales no disponibles no puede desplegarse directamente.
- Referencia educativa sobre RL aplicado a robótica: la descripción del proceso PPO en un simulador exacto del entorno resulta adecuada como ejemplo documentado de flujo de trabajo en competición.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,765 | política propia, grabada y acelerada por búsqueda, incluido el arranque |
| 2 | 0,770 | política propia, grabada y acelerada por búsqueda, incluido el arranque |
| 3 | 0,770 | política propia, grabada y acelerada por búsqueda, incluido el arranque |
| 4 | 0,770 | política propia, grabada y acelerada por búsqueda, incluido el arranque |
| 5 | 0,770 | política propia, grabada y acelerada por búsqueda, incluido el arranque |
| Media | 0,769 | medición duplicada en Linux x86_64 con el runner 5 de la Arena |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de control robótico y no de lenguaje. Las cifras de la tabla son las únicas disponibles y provienen de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto es una reproducción de acciones en ONNX de tamaño muy reducido (repositorio de 0,0 GB).
- GPU recomendadas: no disponibles; el runner de la Arena descrito funciona en CPU x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- ¿Cabe en GPU consumer? No hay requisito de GPU documentado.
- Opciones de despliegue: runner 5 de la Microduck Arena con ONNX Runtime; no constan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se documentan tiempos de carrera de 0,765 s y 0,770 s por arranque, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Política RL en ONNX | no disponible (red de 2×256) | no aplica | media de 0,769 s en 5 arranques | no disponible | Hugging Face, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política RL base del finetune | no disponible | no aplica | no disponible | no disponible (fuentes sin licencia declarada) | Hugging Face |
| a1rb4Ck/microduck-heist | Política/entrada de la Arena; inspira la búsqueda por fila más cercana | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No hay más modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Reproduce acciones únicamente en los cinco arranques oficiales; no es un caminante general.
- No es un modelo de lenguaje: no genera texto, no procesa idiomas y no admite tool calling ni razonamiento.
- La política no está incluida en el fichero, porque necesita velocidad y altura que la Arena no entrega a las entradas; solo se distribuyen las acciones grabadas.
- No usa ninguna carrera grabada por dafrost22, ya que su ficha pide no copiar, editar ni empalmar sus registros.
- Licencia: no disponible; las fuentes declaran no tener licencia y nada se relicencia aquí, por lo que el uso comercial es incierto.
- Riesgo de desactualización: los resultados dependen del runner 5 de la Arena y de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios en el entorno pueden invalidar la reproducción.
- Repositorio sin tracción: 0 descargas, 0 likes y tamaño de 0,0 GB en fecha de creación y actualización del 27 de diciembre de 2026.
- Sesgos o alucinaciones: no disponibles; no aplican a un sistema de control determinista con acciones fijadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia citada para la búsqueda por fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
