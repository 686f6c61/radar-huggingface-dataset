# cjw-apps/opus-mt-sk-en-onnx

## Resumen

`cjw-apps/opus-mt-sk-en-onnx` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-sk-en`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto de eslovaco (sk) a inglés (en) y se distribuye empaquetado para su uso con transformers.js, lo que permite ejecutar la traducción de forma totalmente offline en el navegador o en aplicaciones de escritorio.

La exportación la firma el desarrollador cjw-apps y está pensada específicamente para la función de traducción offline de su aplicación TTS Voice Studio para Windows. Los pesos son idénticos a los del modelo original; solo cambia el formato de los ficheros, que se han generado con Hugging Face Optimum en precisión completa (sin cuantizar) y con la tarea `text2text-generation-with-past`, de modo que el decodificador reutiliza las claves y valores de atención (past key values) para acelerar la generación autorregresiva.

Se trata, por tanto, de un modelo pequeño y especializado, orientado a un único par de idiomas, sin capacidades generales de razonamiento ni de conversación. Su interés radica en la ligereza del artefacto (0,4 GB de repositorio), la licencia permisiva CC BY 4.0 y la posibilidad de integrarlo en entornos JavaScript sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), según la model card original de OPUS-MT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la exportación se distribuye en precisión completa (no cuantizada) |
| Idiomas soportados | eslovaco (sk) como origen, inglés (en) como destino |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/encoder_model.onnx`, `onnx/decoder_model_merged.onnx`), ONNX IR 9, más tokenizer y ficheros de configuración copiados del modelo original |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado para traducción automática neuronal y entrenado con los datos paralelos del corpus OPUS. La exportación a ONNX conserva la topología y los pesos originales; el decodificador se ha fusionado en un único grafo (`decoder_model_merged.onnx`) que gestiona las past key values, lo que reduce la sobrecarga en cada paso de decodificación. La exportación se realizó con Hugging Face Optimum con la tarea `text2text-generation-with-past`.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni sobre si se aplicaron técnicas de RLHF o DPO; la model card del autor de la exportación remite al modelo original de Helsinki-NLP para esos detalles. El autor sí documenta una verificación de equivalencia: sobre frases de prueba, la versión ONNX produce los mismos identificadores de token y las mismas traducciones con decodificación greedy que el modelo PyTorch original.

## Capacidades

- Traducción de texto de eslovaco a inglés, con salida de texto plano.
- Ejecución offline en JavaScript mediante transformers.js, sin llamadas a servicios externos.
- Decodificación autorregresiva con past key values, lo que mejora la latencia en generaciones de varios tokens.
- Equivalencia funcional verificada con el modelo PyTorch original en decodificación greedy.
- No soporta tool calling ni function calling.
- No incorpora modo de razonamiento ni capacidades de agente multi-paso.
- No soporta visión ni audio.
- Capacidad multilingüe limitada estrictamente al par sk-en.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio: TTS Voice Studio la usa para traducir texto eslovaco antes de la síntesis de voz, aprovechando que el modelo ONNX se ejecuta localmente sin conexión.
- Traducción offline en el navegador: con transformers.js, el modelo puede cargarse en una web app y traducir contenido sin enviar datos a servidores externos, útil en entornos con requisitos de privacidad.
- Preprocesado de corpus: convertir documentación o textos eslovacos a inglés antes de alimentar otros pipelines de NLP, dado el tamaño reducido del artefacto y su licencia permisiva.
- Subtitulado y localización de contenido: traducir guiones o subtítulos en eslovaco a inglés como paso previo a la revisión humana, con la ventaja de poder ejecutarse en máquinas sin GPU dedicada.
- Aplicaciones de accesibilidad: traducir instrucciones o interfaces en eslovaco a inglés en tiempo de ejecución dentro de herramientas de lectura o asistentes de voz.
- Prototipado rápido y pruebas de integración: al ser un modelo pequeño y con formato ONNX, sirve para validar pipelines de traducción en entornos JavaScript antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,4 GB y los pesos se distribuyen en precisión completa, por lo que la inferencia cabe holgadamente en GPUs de consumo y también en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier modelo moderno (por ejemplo, RTX 3060 o superiores) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers.js (objetivo principal de esta exportación), ONNX Runtime, y el modelo PyTorch original mediante transformers.
- Latencia y throughput estimados: no disponibles; el autor solo documenta la equivalencia de salidas con el modelo original, no cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-sk-en-onnx | no disponible | no disponible | sk-en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-sk-en | no disponible | no disponible | sk-en | CC BY 4.0 | PyTorch (safetensors/bin) |
| Otros modelos OPUS-MT por par de idiomas | no disponible | no disponible | pares específicos | CC BY 4.0 | PyTorch |

La comparación más directa es con el modelo original de Helsinki-NLP, del que esta exportación es una conversión de formato con pesos idénticos y salidas verificadas como equivalentes. Frente a modelos de traducción multilingües de mayor tamaño, este artefacto sacrifica cobertura de idiomas a cambio de ligereza y ejecución offline en JavaScript.

## Limitaciones y advertencias

- Especializado exclusivamente en el par eslovaco-inglés; no traduce otros idiomas ni direcciones inversas.
- Riesgo de alucinación y de traducciones inexactas inherente a los modelos de traducción neuronal, especialmente en frases largas o dominios muy técnicos.
- No se han publicado datos sobre sesgos; al entrenarse con corpus OPUS, puede heredar sesgos presentes en esos datos.
- Longitud de contexto no documentada; las frases muy largas pueden truncarse o degradar la calidad.
- La licencia CC BY 4.0 exige atribución al proyecto OPUS-MT y a la Universidad de Helsinki en usos derivados, incluido el uso comercial.
- El autor no garantiza el soporte ni el mantenimiento del repositorio; las descargas y likes registrados son cero en el momento de la consulta.
- No debe usarse como único sistema en contextos de alta criticidad (legal, médico) sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-sk-en-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-sk-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia del proyecto OPUS-MT (paper EAMT 2020): Tiedemann, J. y Thottingal, S., "OPUS-MT — Building open translation services for the World", Proceedings of the 22nd Annual Conference of the European Association for Machine Translation (EAMT), Lisboa, 2020.
