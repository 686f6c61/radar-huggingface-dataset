# KhalilSid2000/darija-opus-mt-v2-s7

## Resumen

`darija-opus-mt-v2-s7` es un modelo de traduccion automatica neural desarrollado por KhalilSid2000, obtenido mediante fine-tuning del modelo `Helsinki-NLP/opus-mt-ar-en` de la familia OPUS-MT. El objetivo declarado por el nombre del repositorio es la traduccion desde darija (arabe marroqui) hacia ingles, partiendo de un modelo base entrenado originalmente para arabe estandar a ingles. El modelo se publica bajo licencia Apache 2.0 y con formato de pesos safetensors, listo para su uso con la libreria Transformers.

Se trata de un modelo encoder-decoder de tipo Marian, con 76,37 millones de parametros totales y un tamano de repositorio de 2,1 GB. La model card ha sido generada automaticamente por el Trainer de Hugging Face y contiene informacion tecnica de entrenamiento pero muy poca documentacion sobre el dataset, los usos previstos o las limitaciones. El autor reporta metricas de evaluacion de BLEU 32,04 y chrF 49,51, aunque no especifica el conjunto de evaluacion.

Su relevancia es limitada pero concreta: cubre un par linguistico de bajos recursos (darija-ingles) para el que existen pocos modelos publicos, y lo hace reutilizando un checkpoint consolidado de OPUS-MT, lo que reduce el coste computacional del fine-tuning. No obstante, el modelo tiene 2 descargas y 0 likes en el momento de la consulta, y la ausencia de documentacion sobre datos de entrenamiento limita seriamente su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 76.372.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible en metadatos; por nombre del modelo, darija (arabe marroqui) a ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neural, heredada del checkpoint base `Helsinki-NLP/opus-mt-ar-en`. El fine-tuning se realizo con el Trainer de Hugging Face sobre un dataset no identificado en la model card (aparece como "None dataset"). Los hiperparametros reportados son: learning rate de 5e-05, batch size de entrenamiento y evaluacion de 32, semilla 7, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con 609 pasos de warmup, 10 epocas y precision mixta nativa (AMP).

El entrenamiento completo abarco 12.190 pasos, con 1.219 pasos por epoca. La perdida de entrenamiento descendio de 2,2717 en la epoca 1 a 0,7926 en la epoca 10, mientras que la perdida de validacion toco minimo en la epoca 5 (1,6970) y comenzo a subir ligeramente despues (1,7431 en la epoca 10), lo que sugiere un cierto sobreajuste en las ultimas epocas. Las metricas de evaluacion mejoraron de forma sostenida hasta la epoca 9-10, donde BLEU alcanzo 32,1702 en la epoca 9 y 32,0398 en la epoca 10, y chrF llego a 49,5111 en la epoca 10. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion automatica de texto de darija (arabe marroqui) a ingles, segun la denominacion del repositorio y su modelo base.
- Generacion de texto condicionada a una secuencia de entrada (pipeline text2text-generation).
- Compatible con la libreria Transformers y con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta soporte multimodal (vision, audio) ni capacidades multilingues adicionales mas alla del par declarado.
- No se documenta comportamiento de chat ni formato de conversacion.

## Casos de uso

- Traduccion de contenido de redes sociales y mensajes informales en darija a ingles: el modelo puede procesar frases cortas de registro coloquial marroqui, un dominio donde los traductores genericos suelen fallar por la mezcla de arabe, frances y amazigh.
- Localizacion de documentacion de producto para mercados marroquies: util para convertir guias o avisos escritos en darija a ingles antes de una traduccion posterior a otros idiomas.
- Analisis de opiniones y encuestas en darija: permite traducir respuestas abiertas de usuarios marroquies a ingles para su posterior procesamiento con modelos de clasificacion o analisis de sentimiento.
- Moderacion de contenido en plataformas con usuarios marroquies: traduccion previa de mensajes en darija a ingles para aplicar clasificadores de toxicidad entrenados en ingles.
- Investigacion en traduccion de lenguas de bajos recursos: el checkpoint sirve como punto de partida para experimentos de fine-tuning adicional o para comparar estrategias de adaptacion de modelos OPUS-MT a dialectos arabes.
- Construccion de corpus paralelos darija-ingles: el modelo puede generar traducciones preliminares que luego se revisan manualmente para crear datos de entrenamiento de mayor calidad.
- Traduccion asistida en atencion al cliente: integrado en un pipeline de Transformers, puede preprocesar consultas en darija antes de pasarlas a un sistema de tickets o a un asistente en ingles.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card durante el entrenamiento:

| Metrica | Valor (epoca 10) | Mejor valor observado | Epoca del mejor valor |
|---|---|---|---|
| Loss (validacion) | 1,7431 | 1,6970 | 5 |
| chrF | 49,5111 | 49,5111 | 10 |
| BLEU | 32,0398 | 32,1702 | 9 |

Evolucion completa por epoca:

| Epoca | Training Loss | Validation Loss | chrF | BLEU |
|---|---|---|---|---|
| 1 | 2,2717 | 1,9983 | 41,1860 | 23,7979 |
| 2 | 1,8082 | 1,7864 | 44,8828 | 27,5159 |
| 3 | 1,5495 | 1,7179 | 46,6957 | 29,2477 |
| 4 | 1,3414 | 1,6974 | 47,6722 | 30,6852 |
| 5 | 1,2058 | 1,6970 | 49,0234 | 31,5455 |
| 6 | 1,0603 | 1,7048 | 49,3078 | 31,9007 |
| 7 | 0,9849 | 1,7158 | 49,1811 | 31,2819 |
| 8 | 0,9004 | 1,7306 | 49,4682 | 31,7520 |
| 9 | 0,8277 | 1,7352 | 49,3836 | 32,1702 |
| 10 | 0,7926 | 1,7431 | 49,5111 | 32,0398 |

El campo `model-index` de la model card declara el nombre `darija-opus-coherence-l1-s7-v2` con una lista de resultados vacia, por lo que no hay benchmarks independientes verificables. No se especifica el conjunto de evaluacion utilizado, lo que impide comparar estas cifras con las de otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos (76,37 millones de parametros), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB en GPU.
- VRAM estimada en fp16/bf16: aproximadamente 0,15 GB para los pesos, con un consumo total inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. En CPU tambien es viable para cargas por lotes pequenas.
- Cabe en GPU consumer sin problema; incluso en GPUs de gama baja con 4 GB de VRAM.
- Opciones de despliegue: Transformers (pipeline text2text-generation), endpoints de Hugging Face, y conversion a ONNX o a formatos de inferencia optimizada si se requiere. No se han publicado variantes GGUF ni quantizadas en el repositorio.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo Marian de 76 millones de parametros, se espera una latencia baja (decenas de milisegundos por frase en GPU consumer), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KhalilSid2000/darija-opus-mt-v2-s7 | 76,37 M | no disponible | BLEU 32,04 / chrF 49,51 (autor, sin dataset especificado) | Apache 2.0 | Hugging Face, 2 descargas |
| Helsinki-NLP/opus-mt-ar-en | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) |
| Otros modelos darija-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria. El unico punto de referencia claro es el modelo base `Helsinki-NLP/opus-mt-ar-en`, del que este checkpoint es un fine-tuning, pero no se han incluido sus metricas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed") en descripcion, usos previstos, limitaciones y datos de entrenamiento.
- No se identifica el dataset de entrenamiento ni el de evaluacion, por lo que las metricas reportadas (BLEU 32,04, chrF 49,51) no son reproducibles ni comparables con garantias.
- La perdida de validacion aumenta a partir de la epoca 5, lo que indica sobreajuste en las ultimas epocas; el checkpoint final no es necesariamente el mejor.
- El modelo parte de un checkpoint entrenado para arabe estandar a ingles; no hay evidencia documentada de que el fine-tuning haya cubierto realmente las particularidades de la darija (mezcla de arabe, frances y amazigh, ortografia no estandarizada).
- No se documentan sesgos conocidos, pero al ser un modelo de traduccion entrenado sobre datos no descritos, existe riesgo de sesgos de genero, regionales y de dominio.
- Riesgo de alucinacion en traduccion: como todo modelo generativo seq2seq, puede producir traducciones fluidas pero incorrectas, especialmente en entradas ambiguas o fuera de dominio.
- No se especifica la longitud maxima de contexto soportada; los modelos Marian suelen estar limitados a secuencias de 512 tokens, pero este dato no esta confirmado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Helsinki-NLP/opus-mt-ar-en` tiene su propia licencia que conviene verificar antes de desplegar en produccion.
- El modelo tiene un uso y visibilidad muy bajos (2 descargas, 0 likes), sin evidencia de validacion por parte de la comunidad.
- No hay variantes cuantizadas ni formatos alternativos publicados, lo que limita su integracion en herramientas como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-mt-v2-s7
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
