# arcee-ai/Neo-Flash-Base

## Resumen
Neo-Flash-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por Arcee AI, segunda generación de su familia de modelos preentrenados "Arcee Neo". Cuenta con 426.000 millones de parámetros totales y activa 7,04 mil millones de parámetros por token en un pase completo por sus 48 capas, aunque el uso de "layer looping" duplica la profundidad efectiva hasta 96 capas y eleva las activaciones de pesos a 13,19 mil millones por token.

Se entrenó sobre 18 billones de tokens (15 billones a 64K de contexto más 3 billones de mid-training a 512K), con aproximadamente un 40% del corpus dedicado a código y un bucle de capas activado durante los últimos 7,5 billones de tokens. Su ventana de contexto alcanza los 524.288 tokens, lo que lo posiciona en la gama alta de modelos de contexto largo.

El checkpoint publicado es un modelo base sin ajuste de instrucciones, pensado para completado de texto y fine-tuning. Su relevancia actual radica en combinar una arquitectura MoE muy dispersa con "layer looping" y pesos prepacked en cuantización NVFP4/MXFP8 para expertos enrutados, lo que permite inferencia con paralelismo de expertos (EP4) en hardware de cuatro GPUs de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoopedAfmoe2ForCausalLM (transformer MoE con layer looping) |
| Parámetros totales | 426.000 millones (426B) |
| Parámetros activos | 7,04B por token en un pase; 13,19B de activaciones de pesos por token contando los dos pases extra por las capas intermedias |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantización | BF16; prepacked EP4 con NVFP4 para expertos enrutados del bloque en bucle (capas 12-35) y MXFP8 para el resto de expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `license: other` en el repo) |
| Formato de pesos | safetensors (BF16 y prepacked EP4) |

## Arquitectura y entrenamiento
El modelo usa una arquitectura MoE dispersa con 48 capas de transformer: 2 densas y 46 MoE. La innovación principal es el "layer looping": cada token pasa una vez por las primeras 12 capas, tres veces por las 24 capas intermedias (que comparten pesos entre los tres pases) y una vez por las 12 capas finales, lo que da una profundidad efectiva de 96 capas. Una compuerta aprendida mezcla la entrada y la salida de cada pase de forma independiente por token. Cada capa MoE tiene 576 expertos enrutados y 1 compartido, activando 4 enrutados y 1 compartido por token. La atención es grouped-query attention con 48 cabezas de consulta y 8 de clave/valor, con un patrón alterno de 7 capas de ventana deslizante de 512 tokens seguidas de 1 capa de atención completa. El tamaño oculto es 2.304 y el vocabulario de 200.004 tokens (200.192 filas de embedding).

El preentrenamiento cubrió 15 billones de tokens a 64K de contexto, seguidos de 3 billones de tokens de mid-training a 512K; el layer looping se activó en los últimos 7,5 billones de tokens, incluido todo el mid-training. Alrededor del 40% de los tokens fueron código, emparejando código de repositorios con pull requests y ejemplos sintéticos (walkthroughs y pares pregunta-respuesta). Para equilibrar la carga entre los 576 expertos enrutados por capa se usó Exact Quantile Balancing (EQB) de Aleph Alpha. No se informa de RLHF o DPO, coherente con que el checkpoint sea una versión base.

## Capacidades
- Generación de texto (completado de prompt sin plantilla de chat, al ser modelo base).
- Fuerte especialización en código: aproximadamente el 40% del corpus de preentrenamiento.
- Contexto muy largo de hasta 512K tokens, adecuado para documentos extensos, repositorios completos o análisis multi-documento.
- Vocabulario amplio (200.004 tokens) que facilita el modelado eficiente de texto y código.
- Capacidad de fine-tuning para tareas posteriores (instrucción, herramientas, agentes) al no estar ajustado.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo "thinking".

## Casos de uso
- Análisis de repositorios completos: el modelo puede procesar código fuente de proyectos grandes (decenas o cientos de miles de tokens) gracias a su contexto de 512K y su especialización en código del 40%, lo que facilita tareas de resumen, detección de patrones o generación de documentación técnica.
- Completado de código en entornos de desarrollo: al ser un modelo base entrenado con código de repositorios y pull requests, puede servir como base para fine-tuning orientado a autocompletado y revisión de cambios.
- Fine-tuning específico de dominio: al publicarse un checkpoint base limpio, es adecuado para ajuste supervisado sobre datos propios (legal, financiero, industrial) antes de añadir instrucciones o herramientas.
- Generación de documentación técnica y guías: su exposición a walkthroughs y pares pregunta-respuesta sintéticos lo hace útil para tareas de documentación automática y explicación de código.
- Investigación en arquitecturas MoE y layer looping: es un punto de partida para estudiar cómo afecta el bucle de capas a la eficiencia y calidad del modelado, con pesos abiertos y configuraciones reproducibles.
- Modelado de lenguaje en contexto largo: tareas de summarización de libros, informes extensos o transcripciones largas donde la ventana de 512K evita troceo agresivo.
- Base para despliegue con paralelismo de expertos: su formato prepacked EP4 (NVFP4/MXFP8) permite montar inferencia distribuida en cuatro GPUs para reducir la huella de descarga (340 GB frente a 852 GB en BF16).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos en el informe de evaluación disponible, más allá de comparativas gráficas de "Uncheatable Eval" (pérdida de código en bits por byte en el split de octubre) donde se indica que Neo-Lite-Base y Neo-Flash-Base obtienen menor pérdida que Trinity Large. No hay cifras tabuladas de MMLU, HumanEval, GSM8K ni similares en la información proporcionada.

## Requisitos de hardware
- Pesos BF16: descarga aproximada de 852 GB; recomendable para fine-tuning o inferencia con Transformers/vLLM en infraestructura de gran escala.
- Pesos prepacked EP4: descarga aproximada de 340 GB; orientado a inferencia con vLLM y paralelismo de expertos en cuatro vías.
- Configuración probada por el autor: cuatro NVIDIA GB300 con Python 3.12 y CUDA 13.0 (torch 2.14.0, transformers 5.27.1, accelerate 1.16.0, safetensors 0.8.0).
- No cabe en GPUs de consumo (tipo RTX 4090); requiere hardware de centro de datos de gama alta (GB300, H100/H200, B200) en configuración multi-GPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (y compilador C + cabeceras de Python para Triton) o vLLM con imagen compatible con ambos formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Neo-Flash-Base | 426B / 7,04B por pase (13,19B activaciones de pesos con looping) | 512K | OpenMDW-1.1 | MoE con layer looping, base sin instrucciones |
| Neo-Lite-Base | no disponible en la información | no disponible | no disponible | Hermano menor de la misma familia Arcee Neo |
| Trinity Large | no disponible en la información | no disponible | no disponible | Usado como referencia comparativa en Uncheatable Eval; Neo-Flash-Base muestra menor pérdida de código |

No se dispone de datos suficientes de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo base no ajustado a instrucciones: no debe usarse como asistente conversacional sin fine-tuning o plantilla de chat; las respuestas pueden ser incoherentes o incompletas.
- Riesgo de alucinación y de reproducir sesgos del corpus de preentrenamiento (documentado explícitamente por el autor).
- Idiomas soportados no documentados: la cobertura multilingüe no puede garantizarse sin evaluación propia.
- Licencia OpenMDW-1.1 con etiqueta `license: other`: conviene revisar los términos de uso comercial y redistribución antes de producción.
- Dependencia de código personalizado (`LoopedAfmoe2ForCausalLM`) con `trust_remote_code=True`, lo que implica ejecutar código del repositorio y complica la auditoría y la portabilidad entre versiones de librerías.
- Requisitos de hardware muy elevados (852 GB BF16 o 340 GB EP4 en cuatro GPUs GB300), lo que limita su uso a entornos con infraestructura de centro de datos.
- Las cuantizaciones NVFP4/MXFP8 solo se ofrecen en el formato prepacked EP4 y solo para expertos enrutados, no para todas las capas.
- El alcance del recuento de parámetros figura como no verificado en la ficha de Hugging Face.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arcee-ai/Neo-Flash-Base
- Modelo hermano Neo-Lite-Base: https://huggingface.co/arcee-ai/Neo-Lite-Base
- Pesos prepacked EP4: https://huggingface.co/arcee-ai/Neo-Flash-Base/tree/main/prepacked/ep4
- Gráfica de Uncheatable Eval: https://huggingface.co/arcee-ai/Neo-Flash-Base/resolve/main/assets/uncheatable-eval.png
- Licencia (LICENSE): https://huggingface.co/arcee-ai/Neo-Flash-Base/blob/main/LICENSE
