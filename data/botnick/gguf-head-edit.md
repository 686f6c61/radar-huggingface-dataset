# botnick/gguf-head-edit

## Resumen

`botnick/gguf-head-edit` no es un modelo de lenguaje en el sentido habitual, sino un repositorio de herramientas y scripts publicado por el desarrollador botnick (Srida.ai) para manipular la cabeza de salida (`output.weight`) de ficheros GGUF sin reentrenar el modelo completo. Incluye utilidades para intercambiar la cabeza entre modelos con el mismo vocabulario (`headswap.py`), volcar la matriz de salida a float16 (`dump_head.py`), ajustar una edición de rango 1 sobre los estados ocultos (`fit_sim.py`) y exportar esa edición como LoRA en formato GGUF (`head_lora.py`). Todo el flujo funciona en CPU con Python 3.9 o superior, las librerías `gguf` y `numpy`, y un modelo de juguete de vocabulario 512 y tamaño oculto 64.

El interés del repositorio es metodológico: documenta un intento real de eliminar las fugas de tokens chinos y cirílicos en el modelo Srida v1.1 (basado en Qwen4-35B-A3B) mediante una edición rank-1 de la cabeza de salida. El autor publica el resultado como "resultado negativo": ninguna intensidad de edición cumple el criterio fijado de antemano (reducción de al menos el 50 % de las fugas con una pérdida máxima del 2 % en respuestas solicitadas en chino o ruso). Sirve, por tanto, como referencia para quien considere técnicas de edición de cabeza en lugar de fine-tuning completo.

El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y está etiquetado con `th` y `en`. No es un modelo desplegable: es un conjunto de scripts y documentación con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramientas de edición de cabeza de salida sobre GGUF; el modelo de juguete usa arquitectura llama con vocabulario 512 y hidden size 64) |
| Parametros totales | No disponible (no es un modelo; el modelo de juguete del quickstart es de tamaño mínimo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (opera sobre tensores GGUF existentes; exporta LoRA en GGUF) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (entrada y salida); volcado intermedio en float16 crudo; LoRA en GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo. Implementa dos operaciones sobre la cabeza de salida de un GGUF: (1) sustitución byte a byte de `output.weight` por la cabeza de otro modelo con el mismo vocabulario, verificando que solo cambian los tensores indicados; y (2) una edición de rango 1 que reduce la puntuación de un conjunto de filas (por ejemplo, todos los tokens chinos) condicionada a que el estado oculto indique un error. La edición se calcula en forma cerrada, se ajusta en segundos y se serializa como LoRA GGUF con fuerza elegible en tiempo de ejecución mediante `--lora-scaled`.

El flujo incluye una simulación en CPU (`fit_sim.py`) que mide, sobre estados ocultos no usados en el ajuste, la probabilidad del siguiente token, la masa de probabilidad sobre las filas editadas y cuántas veces el máximo cae en esas filas. El experimento real documentado en `srida/RESULT.md` aplica la edición a 84.884 filas del modelo Srida v1.1 y no alcanza el umbral de aceptación en ninguna intensidad probada.

## Capacidades

- Intercambio de cabezas de salida entre ficheros GGUF con vocabulario compartido, con verificación de que solo cambian los tensores objetivo.
- Volcado de `output.weight` a matriz float16 cruda para su análisis o ajuste.
- Ajuste de ediciones rank-1 sobre estados ocultos y simulación de su efecto antes de usar GPU.
- Exportación de la edición ajustada como LoRA GGUF con escala configurable en inferencia.
- Ejecución íntegra en CPU con Python 3.9+, `gguf` y `numpy`; probado en Python 3.12, gguf 0.19.0 y numpy 2.5.5.
- Modelo de juguete reproducible (`examples/make_tiny.py`) con 2.000 estados ocultos simulados para validar el pipeline en unos 3 segundos.
- Documentación bilingüe tailandés/inglés del procedimiento y de los resultados negativos.

## Casos de uso

- Evaluación de técnicas de edición de cabeza frente a fine-tuning: permite reproducir el experimento completo en CPU antes de comprometer horas de GPU, comparando el coste de un ajuste en forma cerrada con el de un entrenamiento LoRA convencional.
- Intercambio de cabezas entre modelos del mismo tokenizador: útil para sustituir la cabeza de un modelo base por la de una versión afinada en otro idioma (el propio Srida v1 se construyó así, con la cabeza tailandesa de centillex Wisp v3.3 sobre Qwen4-35B-A3B).
- Mitigación de fugas de idioma en producción: el pipeline permite medir, sobre estados ocultos reales, cuánto se reduce la masa de probabilidad de tokens no deseados antes de aplicar la edición al modelo desplegado.
- Auditoría de ficheros GGUF: `headswap.py` verifica byte a byte que solo se modifican los tensores declarados, lo que sirve para validar integridad en pipelines de distribución de pesos.
- Investigación sobre representaciones internas: el volcado de `output.weight` y la simulación sobre estados ocultos permiten estudiar la separabilidad lineal entre contextos de error y contextos legítimos.
- Docencia y reproducibilidad: el modelo de juguete y el quickstart de 3 segundos permiten demostrar en un portátil cómo funciona una edición rank-1 y por qué puede fallar en modelos reales.
- Base para experimentos propios: los scripts son puntos de partida para probar ediciones de cabeza en otros modelos GGUF con licencia permisiva.

## Benchmarks y rendimiento

El autor publica resultados del experimento sobre Srida v1.1 (84.884 filas editadas), con criterio de aceptación fijado antes de la ejecución: reducción de fugas de al menos el 50 % y pérdida máxima del 2 % en respuestas solicitadas en chino o ruso.

| α | Reducción de fugas | Pérdida en respuestas solicitadas zh/ru | Pérdida en chino entre comillas |
|---:|---:|---:|---:|
| 8 | 7,0 % | 1,7 % | 5,1 % |
| 16 | 12,9 % | 5,5 % | 10,7 % |

Ninguna configuración cumple el criterio: la reducción de fugas queda muy por debajo del 50 % y la pérdida en respuestas legítimas supera el 2 % a partir de α=16. En el modelo de juguete, con α=8 y T=0,7, la edición reduce un 95,2 % la masa de probabilidad sobre filas prohibidas en contexto tailandés (de 0,9908 a 0,0478) con solo un 2,2 % de pérdida en el contexto entre comillas, pero el autor advierte que el juguete está construido para ser separable y el modelo real no lo es.

## Requisitos de hardware

- CPU únicamente: los scripts de intercambio, volcado, ajuste y simulación no requieren GPU; el quickstart se ejecuta en unos 3 segundos.
- Dependencias: Python 3.9 o superior, `gguf` (probado con 0.19.0) y `numpy` (probado con 2.5.5).
- El volcado de `output.weight` a float16 de un modelo grande requiere RAM proporcional al tamaño del vocabulario por la dimensión oculta; para Srida v1.1 (84.884 filas editadas) conviene disponer de varios GB libres.
- La aplicación de la edición al modelo real y su evaluación cualitativa sí requieren el hardware de inferencia del modelo base (Qwen4-35B-A3B), no incluido en este repositorio.
- No se publican datos de latencia ni throughput de inferencia, porque el repositorio no incluye un motor de inferencia propio.

## Comparativa con modelos similares

| Repositorio | Tipo | Enfoque | Licencia | Estado |
|---|---|---|---|---|
| botnick/gguf-head-edit | Herramientas + resultado negativo | Edición rank-1 de la cabeza de salida en GGUF | Apache-2.0 | Publicado, sin métricas de aceptación |
| botnick/Srida-v1-Qwen4-35B-TH-Uncensored | Modelo (base del experimento) | Qwen4-35B-A3B sin censura con cabeza tailandesa de centillex Wisp v3.3 | No disponible en la información | Publicado |
| Herramientas genéricas de merge de LoRA (por ejemplo, scripts de llama.cpp) | Utilidades | Combinación de adaptadores LoRA con pesos base | Varía según herramienta | No disponible en la información |

No se dispone de información sobre otros repositorios que implementen edición de cabeza rank-1 condicionada al estado oculto, por lo que la comparativa directa no está disponible.

## Limitaciones y advertencias

- Resultado negativo documentado: la edición no cumple el criterio de aceptación en el modelo real; no debe presentarse como una solución validada para eliminar fugas de idioma.
- El modelo de juguete está diseñado para ser separable linealmente; sus cifras (95 % de reducción con 2 % de pérdida) no son extrapolables a modelos reales.
- La edición rank-1 depende de que el estado oculto separe errores de usos legítimos; si la separación es débil, se penalizan respuestas solicitadas por el usuario.
- El repositorio no contiene un modelo desplegable ni pesos: es un conjunto de scripts y documentación.
- Solo se documentan tailandés e inglés; el resto de idiomas no está cubierto.
- No se publican datos de sesgos, alucinación ni evaluaciones de seguridad del modelo base.
- La licencia Apache-2.0 cubre los scripts del repositorio, pero el uso comercial del modelo base Srida v1.1 debe verificarse en su propia ficha.
- Los scripts asumen ficheros GGUF con la estructura esperada; no se documenta compatibilidad con arquitecturas distintas de llama ni con cuantizaciones específicas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/gguf-head-edit
- Modelo base Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del autor: https://srida.ai
- README en inglés: https://huggingface.co/botnick/gguf-head-edit/blob/main/README.en.md
- Resultado del experimento: https://huggingface.co/botnick/gguf-head-edit/blob/main/srida/RESULT.md
- Licencia: https://huggingface.co/botnick/gguf-head-edit/blob/main/LICENSE
