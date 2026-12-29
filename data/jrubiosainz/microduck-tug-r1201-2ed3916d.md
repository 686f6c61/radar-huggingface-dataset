# jrubiosainz/microduck-tug-r1201-2ed3916d

## Resumen

`microduck-tug-r1201-2ed3916d` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es una política entrenada para la prueba de "Tug of War" (tirar de la cuerda) de la Microduck Arena, un espacio de simulación de robots tipo Microduck. El autor indica explícitamente en la model card que es solo para simulación y que no sirve como controlador para un robot real.

Se trata de un "remix" construido a partir de 20 modelos base de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) mediante un proceso de búsqueda y fusión. El artefacto se distribuye en formato ONNX y su tamaño de repositorio es de 0,0 GB. Su relevancia es acotada: interesa a quienes participan en la Microduck Arena o investigan búsqueda de políticas por optimización directa sobre simulador, no a desarrolladores de aplicaciones de IA generativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control; red neuronal exportada a ONNX, arquitectura interna no detallada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (las fuentes declaran licencias dispares; ver advertencias) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| SHA-256 de la política | `2ed3916d646157035f5e20cbf82ad624373233562dff7719a371121bec238e2e` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red, pero por la naturaleza del artefacto (exportado a ONNX y ejecutado con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1) se trata de una política de control que mapea observaciones del simulador a acciones del robot. El autor no publica número de parámetros, capas ni función de pérdida.

El procedimiento de construcción es una búsqueda local sobre trayectorias: cada "rating bout" parte de la mejor política publicada para esa semilla y el autor aplica una búsqueda propia que modifica unas pocas acciones cerca del final de la trayectoria, la reproduce con el código oficial de la Arena y conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada trayectoria no se tocan. Los cinco bouts de rating reportados son: semilla 1 con 169,71931 cm (mejora de 0,000197 cm sobre `tug-rating-v123`), semilla 2 con 169,23400 cm (sin cambios), semilla 3 con 170,02007 cm (sin cambios), semilla 4 con 170,32894 cm (mejora de 0,017053 cm sobre `tug-rating-v157`) y semilla 5 con 169,32176 cm (sin cambios), con una media de 169,724817 cm. Los bouts de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`. El autor aporta una "replay receipt" (`x86-replay-receipt.json`) con dos procesos Linux x86_64 independientes en el runner 5 de la Arena que reproducen los mismos resultados y la misma traza.

## Capacidades

- Control de una política de "Tug of War" en el simulador de la Microduck Arena (pipeline `robotics`).
- Ejecución mediante ONNX Runtime sobre MuJoCo, con trazabilidad de acciones reproducibles.
- Reproducción determinista verificada en Linux x86_64 (dos procesos independientes, mismos resultados y traza).
- No es un modelo de lenguaje: no genera texto, no razona, no programa, no hace matemáticas ni tiene capacidades multilingües.
- Sin soporte de tool calling, function calling ni agentes.
- Sin visión, audio, modo de razonamiento ni etiquetas think.
- Solo simulación; el autor excluye explícitamente su uso como controlador de robot real.

## Casos de uso

- Participación en la Microduck Arena: la política sirve como entrada en la competición de Tug of War del espacio de Hugging Face, donde se compara contra otras políticas publicadas bajo las mismas semillas.
- Investigación sobre búsqueda de políticas por optimización directa: el método de modificar acciones al final de la trayectoria y validar con replay es un ejemplo reproducible de búsqueda local sobre un simulador.
- Reproducción de resultados de la Arena: el SHA-256 de la política y el receipt de replay permiten a terceros verificar los cinco bouts de rating con las versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Línea base para fusiones de políticas: el modelo documenta la cadena de ascendencia (20 modelos base con `base_model_relation: merge`), lo que facilita comparar el efecto de cada contribución sobre la puntuación.
- Evaluación de robustez del simulador: al ser determinista y reproducible en dos procesos, puede usarse para comprobar que cambios en el runner o en las dependencias alteran o no el resultado.
- Estudio de licencias en modelos derivados: el caso ilustra cómo un artefacto combina fuentes con licencias heterogéneas (una Apache-2.0 y varias sin licencia declarada) y cómo se documenta en `NOTICE`.

## Benchmarks y rendimiento

Los datos disponibles son las puntuaciones de la propia competición (distancia en centímetros en la prueba de Tug of War):

| Semilla | Resultado (cm) | Política de partida | Mejora aportada |
|---|---|---|---|
| 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912) | +0,000197 |
| 2 | 169,23400 | `jrubiosainz/microduck-tug-r806-21fea38e` (169,23400) | sin cambios |
| 3 | 170,02007 | `alinalabaz/microduck-tug-rating-v176` (170,02007) | sin cambios |
| 4 | 170,32894 | `alinalabaz/microduck-tug-rating-v157` (170,31189) | +0,017053 |
| 5 | 169,32176 | `alinalabaz/microduck-tug-rating-v150` (169,32176) | sin cambios |
| Media | 169,724817 | — | — |

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni equivalentes, que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es una política ONNX de tamaño reducido, pero no se publican cifras de memoria.
- GPU recomendadas: no disponibles; el autor no especifica GPU. La verificación se hizo en CPU con dos procesos Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto y el uso de ONNX Runtime es esperable que quepa en cualquier equipo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, en el runner de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Solo se indica que dos procesos independientes produjeron los mismos cinco resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1201-2ed3916d` | Política ONNX (remix por búsqueda) | Media 169,724817 cm en 5 semillas | no disponible (fuentes sin licencia declarada, salvo alexhegit Apache-2.0) | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base | 169,71912 cm en semilla 1 | no disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v176` | Política base | 170,02007 cm en semilla 3 | no disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política base | 170,31189 cm en semilla 4 | no disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de copa | no disponible | no disponible | Pública en Hugging Face |

No hay datos de parámetros ni de contexto para ninguno de los modelos comparados, por lo que la comparación se limita a la puntuación en la Arena y a la licencia.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencias heterogéneas: `alexhegit` declara Apache-2.0 y su texto se incluye, pero el resto de fuentes no declara licencia; el autor indica que no relicencia el trabajo ajeno y que no pidió permiso a los autores antes de publicar. Si algún autor se opone, pide abrir una discusión en el repositorio. Esto supone un riesgo legal para uso comercial o redistribución.
- Mejora marginal: en tres de las cinco semillas no hay cambio alguno y en las otras dos la mejora es de 0,000197 cm y 0,017053 cm, respectivamente; conviene no sobreinterpretar el resultado.
- Dependencia del código de la Arena: los resultados están ligados a versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5); cambios en el entorno pueden invalidar la reproducibilidad.
- Ascendencia compleja: 20 modelos base con relaciones de merge hacen difícil atribuir el comportamiento a una contribución concreta.
- Sin documentación de arquitectura, parámetros, sesgos ni alucinación: no aplican métricas de modelos de lenguaje, pero tampoco hay información técnica de la red.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-28; no hay evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1201-2ed3916d
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de la semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Fuente de la semilla 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Fuente de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
