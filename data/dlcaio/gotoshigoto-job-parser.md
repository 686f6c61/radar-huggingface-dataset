# dlcaio/gotoshigoto-job-parser

## Resumen

Gotoshigoto job parser es un adaptador LoRA de extraccion de informacion desarrollado por el usuario dlcaio sobre el modelo base Qwen3-4B-Instruct-2507 en su version cuantizada a 4 bits de MLX. Su proposito es leer descripciones de empleo en ingles y japones y proponer afirmaciones verificables sobre requisitos laborales (visa, residencia, idioma, salario, experiencia), conservando siempre la linea exacta del texto fuente que respalda cada sugerencia. No es un modelo de generacion de texto al uso: el checkpoint incluye cabeceras personalizadas de clasificacion que un pipeline estandar de PEFT o text-generation no puede interpretar.

El modelo resuelve un problema muy concreto de extraccion estructurada con trazabilidad: en lugar de responder libremente, emite sugerencias con numero de linea, cita literal, campo, valor y metodo, dejando los campos sin evidencia suficiente como nulos. Esta disenado para revision humana de textos de empleador, no para decisiones automaticas sobre candidatos.

Su relevancia practica radica en que puede ejecutarse en CPU con NumPy (con una variante opcional en C con OpenMP), sin GPU, y con un checkpoint de apenas 55,4 MB que contiene 13,85 millones de parametros entrenados. La licencia Apache 2.0 facilita su reutilizacion, aunque el alcance es deliberadamente limitado y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-4B-Instruct-2507 (transformer decoder-only) con cabeceras de clasificacion personalizadas |
| Parametros totales | 13.851.178 parametros entrenados en 118 tensores (adaptador); el backbone Qwen3-4B se descarga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el worker limita a 6.144 tokens por lote y 300 lineas por oferta |
| Tipos de cuantizacion | backbone en 4 bits (snapshot MLX); inferencia en CPU con aritmetica FP32 y redondeo BF16 en pasos intermedios |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint de 55.416.952 bytes) |

## Arquitectura y entrenamiento

El adaptador aplica matrices LoRA de rango 32 a las proyecciones query, value, salida de atencion y down del MLP de las capas 24 a 35 del backbone Qwen3-4B-Instruct-2507. Sobre esa base se anaden una proyeccion compartida y nueve cabeceras de clasificacion, una por campo de extraccion (ingles, arreglos de trabajo, solicitudes desde el extranjero, patrocinio de visado, habilidades, anos de experiencia, rangos salariales en yenes y otras cualificaciones). El clasificador combina el estado final de nueva linea de cada linea con su estado oculto medio; la atencion es causal, por lo que una excepcion posterior en el texto puede pasarse por alto. Un decodificador posterior comprueba contradicciones y evidencia explicita, y ciertas afirmaciones directas pueden generar sugerencia aunque el clasificador se abstenga.

El entrenamiento se realizo en una RTX 5090 con tres pasadas sobre 2.000 ofertas de 263 empleadores. Cada campo recibio el mismo peso en el objetivo principal, y la mitad de ese peso se asigno a ejemplos desconocidos, incluidos casos con menciones enganosas. El ejercicio de elegibilidad conto con 68 citas de entrenamiento distintas, 88 extractos adicionales revisados por maquina y 112 casos redactados. Se usaron 60 ofertas de validacion para elegir umbrales y checkpoint, y la evaluacion final cubrio 200 ofertas adicionales de 64 empleadores, separando identidades de empleador y portales entre particiones. No se distribuyen descripciones de empleador ni ficheros de anotacion.

## Capacidades

- Extraccion de afirmaciones estructuradas sobre requisitos laborales a partir de texto libre en ingles y japones.
- Trazabilidad obligatoria: cada sugerencia incluye numero de linea (base 1), cita literal exacta, campo, valor y metodo.
- Deteccion de restricciones de residencia, permisos de trabajo, patrocinio de visado, solicitudes desde el extranjero, nivel de japones (codigos tipo N2), nivel de ingles, habilidades, anos de experiencia, rangos salariales en yenes y otras cualificaciones.
- Distincion entre ausencia de evidencia y afirmacion negativa: un campo desconocido indica solo que no hubo soporte suficiente.
- Reglas directas de texto con puntuacion nula, complementarias al clasificador.
- Decodificador con comprobacion de contradicciones y evidencia explicita.
- Ejecucion offline en CPU tras la descarga inicial de pesos y backbone.
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso; su salida es una estructura JSON con sugerencias.

## Casos de uso

- Revision de ofertas de empleo en portales japoneses: el modelo procesa lotes de hasta 80 ofertas (300 lineas y 1.000 caracteres por linea) y devuelve sugerencias con cita literal para que un revisor humano confirme requisitos de visado, residencia o idioma antes de publicar la ficha.
- Auditoria de cumplimiento en textos de empleador: permite localizar afirmaciones sobre patrocinio de visado o permisos de trabajo y contrastarlas con la linea exacta del original, reduciendo el riesgo de interpretaciones erroneas en revisiones legales internas.
- Enriquecimiento de bases de datos de empleo: las sugerencias estructuradas (campo, valor, linea) pueden alimentar un pipeline de indexacion o etiquetado que marque ofertas que requieren revision manual por ambiguedad.
- Control de calidad de anuncios publicados: el decodificador detecta contradicciones entre lineas (por ejemplo, una excepcion posterior que invalida un requisito previo) y las expone al revisor.
- Filtrado previo en busquedas de empleo: la aplicacion Gotoshigoto puede usar las sugerencias para clasificar ofertas por elegibilidad potencial, siempre con revision humana antes de cualquier decision.
- Analisis de mercado laboral: agregando los campos extraidos sobre grandes conjuntos de ofertas se pueden estimar proporciones de ofertas con patrocinio de visado, requisitos de japones o rangos salariales, con la precaucion de que las etiquetas son incompletas.
- Prototipado en entornos sin GPU: al ejecutarse en CPU con NumPy o con el descompresor C/OpenMP, es viable en portatiles o servidores modestos para pruebas de extraccion sobre corpus pequenos.

## Benchmarks y rendimiento

Resultados en GPU sobre cinco politicas (patrocinio, solicitudes desde el extranjero, japones, ingles y arreglos de trabajo), agrupando coincidencias distintas de oferta, campo y valor. El silencio no genera verdaderos positivos.

| Metodo | Correctos | Extra | Perdidos | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Clasificador solo | 149 | 40 | 193 | 78,8% | 43,6% | 56,1% |
| Primeras comprobaciones de evidencia | 142 | 7 | 200 | 95,3% | 41,5% | 57,8% |
| Comprobaciones revisadas, exploratorio | 136 | 0 | 206 | 100% | 39,8% | 56,9% |

El parser revisado hizo coincidir 134 de esos 136 valores de politica con la linea de referencia exacta. En los nueve campos obtuvo 64,4% de F1 con 73 predicciones extra, y recupero solo 11 de 63 arreglos de trabajo. Las etiquetas fueron revisadas por maquina y la fila final es una comprobacion de regresion tras cambios en el decodificador; cero valores extra en estos ejemplos no implica precision perfecta en ofertas nuevas.

## Requisitos de hardware

- Inferencia en CPU: Python 3.12 y Node.js 22 en maquina little-endian, varios GB de RAM y aproximadamente 2,4 GB para los ficheros del modelo (checkpoint mas backbone de 4 bits y tokenizador).
- GPU: no es necesaria para inferencia; el entrenamiento se realizo en una RTX 5090.
- Opcion de aceleracion: descompresor en C con GCC y OpenMP (`unpack.c` compilado como `unpack.so`) para matrices mas rapido que la implementacion NumPy por defecto, que puede ser lenta.
- Despliegue: descarga con `huggingface-hub==1.16.1`, lector propio incluido en el repo y ejecucion con `python cpu.py < example.json`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque las cabeceras personalizadas no las interpreta un pipeline estandar.
- Latencia y throughput: no disponibles; el autor advierte que la implementacion NumPy puede ser lenta y recomienda el descompresor C con `OPENBLAS_NUM_THREADS=4` y `OMP_NUM_THREADS=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gotoshigoto job parser (este) | 13,85 M entrenados (LoRA sobre Qwen3-4B) | no disponible (limite de 6.144 tokens por lote) | Extraccion de requisitos laborales con cita | Apache 2.0 | Hugging Face, ejecucion en CPU |
| Qwen3-4B-Instruct-2507 | 4.000 M | no disponible en esta ficha | LLM generalista de instrucciones | Apache 2.0 | Hugging Face |
| Modelos de extraccion NER genericos | no disponible | no disponible | Etiquetado de entidades | variable | variable |

La comparativa con alternativas especificas de extraccion de ofertas de empleo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para revision de texto de empleador; debe mantenerse alejado de curriculos, decisiones individuales sobre candidatos, rechazo automatico y asesoramiento migratorio.
- Las predicciones son incompletas y una cita real puede interpretarse mal; el propio autor indica que se necesita revision humana independiente y nuevos empleadores antes de decidir un despliegue.
- La atencion causal puede hacer que se pierda una excepcion posterior en el texto.
- El score del clasificador no esta calibrado; las reglas directas tienen score nulo.
- Los campos publicos permanecen nulos y `publishable` es siempre falso; un valor `none` en idioma exige renuncia explicita.
- Las decisiones cercanas a un umbral pueden variar entre hardware por el redondeo BF16 en pasos intermedios.
- El recall es bajo (43,6% en el clasificador solo, 39,8% en la version revisada) y la recuperacion de arreglos de trabajo es especialmente debil (11 de 63).
- Requiere el lector incluido; un pipeline estandar de text-generation o PEFT no puede interpretar las cabeceras personalizadas.
- No se distribuyen descripciones de empleador ni anotaciones, lo que limita la reproducibilidad externa.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre el alcance recomendado deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlcaio/gotoshigoto-job-parser
- Aplicacion Gotoshigoto: https://gotoshigoto.vercel.app/
- Modelo base en MLX: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Ejemplos locales: example.json (incluido en el repositorio del modelo)
- Checkpoint: model.safetensors (incluido en el repositorio del modelo)
- Configuracion: config.json (incluido en el repositorio del modelo)
