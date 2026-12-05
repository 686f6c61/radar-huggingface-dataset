# iamtatsuki05/Llama-EN-1B-PT-stage2

## Resumen

Llama-EN-1B-PT-stage2 es un modelo de lenguaje decoder-only de tipo Llama desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores) dentro del proyecto MIREI. Se trata de la segunda etapa de preentrenamiento de una serie de checkpoints de aproximadamente 1.400 millones de parametros, entrenada sobre el corpus google/wiki40b en ingles. El modelo parte de iamtatsuki05/Llama-EN-1B-PT-stage1 y anade un segundo tramo de preentrenamiento en el que observa unos 2.500 millones de tokens adicionales con ventanas de contexto de 8.192 tokens.

El objetivo del proyecto MIREI es comparar arquitecturas encoder y decoder bajo condiciones de entrenamiento identicas para analizar su comportamiento en tareas de representacion y generacion. Este checkpoint concreto constituye la variante Llama de esa comparativa, frente a la variante ModernBERT del mismo autor. No es un modelo instruido ni alineado: es una base de preentrenamiento pensada como punto de partida para tareas generativas en ingles y para experimentacion academica.

Su relevancia es fundamentalmente metodologica: ofrece un backbone Llama de 1B con contexto de 8K, licencia MIT y un tokenizador SentencePiece de vocabulario 102.400, lo que lo hace util para estudiar el efecto de la arquitectura en igualdad de condiciones y como base para fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only transformer) |
| Parametros totales | 1.407.538.944 (~1,4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas en la informacion) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Modelo base | iamtatsuki05/Llama-EN-1B-PT-stage1 |
| Dataset de entrenamiento | google/wiki40b |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con dimension de embedding de 1.792, codificacion posicional rotatoria (RoPE) y un tokenizador SentencePiece de vocabulario 102.400. El contexto maximo es de 8.192 tokens. No se dispone de informacion detallada sobre el numero de capas, cabezas de atencion o dimension de la capa feed-forward en la informacion proporcionada.

El entrenamiento corresponde a la etapa 2 de un pipeline de preentrenamiento por etapas: parte del checkpoint stage1 y continua el entrenamiento sobre google/wiki40b, observando aproximadamente 2.500 millones de tokens con ventanas de 8.192 tokens. No se indica en la model card si hubo fases de RLHF, DPO o instruccion; el modelo se presenta como base de preentrenamiento puro. La innovacion principal del proyecto MIREI es metodologica: entrenar arquitecturas encoder (ModernBERT) y decoder (Llama) bajo recetas identicas para comparar su rendimiento en tareas de representacion y generacion, segun los articulos citados del autor.

## Capacidades

- Generacion de texto autoregresiva en ingles, como modelo base de preentrenamiento.
- Modelado de lenguaje y continuacion de texto con contexto de hasta 8.192 tokens.
- Base para fine-tuning supervisado en tareas generativas descendentes.
- Capacidad multilingue: no disponible (entrenado solo en ingles).
- Tool calling / function calling: no disponible (no es un modelo instruido).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion comparativa de arquitecturas: usar el checkpoint junto a la variante ModernBERT del mismo autor para medir diferencias encoder/decoder en igualdad de condiciones de entrenamiento y datos.
- Fine-tuning supervisado en ingles: partir de esta base para adaptar el modelo a tareas como clasificacion de texto, resumen o generacion controlada mediante SFT con datasets propios.
- Generacion de texto de dominio general: completar articulos, parrafos o descripciones en ingles aprovechando el contexto de 8.192 tokens para mantener coherencia en documentos largos.
- Experimentacion academica en embeddings de frases: emplear el backbone decoder para estudiar representaciones de frases, alineado con el objetivo del paper citado.
- Prototipado rapido de pipelines de NLP: al ser un modelo de 1,4B con licencia MIT y pesos safetensors, permite desplegar servicios de generacion en entornos de investigacion sin restricciones comerciales.
- Base para destilacion o inicializacion: servir como punto de partida para modelos mas pequenos o para inicializar experimentos de entrenamiento con recetas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2,8-3,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 8.192 tokens el consumo efectivo puede superar los 4-6 GB.
- En cuantizacion de 8 bits: aproximadamente 1,4-1,6 GB de pesos.
- En cuantizacion de 4 bits (si se generan pesos GGUF/AWQ, no confirmado): en torno a 0,8-1 GB de pesos.
- GPU recomendadas: A100 o H100 para entrenamiento y fine-tuning; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en bf16 con contexto completo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 con contexto moderado; en 4-6 GB con cuantizacion, siempre que se disponga de pesos cuantizados.
- Opciones de despliegue: transformers (con accelerate y flash-attn 2.7.3 o superior), text-generation-inference (el modelo esta etiquetado como endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-EN-1B-PT-stage2 | ~1,4B | 8.192 | Ingles | MIT | Base de preentrenamiento, proyecto MIREI |
| ModernBERT-EN-1B-PT-stage2 (iamtatsuki05) | ~1B (no confirmado) | 8.192 (no confirmado) | Ingles | MIT (no confirmado) | Variante encoder de la misma receta MIREI |
| Llama 3.2 1B (Meta) | ~1,2B | 128K | Multilingue | Llama 3.2 Community License | Modelo instruido y alineado, con contexto mucho mayor |

La comparacion con Llama 3.2 1B es la mas directa por tamano, aunque las condiciones de entrenamiento y el nivel de alineacion difieren sustancialmente: el modelo de Meta esta instruido y soporta contextos mucho mayores, mientras que Llama-EN-1B-PT-stage2 es una base de preentrenamiento en ingles con contexto de 8K. No se dispone de benchmarks publicados que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- No es un modelo instruido: no sigue instrucciones de forma fiable ni esta alineado con preferencias humanas; requiere fine-tuning para uso conversacional.
- Entrenado exclusivamente en ingles: el rendimiento en castellano u otros idiomas sera deficiente.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, especialmente por el limitado volumen de tokens de entrenamiento observado (~2,5B en esta etapa).
- Posibles sesgos heredados de google/wiki40b, un corpus de Wikipedia con sesgos de cobertura y representacion.
- Contexto limitado a 8.192 tokens, inferior al de modelos contemporaneos de tamano similar.
- Aunque la licencia MIT permite uso comercial, el modelo no esta validado para produccion; su uso en entornos reales exige evaluacion y posiblemente fine-tuning adicional.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en llama.cpp/Ollama, lo que puede limitar el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-EN-1B-PT-stage2
- Modelo base (stage1): https://huggingface.co/iamtatsuki05/Llama-EN-1B-PT-stage1
- Variante ModernBERT del mismo autor: https://huggingface.co/iamtatsuki05/ModernBERT-EN-1B-PT-stage2
- Coleccion MIREI en Hugging Face: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset google/wiki40b: https://huggingface.co/datasets/google/wiki40b
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
