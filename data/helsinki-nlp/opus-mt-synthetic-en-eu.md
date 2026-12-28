# Helsinki-NLP/opus-mt-synthetic-en-eu

## Resumen

`Helsinki-NLP/opus-mt-synthetic-en-eu` es un modelo de traduccion automatica neuronal (NMT) para el par de idiomas ingles-basco, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Forma parte del trabajo experimental del articulo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs" (arXiv:2505.14423), que investiga como el uso de datos sinteticos generados por LLMs puede mejorar la traduccion automatica en idiomas con pocos recursos.

El modelo es una linea base (baseline) con arquitectura transformer-base de Marian, entrenada con datos generados mediante la traduccion directa del corpus Europarl en ingles con GPT-4o. El objetivo es demostrar que los datos sinteticos de alta calidad pueden complementar los datasets tradicionales y mejorar el rendimiento en idiomas subrepresentados como el euskera.

Es relevante ahora porque ofrece un punto de referencia reproducible y abierto (licencia Apache 2.0) para evaluar el impacto de la generacion de datos sinteticos en NMT de bajos recursos, y porque el par en-eu es historicamente uno de los mas dificiles dentro de los idiomas europeos por su tipologia aglutinante y su escasez de corpus paralelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-base (Marian) |
| Parametros totales | no disponible (repositorio de 0,3 GB; el articulo indica transformer-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles), eu (euskera/basco) |
| Licencia | Apache-2.0 OR CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio PyTorch, carga via `MarianMTModel.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-base empleada en la familia OPUS-MT de Helsinki-NLP, implementada en la libreria `transformers` de Hugging Face mediante las clases `MarianMTModel` y `MarianTokenizer`. Es un modelo encoder-decoder estandar de traduccion automatica, sin innovaciones de arquitectura propias (no usa MoE, SSM ni hibridos).

Los datos de entrenamiento son sinteticos: se generaron traduciendo al euskera el corpus Europarl en ingles mediante GPT-4o (traduccion directa forward). El articulo evalua la calidad de estos datos sinteticos tanto con metricas automaticas (COMET y ChrF) como con evaluacion humana, y muestra que los datos sinteticos funcionan bien en idiomas de bajos recursos y aportan ganancias significativas cuando se usan en el entrenamiento posterior de sistemas de MT. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traduccion automatica de texto entre ingles y euskera (el model card indica el par English ↔ Basque; el nombre del modelo sugiere direccion en→eu).
- Generacion de texto traducido en modo batch mediante `MarianMTModel.generate`.
- Capacidad multilingue limitada a los dos idiomas del par (en, eu).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Se usa como baseline de evaluacion en el articulo y como modelo de generacion de datos sinteticos para aumentar corpus de bajos recursos.

## Casos de uso

- **Generacion de datos sinteticos para MT de bajos recursos**: el modelo sirve como linea base para medir hasta que punto las traducciones generadas por LLMs (GPT-4o) superan a un sistema NMT clasico; se emplearia para comparar curvas de aprendizaje al sustituir o complementar Europarl.
- **Traduccion de documentos administrativos ingleses al euskera**: al estar entrenado sobre Europarl (texto parlamentario), es adecuado para traducir actas, informes y boletines institucionales con registro formal.
- **Prototipado rapido de traduccion en-eu en pipelines de datos**: mediante la API de `transformers`, se puede integrar en scripts de procesamiento por lotes para traducir corpus en ingles a euskera en investigacion linguistica.
- **Evaluacion comparativa de modelos OPUS-MT**: gracias a su licencia permisiva y su tamano reducido (repo de 0,3 GB), es util como referencia experimental en estudios sobre estrategias de aumento de datos.
- **Investigacion sobre tipologia aglutinante**: el par en-eu es un caso dificil por la morfologia del euskera; este modelo permite estudiar errores morfologicos y de concordancia en un sistema transformer-base estandar.
- **Aplicaciones educativas y de preservacion linguistica**: se puede desplegar en entornos de bajo coste para dar acceso basico a traduccion automatica en euskera en contextos donde no hay modelos comerciales especificos.
- **Base para fine-tuning en dominios especificos**: al ser un modelo Marian ligero y abierto, puede servir como punto de partida para ajuste en dominios concretos (legal, sanitario, administrativo) con corpus paralelos propios.

## Benchmarks y rendimiento

Resultados de evaluacion en FLORES+ reportados en el model card:

| Par de idiomas | ChrF | COMET |
|---|---|---|
| Ingles ↔ euskera | 53,00 | 81,51 |
| Ingles ↔ gaelico escoces | 51,10 | 78,04 |
| Ingles ↔ islandes | 49,91 | 80,16 |
| Ingles ↔ georgiano | 49,49 | 80,72 |
| Ingles ↔ macedonio | 57,72 | 82,24 |
| Ingles ↔ somali | 45,10 | 78,15 |
| Ingles ↔ ucraniano | 51,71 | 78,89 |

Los resultados muestran un rendimiento solido como linea base sintetica en todos los pares, con mejor desempeno en macedonio y ucraniano (idiomas relativamente menos subrepresentados). El card no ofrece comparativas directas con otros modelos en los mismos pares.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible explicitamente en la informacion; por tipo y tamano (transformer-base, repo de 0,3 GB), cabe holgadamente en GPUs de consumo y en CPU.
- **GPU recomendadas**: no se indican; por escala, cualquier GPU NVIDIA reciente (RTX 3060 o superior) es suficiente.
- **Cabe en consumer GPU**: si, por el tamano reducido del modelo.
- **Opciones de despliegue**: carga via `transformers` (`MarianMTModel`, `MarianTokenizer`); por el formato no especificado (PyTorch) no se confirma soporte directo en llama.cpp, Ollama o vLLM en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en en-eu | Disponibilidad |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-synthetic-en-eu` | transformer-base (no detallado) | no disponible | Apache-2.0 OR CC-BY-4.0 | ChrF 53,00 / COMET 81,51 en FLORES+ | Hugging Face |
| OPUS-MT en-eu estandar | no disponible en esta informacion | no disponible | no disponible en esta informacion | no disponible | Hugging Face |
| Sistemas LLM (GPT-4o) para traduccion en-eu | no aplica | no disponible | propietaria | no disponible | API comercial |

No se ha incluido informacion detallada de los modelos alternativos en la busqueda proporcionada; los datos marcados como no disponibles no se han verificado.

## Limitaciones y advertencias

- **Datos completamente sinteticos**: el modelo se entrena con traducciones generadas por GPT-4o, por lo que puede heredar sesgos y errores sistematicos del LLM generador.
- **Riesgo de alucinacion en datos sinteticos**: al ser un modelo de traduccion entrenado sobre datos sinteticos, puede reproducir frases plausibles pero incorrectas, especialmente en terminos especializados.
- **Dominio limitado**: entrenado sobre Europarl (registro parlamentario/administrativo), su rendimiento en dominos coloquiales, tecnicos o literarios no esta documentado.
- **Par de idiomas restringido**: solo en y eu; no es multilingue.
- **Longitud de contexto**: no documentada; Marian suele limitar a unas pocas centenas de tokens, pero no se confirma en el card.
- **Idioma**: el card indica English ↔ Basque aunque el ID sugiere en→eu; conviene validar la direccion real antes de produccion.
- **Licencia doble**: Apache-2.0 como principal, con CC-BY-4.0 todavia disponible; en produccion conviene elegir una sola licencia y cumplir las condiciones de atribucion.
- **Sesgos**: no se documentan evaluaciones de sesgo de genero o demografico; al tratarse de datos generados por un LLM, se recomienda auditar en produccion.
- **Uso comercial**: permitido por las licencias (Apache-2.0/CC-BY-4.0), pero conviene revisar las condiciones del dataset Europarl y de los datos sinteticos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-eu
- Paper: https://arxiv.org/abs/2505.14423
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio de OPUS-MT (Helsinki-NLP): https://huggingface.co/Helsinki-NLP
