# Drednauts/rapidtt-mistral-5-flash

## Resumen

RapidTT Mistral 5 Flash es una conversión de pesos del modelo Mistral 5 Flash (identificador base `mistralai/NemoChonk-Flash-422B-A24B-Preview`) al formato propietario de RapidTT, un motor de inferencia desarrollado para el acelerador Tenstorrent Blackhole. La publicación corre a cargo del usuario Drednauts y mantiene la licencia del modelo original, la Mistral 5 Ecosystem Open Weight License.

El modelo subyacente es un Mixture-of-Experts de gran escala: 422 000 millones de parámetros totales con 24 000 millones activos por token, según la nomenclatura del identificador base. La conversión incluye cuantización y reordenación de los pesos originales para que RapidTT pueda ejecutarlos sobre hardware de Tenstorrent, lo que lo convierte en una pieza relevante para quienes despliegan modelos abiertos fuera de las pilas CUDA habituales.

En el momento de redactar esta ficha el repositorio está en proceso de subida y los pesos todavía no son utilizables: el autor indica que el listado de archivos (`mistral-5-flash/files.json`) se publicará en último lugar y que entonces se sustituirá la descripción. Cualquier evaluación práctica de esta conversión debe posponerse hasta que la subida finalice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mixture-of-Experts según el identificador `422B-A24B`) |
| Parámetros totales | 422 000 millones (según el identificador del modelo base) |
| Parámetros activos | 24 000 millones (según el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | cuantización aplicada en la conversión a RapidTT; esquema concreto no disponible |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | formato propietario de RapidTT, legible solo por ese motor |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. El identificador `mistralai/NemoChonk-Flash-422B-A24B-Preview` sugiere una arquitectura Mixture-of-Experts con 422 000 millones de parámetros totales y 24 000 millones activos por token, cifras que no vienen acompañadas de documentación sobre número de expertos, dimensión de las capas, mecanismo de atención ni número de tokens de entrenamiento.

Lo que sí se documenta es el proceso de conversión: los pesos originales se cuantizan y reorganizan para adaptarse al formato que consume RapidTT, un motor de inferencia orientado al acelerador Tenstorrent Blackhole. El autor advierte de que estos pesos están modificados respecto a los originales, por lo que diferencias de precisión respecto al modelo base son esperables y no cuantificadas en la documentación disponible.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base, aunque la model card no documenta ninguna de forma explícita.
- Código y matemáticas: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Ejecución en hardware Tenstorrent Blackhole mediante el motor RapidTT, única vía de uso de estos pesos.

## Casos de uso

- Despliegue de un MoE de 422 000 millones de parámetros sobre hardware Tenstorrent: el formato RapidTT es la única vía para ejecutar esta conversión en aceleradores Blackhole, por lo que encaja en entornos que evitan GPU NVIDIA.
- Evaluación comparativa de hardware: útil para medir el comportamiento de un modelo de esta escala en Blackhole frente a referencias en CUDA, siempre que la conversión esté completa.
- Investigación en cuantización: la conversión aplica cuantización y reordenación de pesos, lo que permite estudiar la degradación de calidad del modelo base conforme se reduce la precisión.
- Integración en pilas de inferencia propias: RapidTT puede actuar como backend alternativo en servicios internos que ya operan sobre infraestructura Tenstorrent.
- Experimentación en entornos aislados: al ser un único artefacto de formato propietario, resulta cómodo para pruebas controladas de rendimiento y consumo energético.
- Prototipado de aplicaciones sobre hardware no NVIDIA: para equipos que ya disponen de tarjetas Blackhole y quieren validar flujos de generación de texto con un modelo de gran tamaño.

Todos estos casos están condicionados a que finalice la subida de los pesos; actualmente no son ejecutables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole, según la model card.
- VRAM estimada para inferencia: no disponible. Un MoE de 422 000 millones de parámetros totales exige almacenar la totalidad de los pesos, pero el requisito concreto depende del esquema de cuantización aplicado en la conversión, que no se detalla.
- GPU recomendadas: no aplica; los pesos solo son legibles por RapidTT sobre Blackhole.
- Compatibilidad con GPU de consumo: no; el formato es propietario de un motor específico para hardware Tenstorrent.
- Opciones de despliegue: RapidTT exclusivamente. No hay indicios de conversión disponible a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RapidTT Mistral 5 Flash (esta conversión) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | no utilizable: subida en curso |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (base) | 422B totales / 24B activos | no disponible | mismas condiciones del modelo original | referencia de origen de esta conversión |
| Otros MoE de gran escala del mismo rango | 400-500B totales / 20-40B activos típicamente | no disponible | variable | no disponible en la información proporcionada |

La única alternativa directamente comparable que aparece en la información es el propio modelo base en formato original; la conversión añade la dependencia de RapidTT y la cuantización como diferencias. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los pesos no están disponibles todavía: el autor indica explícitamente que la subida está en curso y que el repositorio no se puede usar hasta que se publique el listado de archivos.
- Formato propietario: solo RapidTT puede leer estos pesos; no hay rutas de conversión a otras pilas documentadas.
- Cuantización no detallada: la conversión modifica los pesos originales, pero no se especifica el esquema de cuantización ni la pérdida de calidad resultante.
- Licencia: la Mistral 5 Ecosystem Open Weight License condiciona el uso comercial; hay que revisar el archivo `LICENSE.md` antes de integrar el modelo en producto.
- Idiomas y capacidades sin documentar: el campo de idiomas está vacío y la model card no describe usos previstos ni limitaciones.
- Riesgo de alucinación, sesgos y comportamiento en contexto largo: sin datos publicados.
- Madurez del artefacto: el repositorio tiene cero descargas y cero likes, y la documentación está incompleta, lo que reduce la fiabilidad para uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Drednauts/rapidtt-mistral-5-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: archivo `LICENSE.md` dentro del repositorio (enlace completo no disponible)
- Listado de archivos citado por el autor: `mistral-5-flash/files.json` (pendiente de publicación)
