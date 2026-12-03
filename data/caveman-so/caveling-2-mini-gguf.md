# caveman-so/caveling-2-mini-GGUF

## Resumen
Caveling-2-Mini GGUF es la versión cuantizada en formato GGUF del modelo Caveling-2-Mini, un ajuste fino de Inkling-2-Mini desarrollado por Thinking Machines. El modelo base es un transformer de tipo Mezcla de Expertos (MoE) con 26.070.390.272 parámetros totales y aproximadamente 3.400 millones de parámetros activos por token, con una ventana de contexto de 1 millón de tokens y capacidades multimodales de texto e imagen. Caveling-2-Mini se presenta como un reemplazo directo del modelo original orientado a cargas de trabajo de razonamiento, generación de código y uso de herramientas.

La innovación principal del ajuste consiste en reducir el "sobrepensamiento" repetitivo (overthinking) mediante un ajuste ligero que afecta únicamente a las capas de atención, dejando intacto el resto del modelo base. El objetivo declarado es obtener respuestas completas más rápido y con menor coste en tokens sin sacrificar precisión. Esta versión GGUF, publicada por el usuario caveman-so, facilita la ejecución del modelo en llama.cpp y entornos de inferencia local compatibles con GGUF.

La relevancia actual del modelo radica en su combinación de contexto extremadamente largo (1M tokens), arquitectura MoE eficiente en cómputo (3,4B activos sobre 26B totales) y licencia Apache 2.0, lo que lo hace atractivo para despliegues comerciales y para entornos con recursos limitados que no pueden asumir el coste de un modelo denso de tamaño equivalente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mezcla de Expertos (MoE) |
| Parámetros totales | 26.070.390.272 |
| Parámetros activos | ~3.400 millones (3,4B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | GGUF Q4_K_M (etiqueta declarada); el modelo base dispone de NVFP4/MXFP8 en SafeTensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); SafeTensors en el repositorio base |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer con Mezcla de Expertos (MoE), con 26.070.390.272 parámetros totales y aproximadamente 3,4B activos por token, lo que reduce el coste computacional de inferencia en comparación con un modelo denso del mismo tamaño. El modelo base Inkling-2-Mini, de Thinking Machines, incorpora capacidades multimodales (texto e imagen) y una ventana de contexto de 1 millón de tokens.

El ajuste fino de Caveling-2-Mini se realizó modificando únicamente las capas de atención, dejando el resto de los pesos del modelo base sin cambios. Según la model card, el objetivo es recortar el razonamiento repetitivo para acelerar la generación de respuestas finales y reducir el consumo de tokens sin pérdida de precisión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio base ofrece pesos nativos en NVFP4/MXFP8 en SafeTensors, mientras que esta versión se distribuye en GGUF Q4_K_M para su uso con llama.cpp.

## Capacidades
- Generación de texto y razonamiento de múltiples pasos, con un modo de razonamiento optimizado para evitar la verbosidad excesiva.
- Generación y comprensión de código, orientada a cargas de trabajo de programación.
- Capacidades matemáticas y de resolución de problemas estructurados.
- Procesamiento multimodal de texto e imagen (pipeline image-text-to-text).
- Soporte de tool calling / function calling para integración con herramientas externas.
- Capacidades de agente y razonamiento multi-paso.
- Ventana de contexto de hasta 1 millón de tokens para documentos y conversaciones extensas.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncamientos agresivos.
- Generación de código en producción: su soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar y generar pruebas, con un coste de inferencia contenido al activar solo 3,4B parámetros por token.
- Análisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada, extrayendo resúmenes y respuestas sin necesidad de fragmentación.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y contexto largo permite construir agentes que planifican, ejecutan herramientas y revisan resultados en cadenas de pasos largas.
- Asistencia técnica con imágenes: al aceptar entradas de imagen y texto, puede emplearse para diagnosticar capturas de pantalla, diagramas o errores visuales en soporte técnico.
- Despliegue local en estaciones de trabajo: la versión GGUF Q4_K_M permite ejecutar el modelo con llama.cpp en hardware de gama alta de consumo, útil para prototipado y entornos con requisitos de privacidad.
- Razonamiento eficiente en producción: el ajuste orientado a reducir el sobrepensamiento disminuye la latencia y el coste por respuesta en cargas de razonamiento y código, manteniendo la precisión declarada por el autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 26.070.390.272 parámetros en Q4_K_M, el peso de los pesos ronda los 14-16 GB, a lo que hay que sumar la caché KV para contextos largos, que puede crecer significativamente con ventanas de hasta 1M tokens.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU con 24 GB de VRAM (RTX 4090, A10G, L4) o superior (A100, H100) sería adecuada para contextos moderados.
- Cabe en GPU de consumo: probablemente en GPUs con 24 GB o más en cuantización Q4_K_M para contextos cortos; los contextos muy largos requerirán mayor VRAM o técnicas de offloading.
- Opciones de despliegue: llama.cpp (formato GGUF), y entornos compatibles con GGUF como Ollama o servidores basados en llama.cpp; el modelo base puede desplegarse con vLLM o TGI usando SafeTensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Caveling-2-Mini GGUF | 26,07B / ~3,4B | 1M | Apache 2.0 | GGUF | Ajuste de eficiencia sobre Inkling-2-Mini; multimodal; solo inglés |
| Inkling-2-Mini (base) | 26B / 3,4B | 1M | no disponible en la información | SafeTensors (NVFP4/MXFP8) | Modelo original de Thinking Machines; multimodal; razonamiento más verboso |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

## Limitaciones y advertencias
- Idioma: la model card declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta, especialmente en contextos muy largos donde la recuperación de detalles es más frágil.
- Sesgos: no se documentan en la información disponible los sesgos conocidos del modelo base ni del ajuste.
- Contexto largo: aunque soporta 1M tokens, el rendimiento efectivo en ventanas extremas puede degradarse y el coste de memoria de la caché KV es elevado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Inkling-2-Mini, cuya licencia no se detalla en la información proporcionada.
- Cuantización: la versión Q4_K_M introduce pérdida de precisión respecto a los pesos originales en NVFP4/MXFP8; para tareas sensibles conviene evaluar la versión SafeTensors.
- Producción: no hay benchmarks publicados que respalden las afirmaciones de eficiencia del ajuste; se recomienda validación propia antes de desplegar.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Repositorio del modelo base ajustado: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo original Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
