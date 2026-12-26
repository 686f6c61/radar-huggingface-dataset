# Mateenkhan1122/alif-arabic-05-100m

## Resumen

MSSE-100M-Arabic-5 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen y publicado bajo el identificador Mateenkhan1122/alif-arabic-05-100m. Se trata de un modelo de lenguaje causal con arquitectura Mixture-of-Experts dispersa de 98.550.272 parametros totales y aproximadamente 61 millones de parametros activos por token, con un vocabulario de 48.000 tokens.

El modelo emplea 12 capas con hidden size de 512, atencion grouped-query (8 cabezas de consulta, 2 de clave-valor) y atencion multi-escala: las capas locales usan una ventana deslizante de 4.096 tokens y las capas 3, 7 y 11 usan atencion global. Fue entrenado con secuencias de 2.048 tokens y un objetivo de 625 millones de tokens de entrenamiento, todo ello sobre el dataset MSSE-Dataset-Arabic.

Su relevancia actual es limitada pero concreta: es un modelo base pequeño, sin ajuste por instrucciones ni alineamiento de seguridad, pensado para investigacion sobre MoE de escala reducida, educacion y como punto de partida para fine-tuning. No compite con modelos de produccion, pero permite experimentar con arquitecturas MoE dispersas en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts dispersa y atencion multi-escala |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2.048 tokens entrenados; maximo configurado de 8.192 no entrenado |
| Tipos de cuantizacion | No disponible (solo se publican pesos en FP16) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y un hidden size de 512. La atencion usa grouped-query attention con 8 cabezas de consulta y 2 cabezas de clave-valor. La atencion es multi-escala: las capas locales emplean una ventana deslizante de 4.096 tokens y las capas 3, 7 y 11 (indexadas desde 0) usan atencion global. Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los top-2 por token; el bloque experto es SwiGLU con tamano intermedio 512. El enrutador se entrena con una perdida auxiliar de balanceo de carga con coeficiente 0.01. Ademas, se usa RMSNorm en configuracion pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos y capas lineales sin terminos de sesgo.

El reparto de parametros es: 66.060.288 en expertos (todas las capas), 24.576.000 en el embedding de tokens compartido, 7.864.320 en atencion, 36.864 en enrutadores y 12.800 en normalizacion. El entrenamiento emplea AdamW con betas (0,9, 0,95), learning rate pico de 6e-4, calentamiento de 200 pasos seguido de decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, gradient clipping de 1,0, 131.072 tokens por paso de optimizador, aproximadamente 4.769 pasos planificados y precision mixta (bfloat16 o float16). El procesamiento de datos toma el texto de cada registro del dataset MSSE-Dataset-Arabic, une campos como instruction y answer con saltos de linea, tokeniza cada documento, lo termina con el token `</s>` y lo empaqueta en secuencias de longitud fija. No hay etapa de instruction tuning ni de alineamiento de seguridad.

## Capacidades

- Generacion de texto causal en arabe a partir de un prompt.
- Modelo base pretrenado: no sigue instrucciones de forma fiable.
- Capacidad potencial de continuacion de texto, con perdida de entrenamiento aproximada de 2 a 3.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte multilingue limitado a arabe; el autor advierte de resultados debiles fuera de ese idioma.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre Mixture-of-Experts pequenos: permite estudiar el comportamiento de enrutadores con 6 expertos enrutados y top-2, y de perdidas de balanceo con hardware reducido.
- Educacion en arquitecturas transformer y MoE: el codigo propio (`model.py`) y los pesos abiertos facilitan explicar atencion grouped-query, atencion multi-escala y embeddings compartidos sobre un modelo real.
- Fine-tuning como punto de partida: con 98,6 millones de parametros totales y pesos FP16, cabe en una GPU de consumo y sirve para experimentar ajustes de dominio arabe.
- Generacion de texto exploratoria en arabe: continuaciones de frases y documentos para estudiar la calidad de un modelo base de ~100M en este idioma.
- Prototipado de pipelines de inferencia: al usar safetensors y un tokenizer independiente (MSSE-Tokenizer), es util para montar y depurar integraciones de carga y generacion.
- Experimentos de empaquetado de datos y tokenizacion en arabe: el vocabulario de 48.000 tokens y el formato de datos con `</s>` permiten analizar cobertura lexical y efectos del empaquetado a 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de 2 a 3 durante el entrenamiento y advierte de que la perdida por si sola no indica utilidad ni precision.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB para los pesos, mas memoria para el contexto y activaciones; con 2.048 tokens de contexto el consumo es minimo y cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA consumer con 4 GB o mas de VRAM es suficiente; tambien puede ejecutarse en CPU.
- Despliegue: no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el autor indica que usa codigo propio (`model.py`) y que `AutoModelForCausalLM` no carga el modelo. La via documentada es `safetensors` + `tokenizers` + `huggingface_hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MSSE-100M-Arabic-5 | 98,55 M totales / ~61 M activos | 2.048 entrenados (8.192 configurados) | CC-BY-4.0 | Hugging Face, codigo propio |
| MSSE-100M-Urdu-1 a Urdu-8 | ~100 M (misma familia) | 2.048 entrenados | No disponible en la informacion | Hugging Face, misma familia |
| Otros modelos arabes de ~100M | No disponibles en la informacion | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No esta ajustado por instrucciones; no debe esperarse que siga ordenes.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado para un unico idioma (arabe); se esperan resultados debiles fuera de ese idioma.
- El maximo configurado de 8.192 tokens no esta entrenado mas alla de 2.048, por lo que no debe usarse contexto superior al de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor declara fuera de alcance las decisiones medicas, legales, financieras o de seguridad.
- Uso responsable solicitado por el autor: no usar para ataques a sistemas, malware, fraude, acoso, invasion de privacidad ni desinformacion; revisar la salida con un profesional antes de confiar en ella y avisar de que el texto es generado por maquina.

## Enlaces

- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-05-100m
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
