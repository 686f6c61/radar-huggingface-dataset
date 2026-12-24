# cagataydev/microduck-arena-anchor

## Resumen
Anchor es una política de control robótico desarrollada por el usuario cagataydev para el entorno de simulación MicroDuck Arena, concretamente en la modalidad Tug of War (tira y afloja) contra el oponente congelado T20-500. Se distribuye como un archivo ONNX (policy.onnx) y no como un modelo de lenguaje: su función es generar comandos de motor que permiten a un robot simulado ganar terreno y arrastrar al rival hacia una fosa.

La política se entrena a partir de demostraciones de controladores propios previos (Hammer, Snapback y Capstan) y de la referencia de Pollen Robotics, refinando la temporada de retirada y el cambio de postura en el borde de la fosa. El resultado oficial declarado es de 164,912 cm con 5/5 victorias en fosa sobre los cinco arranques estándar, y un 1.º puesto de 6 en un conjunto de 1.024 arranques frescos.

Su relevancia es acotada: no es un modelo fundacional sino un especialista de simulación para un benchmark concreto de robótica, publicado con artefactos de reproducción (replays, checksums, JSON de evaluación) que permiten verificar resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal específica de política de control (entrada con velocidad angular, orientación, posición y velocidad articular; fase derivada del comando previo de giro de cabeza; 384 características coseno mapeadas por regresión ridge a correcciones de 1/2048) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje) |
| Tipos de cuantización | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento
Anchor no es un transformer ni un modelo de lenguaje: es un controlador para simulación física. Parte de los controladores T20-500 (Pollen Robotics), Hammer, Snapback y Capstan del propio autor, y añade una red que aprende correcciones de motor mediante regresión ridge sobre 384 características coseno, con incrementos de 1/2048. La fase se obtiene del comando previo de giro de cabeza, y las entradas incluyen velocidad angular, orientación, posición y velocidad articular.

El entrenamiento usa las cinco salidas puntuadas (los arranques estándar) para generar demostraciones, más 64 ejemplos aleatorizados adicionales de la respuesta habitual de Capstan. Las pruebas de transferencia se realizan sobre conjuntos separados de semillas (53811671–53812694 y 71684131–71685154), con intervalos de confianza del 95 % mediante 10.000 muestras bootstrap emparejadas.

## Capacidades
- Control de política para la tarea Tug of War en MicroDuck Arena (simulación).
- Generación de comandos de motor con correcciones finas alrededor del instante de contacto con el suelo.
- Ajuste de temporización de la retirada y del cambio de postura en el borde de la fosa.
- Ejecución en formato ONNX sobre el runner de Arena (probado en Linux, runner 5).
- Reproducibilidad mediante artefactos: manifest.json, evaluation.json, SHA256SUMS, replays y JSON de comparación.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni generación de texto.

## Casos de uso
- Evaluación de políticas de control en el benchmark MicroDuck Arena: Anchor sirve como referencia fuerte para comparar nuevos controladores en la modalidad Tug of War.
- Investigación en transferencia de políticas: los dos conjuntos de 1.024 arranques frescos permiten medir generalización fuera de los cinco arranques de entrenamiento.
- Desarrollo de controladores híbridos: la red de correcciones de Anchor puede combinarse con controladores base (T20-500, Capstan) para mejorar el agarre y la temporización.
- Simulación de competiciones robóticas: útil para validar pipelines de evaluación con puntuación consistente (cm, victorias en fosa, penalizaciones).
- Reproducción de resultados: los ficheros de checksums y revisión inmutable permiten auditar exactamente qué política generó cada puntuación.
- Formación y divulgación: los replays en vídeo y el replay.json sirven para explicar estrategias de control en entornos simulados.

## Benchmarks y rendimiento

| Política | Oficial (cm) | Media anterior (cm) | Victorias fosa | Media fresca (cm) | Victorias fosa |
|---|---:|---:|---:|---:|---:|
| Anchor | 164,912 | 148,1262 | 1.015 | 147,9047 | 1.014 |
| GinDuck | 169,000 | 138,5873 | 1.012 | 140,6169 | 1.019 |
| alinalabaz | 169,001 | 121,3725 | 1.022 | 121,9847 | 1.023 |
| rumezhak | 169,000 | 109,5149 | 942 | 109,9939 | 946 |
| suraj-phanindra | 168,978 | 109,5149 | 942 | 109,9939 | 946 |
| jrubiosainz | 169,000 | 72,9810 | 777 | 77,7070 | 795 |
| Capstan (anterior) | 163,065 | 147,4707 | 1.011 | 148,7830 | 1.018 |

Validación separada: 64/64 victorias en fosa con media de 149,652 cm. Diferencia frente al mejor rival: +9,5390 cm en el conjunto anterior (IC 95 %: +6,8210 a +12,3756) y +7,2877 cm en el conjunto fresco (IC 95 %: +5,1872 a +9,3730). En el conjunto fresco, Anchor ocupó el puesto 1 de 6 por puntuación media con penalizaciones.

## Requisitos de hardware
- Modelo muy ligero (repo de 0,0 GB, archivo ONNX pequeño); no requiere GPU dedicada.
- Ejecutable en CPU mediante ONNX Runtime; la carga principal es la simulación física de MicroDuck Arena.
- GPU recomendadas: no disponibles específicamente; cualquier GPU consumer (p. ej. RTX 3060 o superior) acelera la simulación.
- Despliegue: runner de Arena (Linux, runner 5) y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación oficial (cm) | Victorias fosa | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Anchor | Política ONNX Tug of War | 164,912 | 5/5 | no disponible | Hugging Face |
| GinDuck | Política ONNX Tug of War | 169,000 | no disponible | no disponible | Hugging Face Spaces |
| alinalabaz | Política ONNX Tug of War | 169,001 | no disponible | no disponible | Hugging Face Spaces |
| Capstan (cap) | Política ONNX Tug of War | 163,065 | no disponible | no disponible | Hugging Face |

Comparativa limitada a políticas de la misma tarea; no hay modelos comparables fuera de MicroDuck Arena en la información disponible.

## Limitaciones y advertencias
- Especialista de simulación: entrenada sobre los cinco arranques puntuados; la transferencia a arranques nuevos está medida (puesto 1 de 6 en el conjunto fresco) pero no garantizada en entornos reales.
- Resultados comparados contra un oponente congelado (T20-500); no se ha evaluado frente a oponentes dinámicos.
- Licencia no especificada: riesgo legal para uso comercial o redistribución derivada.
- Sin documentación de parámetros, arquitectura exacta de capas ni requisitos de cómputo; dificulta la auditoría técnica.
- No es un modelo de lenguaje: no aplican capacidades de texto, código, razonamiento ni multilingüismo.
- Los intervalos de confianza no corrigen la selección del mejor rival entre cinco, según el propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-anchor
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNPS52DEEMCBM012HQ
- Política: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/manifest.json
- Evaluación: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/SHA256SUMS
- Replay: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/replay.mp4
- Film JSON: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/film.json
- Comparativa anterior: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/field-check.json
- Replicación: https://huggingface.co/cagataydev/microduck-arena-anchor/resolve/main/replication.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-anchor/tree/aea091ab324a46f86d257f7cb0ef2c3465cb29aa
- T20-500 (Pollen Robotics): https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Hammer: https://huggingface.co/cagataydev/microduck-arena-hammer/blob/e001c3f2055c7cfaea35af248b058c048f8afb79/policy.onnx
- Snapback: https://huggingface.co/cagataydev/microduck-arena-snapback/blob/639b20fc7134bad651c135df75756faa191f59d4/policy.onnx
- Capstan: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/5261298b4a02efb3b96890514640f62dffa20384/policy.onnx
