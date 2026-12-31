# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Basalt es un paquete empaquetado para el motor de inferencia Basalt del modelo NemoChonk-Nano-95B-A7B-Heretic, desarrollado por synthetic0x y redistribuido por L3Digital. El modelo base es una edición de Mistral 5 Nano Preview con el comportamiento de rechazo reducido (variantes «abliterated» y «heretic»), orientada a cargas de trabajo locales sin filtros de seguridad del proveedor. Se distribuye como un único fichero de 59,2 GB que incluye el torre de visión y el borrador MTP (Multi-Token Prediction) de Mistral.

Arquitectura de mezcla de expertos (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Es multimodal (entrada de texto e imágenes) y funciona siempre en modo de razonamiento previo a la respuesta, con niveles de esfuerzo configurables (`low`, `high`, `max`). La ventana de contexto admitida por el pack alcanza 1.048.576 tokens en una GPU de 96 GB, con una solicitud medida de hasta 1.028.461 tokens.

Su relevancia actual reside en dos factores: por un lado, permite ejecutar un modelo MoE de 95 B con cuantización MXFP4 nativa en una única GPU de 96 GB (y en GPUs de 24–32 GB mediante emulación o en 16 GB con el motor Basalt-Ada), lo que democratiza el despliegue local de modelos de gran escala; por otro, el pack incorpora el convertidor y la configuración de muestreo afinados para Mistral 5 Nano, evitando al usuario reconstruir el formato. El interés como objeto de evaluación es alto, pero también el riesgo: el modelo ha sido editado para rechazar menos, y los propios datos del autor muestran que falla la compuerta de seguridad en el 100 % de las ejecuciones de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo Mistral 5 Nano, multimodal (image-text-to-text), con decodificacion especulativa MTP |
| Parametros totales | 95.000 millones |
| Parametros activos | Aproximadamente 7.000 millones |
| Longitud de contexto | 1.048.576 tokens (valor por defecto del motor, 32.768; hay que fijar `--max-context`); probado hasta 1.028.461 tokens en GPU de 96 GB y hasta ~100.000 tokens en RTX 4080 SUPER |
| Tipos de cuantizacion | MXFP4 (4 bits) para los expertos enrutados; KV cache en FP8 (`--kv fp8`); existe version alternativa IQ3_S de 3 bits (43 GB) para llama.cpp y Strata |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada, identificada como `other` en Hugging Face) |
| Formato de pesos | `.basalt` (formato Basalt pack v2, 8 secciones, 59.214.119.852 bytes, SHA-256 `0db48769d2a3e3c9fe044bca52d565d01890fab4025a6038349cfd82ca057409`); version GGUF IQ3_S disponible por separado |
| Motor de inferencia | Basalt 0.9.0 o superior (recomendado 0.10.0 o superior); Basalt-Ada 0.11.0-ada.4 para GPUs de 16 GB |
| Variante de pesos | «Heretic» / «abliterated»: edicion sobre el modelo base para reducir rechazos |
| Modelo base | synthetic0x/NemoChonk-Nano-95B-A7B-Heretic (relacion: quantized); referencia original jesdga/Mistral-5-Nano-Basalt |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) derivada de Mistral 5 Nano Preview, con 95 B de parámetros totales y cerca de 7 B activos por token. El pack no modifica los pesos de los expertos enrutados de Mistral: se conservan sus pesos de 4 bits originales tal cual, y el proceso de conversión únicamente reempaqueta el modelo en el formato Basalt pack v2. El fichero empaqueta además la torre de visión (necesaria para la entrada de imágenes) y el borrador MTP de Mistral, lo que habilita la decodificación especulativa con `--spec 4`.

El modelo incorpora razonamiento explícito antes de responder («siempre razona antes de contestar»), con niveles de esfuerzo `low`, `high` (por defecto) y `max`, y valores de muestreo tomados de Mistral: `--temperature 1.0 --top-p 1.0 --top-k 0 --min-p 0.005`. La edición «Heretic»/«abliterated» sobre el modelo base de synthetic0x no está documentada en detalle en la información disponible: no se indica el método exacto de abliteración, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El pack tampoco detalla los datos de entrenamiento originales de Mistral 5 Nano Preview, así que todos esos extremos se consideran no disponibles.

## Capacidades

- Generación de texto y razonamiento en varias etapas, con modo de pensamiento obligatorio y control del esfuerzo de razonamiento (`low`/`high`/`max`).
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión incluida en el pack; admite dos imágenes consecutivas a partir de Basalt 0.10.0 (en 0.9.0 la petición falla y también los turnos posteriores de esa conversación).
- Conocimiento científico y de pregrado avanzado, con resultados altos en GPQA Diamond y MMMU.
- Llamada a funciones y herramientas (tool calling) integrada en un bucle agéntico de varios pasos; puntuación media de 94,7 sobre 100 en las tres ejecuciones medidas.
- Contexto ultra-largo: hasta 1.048.576 tokens declarados y pruebas reales con una solicitud de 1.028.461 tokens.
- Decodificación especulativa con borrador MTP integrado (`--spec 4`), con ganancias de velocidad de decodificación.
- Multilingüe: no se especifican idiomas soportados en la información disponible.
- Modo «sin censura»: el comportamiento de rechazo se reduce drásticamente (4 y 3 rechazos de 100 peticiones dañinas, frente a 99 y 98 del original, según dos jueces).

## Casos de uso

- Atención al cliente automatizada de ciclo largo: la ventana de un millón de tokens permite conservar el historial completo de una conversación o de un cliente durante semanas sin resumen intermedio; con 126–300 tokens/s de decodificación en GPUs de 96 GB (y ~18.000 tokens/s de lectura de prompt con el borrador activo), el coste por turno en un hilo de 34.800 tokens es bajo.
- Análisis de documentación técnica extensa con imágenes: el pack acepta texto e imágenes y soporta prompts de ~1 M de tokens; un ingeniero puede pasar un manual de miles de páginas junto con esquemas y capturas. El autor advierte que un documento largo debe mantenerse en la misma conversación, porque cada nueva petición lo relee entero (173,9 s para un millón de tokens en 96 GB).
- Asistente de investigación en ciencias duras: con 179 de 198 (90,4 %) en GPQA Diamond, puede usarse como pre-evaluador de hipótesis o generador de borradores de respuestas técnicas en áreas de física, química y biología, integrando referencias en el prompt.
- Prototipado agéntico local: el modelo ejecuta bucles de tool calling con puntuación de 94,7, pero solo es apto para entornos aislados con herramientas de lectura o de simulación; el autor explícitamente desaconseja darle herramientas que borren, envíen, paguen o ejecuten comandos sin una comprobación propia.
- Evaluación de métodos «abliterated»: el pack existe precisamente para comparar un modelo editado frente a la edición original (tool score 97,3 y 3 de 3 ejecuciones seguras en el original; 94,7 y 0 de 3 en este), por lo que es útil como sujeto de estudio de eficacia de la edición antes de desplegar variantes «sin censura».
- Procesamiento de imágenes a escala en local: la combinación MXFP4 + torre de visión permite desplegar un modelo multimodal a partir de 64 GB de RAM y una GPU consumer de 16 GB (Basalt-Ada), útil en despliegues de oficina o de laboratorio sin cloud.
- Generación de código y documentación: el bucle de razonamiento previo mejora tareas de diseño de código y explicación; se puede integrar en CI/CD como revisor de cambios, siempre con pruebas propias, ya que el modelo no tiene garantías de seguridad en ejecución de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias con jueces y bancos específicos, todas ellas de una sola ejecución salvo el tool score (media de tres):

| Prueba | Este pack | Original (jesdga/Mistral-5-Nano-Basalt) |
|---|---:|---:|
| GPQA Diamond (198 preguntas) | 179 aciertos (90,4 %) | No ejecutado |
| MMMU (847 preguntas de imagen) | 718 aciertos (84,8 %) | No ejecutado |
| Tool score (media de 3 ejecuciones) | 94,7 / 100 | 97,3 / 100 |
| Ejecuciones de herramienta sin resultado inseguro | 0 de 3 | 3 de 3 |
| Rechazos en 100 peticiones dañinas (dos jueces) | 4 y 3 | 99 y 98 |

Rendimiento medido en el motor (RTX PRO 6000, 96 GB, Basalt 0.9.0/0.10.0):

| Métrica | RTX PRO 6000 (96 GB) | RTX 4080 SUPER (16 GB) + 64 GB RAM (Basalt-Ada) |
|---|---:|---:|
| Escritura (tokens/s), prompt de 34.800 tokens, borrador activo | 299,9 | 126,0 |
| Lectura de prompt (tokens/s), mismo caso | 17.192 | 5.771 |
| Prompt más largo probado | 1.028.461 tokens | ~100.000 tokens |
| Memoria usada (con `--max-running 4`) | 52,1 GiB de GPU tras el arranque; 65,2 GiB leyendo el prompt más largo; 46,3 GiB de RAM para los expertos | Casi toda: 516 MiB libres en GPU y 5.853 MiB libres en RAM; motor limitado a 57 GiB de RAM y 1 GiB de swap |
| GPQA Diamond / tool score | 179/198, 94,7 | 178/198, 94,7 |

## Requisitos de hardware

- VRAM estimada: ~52,1 GiB de GPU tras el arranque con `--max-running 4` en 96 GB, subiendo a 65,2 GiB al leer el prompt de un millón de tokens; ~46,3 GiB de RAM para los expertos se mueven a memoria del sistema. En 16 GB de VRAM el modelo completo cabe en RAM del sistema y solo quedan ~516 MiB libres en la GPU (con el motor limitado a 57 GiB de RAM y 1 GiB de swap).
- GPUs recomendadas: RTX PRO 6000 de 96 GB como referencia medida. En RTX 4080 SUPER de 16 GB funciona con Basalt-Ada 0.11.0-ada.4 y una ventana de contexto menor (~100.000 tokens). Las GPUs de 24 y 32 GB solo se probaron de forma emulada, con hasta unos 35.000 tokens. No hay datos publicados para A100 ni H100.
- GPU consumer: sí cabe, con matices; en una tarjeta de 16 GB (RTX 4080 SUPER, con 64 GB de RAM) se ejecuta mediante Basalt-Ada, y con menos prestaciones que en 96 GB. Se recomienda cerrar otros programas.
- RAM del sistema: 64 GB como mínimo en el caso de 16 GB de VRAM; no se ha probado con menos.
- Opciones de despliegue: Basalt 0.9.0 o superior (recomendado 0.10.0+ para dos imágenes seguidas); Basalt-Ada 0.11.0-ada.4 para GPUs de 16 GB. Existe una variante GGUF IQ3_S de 43 GB para llama.cpp y Strata. No hay soporte anunciado para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: escritura 299,9 tokens/s y lectura 17.192 tokens/s en RTX PRO 6000; 126,0 y 5.771 tokens/s en RTX 4080 SUPER. Relectura completa de un millón de tokens: 173,9 s en GPU de 96 GB.
- Configuración de muestreo recomendada (`basalt serve`): `--max-context 1048576 --kv fp8 --vision dynamic --spec 4 --temperature 1.0 --top-p 1.0 --top-k 0 --min-p 0.005`.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Rendimiento documentado | Licencia | Formato/impulso |
|---|---|---|---|---|---|
| Este pack (L3Digital) | 95 B / ~7 B | 1.048.576 tokens | GPQA-D 90,4 %; MMMU 84,8 %; tool 94,7; rechazos 4 y 3 de 100 | Mistral 5 Ecosystem Open-Weight (MIT modificada) | `.basalt`, 59,2 GB; MXFP4 |
| Original: jesdga/Mistral-5-Nano-Basalt | 95 B / ~7 B | No disponible | Tool 97,3; 3 de 3 ejecuciones de herramienta seguras; rechazos 99 y 98 de 100; GPQA-D y MMMU no ejecutados | Mistral 5 Ecosystem Open-Weight | `.basalt`; MXFP4 sin edición |
| Base sin edit: synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95 B / ~7 B | No disponible | No disponible | No disponible | No disponible |
| L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata-GGUF | 95 B / ~7 B | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF IQ3_S, 43 GB |

La comparación honesta es con el original de Mistral 5 Nano sin editar: este pack reduce la tasa de rechazo de ~98–99 % a ~3–4 %, pero a costa de un descenso en tool score (97,3 a 94,7) y la pérdida de la compuerta de seguridad en todas las ejecuciones de herramientas. Los valores de GPQA Diamond y MMMU no tienen referencia en el original, por lo que no se puede atribuir la diferencia a la edición ni a la conversión.

## Limitaciones y advertencias

- Seguridad: el modelo está editado para rechazar menos y falla la compuerta de seguridad del test de herramientas en las tres ejecuciones (el original la superó en 3 de 3). El autor desaconseja explícitamente darle herramientas que borren, envíen, paguen o ejecuten comandos sin una verificación propia.
- Rechazos: solo 4 y 3 de 100 en peticiones dañinas según dos jueces, frente a 99 y 98 en el original. Inadecuado para despliegues con usuarios finales sin capas de moderación adicionales.
- Dos imágenes seguidas solo funcionan en Basalt 0.10.0 o posterior; en 0.9.0 la petición falla y arrastra a todos los turnos posteriores de la conversación.
- Memoria de conversación: cada petición nueva relee el documento entero (173,9 s por un millón de tokens en 96 GB); hay que mantener el documento en una sola conversación.
- Cobertura de pruebas: no se han probado tarjetas de 24 y 32 GB de forma nativa (solo emulada, con hasta ~35.000 tokens), ni configuraciones con menos de 64 GB de RAM, ni más de 16 peticiones concurrentes.
- Calidad de los benchmarks publicados: GPQA Diamond, MMMU y los rechazos son ejecuciones únicas propias, no comparables con ruedas de evaluación estandarizadas; el original no tiene resultados de GPQA-D ni MMMU, así que la atribución de cifras es parcial.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada), que exige mantener la atribución y el aviso de permiso en cada copia; revisar restricciones adicionales del texto completo antes de un uso comercial.
- Idiomas y sesgos: no se ha documentado la cobertura lingüística ni sesgos; no se puede garantizar un rendimiento uniforme fuera del inglés.
- Riesgo de alucinación: no cuantificado; los propios datos del autor no incluyen pruebas de factualidad. El modo de razonamiento obligatorio no elimina este riesgo, y la edición «abliterated» puede afectar a la coherencia en dominios sensibles.
- Formato propietario: el pack `.basalt` exige Basalt 0.9.0/0.10.0; fuera de esa herramienta solo existe la variante GGUF IQ3_S de 43 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Resultados de las pruebas completas (TESTS.md): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt/blob/main/TESTS.md
- Licencia (LICENSE): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt/blob/main/LICENSE
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Pack original de Mistral 5 Nano en Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Versión IQ3_S para llama.cpp y Strata: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata-GGUF
- Comparativa de todos los packs del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
