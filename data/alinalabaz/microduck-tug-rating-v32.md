# alinalabaz/microduck-tug-rating-v32

## Resumen
`alinalabaz/microduck-tug-rating-v32` es una política de control para el entorno de simulación Microduck Arena (prueba de "tug of war"), publicada por el usuario alinalabaz el 26 de diciembre de 2026. Se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, y su licencia y datos de entrenamiento no están documentados en la información disponible. El modelo está pensado únicamente para simulación: no es un controlador para un robot real.

El artefacto combina dos comportamientos. Para los cinco "rating bouts", la política identifica la pose inicial (a partir de los ángulos articulares) y reproduce una tape de acciones en lazo abierto claveada por la acción anterior; estas tapes provienen de entradas publicadas por DenRakEiw y jrubiosainz y han sido refinadas mediante búsqueda local del autor. Para cualquier otro bout (incluidos los de copa), se activa una red neuronal afinada con aprendizaje por refuerzo en siete ejecuciones consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

La relevancia es acotada: se trata de una entrada de competición en la Microduck Arena con un rating de 169,006873 cm, ligeramente superior a su versión anterior (169,006734 cm) y prácticamente idéntica a la entrada líder en el momento de su construcción (169,006735 cm). La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v31`, de modo que en un bout de copa el comportamiento es exactamente el mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (entrada 61 observaciones, salida 14 acciones) exportada a ONNX; no se especifica el tipo exacto de capa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; actúa por pasos de simulación) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La política consta de una red de cuatro capas que consume 61 observaciones y produce 14 acciones, empaquetada en un único archivo ONNX. En los cinco rating bouts, el comportamiento no proviene de la red sino de tapes de acciones en lazo abierto, claveadas por la acción emitida en el paso anterior tras reconocer la pose articular de inicio. Las tapes se registraron a partir de entradas de terceros: la seed 1 de `DenRakEiw/microduck-git-pull-force-v17g-169006`, la seed 2 de `DenRakEiw/microduck-git-pull-force-v17b-169006`, la seed 3 de `jrubiosainz/microduck-tug-r27-8ad6477d`, y las seeds 4 y 5 de `DenRakEiw/microduck-git-pull-force-v17f-169006`. Sobre ellas se aplicó búsqueda local del autor, con mejoras por bout entre +0,00000 cm y +0,00090 cm.

Para el resto de bouts, la red parte del punto de control `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida, el autor ejecutó siete pases consecutivos de ajuste fino con aprendizaje por refuerzo contra el campo de copa. El ajuste modificó las cuatro capas ligeramente (cambio máximo en cualquier peso de 0,088, típico de 0,01); el normalizador de observaciones quedó intacto. No se documentan hiperparámetros, número de tokens ni detalles del algoritmo de RL.

## Capacidades
- Control de políticas en simulación para la tarea de "tug of war" de Microduck Arena, con 14 dimensiones de acción.
- Reproducción de tapes open-loop en cinco rating bouts identificados por la pose articular de inicio.
- Política neuronal reactiva para bouts de copa con inicialización aleatoria secreta (las tapes nunca se activan).
- Inferencia en formato ONNX, ejecutable con runtime estándar de ONNX.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión ni soporte multilingüe: no es un modelo de lenguaje.
- No documenta tool calling, function calling, uso como agente ni capacidades multimodales.
- Uso exclusivo en simulación: la propia model card indica que no es un controlador para un robot real.

## Casos de uso
- Competición en Microduck Arena: participación directa en la liga de Tug of War dentro del Space `pollen-robotics/microduck-arena`, donde el modelo compite con bouts puntuados por posición del marcador en centímetros.
- Banco de pruebas de búsqueda local de políticas: el artefacto sirve como referencia para evaluar cómo pequeñas mejoras de búsqueda (del orden de 0,00001 a 0,0009 cm) se trasladan al rating agregado.
- Estudio de transferencia entre entornos de copa: la política permite comparar el efecto de siete pases de fine-tuning con RL sobre una red preexistente, manteniendo fijo el normalizador de observaciones.
- Reproducción de resultados de terceros: las tapes permiten reproducir puntuaciones de entradas de DenRakEiw y jrubiosainz y verificar consistencia numérica (p. ej. comparación de la seed 1 con la entrada original).
- Integración en pipelines de evaluación automatizada de políticas robóticas simuladas: un único fichero ONNX con interfaz fija de 61 entradas y 14 salidas simplifica la carga y la evaluación repetida.
- Análisis comparativo de la cadena de derivaciones: al documentar cada tape y su fuente, el modelo es útil para auditar cómo versiones encadenadas (`v2` a `v17g`, `r25` a `r27`, `cup7`) se distribuyen mejoras entre autores.
- Referencia para desarrollo de agentes de búsqueda sobre entornos de control continuo, ya que la model card describe explícitamente el bucle de captura de tape, búsqueda local y publicación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas sobre conjuntos estándar (MMLU, HumanEval, GSM8K, etc.) al no tratarse de un modelo de lenguaje. Sí se documentan puntuaciones del entorno:

| Metrica | Valor |
|---|---|
| Rating agregado (esta entrada) | 169,006873 cm |
| Rating de `tug-rating-v31` | 169,006734 cm |
| Rating de `jrubiosainz/tug-r33 search remix` (líder al construir) | 169,006735 cm |
| Rating bout seed 1 (esta entrada, +0,00090 cm sobre la fuente) | 169,05785 cm |
| Rating bout seed 2 (esta entrada, +0,00000 cm) | 169,12675 cm |
| Rating bout seed 3 (esta entrada, +0,00000 cm) | 168,82380 cm |
| Rating bout seed 4 (esta entrada, +0,00000 cm) | 169,46824 cm |
| Rating bout seed 5 (esta entrada, +0,00006 cm sobre la fuente) | 168,55773 cm |

## Requisitos de hardware
- VRAM estimada: no disponible (la model card no indica número de parámetros de la red ni tamaño del archivo ONNX; el repositorio ocupa 0,0 GB según Hugging Face, compatible con modelos de un archivo muy pequeño).
- GPU recomendadas: no disponible; al ser un artefacto de control de baja dimensión (61 entradas, 14 salidas) lo esperable es que sea ejecutable en CPU, aunque no se documenta oficialmente.
- Cabe en GPU de consumo: muy probablemente sí por el tamaño reducido del artefacto, pero no se especifican modelos concretos.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime); no se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni herramientas de inferencia de LLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating en Microduck Arena | Contexto / interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v32` | Política ONNX, 61 in / 14 out | 169,006873 cm | No aplica (control continuo) | no disponible | Hugging Face, librería `microduck` |
| `jrubiosainz/microduck-tug-r33-search-remix` | Política de competición | 169,006735 cm (referencia citada) | No aplica | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v31` | Política de competición | 169,006734 cm | No aplica | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red | no disponible en la información | No aplica | no disponible | Hugging Face |

## Limitaciones y advertencias
- Uso exclusivamente en simulación: la model card advierte explícitamente de que no es un controlador para un robot real; no debe emplearse en sistemas físicos.
- Licencia no disponible: no es posible verificar condiciones de uso comercial, atribución ni restricciones de redistribución.
- Idiomas no disponibles y arquitectura no detallada: al no ser un modelo de lenguaje, no debe evaluarse con métricas de NLP ni con benchmarks habituales (MMLU, HumanEval, GSM8K).
- Dependencia de tapes de terceros: cinco de los bouts se reproducen desde archivos de DenRakEiw y jrubiosainz; el comportamiento en esos inicios es herencia de sus políticas, no del ajuste fino del autor.
- Diferencia marginal respecto a la versión previa: la mejora de rating es de 0,000139 cm sobre `tug-rating-v31`; en bouts de copa la política es idéntica, por lo que el beneficio práctico se limita a los cinco rating bouts.
- Inicialización aleatoria secreta en bouts de copa: las tapes no se activan allí, de modo que la porción de búsqueda no contribuye en esas pruebas.
- Rutas de derivación largas y encadenadas (18 modelos base declarados): la trazabilidad completa depende de las model cards de cada escurrimiento intermedio (`v2`, `v3`, `v4`, `v16`, `v17` hasta `v17g`), no todas documentadas aquí.
- Riesgo de ambigüedad de autoría: el autor indica que las tapes de su seed 1 a 5 provienen de terceros y que no conoce cuál de las entradas con rating coincidente se publicó primero (caso "Tug Norris" de GinDuck frente a `rocm-2c9884b2` de jrubiosainz).
- Ausencia de datos sobre robustez, sesgos o comportamiento fuera de distribución: la información disponible no permite estimar el rendimiento en condiciones distintas a los bouts de Microduck Arena.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v32
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base declarada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base declarada (revisión de referencia en la card): `916771bdb7e9273f943ec581f8b6783e2aa2d125`
- Base declarada: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada previa del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v31
- Entrada citada de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Entrada citada de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
- Entrada citada de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Entrada citada de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17f-169006
- Entrada citada de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Entrada citada de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r33-search-remix (referencia de líder citada en la card)
