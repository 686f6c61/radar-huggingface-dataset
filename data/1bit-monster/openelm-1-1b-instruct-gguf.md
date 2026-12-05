# 1bit-MONSTER/OpenELM-1.1B-Instruct-GGUF

## Resumen

OpenELM-1.1B-Instruct es un modelo de lenguaje de 1.079.891.456 parámetros desarrollado por Apple, publicado originalmente bajo la Apple Machine Learning Research License (apple-amlr). Forma parte de la familia OpenELM, una serie de modelos eficientes diseñados para investigación en procesamiento de lenguaje natural, y esta ficha concreta documenta una redistribución comunitaria en formato GGUF (cuantización Q4_K_M) alojada por el usuario 1bit-MONSTER, que no ha cuantizado ni convertido los pesos, sino que re-aloja los bytes de RichardErkhov en una revisión concreta.

El interés de esta publicación es doble: por un lado, ofrece una vía práctica de ejecutar el modelo Instruct de Apple en entornos con llama.cpp o el motor 1bit; por otro, el propio autor advierte que la cuantización Q4_K_M no alcanza su umbral de calidad (91,7 % de coincidencia top-1 y KLD media de 0,0228 frente al BF16, medido sobre 16 x 512 fragmentos de wikitext-2 en CPU), y recomienda usar Q8_0 o superior si se busca fidelidad.

La relevancia actual es limitada: se trata de un modelo de 1.1B parámetros con licencia estrictamente de investigación, sin uso comercial permitido, y con una cuantización que el propio publicador desaconseja para calidad. Es útil como referencia para experimentación académica y para probar pipelines de cuantización GGUF, no como base para productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base transformer de la familia OpenELM de Apple) |
| Parametros totales | 1.079.891.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr (Apple Machine Learning Research License), uso solo de investigacion |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento en la informacion proporcionada para esta publicacion. El modelo base es apple/OpenELM-1_1B-Instruct, de la familia OpenELM de Apple, pero esta ficha no incluye datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información disponible.

El único dato técnico relevante de esta publicación es el proceso de cuantización: se trata de un archivo Q4_K_M generado por RichardErkhov y re-alojado sin modificaciones por 1bit-MONSTER. El autor reporta que la cuantización mide 91,7 % de coincidencia top-1 y una KLD media de 0,0228 frente al BF16 del modelo original, sobre 16 contextos de 512 tokens de wikitext-2, en CPU, con fecha 2026-11-29. Su umbral de calidad para una cuantización anunciada es del 95 %, por lo que este archivo queda por debajo de su propio estándar.

## Capacidades

- Generacion de texto en modo instruct (el modelo base es una variante Instruct).
- No se documentan en la informacion disponible capacidades de codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de function calling ni de agentes multi-paso.
- No se documenta modo thinking ni etiquetas think.
- Capacidades multilingues: no disponibles.
- El autor indica que en el motor 1bit OS v2026.49-rc1 el modelo no se ejecuta en la GPU HRX por un nodo RMS_NORM por cabeza no soportado.

## Casos de uso

- Investigacion academica sobre modelos pequenos: el modelo puede usarse en experimentos de generacion de texto controlados dentro de entornos academicos, ya que la licencia apple-amlr restringe el uso a investigación científica no comercial.
- Evaluacion de pipelines de cuantizacion GGUF: sirve para comparar la fidelidad de Q4_K_M frente a BF16 usando la metodología reportada (coincidencia top-1 y KLD sobre wikitext-2), como caso de estudio de pérdida de calidad en modelos de ~1B.
- Pruebas de integracion con llama.cpp: al ser un GGUF estándar, permite validar flujos de carga, inferencia y benchmark en CPU o GPU con llama.cpp antes de escalar a modelos mayores.
- Desarrollo y depuracion del motor 1bit: el issue documentado sobre el nodo RMS_NORM por cabeza en la GPU HRX convierte este archivo en un caso de prueba para corregir compatibilidad de kernels.
- Docencia sobre licencias de modelos abiertos: el contraste entre "open" en el nombre y una licencia restrictiva de solo investigación es un ejemplo práctico para discutir implicaciones legales en clase.
- Comparativas de eficiencia en hardware de consumo: con 1.1B parámetros y un archivo de ~0.7 GB, permite medir throughput en equipos modestos (el autor reporta 7356 tok/s en pp512 y 234 tok/s en tg128 con backend Vulkan en Strix Halo, mediciones de 2026-09 ya obsoletas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los únicos datos numéricos son de fidelidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 91,7 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0228 | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| pp512 (prefill) | 7356 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |
| tg128 (generacion) | 234 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 0,7 GB, por lo que la inferencia cabe en cualquier GPU de consumo con al menos 1-2 GB de memoria libre, o incluso en CPU.
- GPU recomendadas: no se especifican requisitos mínimos; el autor reporta mediciones en Strix Halo (GPU integrada) con Vulkan, backend ya retirado.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamano del archivo.
- Opciones de despliegue: llama.cpp (ruta GGUF estándar) y el motor 1bit (`1bit serve -m OpenELM-1_1B-Instruct.Q4_K_M.gguf --device hrx`).
- Advertencia de compatibilidad: en 1bit OS v2026.49-rc1 el modelo no se ejecuta en la GPU HRX por un nodo RMS_NORM por cabeza no soportado (issue engine#3554).
- Latencia y throughput: los únicos datos disponibles son los de la tabla anterior (Vulkan, Strix Halo, 2026-09), no re-medidos para la ruta HRX actual.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa. A modo de contexto estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| OpenELM-1.1B-Instruct (esta ficha, GGUF Q4_K_M) | 1,08B | no disponible | apple-amlr (solo investigacion) | GGUF |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: apple-amlr limita el uso a investigación científica no comercial y desarrollo académico; no se permite uso comercial, desarrollo de productos ni integración en productos o servicios comerciales.
- Calidad de cuantizacion por debajo del umbral del propio publicador: 91,7 % de coincidencia top-1 frente al 95 % exigido; se recomienda Q8_0 o superior para calidad.
- Sin datos de benchmarks de calidad publicados en esta ficha: no se puede evaluar el rendimiento real en tareas como razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de modelos de 1B parámetros.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Incompatibilidad conocida con la GPU HRX del motor 1bit en la version indicada.
- Las mediciones de rendimiento corresponden a un backend (Vulkan) ya retirado y no reflejan el estado actual del motor.
- El repositorio no ha sido cuantizado ni verificado por el publicador más allá de la re-subida de bytes de un tercero.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/1bit-MONSTER/OpenELM-1.1B-Instruct-GGUF
- Modelo base: https://huggingface.co/apple/OpenELM-1_1B-Instruct
- Cuantizacion original: https://huggingface.co/RichardErkhov/apple_-_OpenELM-1_1B-Instruct-gguf
- Repositorio del motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue de compatibilidad HRX: https://github.com/1bit-MONSTER/engine/issues/3554
- Pagina de familias del publicador: https://huggingface.co/1bit-MONSTER#families
