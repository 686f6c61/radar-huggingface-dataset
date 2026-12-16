# 123pyLeo/WeVisOne-VL-2B-vln

## Resumen

WeVisOne-VL-2B-vln es un ajuste fino de WeVisOne-VL-2B, un modelo de vision-lenguaje desarrollado por Tencent que combina un codificador de imagen con un decodificador de lenguaje basado en Qwen3-VL. La variante vln, publicada por el usuario 123pyLeo, especializa el modelo en localizacion visual a partir de texto: grounding por puntos, cajas y regiones, y comprension de expresiones referenciales. El autor indica explicitamente que no es una politica de navegacion, pese a las siglas vln del nombre.

El ajuste se limita a los bloques 13 a 16 (en base uno) del decodificador de lenguaje, entrenados durante una epoca sobre 21.000 expresiones referenciales con supervision de caja, region y punto. El codificador de imagen y el decodificador de mascaras conservan los pesos originales. El modelo tiene 2.441.744.384 parametros y un tamano de repositorio de 5,3 GB, con licencia Apache 2.0.

Su relevancia practica radica en que incluye un runtime de inferencia completo (pesos, tokenizador, procesador de imagen, decodificador de mascaras y helper de inferencia en formato fijo) que devuelve coordenadas en una escala 0-1000, lo que simplifica la integracion en pipelines de grounding sin necesidad de ensamblar componentes externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo Qwen3-VL (codificador de imagen + decodificador de lenguaje + decodificador de mascaras) |
| Parametros totales | 2.441.744.384 (~2,44 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los bloques modificados se almacenan en FP32; el resto en BF16 original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de tencent/WeVisOne-VL-2B, una arquitectura de vision-lenguaje que acopla un codificador de imagen con un decodificador de lenguaje de la familia Qwen3-VL y un decodificador de mascaras para segmentacion. En esta variante solo se ajustan los bloques 13 a 16 (en base uno) del decodificador de lenguaje, durante una epoca, sobre 21.000 expresiones referenciales con supervision combinada de caja, region y punto. El codificador de imagen y el decodificador de mascaras mantienen los pesos originales sin cambios.

Una particularidad tecnica relevante es la gestion de precision: los bloques modificados se guardan en FP32 y el resto de tensores principales en su BF16 original. El autor advierte que la carga en BF16 redondea los pesos ajustados, por lo que recomienda inferencia en FP32. El runtime incluido incorpora un decodificador de formato fijo que devuelve coordenadas [x, y] o [left, top, right, bottom] en una escala de 0 a 1000, asumiendo un unico objetivo visible y forzando la salida de coordenadas incluso cuando el objeto no esta presente. Para generacion no restringida o mascaras se debe usar el runtime original de Tencent.

## Capacidades

- Localizacion visual por puntos (point grounding): devuelve coordenadas [x, y] en escala 0-1000 para un objetivo descrito en texto.
- Localizacion por caja delimitadora (box grounding): devuelve [left, top, right, bottom] en escala 0-1000.
- Comprension de expresiones referenciales: identifica el objeto al que se refiere una descripcion textual.
- Segmentacion por mascaras: mediante el runtime original, genera mascaras del objetivo descrito.
- Generacion de texto e inferencia imagen-texto a texto (pipeline image-text-to-text).
- Salida en formato fijo mediante el helper de inferencia incluido, con temperatura configurable (0.0 para decodificacion determinista).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Anotacion automatica de datasets de grounding: el modelo puede generar cajas y puntos para expresiones referenciales sobre imagenes, acelerando la creacion de conjuntos de entrenamiento en tareas de deteccion guiada por lenguaje.
- Robotica asistida y manipulacion: dado un comando textual ("la persona de la izquierda"), el modelo devuelve la ubicacion del objetivo en la imagen para que un modulo de control calcule la trayectoria; el autor advierte que no es una politica de navegacion, pero si sirve como modulo de percepcion.
- Accesibilidad visual: descripciones referenciales convertidas en coordenadas permiten resaltar en pantalla el objeto mencionado por un usuario en aplicaciones de asistencia.
- Interfaces de busqueda visual: localizar en una imagen el elemento descrito por una consulta de texto para sistemas de e-commerce o catalogos.
- Segmentacion interactiva en edicion de imagen: usando el runtime original con tarea de segmentacion, obtener mascaras del objeto referido por texto para recorte o retoque.
- Analisis de escenas en vigilancia o conduccion: localizar peatones, vehiculos u objetos descritos por texto en fotogramas, siempre que se asuma un unico objetivo visible por consulta.
- Verificacion de pipelines de vision: el helper de formato fijo devuelve coordenadas deterministas con temperatura 0.0, util para pruebas de regresion en sistemas de percepcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,44 mil millones de parametros en FP32 (precision recomendada por el autor) el peso de los tensores ronda los 9,8 GB, mas el estado de activaciones y el procesador de imagen.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU con al menos 16 GB de VRAM es el minimo razonable en FP32; no se confirma ningun modelo concreto.
- Cabe en GPU de consumo: previsiblemente en tarjetas de 16 GB o mas en FP32, aunque el autor no lo confirma; en BF16 los pesos ajustados se redondean.
- Opciones de despliegue: el autor proporciona un runtime propio (`wevisone_vl`, clase `WeVisOneVL` con `device="auto"` y `dtype="float32"`) y un script `infer.py` con tareas `point` y `referring`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WeVisOne-VL-2B-vln | 2,44 mil millones | no disponible | Apache 2.0 | Ajuste fino de bloques 13-16 para grounding por punto, caja y region |
| tencent/WeVisOne-VL-2B (base) | no disponible | no disponible | no disponible | Modelo original de Tencent; incluye runtime con segmentacion y generacion libre |
| Otros modelos de grounding visual | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre esta variante y su modelo base ni con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El decodificador de formato fijo asume un unico objetivo visible y fuerza la salida de coordenadas aunque el objeto no exista en la imagen, lo que puede producir localizaciones espurias.
- La carga en BF16 redondea los pesos ajustados; el autor recomienda FP32 para inferencia, lo que aumenta los requisitos de memoria.
- El modelo no es una politica de navegacion, pese a las siglas vln del nombre; no debe usarse como controlador de movimiento.
- Para generacion no restringida o segmentacion por mascaras hay que usar el runtime original incluido, no el helper de formato fijo.
- Riesgo de alucinacion en expresiones referenciales ambiguas o con multiples objetivos: no disponible como dato medido, pero el comportamiento de forzar coordenadas lo agrava.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y LICENSE-runtime para terminos del modelo y de terceros, incluido el runtime incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un ajuste reciente sin validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/123pyLeo/WeVisOne-VL-2B-vln
- Modelo base en Hugging Face: https://huggingface.co/tencent/WeVisOne-VL-2B
- Repositorio de Tencent WeVisOne-VL: https://github.com/Tencent/WeVisOne-VL
