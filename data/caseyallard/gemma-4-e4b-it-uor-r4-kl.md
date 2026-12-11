# caseyallard/gemma-4-E4B-it-uor-r4-kl

## Resumen

`caseyallard/gemma-4-E4B-it-uor-r4-kl` es una cuantización ternary de 1,58 bits del modelo `google/gemma-4-E4B-it`, publicada por el usuario caseyallard. No se trata de un modelo entrenado desde cero, sino de un derivado que aplica entrenamiento consciente de cuantización (QAT) sobre los pesos del Gemma 4 E4B instruct para comprimirlos a valores ternarios (Z/256Z) y posteriormente recuperar calidad mediante destilación KL desde el profesor original en BF16. El resultado se empaqueta en un formato propietario `.uor-r4.bin` de 2,8 GB, pensado para el navegador UOR-R4 Browser Studio.

El interés del artefacto es doble: por un lado, explora la viabilidad de llevar un modelo de la familia Gemma a pesos ternarios manteniendo un comportamiento mínimamente utilizable; por otro, introduce una tabla de borrador D11 (7.772 transiciones) que acompaña al binario, presumiblemente para decodificación especulativa o aceleración de inferencia en el entorno Studio. La model card lo declara explícitamente como pre-release, sin probar en vivo y con resultados preliminares de 6/8 en pruebas manuales.

La información pública es muy limitada: no hay pipeline declarado, ni licencia propia, ni idiomas listados, ni datos de benchmarks. Todo lo que se sabe proviene de la model card y de los metadatos del repositorio de Hugging Face, por lo que esta ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E4B-it), con atención Tsallis-16 aplicada durante la fase QAT |
| Parametros totales | no disponible (el modelo base es Gemma 4 E4B; el binario ocupa 2,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternary de 1,58 bits (Z/256Z), formato propietario `.uor-r4.bin` |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que se aplican los términos del modelo base) |
| Formato de pesos | `.uor-r4.bin` (binario propietario) y `.json` para la tabla de borrador D11 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se somete a un proceso en dos fases descrito en la model card. La primera fase consiste en 8.000 pasos de entrenamiento consciente de cuantización a 1,58 bits con esquema Z/256Z, incorporando atención Tsallis-16. La segunda fase es una recuperación de 800 pasos mediante destilación KL desde el profesor BF16, usando los top-64 logits, temperatura T=2,0 y una función de pérdida combinada `0,7·KL·T² + 0,3·CE`. Durante esta recuperación los embeddings permanecen congelados y se emplea una mezcla de aproximadamente 5 millones de tokens que cubre chat, recall en contexto, código y tool calling.

El artefacto incluye además una tabla de borrador D11 con 7.772 transiciones (`gemma4-e4b-kl-d11-draft.json`), que presumiblemente se usa para decodificación especulativa o para guiar la generación dentro del navegador UOR-R4 Browser Studio. No se detalla en la información disponible cómo se construyó esa tabla ni qué política de borrador implementa. Tampoco se especifican los datos exactos de la mezcla de entrenamiento más allá de las categorías mencionadas.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Gemma 4 E4B instruct.
- Razonamiento en contexto y recall de información dentro de la ventana de contexto (la mezcla de recuperación incluye explícitamente datos de in-context recall).
- Generación de código, según la composición del dataset de recuperación (código y tool calling).
- Soporte de tool calling / function calling, aunque con una salvedad importante: en una de las pruebas manuales el modelo inventó un nombre de herramienta ante un prompt de lectura de fichero no visto; la model card indica que la gramática de tool-call de Studio previene este comportamiento en uso real.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.
- Decodificación asistida por tabla de borrador D11 (7.772 transiciones) en el entorno UOR-R4 Browser Studio.

## Casos de uso

- Despliegue en navegador: el formato `.uor-r4.bin` y el tamaño de 2,8 GB están pensados para ejecutarse dentro de UOR-R4 Browser Studio, lo que permitiría ofrecer un asistente conversacional sin servidor backend, siempre que el navegador y el dispositivo soporten la carga del binario.
- Asistente conversacional ligero en local: al derivar de un modelo instruct con mezcla de chat, puede usarse para diálogos multi-turno en aplicaciones de escritorio o web que no requieran la calidad de un modelo BF16 completo.
- Generación de código asistida en entornos con recursos limitados: la mezcla de recuperación incluye código, por lo que el modelo puede emplearse para autocompletado o explicación de fragmentos en IDE o pipelines ligeros, aceptando la pérdida de precisión frente al modelo original.
- Tool calling con gramática restringida: integrado en un orquestador que imponga una gramática de herramientas (como hace Studio), el modelo puede seleccionar funciones y rellenar argumentos en flujos de automatización, con la cautela de que sin esa restricción tiende a inventar nombres de herramienta.
- Investigación sobre cuantización ternary: sirve como artefacto de estudio para comparar la pérdida de calidad de QAT a 1,58 bits con recuperación KL frente a otras técnicas de compresión, dado que incluye tanto el binario como la tabla de borrador.
- Pruebas de decodificación especulativa: la tabla D11 adjunta permite experimentar con generación asistida por borrador en el entorno Studio, evaluando latencia y aceptación de tokens.
- Evaluación de robustez en tool calling: útil para medir cómo se degrada la selección de herramientas tras cuantización ternary agresiva, comparando con el Gemma 4 E4B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es una prueba manual de 8 sondas leídas a mano, con un resultado de 6/8 aciertos. Los dos fallos documentados son: una definición incorrecta de número primo y la invención de un nombre de herramienta ante un prompt de lectura de fichero no visto previamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el binario ocupa 2,8 GB, por lo que se necesita al menos esa cantidad de memoria más el overhead del runtime; no se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: no disponibles en la información proporcionada. El formato propietario `.uor-r4.bin` sugiere que la inferencia está pensada para el navegador UOR-R4 Browser Studio más que para GPUs de datacenter.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 2,8 GB permitiría en principio cargarlo en GPUs con 4 GB o más de VRAM, pero el runtime necesario no está documentado.
- Opciones de despliegue: UOR-R4 Browser Studio es el único entorno mencionado. No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, dado que el formato de pesos es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caseyallard/gemma-4-E4B-it-uor-r4-kl | no disponible (base E4B) | no disponible | Ternary 1,58 bits (`.uor-r4.bin`) | Términos del modelo base | Hugging Face, pre-release |
| google/gemma-4-E4B-it | E4B | no disponible | BF16 original | Términos de Gemma | Hugging Face |
| Otras cuantizaciones ternary de Gemma | no disponible | no disponible | Ternary | Variable | no disponible |

La comparación cuantitativa con alternativas no es posible con la información disponible: no hay benchmarks publicados ni datos de contexto del modelo base en esta ficha. La diferencia principal frente al Gemma 4 E4B original es la compresión a 1,58 bits y el formato de despliegue en navegador, a costa de una calidad aún no validada en vivo.

## Limitaciones y advertencias

- Estado pre-release: la model card indica explícitamente que no se ha probado en vivo en Studio; los resultados de 6/8 provienen de pruebas manuales sobre 8 sondas.
- Alucinación en tool calling: el modelo inventó un nombre de herramienta ante un prompt no visto; solo la gramática de Studio lo contiene en uso real, por lo que fuera de ese entorno el riesgo persiste.
- Errores factuales: falló en la definición de número primo, lo que sugiere degradación en conocimiento factual tras la cuantización ternary.
- Licencia: no se declara licencia propia; se aplican los términos del modelo base `google/gemma-4-E4B-it`, que deben consultarse antes de cualquier uso comercial.
- Idiomas: no disponibles; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Formato propietario: el `.uor-r4.bin` no es compatible con toolchains estándar (GGUF, safetensors), lo que limita la portabilidad y la inspección de pesos.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la evaluación de calidad es puramente cualitativa.
- Contexto: no se documenta la longitud de contexto efectiva tras la cuantización y la destilación, lo que impide planificar cargas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caseyallard/gemma-4-E4B-it-uor-r4-kl
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- UOR-R4 Browser Studio: no disponible en la información proporcionada
- Paper o blog del método UOR-R4: no disponible en la información proporcionada
