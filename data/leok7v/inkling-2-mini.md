# leok7v/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines Lab, distribuido en esta ficha como un re-host en cuantización UD-Q4_K_M de Unsloth bajo licencia Apache 2.0. El modelo emplea una arquitectura poco habitual denominada `inkling2_loop`, con 24 bloques de dimensión oculta 2304 en los que los bloques 6 a 17 se ejecutan tres veces, de modo que cada token atraviesa 48 evaluaciones de bloque. Cada bloque enruta el token a 8 de 128 expertos, y el vocabulario alcanza los 200.058 tokens.

La relevancia de esta ficha concreta es práctica: leok7v reempaqueta el modelo en un único archivo `.ggxf` (17,7 GB) que integra el modelo de texto cuantizado, la cabeza de borrador (draft head) para decodificación especulativa y el codificador de visión, con alineación a 16 KB pensada para Apple Silicon y una tarjeta de muestreo embebida. El objetivo declarado es disponer de una instantánea estable que sobreviva a cambios o retiradas del repositorio original, orientada a la aplicación ChatOKF (chat en Swift sobre Metal para macOS e iOS).

El contexto entrenado es de 1.048.576 tokens, con atención híbrida: 20 de los 24 bloques usan ventana deslizante de 1024 tokens y 4 atienden el contexto completo. El modelo incluye modo de razonamiento configurable mediante `reasoning_effort` (de `none` a `max`) y capacidad de visión gracias al codificador incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con bucle (`inkling2_loop`), 24 bloques de hidden 2304; bloques 6-17 ejecutados 3 veces (48 evaluaciones por token) |
| Parametros totales | no disponible |
| Parametros activos | 8 de 128 expertos por bloque (no se indica el total de parametros activos) |
| Longitud de contexto | 1.048.576 tokens entrenados; atencion hibrida: 20 bloques con ventana deslizante de 1024 tokens y 4 con contexto completo |
| Tipos de cuantizacion | UD-Q4_K_M (texto); en el archivo: 518 tensores F32, 150 Q8_0, 40 NVFP4, 32 BF16, 4 Q5_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF modificado (`.ggxf`), archivo unico de 17.651.384.320 bytes con 1224 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con una innovación estructural: un bucle que repite los bloques 6 a 17 tres veces, lo que multiplica la profundidad efectiva sin aumentar el número de bloques almacenados. La atención usa 24 cabezas de consulta sobre 8 cabezas clave-valor de dimensión 128, con un esquema híbrido de ventana deslizante (1024 tokens en 20 bloques) y atención completa (4 bloques), lo que reduce el coste de atención a contextos largos manteniendo acceso global. El enrutamiento envía cada token a 8 de 128 expertos por bloque.

El archivo re-hosted añade tres componentes sobre el modelo de texto: la cabeza de borrador `dflash.` (58 tensores, proyecciones cuantizadas a Q8_0 a partir del `mtp.safetensors` del fabricante) para decodificación especulativa, el codificador de visión `mmproj-BF16.gguf` (422 tensores, sin modificar) y metadatos propios (`general.alignment = 16384`, `general.generation_config_json` y `tokenizer.ggml.eos_token_ids = [200006]`). Los 744 tensores del modelo de texto son byte a byte idénticos a los de Unsloth (revisión `8078d149286eec7193795413b9e0643da6d11fa1`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat propia.
- Modo de razonamiento (thinking) configurable mediante `reasoning_effort` de `none` a `max`; el fabricante advierte de que el mínimo no desactiva por completo el razonamiento.
- Decodificación especulativa mediante la cabeza de borrador incluida en el archivo, que acelera la generación.
- Capacidad de visión a través del codificador `mmproj` incluido (422 tensores BF16).
- Atención de contexto largo de hasta 1.048.576 tokens, con ventana deslizante en la mayoría de bloques.
- Enrutamiento MoE con 8 expertos activos de 128 por bloque.
- Idioma: inglés como único idioma declarado.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Chat en dispositivos Apple: la aplicación ChatOKF ejecuta el archivo directamente sobre Metal en macOS e iOS, con el modelo en un solo fichero y la tarjeta de muestreo embebida, lo que simplifica el despliegue en cliente.
- Asistente con razonamiento ajustable: el parámetro `reasoning_effort` permite reducir el coste de cómputo en consultas simples (`none`) y activar razonamiento profundo (`max`) en tareas complejas, mostrando el pensamiento separado de la respuesta.
- Procesamiento de documentos largos: el contexto de 1 millón de tokens permite resumir o consultar manuales extensos, contratos o bases de código completas sin trocear en exceso.
- Análisis de imágenes con texto: el codificador de visión integrado permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en la misma conversación.
- Generación asistida en local con decodificación especulativa: la cabeza de borrador reduce la latencia de decodificación en hardware Apple Silicon, relevante para aplicaciones interactivas sin GPU dedicada.
- Evaluación de modelos MoE con bucle: el modelo sirve como caso de estudio para investigar el efecto del bucle de bloques y el enrutamiento disperso en calidad y throughput.
- Prototipado de inferencia en llama.cpp: aunque el `.ggxf` no carga en llama.cpp, los archivos upstream de Unsloth sí, permitiendo usar el modelo con su ecosistema de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia en un MacBook Pro M5 Max con 48 GB, con prefill de 512 tokens y decode de 128, en tokens por segundo (media de tres ejecuciones):

| Profundidad (tokens) | ChatOKF prefill | ChatOKF decode | llama.cpp prefill | llama.cpp decode |
|---|---|---|---|---|
| 0 | 1561 | 47.2 | 864 a 1088 | 47 |
| 4096 | 1357 | 45.3 | 763 | 34.7 |
| 32768 | 875 | 37.7 | 337 | 16.0 |

ChatOKF mantiene mejor el rendimiento a medida que crece la profundidad de contexto, con 875 tok/s de prefill y 37.7 tok/s de decode a 32K frente a 337 y 16.0 de llama.cpp.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 17,7 GB, por lo que la inferencia requiere al menos ~18 GB de memoria unificada o VRAM para cargar los pesos, más espacio para la caché KV.
- GPU recomendadas: no se documentan; las mediciones disponibles son en Apple Silicon (MacBook Pro M5 Max, 48 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo RTX 4090) si se usa un runtime compatible con el formato; no hay datos de rendimiento en esas GPU.
- Opciones de despliegue: ChatOKF (Swift/Metal, macOS e iOS) para el archivo `.ggxf`; llama.cpp, Ollama o vLLM para los archivos GGUF upstream de Unsloth (el `.ggxf` no carga en llama.cpp por los tensores extra).
- Latencia y throughput: ver tabla de benchmarks; en el M5 Max, decode de 47 tok/s a profundidad 0 y 37.7 tok/s a 32K con ChatOKF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros totales de Inkling 2 Mini en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. La información disponible solo permite señalar que el modelo compite en la categoría de MoE cuantizados para ejecución local, donde los candidatos habituales serían otros MoE GGUF de tamaño similar; no obstante, no se han encontrado datos concretos de esos modelos en la búsqueda.

| Aspecto | Inkling 2 Mini | Alternativas |
|---|---|---|
| Parámetros totales | no disponible | no disponible |
| Contexto | 1.048.576 tokens | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Rendimiento | sin benchmarks de calidad | no disponible |

## Limitaciones y advertencias

- El archivo `.ggxf` no carga en llama.cpp debido a los 58 tensores de la cabeza de borrador y los 422 del codificador de visión; para llama.cpp hay que usar los archivos upstream de Unsloth.
- Este repositorio no es la fuente autoritativa: es un re-host de terceros; para la model card completa, evaluaciones y política de uso hay que acudir a los repositorios originales.
- Idioma limitado a inglés; no se garantiza calidad en castellano u otros idiomas.
- El modo de razonamiento no se desactiva por completo con `reasoning_effort = none` según el fabricante, lo que puede añadir latencia y tokens no deseados.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fiabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a Thinking Machines Lab y la cuantización a Unsloth; conviene verificar la política de uso del fabricante.
- El alineamiento a 16 KB y los metadatos extra son específicos de este archivo y pueden no ser compatibles con herramientas estándar.
- No hay datos sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/leok7v/Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización upstream de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Aplicación ChatOKF: https://github.com/leok7v/ChatOKF
