# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-B

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-B es un modelo multimodal (image-text-to-text) obtenido mediante ajuste supervisado (SFT) sobre Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 dentro del proyecto HexaShell, orientado a robótica. Su función concreta es predecir valores numéricos y su terminador `<NUM>` a partir de un prefijo de código, sin ver el resto de la plantilla: es decir, un rol especializado dentro de un protocolo de generación mayor, no un asistente conversacional general.

El entrenamiento parte de 1.717 pares de tarea y semilla exitosos de la colección original LIBERO, de los que este rol consume 11.268 ejemplos en 353 actualizaciones de optimizador (una época, batch global de 32 con último batch parcial). El codificador visual y el merger se mantuvieron congelados durante el ajuste. El repositorio contiene el modelo final en BF16 junto con el procesador, y exige usar la misma revisión para ambos, además de las instrucciones de rol y el protocolo de generación específicos de HexaShell.

Su relevancia es acotada pero clara: demuestra un patrón de especialización por rol sobre un VLM base de ~4,5B parámetros, con licencia Apache-2.0, que puede integrarse en pipelines de robótica simulada. No obstante, el modelo tiene 0 descargas y 1 like en el momento de la consulta, y no publica resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; codificador visual + merger congelados durante el ajuste |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers), BF16 |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Pipeline | image-text-to-text |
| Tipo de ajuste | Supervised fine-tuning (SFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal con codificador visual y módulo merger que proyecta representaciones de imagen al espacio del modelo de lenguaje. Durante el SFT, tanto el codificador visual como el merger permanecieron congelados, de modo que el ajuste afecta únicamente a los parámetros del componente de lenguaje y a las proyecciones entrenables. No se especifica en la información disponible si se emplearon técnicas como RLHF, DPO o decodificación especulativa.

El corpus de entrenamiento procede de LIBERO: 1.717 pares de tarea y semilla exitosos, de los que este rol ("Point B") utiliza 11.268 ejemplos repartidos en 353 actualizaciones de optimizador, con batch global de 32 y un último batch parcial, durante una época. El corpus incluye 66 episodios con índices de estado inicial 25 o 26, un detalle que el autor señala explícitamente para interpretar comparativas. La tarea aprendida es estrecha: dado un prefijo de código, predecir cada valor numérico y su terminador `<NUM>`, sin acceso al resto de la plantilla.

## Capacidades

- Predicción de valores numéricos y terminador `<NUM>` a partir de un prefijo de código, dentro del protocolo de generación de HexaShell.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text) heredado del modelo base.
- Generación de texto y código en el contexto de plantillas de acciones robóticas.
- Rol especializado dentro de un flujo multi-rol: no está pensado para operar de forma autónoma sin las instrucciones de rol y el protocolo de generación correspondientes.
- Capacidades conversacionales y de razonamiento general: no verificadas en la información disponible; el ajuste se orienta a una tarea concreta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades de agente multi-paso: no disponibles como capacidad declarada del modelo.

## Casos de uso

- Generación de acciones robóticas en simulación: el modelo completa los valores numéricos de una plantilla de acción a partir del prefijo de código, lo que permite construir comandos de control en entornos LIBERO antes de validarlos en simulador.
- Integración en un pipeline multi-rol HexaShell: al ser el rol "Point B", se usa junto con los demás roles e instrucciones del proyecto para completar plantillas de código de forma secuencial, aprovechando que solo necesita el prefijo.
- Evaluación de políticas de manipulación en LIBERO: los 1.717 pares de tarea y semilla del corpus permiten reproducir experimentos sobre las mismas tareas y comparar el comportamiento del rol frente a otras variantes.
- Análisis de sensibilidad a estados iniciales: el autor documenta 66 episodios con índices de estado 25 o 26, útiles para estudiar cómo afecta la condición inicial a las acciones generadas.
- Prototipado de agentes visuales con modelo pequeño: con ~4,5B parámetros y licencia Apache-2.0, sirve como base para experimentos académicos de visión-lenguaje-acción en hardware modesto.
- Generación asistida de código de control con anclaje visual: al aceptar imagen y texto, puede condicionar la predicción de parámetros numéricos a una observación visual del entorno simulado.
- Validación previa a hardware: el propio autor recomienda validar las acciones generadas en simulación antes de cualquier uso en robot físico, lo que convierte al modelo en una pieza de un bucle de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y del codificador visual; en la práctica, se recomienda al menos 16 GB para inferencia cómoda.
- Cuantización a 8 bits: ~4,5-5 GB de pesos; a 4 bits: ~2,3-2,5 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB (por ejemplo RTX 4070 o RTX 3060 12 GB), siempre que se genere la cuantización por cuenta propia.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con el formato safetensors, vLLM o TGI; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Nota: el repositorio ocupa 9,1 GB, lo que incluye pesos BF16 y procesador; prever ese espacio en disco además de la VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-B | ~4,54B | no disponible | SFT de rol para robótica (LIBERO) sobre Qwen3.5-4B | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | ~4,5B (según metadatos del derivado) | no disponible | VLM generalista image-text-to-text | Apache-2.0 | Hugging Face, modelo oficial |
| Otras variantes HexaShell del mismo autor | no disponible | no disponible | Roles especializados del mismo protocolo | Apache-2.0 (presumible por el repo) | no disponible en la información |

El modelo base Qwen3.5-4B es la alternativa natural para tareas generales de visión-lenguaje; HexaShell-Point-B solo es preferible si se sigue el protocolo de generación y las instrucciones de rol del proyecto. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ambos.

## Limitaciones y advertencias

- El modelo está especializado en una tarea muy estrecha (predecir valores numéricos y `<NUM>` desde un prefijo de código); usarlo fuera de ese protocolo probablemente degrade la calidad de forma significativa.
- Requiere las instrucciones de rol y el protocolo de generación de HexaShell, además de la misma revisión del modelo y del procesador; ignorar esta condición invalida los resultados.
- Riesgo de alucinación en valores numéricos: al predecir números sin ver el resto de la plantilla, los errores pueden propagarse a acciones robóticas; el autor recomienda validar en simulación antes de usar hardware.
- Sesgo de corpus: el entrenamiento se limita a 1.717 pares de LIBERO y 66 episodios con índices de estado inicial 25 o 26, lo que puede sesgar el comportamiento hacia esas condiciones; cualquier comparativa debe interpretarse en ese contexto.
- Idiomas no declarados: no hay información sobre capacidades multilingües.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con prefijos largos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del modelo base.
- Madurez muy baja: 0 descargas y 1 like; sin benchmarks publicados ni validación externa conocida.
- No se publican cuantizaciones oficiales; cualquier versión GGUF o de 4/8 bits debe generarse y validarse por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
