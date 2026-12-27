# alinalabaz/microduck-tug-rating-v73

## Resumen

`alinalabaz/microduck-tug-rating-v73` es una política neuronal para el juego de simulación Tug of War de la Microduck Arena, un entorno de robótica simulado alojado en un Space de Hugging Face. Lo desarrolla el usuario alinalabaz y se publica como un único archivo ONNX que recibe 61 observaciones y emite 14 acciones. No es un controlador para un robot real: la model card lo marca explícitamente como "simulation only", orientado a competiciones de agentes en el entorno Microduck.

El modelo es un remix construido sobre una larga cadena de políticas base publicadas por otros usuarios (rumezhak, DenRakEiw y jrubiosainz). En las cinco "rating bouts" (combates de clasificación con semillas abiertas) el modelo reconoce la pose inicial por los ángulos de las articulaciones y reproduce cintas de acciones pregrabadas; en el resto de combates, incluidos todos los de copa con semilla secreta, actúa la red neuronal ajustada, que replica exactamente la de `tug-rating-v72` en su parte de red.

Es relevante por su función concreta dentro de la Microduck Arena: mejora el récord de distancia de 169.011558 cm de `v72` hasta 169.018601 cm, quedando una diezmillonésima por encima del líder previo, `tug-r380-85b8adfd` (169.018596 cm). La política ha sido afinada por aprendizaje por refuerzo en siete ejecuciones sucesivas sobre `rumezhak/microduck-tug-cup7-tug14-search-own`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en formato ONNX con 61 entradas (observaciones) y 14 salidas (acciones); cuatro capas según la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por paso, sin ventana de contexto conversacional) |
| Tipos de cuantizacion | no disponible; el peso se distribuye como archivo ONNX |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red neuronal exportada a ONNX que mapea un vector de 61 observaciones a 14 acciones. La model card indica que el afinado movió las cuatro capas "un poco", sin que ningún peso variase más de 0,09, y que el normalizador de observaciones no se tocó. La red tiene la misma forma que su punto de partida, `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`.

El entrenamiento consistió en afinado por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, arrancando de `tug-cup7-tug14-search-own`. Las cinco rating bouts se resuelven con cintas de acciones en bucle abierto grabadas a partir de políticas publicadas por otros autores (r352 y r380 de jrubiosainz), a las que se suma una búsqueda local propia con ganancias declaradas de entre 0,00000 y 0,0000 cm. Los datos de entrenamiento (número de pasos, tamaño de lote, algoritmo de RL exacto) no están disponibles.

## Capacidades

- Generación de acciones de control en el entorno simulado Microduck (Tug of War), con salida de 14 dimensiones.
- Reconocimiento de poses de inicio: detecta un arranque de rating bout por los ángulos de articulación y repite la cinta correspondiente a esa semilla.
- Ejecución de la política neuronal en cualquier otro combate, incluidos los de copa con semilla aleatoria secreta.
- Juego de copa: en un cup bout el modelo se comporta exactamente como `tug-rating-v72`.
- Mejora de distancia en clasificación: 169.018601 cm en rating frente a 169.011558 cm de `v72`.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Competición en la Microduck Arena: el modelo actúa como participante de la categoría Tug of War, eligiendo acciones a partir de las 61 observaciones del entorno; su idoneidad viene de la cadena de afinado específica contra el campo de copa.
- Clasificación en rating bouts: sirve para medir la distancia de referencia de la política en las cinco semillas públicas mediante la reproducción de cintas, lo que permite comparar de forma reproducible con otras entradas del Space.
- Combate de copa con semilla secreta: al arrancar desde una semilla aleatoria desconocida, la política usa la red afinada en lugar de cintas y ofrece el mismo comportamiento que `tug-rating-v72`.
- Referencia de remix para desarrolladores: sirve como punto de partida para nuevos afinados de RL sobre `tug-cup7-tug14-search-own`, documentando las fuentes de cada cinta y su ganancia.
- Investigación lúdica sobre políticas de control: permite estudiar cómo una política de cuatro capas mantiene el rendimiento al ser ajustada de forma secuencial contra un campo competitivo.
- Integración en pipelines de evaluación de agentes: al ser un único ONNX, se puede cargar con la librería `microduck` en un script de evaluación autónomo para comparar resultados entre revisiones.
- Análisis de la cadena de herencia de modelos: los metadatos de modelo base (decenas de revisiones) permiten trazar procedencia y reproducibilidad de cada entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos publicados son las distancias de rating:

| Semilla | Distancia (cm) | Fuente de la cinta |
|---|---|---|
| 1 | 169,07264 | `jrubiosainz/microduck-tug-r352-d9859e93@22ff8cc8`, más búsqueda local: +0,00000 cm |
| 2 | 169,16838 | `jrubiosainz/microduck-tug-r380-85b8adfd@147a71e2`, más búsqueda local: +0,00000 cm |
| 3 | 168,82393 | `jrubiosainz/microduck-tug-r352-d9859e93@22ff8cc8`, ganancia local no disponible |
| Global | 169,018601 | media declarada frente a 169,011558 de `tug-rating-v72` y 169,018596 de `tug-r380-85b8adfd` |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el único artefacto es un ONNX de red de cuatro capas, con lo que debería caber en cualquier GPU consumer y ejecutarse incluso en CPU.
- GPU recomendadas: no especificadas; no requiere A100, H100 ni RTX 4090 salvo por el entorno de simulación completo.
- Cabe en consumer GPU: sí, presumiblemente en cualquier GPU con soporte ONNX Runtime, incluida integrada; el coste real está en la simulación Microduck.
- Despliegue: librería `microduck`, ONNX Runtime y el Space `pollen-robotics/microduck-arena`. vLLM, llama.cpp, Ollama o TGI no aplican.
- Latencia y throughput: no disponibles; no se publican mediciones de la inferencia en arena.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Red de copa | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v73` | Remix con cintas + red afinada | 169,018601 | Igual que `v72` | no disponible |
| `alinalabaz/microduck-tug-rating-v72` | Versión anterior | 169,011558 | Memoria de red de `v73` | no disponible |
| `jrubiosainz/microduck-tug-r380-85b8adfd` | Líder previo | 169,018596 | no disponible | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida del afinado | no disponible | Base de la red | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Base anterior en la cadena | no disponible | Origen de la habilidad de tiro | no disponible |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Rendimiento dependiente de cintas: en las cinco rating bouts el resultado proviene de cintas grabadas y búsqueda local con ganancias declaradas de 0,00000 a 0,0000 cm, no de capacidad generalizable del modelo.
- Sin datos de licencia: no disponible; no puede asumirse uso comercial.
- Idiomas y contexto: no aplicables; el modelo no procesa texto.
- Procedencia compleja: la cadena de modelos base incluye decenas de revisiones de tres autores, lo que dificulta auditar el origen exacto de cada peso.
- Sobreajuste a la arena: el afinado se hizo contra el campo de copa de Microduck; el comportamiento fuera de ese entorno no está evaluado.
- Alucinación y sesgos: no aplicables en el sentido habitual, pero no hay evaluación de robustez ante distribuciones de observaciones fuera del dominio de simulación.
- Métricas limitadas: no hay benchmarks públicos ni latencias; solo distancias.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v73
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Otras entradas de la cadena (según la model card): https://huggingface.co/jrubiosainz/microduck-tug-r380-85b8adfd, https://huggingface.co/jrubiosainz/microduck-tug-r352-d9859e93, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Paper, blog o demo adicionales: no disponible.
