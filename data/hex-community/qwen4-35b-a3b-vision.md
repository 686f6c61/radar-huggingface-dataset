# hex-community/qwen4-35b-a3b-vision

## Resumen

Qwen4 35B-A3B Vision es una conversión comunitaria del modelo Qwen/Qwen4-35B-A3B de la familia Qwen, listada bajo el ID hex-community/qwen4-35b-a3b-vision en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3000 millones activos por token, que acepta texto e imagen como entrada y devuelve texto como salida, adecuado para tareas de imagen-a-texto.

El modelo original lo desarrolla el equipo Qwen y se distribuye con licencia Apache 2.0. La versión de hex-community no es un reentrenamiento ni un fine-tune sobre nuevos datos: consiste en una conversión de pesos y formatos para el motor de inferencia local Héctor (C++/CUDA), empaquetando los tensores en el contenedor HNF v10 con cuantización mixta de bloques.

Su relevancia está en habilitar la ejecución local de un MoE multimodal de 35B en GPUs de consumo. Los dos ficheros publicados, de 35,71 GB y 32,76 GB, incluyen la torre de visión y permiten inferencia en tarjetas de 12 GB y hasta 8 GB con la variante de 3 bits, con velocidades de decodificación medidas entre 63 y 101 tokens por segundo según GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer multimodal; detalles internos no disponibles |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3000 millones) por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el motor expone `--ctx auto`) |
| Tipos de cuantizacion | HQ4-HQ8 (expertos en HQ44, proyecciones `down` en HQ52 en las 40 capas, mixers en HQ8); HQ3-HQ8 (expertos mixtos 3.75 bits en `gate_up` de capas 0-23, HQ44 en `gate_up` de capas 24-39 y `down` de todos los expertos, GPTQ en HQ3, mixers en HQ8) |
| Idiomas soportados | No disponibles (la model card del autor no los enumera; los usuarios originales son Qwen, pero no se especifican) |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (`qwen4-35b-a3b-hq4-hq8-vision.v10.hnf` de 35,71 GB y `qwen4-35b-a3b-hq3-hq8-vision.v10.hnf` de 32,76 GB), empaquetados para el motor Héctor |

## Arquitectura y entrenamiento

La model card indica que se trata de un MoE multimodal con 35B de parámetros totales, 3B activos por token, entrada de texto e imagen y salida de texto. La conversión documenta componentes concretos: 40 capas, proyecciones de tipo `gate_up` y `down` por experto, y mixers de «hyper-connection»; las proyecciones `down` de las 40 capas se mantienen en HQ52 en el fichero HQ4-HQ8 y los mixers se cuantizan a HQ8 (FP16 en versiones anteriores).

En cuanto al entrenamiento, esta publicación no incluye detalles de dataset, número de tokens, composición ni si hubo RLHF o DPO. La model card remite a la tarjeta del modelo original (Qwen/Qwen4-35B-A3B) para esos datos. La contribución técnica local es la cuantización calibrada: una importancia por experto para HQ44/HQ52, refinamiento GPTQ en el fichero HQ3-HQ8 y el empaquetado en HNF v10 que incluye tokenizer, plantilla de chat y marcas de chat dentro del propio fichero. Se documentan métricas de fidelidad frente a la implementación oficial: acuerdo top-1 del 92,4 % y KL media de 0,0423 en HQ4-HQ8 (92,2 % y 0,0502 en HQ3-HQ8) sobre 2044 posiciones con teacher forcing, y del 90,6 % de acuerdo top-1 sobre 3591 posiciones para el HQ4 anterior frente a transformers en fp32.

## Capacidades

- Generación de texto e inferencia multimodal de entrada imagen más texto (pipeline `image-text-to-text`), con torre de visión incluida en ambos ficheros.
- Modo de razonamiento: la model card menciona la parametrización recomendada sin thinking (temperature 0.7, top-k 20, top-p 0.8) frente al modo con thinking (1.0, 20, 0.95).
- Capacidad MoE con 3B de parámetros activos por token, pensada para equilibrar calidad de un modelo de 35B con coste computacional de activación bajo.
- Ejecución local en C++/CUDA mediante el motor Héctor, con inferencia sin dependencias de la pila de transformers en producción.
- Multilingüismo: no se especifican idiomas en la información disponible; las pruebas de fidelidad incluyen prosa y texto técnico en español y código fuente.
- Tool calling, agentes y otras capacidades específicas: no documentadas en la información proporcionada.

## Casos de uso

- **Asistente de escritorio offline con imágenes**: ejecutar un MoE multimodal de 35B en una GPU de 12 GB (RTX 4070 Ti) a 87,1 tok/s y en una de 11 GB (RTX 2080 Ti) a 63,4 tok/s con el fichero HQ3-HQ8, sin enviar datos a servicios en la nube.
- **Análisis de capturas y documentos en local**: la entrada imagen más texto permite describir capturas de pantalla o leer documentos escaneados en portátiles con GPU de 8 GB, usando el fichero HQ3-HQ8 de 32,76 GB y el motor Héctor.
- **Procesamiento de código con fidelidad controlada**: las pruebas documentan un 96,4 % de acuerdo top-1 en salida de código (HQ4 anterior), lo que lo hace apto para tareas de revisión y generación de código donde se requiere verificar desviaciones frente al modelo original.
- **Sistemas de chat sobre textos técnicos**: el 92,9 % de acuerdo top-1 en texto técnico en español con HQ4 sugiere que es razonable para documentación y asistencia técnica, siempre monitorizando la tasa de divergencia.
- **Investigación sobre cuantización MoE**: las métricas detalladas de KL y acuerdo top-1 por tipo de contenido permiten reproducir y comparar estrategias de cuantización (HQ4 frente a HQ3, mixers en FP16 frente a HQ8).
- **Generación en lotes con ventana de 4096 tokens**: las mediciones se hicieron con ventana de 4096 y respuestas de 200 tokens, un perfil realista para resúmenes y respuestas cortas en pipelines locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente métricas de fidelidad de la cuantización y velocidades de decodificación.

Fidelidad frente a referencia fp16, posiciones 512-1022 de prosa en español, texto técnico y código (acuerdo top-1 y KL media por token):

| Fichero | Prosa | Técnico | Código |
|---|---|---|---|
| HQ4 anterior | 85,2 % · 0,066 | 92,9 % · 0,033 | 96,4 % · 0,018 |
| HQ3 anterior | 85,1 % · 0,085 | 91,8 % · 0,041 | 95,6 % · 0,022 |

Velocidad de decodificación medida con ventana de 4096 tokens, media de ocho respuestas de 200 tokens en dos rondas:

| GPU | HQ3 anterior | HQ3-HQ8 |
|---|---|---|
| RTX 4070 Ti 12 GB | 80,6 tok/s | 87,1 tok/s |
| RTX 2080 Ti 11 GB | 58,7 tok/s | 63,4 tok/s |
| Ambas juntas | 93,9 tok/s | 101,1 tok/s |

Con ambas GPU, el fichero HQ4-HQ8 decodifica a 90,7 tok/s (85,2 tok/s el HQ4 anterior). El HQ3-HQ8 es aproximadamente un 8 % más rápido que el HQ3 anterior sin pérdida medible.

## Requisitos de hardware

- **VRAM**: el fichero HQ4-HQ8 ocupa 35,71 GB y el HQ3-HQ8 32,76 GB; el HQ3-HQ8 está pensado para tarjetas de 8 GB y el HQ4-HQ8 se ha probado en tarjetas de 11-12 GB.
- **GPUs probadas**: RTX 4070 Ti (12 GB) a 87,1 tok/s con HQ3-HQ8 y RTX 2080 Ti (11 GB) a 63,4 tok/s; combinadas, 101,1 tok/s (HQ3-HQ8) y 90,7 tok/s (HQ4-HQ8).
- **GPUs de centro de datos**: no se han publicado mediciones en A100, H100 u otras; no disponibles.
- **Opciones de despliegue**: motor Héctor versión `engine-2026.12.21.1` o posterior, con el comando `helios_runtime --model qwen4-35b-a3b-hq4-hq8-vision.v10.hnf --ctx auto`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato propietario HNF v10.
- **Latencia y throughput**: decodificación entre 58,7 y 101,1 tok/s según GPU y fichero; no se reportan métricas de prefill ni de latencia de primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| hex-community/qwen4-35b-a3b-vision | 35B | 3B | No disponible | Apache 2.0 | HNF v10 | Publicado (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B | 35B | 3B | No disponible | Apache 2.0 | No especificado | Modelo base oficial |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparación se reduce al modelo base, del que esta publicación es una conversión cuantizada y empaquetada: misma arquitectura, mismos parámetros y misma licencia, con la diferencia del formato de ejecución (HNF v10 para Héctor frente a lo que distribuya el autor original) y de la cuantización aplicada. No se dispone de datos de rendimiento del modelo base publicados en esta información.

## Limitaciones y advertencias

- **Alucinación**: el 90,6 % de acuerdo top-1 con la implementación fp32 (medido sobre 3591 posiciones) implica que aproximadamente uno de cada diez tokens divergen del modelo original; esta fidelidad no equivale a calidad de respuesta y los modos de fusión de cuantización pueden amplificar errores en tareas de razonamiento largo.
- **Cuantización con pérdida**: en HQ3-HQ8, el acuerdo top-1 baja al 91,8 % en texto técnico y 95,6 % en código frente al fp16; el uso de 3,75 bits en las capas 0-23 reduce fidelidad de forma medible.
- **Parametrización de sampling**: el motor no aplica la *presence penalty* de 1,5 que Qwen recomienda sin modo thinking; si la calidad de salida en ese modo depende de esa penalización, podría degradarse.
- **Idiomas**: no se han especificado los idiomas soportados; no hay información sobre cobertura multilingüe.
- **Licencia**: Apache 2.0 permite uso comercial, pero la model card pide consultar la tarjeta del modelo original para usos previstos y limitaciones.
- **Dependencia de plataforma**: los ficheros solo son utilizables con la versión `engine-2026.12.21.1` o posterior del motor Héctor; no hay conversión documentada a GGUF, safetensors ni otro formato estándar.
- **Datos de contexto**: la longitud de contexto real no está documentada; el argumento `--ctx auto` del motor sugiere configuraciones dependientes del hardware.
- **Adopción mínima**: el repositorio no registra descargas ni likes en el momento de la consulta, y no está claro si el equipo Qwen ha publicado ya el modelo original en abierto ni sus términos exactos de mantenimiento.

## Enlaces

- https://huggingface.co/hex-community/qwen4-35b-a3b-vision
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/andres-agv/Hector-engine-v1.1
