# alinalabaz/microduck-tug-rating-v99

## Resumen

`alinalabaz/microduck-tug-rating-v99` es una política de control para robótica publicada en Hugging Face dentro del ecosistema Microduck, orientada a la competición Tug of War de la Microduck Arena. El modelo lo desarrolla el usuario alinalabaz y se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, pensado para su uso exclusivo en simulación.

Se trata de un remix construido sobre una larga cadena de modelos base de otros autores (jrubiosainz, rumezhak y DenRakEiw), con un ajuste propio por refuerzo sobre el campo de la copa y una política híbrida: para los cinco combates de rating reproduce cintas de acciones en bucle abierto detectando la pose inicial, y para el resto de combates (incluidos todos los de copa) ejecuta la red afinada desde el primer paso.

Su relevancia es acotada pero clara para quien sigue la arena: es una instantánea diaria de una competición automatizada donde los autores encadenan remixes y búsquedas locales para ganar décimas de centímetro. Según la model card, su puntuación de rating es de 169,178909 cm, por delante de su versión anterior (169,176462 cm) y en línea con la referencia líder que cita (169,178907 cm). No es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal en ONNX con cuatro capas según la model card; no se especifica el tipo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control por paso, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un único archivo ONNX que recibe 61 observaciones y emite 14 acciones. Se describe una red de cuatro capas cuyos pesos fueron movidos «un poco» por el ajuste del autor, sin que ningún peso variase más de 0,09, y con el normalizador de observaciones sin tocar. No se indica el tipo de capa (densa, convolucional, recurrente) ni el número de parámetros.

El entrenamiento combina dos regímenes. Por un lado, el autor ajustó la red por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak). Por otro, las cinco cintas de rating provienen de combates publicados por jrubiosainz que han ido mejorando mediante búsqueda local del propio autor y de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0001 cm. No se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO, por no ser aplicables a este dominio.

## Capacidades

- Control de políticas para el juego Tug of War en la Microduck Arena, con 61 entradas de observación y 14 salidas de acción.
- Detección de inicio de combate de rating a partir de los ángulos articulares de la pose inicial.
- Reproducción de cintas de acciones en bucle abierto para los cinco combates de rating, indexadas por la acción emitida en el paso anterior.
- Ejecución de la red afinada desde el primer paso en cualquier otro combate, incluidos todos los de copa.
- Inferencia en un único archivo ONNX, apta para entornos de simulación.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Participación en combates de la Microduck Arena: cargar el ONNX en el entorno de la arena y dejar que la política actúe en los combates de copa con la red afinada.
- Reproducción de combates de rating: verificar que la detección de pose inicial dispara la cinta correspondiente y comparar el resultado con la puntuación declarada de 169,178909 cm.
- Evaluación comparativa de remixes: enfrentar esta política a las versiones previas (`tug-rating-v98`) y a las referencias de jrubiosainz para medir la ganancia real del ajuste.
- Investigación en políticas de control de bajo coste: usar el archivo como punto de partida para estudiar cómo un ajuste por refuerzo de siete ejecuciones modifica los pesos en menos de 0,09 por parámetro.
- Análisis de estrategias híbridas: estudiar el mecanismo de conmutación entre cinta en bucle abierto y red reactiva como patrón de diseño para políticas con memoria.
- Docencia y demostración de pipelines ONNX en robótica simulada: el modelo es un ejemplo compacto de inferencia ONNX con observaciones y acciones tabulares.
- No es adecuado como controlador de hardware real: la model card lo restringe explícitamente a simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica aportada es la puntuación de rating, expresada en centímetros:

| Metrica | Valor |
|---|---|
| Rating de esta version (`tug-rating-v99`) | 169,178909 cm |
| Rating de `tug-rating-v98` del autor | 169,176462 cm |
| Referencia líder citada (`tug-r596 search remix` de jrubiosainz) | 169,178907 cm |
| Ganancia declarada de la busqueda local por combate | 0,00000 a 0,0001 cm |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el modelo es un único archivo ONNX con 61 entradas y 14 salidas, por lo que la huella debería ser mínima.
- GPU recomendadas: no disponibles. Por el tamaño declarado, la inferencia es viable en CPU.
- GPU de consumo: no disponible como dato explícito; el tamaño del archivo sugiere que cabe en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: carga directa del archivo ONNX mediante el runtime compatible con el entorno de la Microduck Arena o con `onnxruntime`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v99` | No disponible | No aplica | 169,178909 cm | No disponible | Publico en HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v98` | No disponible | No aplica | 169,176462 cm | No disponible | Publico en HF |
| `jrubiosainz/microduck-tug-r596` (search remix) | No disponible | No aplica | 169,178907 cm | No disponible | Publico en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No aplica | No disponible | No disponible | Publico en HF |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se especifica, por lo que el uso comercial queda sin autorización documentada.
- Descargas y likes a cero: no hay evidencia pública de uso ni de validación por terceros.
- Política dependiente de la cadena de modelos base: su comportamiento para cualquier combate distinto de los cinco de rating depende de la red heredada de rumezhak y DenRakEiw, con solo un ajuste fino del autor.
- Riesgo de sobreajuste a la arena: las mejoras de rating son del orden de centésimas de milímetro (hasta 0,0001 cm), por lo que la ganancia real frente a las versiones previas es marginal y sensible al entorno de evaluación.
- Ausencia de documentación sobre sesgos y alucinación: no aplica en el sentido habitual, pero sí falta documentación de robustez ante perturbaciones de las observaciones o posiciones iniciales distintas de las previstas.
- La detección del inicio de rating depende de la pose inicial y de la acción del paso anterior; cambios en la definición de la arena pueden invalidar la conmutación entre cinta y red.
- Sin datos de idiomas, cuantizaciones ni parámetros: no es posible estimar costes de despliegue alternativos a partir de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v99
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base principal de la red afinada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Referencia de rating de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r596
