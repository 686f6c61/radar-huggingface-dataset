# Marcus2112/crux-single_loop-66m

## Resumen
CRUX (light, single-loop) es un modelo de lenguaje de difusion discreta recursiva y anidada, desarrollado por el usuario Marcus2112 y publicado en Hugging Face. Con 66,3 millones de parametros, emplea el tokenizador de Qwen3-8B y esta entrenado sobre el dataset codelion/sutra-1B. Su propuesta tecnica es poco habitual: en lugar de generar tokens de forma autorregresiva, aplica un proceso de difusion discreta con 32 pasos y un token de mascara para producir texto.

El modelo se enmarca en la linea de investigacion de modelos de difusion para lenguaje, una alternativa a los transformers autorregresivos clasicos que busca generar secuencias completas de forma iterativa. Su contexto es de solo 512 tokens y el entrenamiento alcanza el paso 94.016. Es relevante como pieza experimental de codigo abierto para estudiar difusion discreta en modelos pequenos, aunque su adopcion practica es muy limitada: cuenta con 8 descargas y ningun "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion discreta recursiva anidada (configuracion `light`) |
| Parametros totales | 66,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt) |
| Pasos de difusion | 32 |
| Token de mascara | Si |
| Paso de entrenamiento | 94.016 |
| Tokenizador | Qwen3-8B |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento
CRUX implementa un modelo de lenguaje de difusion discreta con una estructura recursiva anidada ("nested recursive"), en la variante `light` y configuracion "single-loop". En lugar de predecir el siguiente token de forma autorregresiva, el modelo parte de secuencias enmascaradas y las desenmascara iterativamente a lo largo de 32 pasos de difusion. Utiliza el tokenizador de Qwen3-8B, lo que facilita la compatibilidad de vocabulario con modelos de esa familia.

El entrenamiento se realizo sobre el dataset codelion/sutra-1B y alcanzo el paso 94.016. La model card no detalla el numero total de tokens procesados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El codigo de generacion esta disponible en el repositorio GitHub del autor, que se invoca mediante un script `generate.py` con parametros de checkpoint y numero de tokens.

## Capacidades
- Generacion de texto en ingles mediante difusion discreta con 32 pasos.
- Razonamiento y generacion de codigo: no disponible de forma documentada; el modelo es de proposito general pero de escala muy reducida (66,3 M de parametros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: token de mascara para el proceso de difusion; no se documentan modos de pensamiento, vision ni audio.
- Longitud de contexto reducida (512 tokens), lo que restringe tareas que requieran contexto largo.

## Casos de uso
- Investigacion sobre difusion discreta en lenguaje: el modelo sirve como banco de pruebas reproducible para estudiar como afectan el numero de pasos de difusion (32) y la recursion anidada a la calidad de generacion, comparandolo con transformers autorregresivos de tamano similar.
- Experimentos academicos de generacion no autorregresiva: util para validar tecnicas de enmascarado y desenmascarado iterativo en un modelo de 66,3 M de parametros que cabe en una GPU de consumo.
- Prototipado de pipelines de generacion con tokenizador Qwen3-8B: al compartir tokenizador con la familia Qwen3, puede integrarse en flujos existentes que ya usen ese vocabulario para comparar enfoques.
- Docencia y formacion: su tamano reducido y su codigo abierto en GitHub permiten explicar el funcionamiento interno de la difusion discreta sin requerir infraestructura grande.
- Evaluacion de tecnicas de decodificacion: permite medir el efecto de distintos numeros de pasos de difusion y estrategias de muestreo sobre la coherencia del texto generado.
- Pruebas de concepto de generacion de texto corto en ingles: con contexto de 512 tokens, es adecuado para completar frases o parrafos breves en entornos de laboratorio, no para produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precision completa (66,3 M de parametros en float32 equivalen a unos 265 MB de pesos, mas overhead de activaciones y el proceso de difusion de 32 pasos). El repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso podria ejecutarse en CPU.
- Opciones de despliegue: el modelo se distribuye en formato PyTorch (.pt) y se carga con `huggingface_hub` y el script `generate.py` del repositorio GitHub del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generacion requiere 32 pasos de difusion, lo que implica mas pasos de inferencia que un modelo autorregresivo equivalente, pero el tamano reducido compensa en terminos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRUX single-loop 66m | 66,3 M | 512 | Difusion discreta recursiva | No disponible | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1024 | Transformer autorregresivo | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Transformer autorregresivo | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer autorregresivo | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de escala similar porque no se dispone de datos de benchmarks de CRUX. Frente a GPT-2 small o DistilGPT-2, CRUX propone un paradigma distinto (difusion frente a autorregresion) con un contexto menor (512 frente a 1024) y una licencia no especificada, lo que supone una incertidumbre para uso comercial.

## Limitaciones y advertencias
- Licencia no disponible: no se especifica si se permite uso comercial, por lo que debe tratarse como restringido hasta confirmacion del autor.
- Contexto muy limitado (512 tokens): inadecuado para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no hay soporte multilingue documentado.
- Escala reducida (66,3 M de parametros): la calidad de generacion sera inferior a la de modelos de miles de millones de parametros; riesgo alto de incoherencias y alucinaciones.
- Modelo experimental con muy baja adopcion (8 descargas, 0 likes): no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Sin benchmarks publicados: no es posible comparar objetivamente su rendimiento con alternativas.
- Proceso de difusion con 32 pasos: implica mayor coste computacional por token generado que la decodificacion autorregresiva, aunque el tamano del modelo lo compensa.
- Documentacion incompleta: faltan datos sobre composicion del dataset de entrenamiento, sesgos conocidos y tecnicas de alineacion.
- Formato de pesos propietario (.pt) sin soporte documentado en runners estandar (vLLM, llama.cpp, Ollama), lo que complica su despliegue en infraestructura de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Marcus2112/crux-single_loop-66m
- Repositorio GitHub: https://github.com/MK2112/crux
- Dataset de entrenamiento: https://huggingface.co/datasets/codelion/sutra-1B
