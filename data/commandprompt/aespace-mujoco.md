# CommandPrompt/aespace-mujoco

## Resumen

`CommandPrompt/aespace-mujoco` no es un modelo de lenguaje, sino un artefacto de simulación física publicado en Hugging Face bajo el identificador de un repositorio de modelos. Consiste en un atlas de 53 superficies definidas como cuerpos libres dentro del simulador MuJoCo, organizadas en cuatro niveles de autoridad (æ0 a æ3) y soldadas a un punto fijo denominado HUMAN://ROOT situado en el origen de coordenadas. La publicación se etiqueta como `mujoco`, `physics`, `agentic` y `opensourceware`, y se distribuye con licencia Apache-2.0.

El autor, CommandPrompt, presenta el artefacto como la versión 0.1 de "æ://space dentro de MuJoCo", con fecha de 2026-12-05. El cuarto eje æ no se representa geométricamente: se modela como una propiedad física mediante rigideces dependientes de la autoridad de cada superficie (constantes de tiempo de 0.40 s, 0.15 s, 0.04 s y 0.004 s para æ0, æ1, æ2 y æ3 respectivamente). La gravedad se fija a 0.

La relevancia es acotada: se trata de un experimento de dinámica de cuerpos rígidos en MuJoCo, no de un modelo entrenado. No hay pesos, tokenizador, arquitectura neuronal ni datos de entrenamiento. Cualquier evaluación como modelo de IA generativa carece de sentido; la ficha se limita a documentar lo que el autor publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; artefacto de simulación física en MuJoCo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene el atlas y scripts de construcción y prueba) |

## Arquitectura y entrenamiento

El artefacto no sigue una arquitectura de red neuronal. Se compone de un atlas de 53 superficies modeladas como cuerpos libres en MuJoCo, cada una con una posición tridimensional (x:y:z) y una rigidez asociada al eje æ que depende de su nivel de autoridad. El punto HUMAN://ROOT actúa como anclaje fijo en x0:y0:z0:æ0. La gravedad del entorno es 0.

No existe entrenamiento, ajuste fino, RLHF ni DPO. El repositorio incluye scripts `build.py` y `test.py` que se ejecutan con `pip install mujoco` y aplican un mismo empuje sobre todas las superficies durante 0.1 s para medir el desplazamiento en milímetros. La innovación declarada es la noción de "autoridad" codificada como constante de tiempo: a mayor autoridad, menor constante y menor desplazamiento tras el empuje. El autor describe el resultado como "el contexto se propaga, la autoridad no".

## Capacidades

- Simulación de dinámica de cuerpos rígidos en MuJoCo con gravedad nula.
- Modelado de un cuarto eje abstracto (æ) como rigidez dependiente de la autoridad de cada superficie.
- Reproducción de un test de empuje uniforme durante 0.1 s con medición de pico y desplazamiento residual a 2 s.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No incluye modo de pensamiento, audio ni otras capacidades de modelo generativo.

## Casos de uso

- Experimentación con MuJoCo: el atlas permite reproducir el test de empuje y estudiar cómo la constante de tiempo de cada nivel de autoridad modula la respuesta dinámica.
- Docencia de dinámica de cuerpos rígidos: sirve para ilustrar el efecto de la rigidez y de la gravedad nula en un conjunto de 53 cuerpos con anclaje fijo.
- Prototipado de entornos físicos sin gravedad: útil para diseñar escenarios donde la propagación de perturbaciones dependa de jerarquías de autoridad.
- Validación de pipelines de simulación en aarch64: el autor reporta medidas tomadas con `mujoco` de pip en esa arquitectura, lo que permite comparar reproducibilidad.
- Investigación sobre representaciones jerárquicas en simulación: el eje æ como metáfora de autoridad puede servir de base para experimentos de control con rigideces escalonadas.
- Integración en pruebas automatizadas de CI: los scripts `build.py` y `test.py` pueden incorporarse a un pipeline para verificar que los desplazamientos medidos coinciden con los publicados.

## Benchmarks y rendimiento

El autor publica una tabla de desplazamiento tras un empuje de 0.1 s, medida el 2026-12-05 con `mujoco` de pip en aarch64:

| Nivel æ | Superficies | Pico | Tras 2 s |
|---|---|---|---|
| æ0 | 33 | 7.690 mm | 1.807 mm |
| æ1 | 4 | 5.426 mm | 0.001 mm |
| æ2 | 8 | 1.343 mm | 0.000 mm |
| æ3 | 8 | 0.002 mm | 0.000 mm |

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible, porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una simulación de MuJoCo que se ejecuta en CPU.
- Dependencia única declarada: `pip install mujoco`.
- El autor reporta medidas en aarch64; no se especifican requisitos mínimos de CPU ni memoria.
- No aplican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni throughput más allá del test de 0.1 s de empuje y la observación a 2 s.
- El autor indica que no se ha verificado el render (sin GL), el viewport ni iPhone.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de la misma categoría (atlas de superficies en MuJoCo con eje de autoridad). Tampoco procede comparar con modelos de lenguaje, dado que este repositorio no contiene pesos ni arquitectura neuronal.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no puede usarse como sustituto de un LLM.
- El autor declara explícitamente que la publicación incluye solo el atlas público de Yæl (53 superficies).
- No verificado: render (sin GL), viewport e iPhone, según la model card.
- Las medidas de desplazamiento provienen de una única ejecución en aarch64 con `mujoco` de pip; no se reporta variabilidad ni número de repeticiones.
- El eje æ es una construcción abstracta del autor sin definición formal publicada más allá de las constantes de tiempo.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el artefacto no aporta funcionalidad de modelo generativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/CommandPrompt/aespace-mujoco
