# JamesQuartz/aenea-piloto-1.0

## Resumen

AENEA Piloto-1.0 es un modelo de clasificación de texto (enrutador) desarrollado por AENEA Global Ltd, publicado bajo el identificador JamesQuartz/aenea-piloto-1.0 en Hugging Face. No es un modelo generativo: su función es recibir un prompt de usuario y asignarlo a una de nueve categorías de dominio (SyntaxDevOps, Code, Creative, RAG, Architecture, Math, Knowledge, Compliance y Chat) para que un sistema de orquestación MoE externo despache la petición al experto adecuado. Con aproximadamente 47 millones de parámetros y un tamaño de pesos de unos 218 MB en bfloat16, está diseñado para ejecutarse en dispositivo (on-device, edge AI) con latencias por debajo de los 100 ms.

El modelo se construye sobre la arquitectura propietaria Cartan-OLM con atención ortogonal BlockHouseholder, y sustituye a toda la línea anterior de modelos Pinta (1.x y 2.x), que sufría confusión sistemática entre clases de despacho adyacentes. Según la model card, Piloto-1.0 corrige esos problemas mediante minería de negativos duros, aumento de datos con diversidad de estilo y un ajuste fino quirúrgico sobre fronteras de clase, pasando del 76 % al 92,5 % de accuracy en un conjunto de holdout de 200 prompts.

Es relevante ahora porque propone un componente ligero y determinista para pipelines de enrutamiento multi-experto en hardware de consumo, un patrón cada vez más habitual en arquitecturas MoE y sistemas agénticos. Su licencia Apache 2.0 y su empaquetado autocontenido (sin dependencia externa de `cartan_olm`) facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cartan-OLM con atención ortogonal BlockHouseholder (d=512, L=20, H=8, block_size=64) |
| Parametros totales | ~47 M |
| Parametros activos | no disponible (el modelo es un enrutador, no un MoE generativo con expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), con tokenizer.json, vocab.json y merges.txt |
| Tokenizador | QT-Cittern-1.0 (BPE, incluido en el repositorio) |
| Clases de salida | 9 dominios de despacho |
| Tamaño del repositorio | ~0,2 GB |
| Modelo base | JamesQuartz/aenea-cartan-olm-base |
| Emisiones de entrenamiento | 2,8 kg CO2eq (CodeCarbon, fine-tuning, GB-South, 1x RTX 4090) |

## Arquitectura y entrenamiento

Piloto-1.0 emplea la arquitectura Cartan-OLM, un transformer de 20 capas con dimensión oculta de 512, 8 cabezas de atención y un tamaño de bloque de 64, cuya innovación principal es el uso de atención ortogonal BlockHouseholder. El modelo se distribuye como paquete de inferencia autocontenido (`_piloto_core.py` implementa la arquitectura en modo solo inferencia), de modo que no requiere instalar el paquete `cartan_olm` por separado.

El ajuste fino se realizó sobre 63.636 ejemplos de enrutamiento más 585 ejemplos de reparación quirúrgica de fronteras, con optimizador AdamW (beta1=0,9, beta2=0,95), learning rate de 1e-5 en la fase SFT y 5e-6 en la fase de reparación, precisión bfloat16 y una única GPU NVIDIA RTX 4060. Las mejoras clave frente a Pinta incluyen minería de 2.000 ejemplos adversarios dirigidos a pares de confusión exactos, aumento con diversidad de estilo (mezcla de dialectos US/GB, variación de puntuación y estructuras oracionales) y eliminación de atajos de enrutamiento basados en la longitud del prompt. No se documenta en la información disponible el uso de RLHF o DPO, ni el volumen total de tokens de entrenamiento.

## Capacidades

- Clasificación de prompts en 9 dominios de despacho: SyntaxDevOps, Code, Creative, RAG, Architecture, Math, Knowledge, Compliance y Chat.
- Salida de etiqueta de dominio junto con una puntuación de confianza, lo que permite aplicar umbrales de enrutamiento (por ejemplo, derivar a un experto por defecto si la confianza es inferior al 70 %).
- Enrutamiento de baja latencia (95,2 ms de media, 104,0 ms en P95) apto para despliegue en dispositivo.
- Interfaz de API en Python (`PilotoRouter`) y CLI en modo interactivo y modo lote por stdin.
- Tokenizador BPE propio (QT-Cittern-1.0) incluido en el repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión, audio ni modo de pensamiento: es exclusivamente un clasificador de enrutamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Orquestación de un sistema MoE o multi-experto: Piloto-1.0 actúa como primer salto del pipeline, clasificando cada prompt entrante y derivándolo al experto o modelo especializado correspondiente (código, matemáticas, cumplimiento normativo, etc.) con una latencia inferior a 100 ms.
- Enrutamiento en asistentes de desarrollo: un prompt como "Fix this Rust borrow checker error" se clasifica como Code con alta confianza, lo que permite dirigirlo a un modelo generativo especializado en programación dentro de un IDE o plugin.
- Triaje de tickets de soporte: clasificación automática de consultas entrantes en dominios como Compliance, Knowledge o Chat para asignarlas al equipo o al flujo de respuesta adecuado, con umbral de confianza para escalado manual.
- Puerta de entrada en pipelines RAG: detección de consultas de tipo RAG (100 % de accuracy en holdout según el autor) para activar la recuperación documental solo cuando corresponde, ahorrando coste computacional en el resto de peticiones.
- Despliegue en edge y dispositivos de consumo: con ~47 M de parámetros y ~218 MB en bf16, cabe en GPUs de consumo e incluso en entornos con recursos limitados, lo que permite enrutamiento local sin enviar prompts a la nube.
- Filtrado previo en plataformas de contenido creativo: separación de peticiones creativas de las técnicas o de conocimiento general para dirigirlas a modelos con estilos y parámetros de generación distintos.
- Control de cumplimiento en pipelines empresariales: clasificación de consultas en el dominio Compliance (100 % en holdout) para derivarlas a revisión humana o a un modelo con guardarraíles específicos antes de su procesamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente; conjunto de test privado de 200 prompts):

| Benchmark | Metrica | Valor |
|---|---|---|
| Piloto Holdout Test Set (200 prompts) | Accuracy | 92,5 % |
| Piloto Holdout Test Set (200 prompts) | Latencia media | 95,2 ms |
| Piloto Holdout Test Set (200 prompts) | Throughput | 10,5 prompts/s |
| Piloto Holdout Test Set (200 prompts) | Latencia P95 | 104,0 ms |

Desglose de accuracy por clase de despacho (según la model card):

| Clase | Dominio | Accuracy en holdout |
|---|---|---|
| reserved_23 | SyntaxDevOps | 95,5 % |
| reserved_24 | Code | 73,9 % |
| reserved_25 | Creative | 90,9 % |
| reserved_26 | RAG | 100 % |
| reserved_27 | Architecture | 90,9 % |
| reserved_28 | Math | 100 % |
| reserved_29 | Knowledge | 87,0 % |
| reserved_30 | Compliance | 100 % |
| reserved_31 | Chat | 95,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (pesos de ~218 MB más activaciones y tokenizador); en cuantizaciones de 8 o 4 bits sería aún menor, aunque no se documentan formatos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de memoria libre; el autor entrenó el modelo en una NVIDIA RTX 4060, lo que indica que el ajuste fino cabe en gama de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (3060, 4060, 4090) e incluso en iGPU o CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el paquete incluye API Python (`PilotoRouter`) y CLI (`piloto.py`) con modo interactivo y modo lote por stdin; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo estándar de transformers.
- Latencia y throughput estimados: 95,2 ms de latencia media, 104,0 ms en P95 y 10,5 prompts/s según el autor, medidos sobre el holdout de 200 prompts.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de enrutamiento de prompts con arquitectura, tamaño y licencia equivalentes. La model card menciona como predecesores los modelos Pinta (1.x y 2.x) del mismo autor, sustituidos por Piloto-1.0, pero no se aportan sus especificaciones completas ni datos de terceros.

| Modelo | Parametros | Contexto | Accuracy (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AENEA Piloto-1.0 | ~47 M | no disponible | 92,5 % | Apache 2.0 | Hugging Face |
| Pinta (mejor checkpoint) | no disponible | no disponible | 76 % (según el autor) | no disponible | retirado |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe; el autor lo pospone a Piloto-2.0.
- La clase Code es la más débil (73,9 % de accuracy) por ambigüedad real con Architecture y SyntaxDevOps, lo que puede provocar enrutamientos erróneos en prompts de programación.
- Enrutamiento de un solo prompt: no mantiene contexto de conversación multi-turno, por lo que no es adecuado para diálogos con historial.
- No es un modelo de lenguaje autónomo: no genera texto, no razona y no soporta tool calling; usarlo fuera de su función de clasificación producirá resultados sin sentido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza; el autor reporta 2 errores de alta confianza sobre 200 prompts.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se midieron sobre un conjunto privado de 200 prompts, lo que limita su reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base (JamesQuartz/aenea-cartan-olm-base) por si impone condiciones adicionales.
- El modelo depende de un tokenizador propio (QT-Cittern-1.0) incluido en el repositorio; sustituirlo por otro tokenizador invalidaría el enrutamiento.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia estándar (vLLM, llama.cpp, Ollama), lo que puede complicar el despliegue en infraestructuras ya existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JamesQuartz/aenea-piloto-1.0
- Modelo base: https://huggingface.co/JamesQuartz/aenea-cartan-olm-base
- Cita del autor (BibTeX en la model card): Downey, James (2026), "AENEA Piloto-1.0: On-Device MoE Routing via Orthogonal Transformers", Hugging Face.
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
