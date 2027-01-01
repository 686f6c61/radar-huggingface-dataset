# MouseWurX/Franken-Dory2-4B-GGUF

## Resumen
Franken-Dory2-4B-GGUF es una reconstrucción en formato GGUF del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, obtenida uniendo fragmentos de cuantizaciones ya publicadas por terceros (más del 99 % de los bytes provienen de los archivos de Xylolabs) mediante el procedimiento de "joined" descrito en el paper Franken-Quanta. No es un cuantizado propio del autor, sino un ensamblaje mixto-precision pensado para demostrar que se puede reducir el coste de distribución de un modelo cuantizado reutilizando piezas existentes.

El modelo base es un transformer denso y "looped" (repite sus capas intermedias entre una y cuatro veces por token según configuración) de 4.116.202.816 parámetros, orientado a razonamiento y conversación en inglés. El repositorio ofrece dos variantes (2,1 GB con etiqueta IQ3_M y 2,4 GB con etiqueta IQ4_XS) que emulan el comportamiento del modelo BF16 completo con una coincidencia de siguiente token del 91,4 % y 94,2 % respectivamente.

Su relevancia práctica radica en que permite ejecutar un modelo de 4B en hardware de consumo, aunque con dos advertencias importantes: requiere un build específico de llama.cpp (Lamplight, release 56 o superior) porque el soporte para Dory2.0 todavía no está en llama.cpp estándar, y el propio autor indica que existe una alternativa superior de su mismo catálogo (Wicked Dory2.0 4B) con un 5-15 % menos de error.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped): las capas centrales se ejecutan de 1 a 4 veces por token |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en el ejemplo de ejecución se usa `-c 16384`) |
| Tipos de cuantización | Mixta por partes; etiquetas nominales IQ3_M (2,1 GB) e IQ4_XS (2,4 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license_name: openmdw-1.1, clasificada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base, NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, es un transformer denso de 4.116.202.816 parámetros con una innovación estructural clave: es un "looped model", es decir, sus capas intermedias se aplican varias veces sobre el mismo estado oculto antes de avanzar a las capas siguientes. En la ejecución de referencia se configura `dory2.num_loops=2` (valor recomendado por NVIDIA); si no se especifica, el modelo usa 4 bucles. Esta configuración es un parámetro crítico de inferencia y afecta directamente a la latencia: cada bucle adicional supone un pase más por las capas centrales.

Este repositorio no entrena nada: parte de los pesos ya publicados del BF16 oficial y los reconstruye seleccionando fragmentos de archivos GGUF de distintos "makers" (predominantemente Xylolabs), eligiendo un tamaño de precisión para cada parte del modelo. La selección del plan de tamaños se hizo con una prueba por partes cuyo coste fue de 23,62 USD de GPU alquilada; el autor especifica que un plan calculado solo con datos públicos gratuitos no supera a los archivos de Xylolabs (empata a 2,4 GB y pierde un 3 % a 2,1 GB). No se dispone de información sobre datos de entrenamiento (tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades
- Generación de texto en inglés con foco en razonamiento (etiquetado `reasoning` en el Hub).
- Conversación multiturno (pipeline `conversational`, soporte de plantilla Jinja vía `--jinja`).
- Generación de código: el autor reporta mejoras de error frente al archivo de Xylolabs equivalente en el conjunto de texto de código (-15 % en 2,1 GB, -17 % en 2,4 GB).
- Matemáticas y ciencia: -4 %/-10 % en matemáticas y +2 %/-7 % en ciencia (2,1 GB / 2,4 GB).
- Tool calling: etiqueta y evaluación específica en el conjunto "tool calls" (-2 % / -3 %).
- Solo texto: no hay visión ni audio (insignia "Text Only" en la model card).
- No dispone de modo de pensamiento explícito documentado ni se han verificado capacidades multilingües más allá del inglés.

## Casos de uso
- Asistente conversacional local en escritorio: con 2,4 GB de pesos, el modelo cabe en GPU de consumo y puede servirse con llama-server y plantilla Jinja para un chatbot de un solo usuario con sesiones de hasta 16K tokens de contexto (valor usado en el ejemplo oficial).
- Generación de código asistida en ide: el autor documenta mejoras de fidelidad frente al cuantizado de referencia precisamente en texto de código, lo que lo hace adecuado como autocompletado local en entornos sin acceso a modelos en la nube.
- Evaluación de razonamiento en entornos con recursos limitados: el modo "looped" (1-4 bucles) permite ajustar el compromiso entre calidad y coste computacional en una misma carga de pesos.
- Prototipado de agentes con tool calling: el modelo muestra errores bajos en la categoría de llamadas a herramientas (-2/-3 %) y soporta plantillas de chat mediante Jinja para inserción de esquemas de funciones.
- Escenarios de privacidad y air-gapped: al ser GGUF ejecutable en CPU/GPU local, es aplicable a procesamiento de texto confidencial que no puede salir de la infraestructura.
- Experimentación en investigación sobre cuantización mixta ("Franken-Quanta"): el repositorio incluye el programa de unión y los planes en la ruta `/make`, lo que permite reproducir el procedimiento con otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad respecto al modelo BF16 completo ("same next word" y error relativo frente al cuantizado de Xylolabs del mismo tamaño):

| Métrica | 2.1 GB (IQ3_M) | 2.4 GB (IQ4_XS) |
|---|---|---|
| Coincidencia de siguiente token con el modelo completo | 91,4 % | 94,2 % |
| Archivo de Xylolabs del mismo tamaño | 90,7 % | 94,2 % |
| Error relativo, Wikipedia | -14 % | -1 % |
| Error relativo, código | -15 % | -17 % |
| Error relativo, medicina | -8 % | -14 % |
| Error relativo, ciencia | +2 % | -7 % |
| Error relativo, matemáticas | -4 % | -10 % |
| Error relativo, tool calls | -2 % | -3 % |
| Error relativo, media | -7 % | -9 % |

Nota del autor: la muestra evaluada es corta (unos 5.200 palabras por archivo), por lo que diferencias de pocos puntos porcentuales pueden ser ruido estadístico; además, comparado con el propio Wicked Dory2.0 4B del autor, estos archivos tienen un 5 % (2,1 GB) y un 15 % (2,4 GB) más de error.

## Requisitos de hardware
- VRAM estimada: los archivos pesan 2,1 GB y 2,4 GB, por lo que la inferencia completa requiere aproximadamente 3-4 GB de VRAM con la ventana en 16K tokens; no se publican mediciones exactas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU de consumo con 6-8 GB o más (RTX 3060, 4060, 4070, 4090) debería ejecutarlo con `-ngl 99`.
- Cabe en GPU de consumo: sí, en ambas variantes (2,1 GB y 2,4 GB de pesos), con margen amplio en tarjetas de 8 GB.
- Despliegue: llama-server del build Lamplight (release 56 o superior), ya que llama.cpp estándar no abre Dory2.0; el comando del autor es `llama-server -m <archivo.gguf> --jinja -ngl 99 -c 16384 --override-kv dory2.num_loops=int:2 --temp 1.0 --top-p 0.95 --top-k 0 --min-p 0`. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Franken-Dory2-4B-GGUF (2,4 GB) | 4.116.202.816 | No disponible | OpenMDW-1.1 | GGUF | 94,2 % de coincidencia con BF16; +15 % de error frente a Wicked |
| Wicked-Dory2.0-4B-GGUF (mismo autor) | ~4,1B | No disponible | OpenMDW-1.1 | GGUF | Mejor fidelidad del mismo autor (5-15 % menos de error) |
| Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | ~4,1B | No disponible | OpenMDW-1.1 (presumible, no confirmado) | GGUF | Fuente de >99 % de los bytes de este repo; referencia de comparación del autor |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4.116.202.816 | No disponible | OpenMDW-1.1 | BF16 | Modelo base oficial no cuantizado |

## Limitaciones y advertencias
- No es una publicación oficial de NVIDIA ni de Xylolabs; ninguna de las partes implicadas lo respalda.
- Requiere Lamplight (build de llama.cpp) desde la release 56; llama.cpp estándar no carga el modelo, lo que introduce dependencia de un proyecto mantenido por una sola persona.
- La precisión del parámetro `dory2.num_loops` cambia el comportamiento y la latencia (2 bucles recomendado por NVIDIA, 4 por defecto si se omite la opción).
- Fidelidad inferior a la alternativa Wicked Dory2.0 4B del mismo autor, según sus propias mediciones.
- Las métricas de fidelidad se basan en una muestra pequeña (~5.200 palabras), con variaciones de pocos puntos atribuibles al azar.
- Solo inglés; no hay información sobre rendimiento en otros idiomas.
- Riesgo de alucinación no cuantificado en la documentación; el modelo está orientado a razonamiento en modelos de 4B, donde suelen aparecer errores factuales.
- Licencia OpenMDW-1.1 (clasificada como "other" en el Hub): hay que revisar los términos del enlace de licencia antes de uso comercial.
- En el conjunto de ciencia la variante de 2,1 GB obtiene un error del +2 % respecto a su referencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Franken-Dory2-4B-GGUF
- Licencia: https://huggingface.co/MouseWurX/Franken-Dory2-4B-GGUF/blob/main/LICENSE
- Programa de unión y planes: https://huggingface.co/MouseWurX/Franken-Dory2-4B-GGUF/tree/main/make
- Paper Franken-Quanta: https://huggingface.co/spaces/MouseWurX/Franken-paper
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Archivos de Xylolabs (fuente de >99 % de los bytes): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Alternativa del mismo autor: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF
- Build de llama.cpp con soporte para Dory2.0: https://github.com/MouseWurX/lamplight/releases
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
