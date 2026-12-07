# iapp/OpenThai2.2-Qwen4-35b-a3b-MLX-4bit

## Resumen

OpenThai2.2-Qwen4-35b-a3b-MLX-4bit es una cuantizacion en formato MLX del modelo OpenThai2.2-Qwen4-35b-a3b, desarrollado por el equipo OpenThai (iApp Technology en colaboracion con la asociacion AIEAT de Tailandia). Se trata de un ajuste fino del modelo Qwen4-35B-A3B de Alibaba, orientado a responder en tailandes e ingles sin que aparezcan caracteres de otros alfabetos (en particular chinos) mezclados en la respuesta. Esta version concreta es una conversion a 4 bits pensada para ejecutarse en Macs con chips Apple silicon mediante la libreria mlx-lm.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 55.518.000.128 parametros totales, de los cuales aproximadamente 3.000 millones estarian activos por token segun la nomenclatura A3B del nombre. La version MLX ocupa 31.5 GB repartidos en 7 ficheros, con una media de 4.54 bits por peso, y es exclusivamente de texto: el codificador de vision y la cabeza MTP del modelo original no estan incluidos en esta conversion.

La relevancia de esta ficha radica en que es una de las pocas alternativas abiertas con licencia Apache-2.0 para inferencia local en hardware Apple con un modelo MoE de gran tamano y capacidades de razonamiento y tool calling. No obstante, el propio autor advierte que esta build no ha sido medida en benchmarks, pruebas de idioma ni velocidad en Apple silicon, por lo que debe validarse antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), tipo `qwen4_exp` en mlx-lm |
| Parametros totales | 55.518.000.128 |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 en el cuerpo; capa de salida (`lm_head`) en 8 bits; router MoE en bf16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 ficheros, 4.54 bits por peso de media |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con 55.518 millones de parametros totales y alrededor de 3.000 millones activos por token. El ajuste fino lo realizo el equipo OpenThai (iApp Technology y AIEAT) sobre los pesos del modelo original, con el objetivo declarado de que las respuestas en tailandes e ingles no contengan caracteres de otros alfabetos, en especial chinos. Segun la model card, el cambio se concentra en gran medida en la capa de salida, que aplica una compuerta sobre los tokens de otros sistemas de escritura y una correccion contra palabras en ingles.

La conversion a MLX se realizo con mlx-lm (rama principal en el commit `3c5fda5c`) y MLX 0.32.5, partiendo de los pesos BF16 del repositorio principal. Se aplico cuantizacion affine de 4 bits con group size 64 al cuerpo, se mantuvo la capa de salida en 8 bits por su papel en el comportamiento linguistico y se dejo el router MoE en bf16. El tokenizador y la plantilla de chat Jinja son los estandar del modelo base, sin necesidad de `trust_remote_code`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles, con supresion de caracteres de otros alfabetos en las respuestas.
- Razonamiento con modo de pensamiento (thinking) activado por defecto; se puede desactivar mediante `enable_thinking` en la plantilla de chat.
- Soporte de tool calling y function calling, segun las etiquetas del modelo y las pruebas de plantilla de chat con herramientas.
- Capacidades de agente y razonamiento multi-paso, derivadas del modelo base Qwen4.
- Capacidades multilingues limitadas a tailandes e ingles; el resto de idiomas no esta garantizado.
- Modelo exclusivamente de texto en esta conversion: no procesa imagenes (el codificador de vision no esta incluido).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con respuestas limpias de caracteres de otros alfabetos, adecuado para empresas tailandesas que necesitan un asistente local en Macs con Apple silicon.
- Generacion de codigo y asistencia al desarrollo: gracias al soporte de tool calling y a su base Qwen4, puede integrarse en pipelines de CI/CD para autocompletar, revisar o documentar codigo en entornos con hardware Apple.
- Agentes automatizados con razonamiento multi-paso: el modo thinking permite encadenar pasos de razonamiento para tareas de planificacion o resolucion de problemas, con la posibilidad de desactivarlo para respuestas directas.
- Procesamiento de documentacion bilingue tailandes-ingles: traduccion, resumen y extraccion de informacion de textos en ambos idiomas, aprovechando la ventana de contexto del modelo base (no confirmada en esta build).
- Despliegue local en estaciones de trabajo Mac: inferencia privada sin conexion para equipos que manejan datos sensibles y no pueden enviar informacion a la nube.
- Prototipado e investigacion en PLN tailandes: evaluacion de modelos MoE ajustados a idiomas de bajos recursos sobre hardware de consumo Apple, con la advertencia de que esta build no ha sido validada en benchmarks.
- Chatbot de soporte interno para equipos bilingues: integracion en herramientas internas mediante la API de mlx-lm en Python, con control del modo thinking segun el tipo de consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta build MLX. El autor indica explicitamente que no se han medido el test de idioma (4.060 prompts), ningun benchmark, ni la velocidad o memoria en Apple silicon. Como referencia, el fichero GGUF de 4 bits de los mismos pesos si fue medido: 3 de 4.060 respuestas simples contenian un caracter fuera del tailandes y el ingles, pero esa cifra no es trasladable a MLX por diferencias en el metodo de cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 32 GB en pico, segun la referencia de mlx-community para el mismo layout del modelo original en un M3 Ultra.
- GPU recomendadas: exclusivamente Apple silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con al menos 32 GB de memoria unificada; no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con chip Apple silicon y 32 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (rama principal, ya que la version 0.32.2 de PyPI no incluye la arquitectura Qwen4); no compatible con vLLM, llama.cpp ni TGI en este formato.
- Latencia y throughput: no medidos en Apple silicon. En el backend CPU de MLX sobre Linux el autor reporta aproximadamente 0.2 tokens por segundo, cifra no representativa del rendimiento real en Mac.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-MLX-4bit (este) | 55.518 M | no disponible | Apache-2.0 | MLX 4-bit, Apple silicon | Ajuste tailandes-ingles, sin benchmarks publicados en esta build |
| mlx-community/Qwen4-35B-A3B-4bit-text | no disponible | no disponible | no disponible | MLX 4-bit, Apple silicon | Conversion del modelo original sin ajuste tailandes; mismo layout de tensores |
| iapp/OpenThai2.2-Qwen4-35b-a3b (GGUF) | 55.518 M (base) | no disponible | Apache-2.0 | GGUF 4-bit | Mismos pesos en formato GGUF, con test de idioma medido |
| Qwen/Qwen4-35B-A3B (original) | 55.518 M (base) | no disponible | no disponible | BF16 | Modelo base sin ajuste; incluye vision y cabeza MTP |

## Limitaciones y advertencias

- Esta build no ha sido validada en benchmarks, pruebas de idioma ni rendimiento en Apple silicon; el autor recomienda probar el comportamiento linguistico antes de confiar en ella.
- Las respuestas completas en idiomas distintos del chino son poco fiables segun la model card del modelo principal.
- Los prompts escritos en chino se responden en ingles o tailandes y pueden entrar en bucle; se recomienda fijar un limite de tokens y usar el modelo original para esos casos.
- Los caracteres de otros alfabetos estan detras de una compuerta, no eliminados por completo.
- El modelo sabe solo un poco mas sobre Tailandia que el modelo original.
- Esta conversion no procesa imagenes (sin codificador de vision).
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible; aplican los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Requiere la rama principal de mlx-lm; la version estable de PyPI no carga la arquitectura `qwen4_exp`.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-MLX-4bit
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Version GGUF: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion de referencia mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
