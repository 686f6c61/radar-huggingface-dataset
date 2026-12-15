# ExclusiveMoviesOfficial/mrex-dialect-arabertv2-full-3e4-superseded

## Resumen

`mrex-dialect-arabertv2-full-3e4-superseded` es un clasificador de dialectos del árabe desarrollado por ExclusiveMoviesOfficial. Se trata de un fine-tune completo de `aubmindlab/bert-base-arabertv2` (135.197.189 parámetros) que etiqueta un texto árabe en una de cinco clases: msa, egypt, gulf, levant o magreb. La salida son cinco logits; no genera texto ni responde preguntas.

El modelo se publica como registro de un experimento fallido: se entrenó con una tasa de aprendizaje de 3e-4, demasiado alta para un encoder de 135M, lo que provocó un colapso hacia la clase msa. Su accuracy de 0,7743 en test parece superior a la del run corregido (`mrex-dialect-arabertv2-full-2e5`, 0,7193), pero su macro-F1 de cinco clases es aproximadamente la mitad (0,1746 frente a 0,3438), porque dejó de distinguir magreb y levant. El autor recomienda explícitamente usar el run corregido en lugar de este.

El artefacto es relevante únicamente como documentación de un fallo de entrenamiento y como ejemplo reproducible de evaluación honesta en un dataset desbalanceado (ArSarcasm-v2). No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, backbone `aubmindlab/bert-base-arabertv2`) |
| Parametros totales | 135.197.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de carga trunca a 64 tokens; la longitud máxima de entrenamiento no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Propietaria, EXCLUSIVE MOVIES LTD (el backbone conserva Apache-2.0) |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch) mas `backbone_pin.json` con hashes sha256 |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (ArabBERT v2) con una cabeza de clasificación de secuencia de cinco clases. El backbone está fijado a la revisión `97522efce17efa33036ac619802d5cec238dcad9` y verificado por sha256 archivo a archivo en `backbone_pin.json`.

El entrenamiento se realizó sobre las etiquetas de dialecto de ArSarcasm-v2 filtradas a cinco clases, con semilla 13: 11.294 filas de fit, 1.254 de dev (10% estratificado) y 3.000 de test. Se ejecutaron 3 épocas (1.059 pasos) en una Tesla T4 de Kaggle en 159,6 segundos con fp16 AMP. La tasa de aprendizaje fue 3e-4, demasiado alta para un encoder de 135M, lo que produjo el colapso hacia msa. No se aplicó RLHF ni DPO; es un fine-tune supervisado estándar.

## Capacidades

- Clasificación de texto árabe en cinco etiquetas: msa, egypt, gulf, levant, magreb.
- Salida de cinco logits por secuencia; no genera texto, no responde preguntas ni sigue instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al árabe.
- No dispone de modo de razonamiento, visión ni audio.
- El checkpoint se carga con `strict=True` sin claves faltantes ni inesperadas.

## Casos de uso

- Documentación de fallos de entrenamiento: el modelo sirve como referencia reproducible de cómo una tasa de aprendizaje excesiva colapsa un encoder hacia la clase mayoritaria y cómo el macro-F1 lo detecta aunque la accuracy no.
- Auditoría de evaluación en datasets desbalanceados: permite ilustrar por qué la accuracy engaña cuando la distribución de clases es extrema (2.323 filas de msa frente a 47 de levant y 2 de magreb en test).
- Reproducción de experimentos: los hashes de los splits y del backbone permiten verificar exactamente qué datos y pesos produjeron las cifras publicadas.
- Análisis de calibración y colapso de clases: útil para estudiar el comportamiento de un clasificador cuando la clase magreb obtiene F1 de 0,0.
- Referencia negativa en comparativas: puede usarse como línea base de un run fallido frente al run corregido `mrex-dialect-arabertv2-full-2e5` en el mismo split y semilla.
- Pruebas de carga de artefactos: el script de carga con `backbone_pin.json` y `strict=True` sirve como plantilla para publicar checkpoints verificables.

No se recomienda su uso para clasificación de dialectos en producción: el propio autor indica que está publicado para el registro, no para uso.

## Benchmarks y rendimiento

| Split | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0,1874 | 0,086 | 0,1434 |
| dev despues (checkpoint elegido aqui) | 0,6826 | 0,1623 | 0,2705 |
| test antes de entrenar | 0,112 | 0,0683 | 0,1095 |
| test despues (evaluado una sola vez) | 0,7743 | 0,1746 | 0,2909 |

El split de dev eligió el checkpoint; el de test se evaluó una única vez. El macro-F1 de cinco clases (0,1746) está lastrado por las clases raras: magreb obtiene F1 de 0,0. El autor señala que la cifra de tres clases (0,2909) refleja mejor lo aprendido. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB para los pesos (135M parámetros) más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; el checkpoint se carga desde `checkpoint.pt` con `strict=True`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible (el entrenamiento completo de 1.059 pasos tardó 159,6 s en T4, pero no se publican cifras de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrex-dialect-arabertv2-full-3e4-superseded` (este) | 135.197.189 | no disponible | test accuracy 0,7743; macro-F1(5) 0,1746; macro-F1(3) 0,2909 | Propietaria EXCLUSIVE MOVIES LTD | Publico en HF |
| `mrex-dialect-arabertv2-full-2e5` | no disponible (mismo backbone) | no disponible | test accuracy 0,7193; macro-F1(5) 0,3438 | no disponible | Publico en HF (run corregido) |
| `aubmindlab/bert-base-arabertv2` | no disponible | no disponible | no disponible | Apache-2.0 | Publico en HF (backbone) |

El run corregido con tasa 2e-5 es el sustituto recomendado: misma partición, semilla y épocas, con macro-F1(5) aproximadamente el doble. El backbone ArabBERT v2 es la base sobre la que se construyen ambos.

## Limitaciones y advertencias

- Colapso de clases: el modelo se colapsó hacia msa y dejó de distinguir magreb y levant; magreb obtiene F1 de 0,0.
- Métrica engañosa: la accuracy de 0,7743 es superior a la del run corregido, pero el macro-F1 es la mitad; el autor advierte que un run con mayor accuracy puede ser el que dejó de distinguir dialectos.
- Dataset muy desbalanceado: el test contiene 2.323 filas de msa frente a 47 de levant y 2 de magreb, lo que distorsiona las métricas de clases raras.
- No es un modelo generativo: no puede generar texto, responder preguntas, seguir instrucciones ni evaluar cumplimiento.
- Licencia propietaria: EXCLUSIVE MOVIES LTD; el uso comercial está restringido por los términos del titular, mientras que el backbone mantiene Apache-2.0.
- Publicado para el registro, no para uso: el autor recomienda usar `mrex-dialect-arabertv2-full-2e5`.
- Dependencia del backbone fijado: la reproducción de las cifras exige cargar el backbone en la revisión exacta indicada en `backbone_pin.json`.
- Idioma limitado al árabe; no se documenta cobertura de otras lenguas ni de variantes no incluidas en las cinco etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-arabertv2-full-3e4-superseded
- Run corregido: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-arabertv2-full-2e5
- Backbone: https://huggingface.co/aubmindlab/bert-base-arabertv2
