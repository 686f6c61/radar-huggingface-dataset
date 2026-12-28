# alinalabaz/microduck-tug-rating-v108

## Resumen

`alinalabaz/microduck-tug-rating-v108` es una política de control para robótica simulada publicada en Hugging Face dentro del ecosistema Microduck, orientada específicamente a la competición Tug of War de la Microduck Arena. El modelo es un remix construido por el usuario alinalabaz a partir de numerosos modelos base de terceros (jrubiosainz, DenRakEiw y rumezhak), combinando sus episodios de rating con búsqueda local propia y un ajuste por refuerzo sobre el campo de la copa en siete ejecuciones consecutivas.

Técnicamente se distribuye como un único archivo ONNX con una interfaz muy reducida: 61 observaciones de entrada y 14 acciones de salida. La red subyacente es la de `tug-rating-v107`, idéntica respuesta por respuesta, por lo que en un combate de copa se comporta exactamente igual que aquella; lo que cambia respecto a la versión anterior es únicamente el origen de los episodios de rating, que arrancan desde el remix de búsqueda `tug-r642` de jrubiosainz.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un controlador para un robot real, sino una entrada experimental para un simulador de competición. Se publica dentro de una cadencia de actualización diaria ("Rating refresh of 2026-12-28") con un repositorio de peso 0.0 GB y sin descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política compacta con cuatro capas (según indica la model card), inferencia en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitudinal de contexto | no aplica como contexto de lenguaje; interfaz de 61 observaciones de entrada y 14 acciones de salida |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una red de cuatro capas cuyos pesos fueron ajustados en todas ellas por un margen muy pequeño durante el proceso de refinamiento del autor (ningún peso varió más de 0.09) y con el normalizador de observaciones sin tocar. La entrada son 61 observaciones y la salida 14 acciones, empaquetadas en un único archivo ONNX, lo que apunta a una política de control de baja dimensión para el simulador, no a un transformer ni a un modelo generativo.

El entrenamiento se documenta en dos fases diferenciadas. Primero, un ajuste por refuerzo contra el campo de la copa realizado a lo largo de siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak; la red resultante de las ejecuciones `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de ellas y esta versión v108 a la séptima. Segundo, una fase de rating en la que los cinco episodios ("bouts") del modelo proceden de episodios publicados por jrubiosainz y han sido mejorados alternativamente por la búsqueda local del autor y la de DenRakEiw, con ganancias declaradas de entre 0.00000 y 0.0001 cm sobre cada fuente.

## Capacidades

- Política de control para el simulador de Tug of War de la Microduck Arena: recibe 61 observaciones y emite 14 acciones en un archivo ONNX.
- Evaluación en "rating bouts": cinco episodios en la modalidad de rating y modo abierto (open-loop) según la descripción de la model card.
- Comportamiento idéntico al de `tug-rating-v107` en combates de copa, ya que la red subyacente es la misma respuesta por respuesta.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades multilingües ni modo "thinking".
- Compatible con la librería `microduck` y con el pipeline `robotics` de Hugging Face.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: insertar el modelo en el espacio de la arena para medir su puntuación de rating (169.180251 cm) frente a otras entradas de la competición.
- Investigación en optimización por refuerzo de políticas de control: el modelo sirve como punto de partida o de referencia para estudiar cómo evoluciona una red de cuatro capas tras siete ejecuciones secuenciales de RL sobre el campo de la copa.
- Análisis de estrategias de búsqueda local ("search"): dado que las ganancias declaradas por el autor en los episodios de rating son de 0.00000 a 0.0001 cm, el modelo permite medir el retorno marginal de la búsqueda sobre políticas ya publicadas.
- Reprodución de combates en modo copa: al compartir red con `tug-rating-v107`, sirve para verificar de forma controlada que un cambio en el origen de los episodios de rating no altera el comportamiento en combate de copa.
- Integración en pipelines de inferencia ONNX: el archivo único ONNX con 61 entradas y 14 salidas es adecuado para pruebas de carga muy ligeras con la librería `microduck`.
- Estudio de dinámicas de fusión y remix de modelos: el modelo documenta una cadena extensa de remixes con más de cien modelos base y proporciona trazabilidad de cada episodio a su fuente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating Tug of War (modelo) | 169.180251 cm |
| Rating de `alinalabaz/microduck-tug-rating-v107` | 169.180073 cm |
| Rating de `jrubiosainz/microduck-tug-r642 search remix` (líder al construir esta versión) | 169.180248 cm |
| Ganancia de búsqueda local declarada por episodio | 0.00000 a 0.0001 cm |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB (red de cuatro capas en ONNX) y la interfaz de 61 entradas y 14 salidas sugiere un consumo de memoria mínimo, pero no se aportan cifras.
- GPU recomendadas: no disponibles en la documentación. Los nombres de modelos base sugieren entrenamiento en hardware AMD (variantes "rocm") y en otros entornos, pero no se especifica el hardware de inferencia.
- GPU de consumo: no disponible; no se confirma compatibilidad ni mínimos.
- Opciones de despliegue: ONNX con la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v108` (este) | no disponible | 61 obs / 14 acciones | 169.180251 cm | no disponible | Hugging Face, ONNX |
| `alinalabaz/microduck-tug-rating-v107` | no disponible | 61 obs / 14 acciones | 169.180073 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r642 search remix` | no disponible | no disponible | 169.180248 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre las tres entradas comparables son inferiores a 0.001 cm; la red de v108 y la de v107 es la misma.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo es solo de simulación y que no es un controlador para un robot real.
- Rendimiento medido únicamente dentro del simulador de la Microduck Arena; no hay validación en hardware físico ni en entornos distintos.
- Las ganancias atribuidas a la búsqueda local son de 0.00000 a 0.0001 cm, dentro del ruido de la métrica y por debajo de la diferencia observada con el remix de jrubiosainz.
- No se especifica licencia ni idiomas, por lo que no puede asumirse permiso alguno para uso comercial o redistribución.
- La documentación no describe sesgos, límites de contexto, ni comportamiento fuera de la modalidad de rating y copa.
- El repositorio cuelga de más de cien modelos base y no detalla los datos de entrenamiento (número de episodios, número de iteraciones de RL, composición del dataset), lo que dificulta la reproducibilidad.
- El modelo se publica con actualización diaria y 0 descargas registradas; conviene comprobar la versión concreta antes de citar cifras.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v108
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base mencionado como punto de partida del RL: `rumezhak/microduck-tug-cup7-tug14-search-own`
- Modelo base precedente de la cadena: `DenRakEiw/microduck-songkran-duck-tug14`
- Remix líder citado: `jrubiosainz/microduck-tug-r642 search remix`
- Modelo anterior del mismo autor: `alinalabaz/microduck-tug-rating-v107`
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
