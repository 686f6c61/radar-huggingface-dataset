# LiuGEO/LBLM

## Resumen

LBLM (Lorentz Busemann Language Models for Efficient Hyperbolic Language Modeling) es un checkpoint base de un modelo de lenguaje causal desarrollado por LiuGEO, presentado en un articulo aceptado en ICLR 2027 por Zihao Liu y Menglin Yang. Su propuesta principal es sustituir la capa de salida estandar por una capa Lorentz Busemann que puntua los tokens del vocabulario en un espacio hiperbolico, con el objetivo de mejorar la eficiencia del modelado de lenguaje.

El checkpoint tiene 2.818.575.452 parametros (incluyendo los embeddings de valor), 32 capas, tamano oculto de 2.048 y 16 cabezas de atencion, con un vocabulario de 32.768 tokens. Se entreno con 20.132.659.200 tokens y su ventana de contexto practica es de 2.048 tokens segun las instrucciones de la model card. La arquitectura combina tres capas de atencion de ventana corta seguidas de una capa de contexto completo, y la implementacion adapta el codigo de nanochat de Karpathy.

Es relevante ahora porque publica pesos en abierto bajo licencia Apache 2.0 acompanando a un articulo de conferencia, lo que permite reproducir y evaluar la formulacion hiperbolica de la capa de salida. Es un modelo solo preentrenado, sin plantilla de chat ni ajuste por instrucciones, orientado a completado de texto y a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion hibrida (3 capas de ventana corta + 1 capa de contexto completo) y capa de salida Lorentz Busemann |
| Parametros totales | 2.818.575.452 (incluyendo embeddings de valor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + completado) |
| Tipos de cuantizacion | no disponible (pesos originales en FP32 y BF16; inferencia por defecto en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (20 shards en la raiz del repo) y PyTorch nativo (`model_009600.pt`, `meta_009600.json`, `tokenizer/`) |

## Arquitectura y entrenamiento

LBLM es un transformer causal de 32 capas con tamano oculto de 2.048, 16 cabezas de atencion y vocabulario de 32.768 tokens. La atencion alterna tres capas de ventana corta por cada capa de contexto completo, un patron que reduce coste por token manteniendo acceso periodico a todo el contexto. La innovacion tecnica central es la capa de salida `busemann_R`, denominada Lorentz Busemann Logits, que proyecta y puntua los tokens del vocabulario mediante una formulacion de Busemann en geometria lorentziana en lugar de un producto escalar convencional. La implementacion base adapta nanochat (MIT), y el codigo de modelado con `custom_code` se distribuye en el repo (`modeling_lblm.py` y `configuration_lblm.py`).

El checkpoint corresponde al paso 9.600 de preentrenamiento sobre 20.132.659.200 tokens. La model card no documenta composicion del dataset, uso de RLHF o DPO, ni la distribucion de la ventana corta de atencion. La capa de salida hiperbolica es la contribucion tecnica a evaluar; el articulo la presenta como una alternativa eficiente al clasificador softmax estandar. El tokenizer anade automaticamente un token de inicio de documento con ID 32759, que tambien se usa como token de parada y de relleno.

## Capacidades

- Generacion y completado de texto autoregresivo sobre un prompt.
- Razonamiento y modelado lingüistico de forma implicita como checkpoint base preentrenado.
- Soporte de tool calling: no disponible; no hay ajuste por instrucciones ni plantilla de chat.
- Soporte de agentes y razonamiento multi-paso: no disponible para uso directo; el checkpoint base requeriria ajuste adicional.
- Capacidades multilingues: no disponibles en la documentacion; no se declara lista de idiomas.
- Capacidad especial: modulo de salida con geometria hiperbolica (Lorentz Busemann) y patron de atencion hibrido de ventana corta y contexto completo.

## Casos de uso

- Investigacion sobre geometrias hiperbolicas en LLM: sirve para reproducir y extender los resultados del paper de ICLR 2027 comparando la capa Lorentz Busemann con un softmax estandar sobre el mismo cuerpo del modelo.
- Evaluacion reproducible de checkpoint base: la model card indica ejecutar scripts de CORE y BPB desde el repositorio de GitHub con el formato PyTorch nativo (`model_009600.pt`), de modo que se puede medir el efecto de la capa de salida con un protocolo fijo.
- Completado de texto en entornos de investigacion controlados: con un maximo de 2.048 tokens por prompt y completado, es adecuado para experimentos de finalizacion de documentos academicos o tecnicos en un pipeline de laboratorio.
- Destilacion y ajuste posterior como modelo pequeno: con 2.818 millones de parametros, puede ser punto de partida para fine-tuning supervisado (SFT) en tareas de dominios acotados, sirviendo como banco de pruebas de arquitecturas alternativas a la estandar.
- Estudio de atencion hibrida: el patron de tres capas de ventana corta y una de contexto completo permite analizar el compromiso entre coste de atencion y recuperacion de informacion de largo alcance.
- Docencia y validacion de implementaciones: al adaptar nanochat y publicar `modeling_lblm.py`, es util como ejemplo practico de modelo con `custom_code` en transformers, incluido el cuidado con `trust_remote_code` y la fijacion de la revision por SHA.

## Benchmarks y rendimiento

La model card menciona evaluaciones CORE y BPB mediante scripts del repositorio de GitHub, pero no publica resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.818 millones de parametros implican aproximadamente 11,3 GB en FP32 y unos 5,6 GB en BF16 solo para pesos, mas estado de atencion y memoria de activaciones segun longitud de contexto; el repo ocupa 18,0 GB por incluir ambos formatos y precisiones.
- GPUs recomendadas: A100 40GB, H100, L40S o A10G 24GB para ejecutar en BF16 con margen; una RTX 4090 de 24GB puede cargarlo en BF16.
- Cabe en GPU de consumo: en BF16 cabe en RTX 4090, RTX 3090 y tarjetas de 24GB; en FP32 completo requiere aproximadamente 11 GB adicionales, por lo que es aconsejable usar BF16 o recurrir a descarga en CPU.
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code=True` es la via documentada; la biblioteca de evaluacion nativa en PyTorch es la indicada para CORE y BPB. La model card no documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta arquitectura personalizada.
- Latencia y throughput: no disponibles; la model card solo indica que la inferencia por defecto es FP32 y que el total de prompt y completado no debe exceder 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LBLM (LiuGEO) | 2.818.575.452 | 2.048 tokens | Sin cifras en la model card; evaluacion en GitHub | Apache 2.0 | Hugging Face (repo privado en la fecha de la ficha) |
| nanochat (Karpathy) | no disponible | no disponible | no disponible | MIT | GitHub |
| Alternativas de ~3B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de terceros ni de modelos comparables, por lo que la comparativa se limita a la referencia de origen (nanochat, del que adapta la implementacion).

## Limitaciones y advertencias

- Es un checkpoint base sin plantilla de chat ni ajuste por instrucciones: no debe usarse directamente como asistente conversacional.
- Ventana de contexto limitada: la model card fija el total de prompt y completado en 2.048 tokens, por lo que textos lebih largos quedan fuera.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue.
- Riesgo de alucinacion propio de un modelo preentrenado de 2,8B sin alineacion; no hay datos sobre RLHF ni DPO.
- Sesgos conocidos: no documentados en la informacion disponible; la composicion del dataset de entrenamiento tampoco se detalla.
- Licencia Apache 2.0 con aviso MIT de nanochat (`LICENSE.nanochat`): revisar las atribuciones antes de redistribuir el codigo.
- Seguridad en la carga: la arquitectura es personalizada (`custom_code`); el propio autor recomienda revisar `modeling_lblm.py` y `configuration_lblm.py` antes de habilitar `trust_remote_code` y fijar la misma revision por SHA en ambos cargadores.
- El repositorio se menciona como privado en la model card ("an account that has access to this private repository"), lo que condiciona el acceso a los pesos y su reproducibilidad en produccion.
- Preprocesamiento delicado con el token de inicio de documento 32759, que actua tambien como parada y relleno; no usar el mask de atencion correctamente puede degradar los resultados en lotes con padding.
- Solo se dispone de un checkpoint en el paso 9.600; no hay informacion sobre estabilidad de entrenamiento ni variantes por tamano.

## Enlaces

- Hugging Face: https://huggingface.co/LiuGEO/LBLM
- Repositorio GitHub del proyecto: https://github.com/LiuGEO/LBLM
- Scripts de evaluacion (CORE y BPB): https://github.com/LiuGEO/LBLM#evaluate
- nanochat (base de la implementacion): https://github.com/karpathy/nanochat
- Repositorio en Hugging Face, carpeta de pesos nativos: https://huggingface.co/LiuGEO/LBLM/tree/main/native
- Articulo citado: Liu, Zihao and Yang, Menglin, "Lorentz Busemann Language Models for Efficient Hyperbolic Language Modeling", ICLR 2027 (sin URL disponible en la informacion proporcionada)
