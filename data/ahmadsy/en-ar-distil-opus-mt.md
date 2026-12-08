# ahmadsy/en-ar-distil-opus-mt

## Resumen

en-ar-distil-opus-mt es un modelo de traduccion automatica ingles-arabe desarrollado por el usuario ahmadsy y publicado en Hugging Face. Se trata de un fine-tune destilado del modelo base Helsinki-NLP/opus-mt-en-ar (76,8M de parametros), entrenado para igualar o superar a su modelo original mediante destilacion a nivel de secuencia a partir de un profesor mas grande, Helsinki-NLP/opus-mt-tc-big-en-ar (241,17M de parametros). El objetivo es ofrecer traduccion ingles-arabe de calidad mejorada en CPU, manteniendo un tamano reducido y una latencia baja.

La arquitectura es Marian (transformer encoder-decoder de 6+6 capas, d_model 512, embeddings atados, vocabulario de 62.802 tokens), la misma familia que los modelos OPUS-MT de Helsinki-NLP. El modelo se distribuye en dos formatos: safetensors fp32 para transformers y una build int8 para CTranslate2, con un tamano de artefacto de aproximadamente 84 MB en int8.

Su relevancia actual radica en que mejora al modelo base en metricas de traduccion (chrF++, BLEU, spBLEU) sobre FLORES-200 devtest sin incrementar practicamente el tamano ni la latencia, lo que lo hace adecuado para despliegues en CPU con requisitos de recursos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, 6 capas encoder + 6 capas decoder, d_model 512, embeddings atados) |
| Parametros totales | 76.817.408 (conteo Marian); 76.355.922 valores tensoriales en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; entrenamiento con pares de hasta 128 tokens; truncation a max_length 128 en el ejemplo de uso |
| Tipos de cuantizacion | int8 (build CTranslate2); fp32 en safetensors; fp16 en evaluacion de checkpoint |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | cc-by-4.0 (con atribucion; uso comercial permitido) |
| Formato de pesos | safetensors (fp32) y CTranslate2 int8 (directorio ct2-int8/) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder con 6 capas en el encoder y 6 en el decoder, dimension de modelo 512, embeddings atados y un vocabulario de 62.802 tokens. Es un fine-tune del modelo Helsinki-NLP/opus-mt-en-ar (licencia apache-2.0), cuyo espacio de logits no se alinea con el del profesor debido a vocabularios SentencePiece distintos (61.247 vs 62.802 tokens), por lo que se opto por destilacion a nivel de secuencia (texto) en lugar de a nivel de logits.

El proceso de destilacion consistio en traducir 119.991 frases en ingles de OPUS-100 con el profesor (Helsinki-NLP/opus-mt-tc-big-en-ar, 241,17M de parametros) de forma greedy, y despues hacer fine-tune del estudiante sobre esas traducciones durante 2 epocas. El entrenamiento uso 7.500 pasos de optimizador, batch efectivo de 32 (16 x 2 de acumulacion), learning rate 3e-5 con cosine y 5 por ciento de warmup, weight decay 0.01, autocast fp16, una GPU y un proceso, con una duracion de 73 minutos. La generacion de etiquetas se hizo con el profesor en modo greedy, batch 64, a 35,15 frases/s, durante 57 minutos en una Quadro RTX 3000. El pool de entrenamiento se filtro de 1.000.000 a 939.353 pares de OPUS-100 y se muestrearon 120.000 con semilla 13, descartando pares de mas de 128 tokens y cualquier fuente presente en FLORES dev/devtest.

## Capacidades

- Traduccion automatica de ingles a arabe, unica tarea del modelo.
- Generacion de texto secuencia a secuencia mediante pipeline de traduccion de transformers.
- Soporte de inferencia en CPU con CTranslate2 en int8.
- Requiere el prefijo de etiqueta de idioma destino (`>>ara<<`) en el texto de origen, tal como se entreno al estudiante.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue limitada exclusivamente al par en-ar.

## Casos de uso

- Traduccion de documentacion tecnica en ingles a arabe en entornos sin GPU: el modelo en int8 ocupa unos 84 MB y responde con una latencia p50 de 124,8 ms por frase en 8 hilos de CPU, lo que permite procesar lotes de documentacion en servidores convencionales.
- Localizacion de interfaces y textos de producto: al ser un modelo pequeno y rapido, se puede integrar en pipelines de CI/CD para traducir cadenas de recursos de aplicaciones antes de cada release, con un coste computacional minimo.
- Atencion al cliente automatizada en arabe: se puede usar como capa de traduccion previa a un chatbot o sistema de respuestas, traduciendo las consultas del usuario en ingles al arabe o viceversa en conversaciones multi-turno, aunque el contexto se limita a frases de hasta 128 tokens.
- Procesamiento de correos y mensajes en soporte tecnico: traduccion por lotes de tickets en ingles a arabe para equipos de soporte que trabajan en arabe, con throughput adecuado en CPU y sin necesidad de infraestructura GPU.
- Generacion de subtitulos y transcripciones: traduccion de subtitulos en ingles a arabe en herramientas de postproduccion, donde la baja latencia permite procesar horas de texto en minutos en un portatil.
- Investigacion en traduccion automatica de bajo recursos: sirve como punto de partida o baseline para experimentos de destilacion y fine-tune en pares de idiomas con recursos limitados, dado su tamano reducido y su licencia permisiva con atribucion.
- Despliegue en dispositivos edge o entornos con restricciones de memoria: el artefacto int8 de 84 MB cabe en dispositivos con poca RAM y permite traduccion local sin conexion.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest (1.012 frases en ingles), int8 CTranslate2, CPU con 8 hilos, un proceso, medida el 2026-11-16:

| Metrica | Base opus-mt-en-ar int8 | Este modelo int8 | Delta |
|---|---|---|---|
| chrF++ (word_order 2) | 51,221 | 53,302 | +2,081 |
| BLEU (13a) | 22,635 | 25,219 | +2,584 |
| spBLEU (tokenizer flores200) | 36,269 | 38,490 | +2,221 |
| Tamano del artefacto | 84,1 MB | 84,3 MB | +0,2 MB |
| Latencia p50, batch 1 | 130,2 ms | 124,8 ms | -5,4 ms |
| Latencia p90, batch 1 | 199,2 ms | 191,6 ms | -7,6 ms |

Seleccion de checkpoint sobre FLORES-200 dev (997 frases), fp16 greedy chrF++: de 49,967 (paso 0) a 52,552 (mejor, paso 7.500), con intervalo de confianza del 95 por ciento de +2,585 [2,020, 3,167] mediante bootstrap pareado con 1.000 remuestreos y p(delta > 0) = 1,000. El profesor en int8 mide 57,128 chrF++ / 29,444 BLEU con 250,7 MB y p50 de 279,7 ms en la misma familia de harness.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo fp32 ocupa aproximadamente 0,3 GB de pesos, por lo que cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (safetensors fp32), CTranslate2 int8, y potencialmente llama.cpp/Ollama no aplican por ser Marian; vLLM y TGI no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput: p50 de 124,8 ms y p90 de 191,6 ms por frase en 8 hilos de CPU con int8, batch 1. El profesor tarda p50 de 279,7 ms en la misma familia de harness.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200 devtest) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| en-ar-distil-opus-mt (este modelo) | 76,8M | hasta 128 tokens en entrenamiento | 53,302 | cc-by-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-ar (base) | 76,8M | no disponible | 51,221 | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-ar (profesor) | 241,17M | no disponible | 57,128 | cc-by-4.0 | Hugging Face |

El modelo se situa entre el base y el profesor: mejora al base en 2,08 chrF++ con practicamente el mismo tamano y latencia, pero queda 3,8 chrF++ por debajo del profesor, que es 3,0 veces mas grande y aproximadamente 2,2 veces mas lento.

## Limitaciones y advertencias

- Solo traduce ingles a arabe; no soporta otras direcciones ni otros pares de idiomas.
- Requiere el prefijo `>>ara<<` en el texto de origen; sin el, el comportamiento no esta garantizado.
- Longitud de contexto limitada: entrenado con pares de hasta 128 tokens, por lo que frases largas pueden truncarse o degradar la calidad.
- Riesgo de alucinacion y de traducciones inexactas en dominios especializados (medico, legal, tecnico) no representados en OPUS-100.
- Sesgos potenciales heredados de los corpus OPUS y de las traducciones del profesor, con posible infrarrepresentacion de variedades dialectales del arabe.
- Licencia cc-by-4.0: permite uso comercial con atribucion obligatoria al autor y al profesor; la licencia del dataset OPUS-100 figura como desconocida y los corpus OPUS subyacentes tienen licencias mixtas, por lo que la licencia de los datos de entrenamiento se considera no resuelta.
- La redistribucion de pesos derivados es practica comun en esta familia pero no constituye jurisprudencia establecida.
- No dispone de mecanismos de seguridad, filtrado ni moderacion de contenido.
- El Space de demostracion es estatico (ejemplos precalculados), no un servicio en vivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/en-ar-distil-opus-mt
- Demo estatica: https://huggingface.co/spaces/ahmadsy/en-ar-translator
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- Modelo profesor: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset de evaluacion FLORES-200: https://huggingface.co/datasets/facebook/flores
- Paper SLKD (destilacion a nivel de secuencia): https://arxiv.org/abs/1912.03334
- Paper Zipporah (destilacion para traduccion): https://aclanthology.org/D17-1319/
- Paper Distil-Whisper (referencia de destilacion): https://arxiv.org/abs/2311.00430
