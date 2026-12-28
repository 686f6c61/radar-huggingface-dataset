# Helsinki-NLP/opus-mt-synthetic-en-gd

## Resumen
`Helsinki-NLP/opus-mt-synthetic-en-gd` es un modelo de traduccion automatica neuronal (NMT) para el par ingles-gaelico escoces, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Forma parte del articulo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs" (2025) y actua como linea base sintetica para lenguas con pocos recursos.

Se trata de un modelo transformer-base (familia Marian) entrenado sobre datos sinteticos generados traduciendo el corpus ingles Europarl mediante GPT-4o. Su proposito es demostrar que los datos generados por LLM pueden complementar los corpus paralelos tradicionales y mejorar la traduccion en lenguas infrarrepresentadas como el gaelico escoces.

Su relevancia actual reside en su enfoque metodologico: ofrece una receta reproducible y ligera (repo de 0,3 GB) para construir sistemas NMT en pares de idiomas con escasez de datos, con evaluacion en FLORES+ y licencia permisiva dual (Apache 2.0 / CC-BY 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-base (familia Marian, seq2seq encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato PyTorch estandar; cuantizacion via herramientas de terceros no documentada) |
| Idiomas soportados | en (ingles), gd (gaelico escoces) |
| Licencia | Apache-2.0 OR CC-BY-4.0 |
| Formato de pesos | PyTorch (modelo MarianMT cargable con transformers) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura transformer-base de la familia Marian, un encoder-decoder estandar para traduccion automatica neuronal. Los pesos se cargan con `MarianMTModel` y `MarianTokenizer` de la libreria `transformers`. No es un modelo MoE ni hibrido; es un transformer denso de configuracion base, sin atencion lineal ni decodificacion especulativa documentadas.

El entrenamiento utiliza datos sinteticos: el corpus ingles Europarl fue traducido de forma directa (forward translation) al gaelico escoces mediante GPT-4o. El articulo evalua la calidad de estos datos con metricas automaticas (ChrF y COMET) y evaluacion humana, mostrando mejoras en el entrenamiento posterior de sistemas NMT. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades
- Traduccion automatica neuronal entre ingles y gaelico escoces (par bidireccional segun la model card).
- Generacion de texto en tarea de traduccion mediante API de `transformers` (`MarianMTModel.generate`).
- Procesamiento por lotes (batch) de frases con padding y truncado.
- Uso como linea base para experimentos de aumento de datos en lenguas de bajos recursos.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de pensamiento.

## Casos de uso
- Traduccion de microtextos en interfaces: el modelo traduce frases cortas como "Good morning" o "What is your name?" al gaelico escoces, adecuado para localizacion de menus, botones y mensajes de UI en aplicaciones dirigidas a hablantes de gd.
- Aumento de datos para otros sistemas NMT: puede generar traducciones sinteticas que alimenten el entrenamiento de modelos mayores o de sistemas de produccion en pares de idiomas con pocos recursos.
- Investigacion en MT de bajos recursos: sirve como linea base reproducible para comparar estrategias de generacion sintetica con LLM frente a corpus paralelos tradicionales.
- Normalizacion de corpus historicos: traduccion de contenido ingles de dominio europarlamentario hacia gd para construir corpus paralelos alineados en proyectos de documentacion.
- Prototipado rapido de traduccion en entornos de desarrollo: con 0,3 GB de repo y carga directa en `transformers`, permite integrar traduccion en scripts de preprocesado sin infraestructura pesada.
- Evaluacion comparativa de metricas: util para validar pipelines de ChrF y COMET sobre un par de bajos recursos con resultados de referencia publicados (ChrF 51,10, COMET 78,04 en FLORES+).

## Benchmarks y rendimiento
Resultados publicados en la model card sobre FLORES+ (el par ingles-gaelico escoces es el relevante para este modelo):

| Par de idiomas | ChrF | COMET |
|---|---|---|
| Ingles ↔ Gaelico escoces | 51,10 | 78,04 |
| Ingles ↔ Vasco | 53,00 | 81,51 |
| Ingles ↔ Islandes | 49,91 | 80,16 |
| Ingles ↔ Georgiano | 49,49 | 80,72 |
| Ingles ↔ Macedonio | 57,72 | 82,24 |
| Ingles ↔ Somali | 45,10 | 78,15 |
| Ingles ↔ Ucraniano | 51,71 | 78,89 |

La model card no proporciona comparacion directa con otros modelos especificos en esta tabla; los valores corresponden a distintos pares de idiomas del mismo estudio.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con un repo de 0,3 GB y arquitectura transformer-base, el modelo deberia caber en GPU consumer con pocos GB de VRAM en precision FP16/FP32, pero no se publican cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repo (0,3 GB), aunque el fabricante no lo documenta.
- Opciones de despliegue: `transformers` (MarianMTModel / MarianTokenizer) es la via documentada en la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-synthetic-en-gd` | no disponible (transformer-base) | no disponible | NMT Marian con datos sinteticos (GPT-4o) | Apache-2.0 / CC-BY-4.0 | Hugging Face |
| Otros `Helsinki-NLP/opus-mt-en-gd` tradicionales | no disponible | no disponible | NMT Marian con datos estandar | Apache-2.0 / CC-BY-4.0 | Hugging Face (no verificado en la informacion) |
| LLM generalistas multilingues (p. ej. GPT-4o) | no disponible | no disponible | LLM decoder-only | propietaria | API |

No se dispone de datos de comparacion directa con modelos equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: los datos provienen de Europarl, por lo que el registro puede estar sesgado hacia el dominio politico-administrativo europeo.
- Riesgo de alucinacion: al ser un modelo NMT seq2seq, puede producir traducciones fluidas pero incorrectas en terminos de fidelidad; la evaluacion humana del articulo mitiga pero no elimina este riesgo.
- Limitaciones de idioma: solo cubre ingles y gaelico escoces; no es multilingue mas alla de ese par.
- Restricciones de licencia: uso comercial permitido bajo Apache-2.0 o CC-BY-4.0; conviene verificar la atribucion requerida en CC-BY.
- Caveat de produccion: los datos de entrenamiento son sinteticos generados por GPT-4o, por lo que el modelo puede heredar sesgos del generador; no se documentan contextos largos ni cuantizacion oficial.
- No se detallan condiciones de seguridad ni filtros de contenido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-gd
- Articulo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs": https://arxiv.org/abs/2505.14423
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus (referenciado en los tags)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
