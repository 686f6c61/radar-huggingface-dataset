# Masoud-Rastegari/marian-finetuned-kde4-en-to-fr

## Resumen

`marian-finetuned-kde4-en-to-fr` es un modelo de traduccion automatica neuronal (NMT) para el par de idiomas ingles a frances, obtenido mediante ajuste fino (fine-tuning) del modelo base `Helsinki-NLP/opus-mt-en-fr` sobre el conjunto de datos kde4. Lo publica el usuario de Hugging Face Masoud-Rastegari bajo licencia Apache 2.0.

Se trata de un modelo encoder-decoder de la familia Marian, con 74.669.178 parametros en pesos completos y un tamano de repositorio de 0.9 GB. El ajuste fino se realizo con el Trainer de Hugging Face y se declara una puntuacion BLEU de 50.7832 y una perdida (loss) de 0.9122 sobre el conjunto de evaluacion, segun la model card.

Su relevancia es limitada y muy especifica: es un experimento de ajuste fino sobre un dataset concreto (kde4) con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un modelo de investigacion o prueba, no un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Marian) |
| Parametros totales | 74.669.178 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles y frances (par en-to-fr inferido del nombre y del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica, heredada de `Helsinki-NLP/opus-mt-en-fr`. No se documenta en la informacion disponible ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, etc.); se trata de un ajuste fino estandar sobre un modelo preentrenado.

El entrenamiento se realizo con el Trainer de Hugging Face sobre el dataset kde4, con los siguientes hiperparametros: learning rate de 2e-05, tamano de batch de entrenamiento de 32 (tamano total efectivo de 128 con 4 pasos de acumulacion de gradiente), batch de evaluacion de 64, semilla 42, optimizador AdamW fused (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal, 3 epocas y precision mixta nativa (Native AMP). Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.23.3. No se documenta el numero de tokens de entrenamiento ni la composicion del dataset kde4, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo NMT de este tipo).

## Capacidades

- Traduccion automatica de texto del ingles al frances.
- Generacion de texto condicionada a una secuencia de entrada (pipeline text2text-generation).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al par ingles-frances.
- No se documentan capacidades especiales (modo thinking, vision, audio, etc.).

## Casos de uso

- Traduccion de documentacion tecnica interna: el modelo puede traducir manuales o notas en ingles a frances en un pipeline por lotes, aprovechando que ha sido ajustado sobre un dataset de dominio concreto (kde4).
- Localizacion de interfaces y cadenas de software: integrado en un flujo de CI/CD para traducir ficheros de recursos en ingles a frances antes de empaquetar una release.
- Prototipado academico de NMT: sirve como punto de partida reproducible para experimentos de ajuste fino sobre datasets propios, dado que la receta de entrenamiento y los hiperparametros estan documentados.
- Evaluacion comparativa de fine-tuning: util como referencia para medir el efecto del ajuste fino sobre `Helsinki-NLP/opus-mt-en-fr` en tareas de traduccion de dominio.
- Traduccion de contenido de soporte o base de conocimiento: puede procesar articulos y preguntas frecuentes en ingles para generar versiones en frances.
- Generacion de pares paralelos sinteticos: el modelo puede emplearse para crear corpus en-to-fr que alimenten otros sistemas de traduccion o evaluaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluacion:

| Metrica | Valor |
|---|---|
| BLEU | 50.7832 |
| Loss | 0.9122 |
| Model Preparation Time | 0.0071 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 74,7 millones de parametros en precision completa (fp32) el peso ronda los 0,3 GB, y en fp16 aproximadamente 0,15 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: no se documentan; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente servidores compatibles con el pipeline text2text-generation (por ejemplo, TGI o vLLM) aunque no se documentan configuraciones especificas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marian-finetuned-kde4-en-to-fr | 74.669.178 | no disponible | BLEU 50.7832 (evaluacion propia) | Apache 2.0 | Hugging Face, 0 descargas |
| Helsinki-NLP/opus-mt-en-fr (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos NMT en-to-fr | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: inherente a los modelos generativos de traduccion; no se documenta evaluacion especifica.
- Limitaciones de contexto o idioma: solo se cubre el par ingles-frances; no se documenta longitud maxima de secuencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; el modelo base `Helsinki-NLP/opus-mt-en-fr` debe verificarse por separado.
- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), por lo que faltan detalles de uso previsto, datos de entrenamiento y limitaciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; no se recomienda su uso en produccion sin evaluacion propia.
- No se documentan resultados de evaluacion mas alla de BLEU y loss; no hay verificacion independiente del rendimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Masoud-Rastegari/marian-finetuned-kde4-en-to-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Dataset kde4: no disponible (referenciado en la model card sin enlace directo)
