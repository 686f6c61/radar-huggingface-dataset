# BuildWithAdrian/Mynah-4B-GGUF

## Resumen

Mynah-4B es un modelo de lenguaje especializado en la redacción de publicaciones para X (antes Twitter): posts originales, respuestas y quote posts. Lo desarrolla BuildWithAdrian y se distribuye bajo licencia Apache 2.0. Su planteamiento no es competir en capacidades generales, sino resolver un problema muy concreto: generar texto que suene humano y que se ciña estrictamente a los hechos que el usuario proporciona, evitando inventar nombres, enlaces, cifras o menciones.

Esta ficha cubre la variante GGUF del modelo, publicada para su uso con llama.cpp, Ollama y LM Studio en hardware de consumo. El modelo base cuenta con 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y está construido sobre Qwen3.5-4B, del que hereda la arquitectura y la licencia. La cuantización permite ejecutarlo en CPU, con un mínimo de 8 GB de RAM para el archivo Q4_K_M.

La relevancia de esta versión GGUF es práctica: el autor incluye cuantizaciones con importance matrix calculada sobre 400 prompts de entrenamiento del propio modelo, una plantilla de chat embebida y configuraciones de muestreo recomendadas. El modelo está pensado exclusivamente para inglés y para la generación de texto social, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; incluye capa de predicción multi-token que llama.cpp no utiliza) |
| Parametros totales | 4.326.350.848 (4,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens recomendados; el autor documenta servir hasta 32.768 tokens con `-c 32768 -np 4` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (Q4_K_M, Q5_K_M y Q6_K con importance matrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en bf16 disponible por separado) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4,3 mil millones de parámetros derivado de Qwen3.5-4B. La model card menciona que la arquitectura Qwen3.5 incorpora una capa de predicción multi-token (tensores `blk.32`) que llama.cpp no utiliza al cargar el modelo, lo que produce avisos inofensivos durante la carga. El modelo se ha afinado específicamente para la tarea de redacción de posts de X, con etiquetas think desactivadas tanto en entrenamiento como en la plantilla de chat embebida.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor sí documenta un proceso de evaluación orientado a dos métricas: la calidad de los posts según un juez (porcentajes en torno al 54-63 % según el formato) y la tasa de hechos inventados (1,2-2,8 % según cuantización). Las cuantizaciones Q4_K_M, Q5_K_M y Q6_K se generaron con una importance matrix calculada sobre 400 prompts de entrenamiento del modelo, publicada como `Mynah-4B-imatrix.gguf`.

## Capacidades

- Generación de posts originales para X a partir de una descripción con hechos proporcionados por el usuario.
- Redacción de respuestas (replies) y quote posts cuando el usuario muestra la publicación original.
- Imitación de voz y estilo: admite entre 5 y 10 posts de ejemplo de una persona para replicar su tono.
- Restricción factual: el prompt de sistema instruye al modelo a no introducir nombres, @handles, enlaces ni cifras que no estén en la entrada del usuario.
- Salida directa: genera únicamente el texto del post, sin preámbulos ni explicaciones.
- Plantilla de chat embebida en todos los archivos GGUF, con thinking desactivado.
- Compatibilidad con la API de OpenAI a través de llama-server, Ollama (`/v1`) y LM Studio.
- Toolkit auxiliar en Python (sin dependencias) con API HTTP y servidor MCP para verificar borradores y solicitar una nueva generación si detecta hechos inventados.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, audio ni tool calling más allá del toolkit externo.

## Casos de uso

- Gestión de cuentas corporativas en X: el modelo redacta posts de anuncio, respuestas a menciones y quote posts manteniendo el tono de marca, con la garantía de que no añadirá cifras o enlaces no facilitados por el equipo.
- Asistentes de redacción integrados en herramientas internas: mediante la API compatible con OpenAI de llama-server, un equipo de marketing puede conectar el modelo a un panel propio y generar borradores a partir de notas de producto.
- Réplica de la voz de un fundador o portavoz: introduciendo de 5 a 10 publicaciones previas como ejemplos, el modelo produce borradores con el estilo de esa persona, útil para delegar la redacción sin perder identidad.
- Moderación y respuesta a comunidad: el modelo puede generar respuestas contextuales a publicaciones mostradas por el usuario, con la restricción de no inventar datos, lo que reduce el riesgo reputacional en respuestas públicas.
- Despliegue local en portátiles y equipos sin GPU: con el archivo Q4_K_M (2,8 GB en disco, 3,7 GB en uso) funciona en CPU con 8 GB de RAM, adecuado para periodistas, creadores o pequeñas empresas que no quieren enviar datos a la nube.
- Automatización con verificación: el toolkit `mynah_toolkit` permite generar un borrador, comprobar si contiene hechos no aportados y pedir una nueva generación, integrándose en un flujo de publicación semiautomático con revisión humana.
- Investigación sobre detección de texto generado: el autor documenta que las configuraciones de muestreo recomendadas producen textos menos detectables por clasificadores que los ajustes por defecto de llama.cpp, lo que lo convierte en un caso de estudio para evaluar detectores.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones propias del autor sobre 500 peticiones, con un juez y una métrica de hechos inventados. Se comparan el modelo completo en bf16 y las cuantizaciones:

| Archivo | Tamano en disco | Uso en memoria | Posts: juez | Posts: inventados | Replies: juez | Replies: inventados | Quotes: juez |
|---|---|---|---|---|---|---|---|
| Modelo completo (bf16) | 9,3 GB | no disponible | 54,9 % | 1,4 % | 54,1 % | 1,8 % | 63,3 % |
| Q8_0 | 4,6 GB | 5,6 GB | 54,1 % | 1,8 % | 51,1 % | 1,8 % | 61,8 % |
| Q6_K | 3,6 GB | 4,4 GB | 56,0 % | 1,6 % | 53,7 % | 2,8 % | no disponible |
| Q5_K_M | 3,2 GB | 4,1 GB | 55,9 % | 1,2 % | 53,9 % | 1,6 % | no disponible |
| Q4_K_M | 2,8 GB | 3,7 GB | 57,7 % | 2,2 % | 56,7 % | 2,6 % | 57,8 % |

El autor indica que todas las cuantizaciones quedan dentro del ruido de test del modelo completo (±4,4 puntos sobre 500 peticiones). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: 3,7 GB con Q4_K_M, 4,1 GB con Q5_K_M, 4,4 GB con Q6_K y 5,6 GB con Q8_0, medidos por llama-server con una petición y 8.192 tokens de contexto.
- Servir 4 peticiones simultáneas con `-c 32768` añade 1,1 GB adicionales.
- GPU recomendadas: no se especifican modelos concretos; el autor probó con Metal (Apple Silicon) y CUDA. Cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar las cuantizaciones mayores.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060, RTX 4060, etc.) para Q8_0, y en equipos con 8 GB de RAM para Q4_K_M en CPU.
- Opciones de despliegue: llama.cpp (versión b12774 o superior, por el soporte reciente de Qwen3.5), Ollama (0.40.22 probado), LM Studio (motor llama.cpp 2.86.1 probado) y cualquier cliente compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor solo indica que una CPU es suficiente para ejecutar el modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo base Qwen3.5-4B comparte arquitectura, tamaño y licencia Apache 2.0, pero está orientado a propósito general y no a la redacción de posts de X. No se han identificado en la información disponible otros modelos especializados en generación de contenido para redes sociales con los que comparar parámetros, contexto o rendimiento de forma rigurosa.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Está especializado en un dominio muy estrecho (posts de X) y no es adecuado como asistente general, para código, matemáticas o razonamiento complejo.
- Aunque la tasa de hechos inventados es baja (1,2-2,8 %), no es cero: entre 1 y 3 borradores de cada 100 contienen un dato no aportado por el usuario, por lo que se recomienda usar el toolkit de verificación en producción.
- Los porcentajes del juez (en torno al 51-63 %) indican que una fracción significativa de los posts no supera el criterio de calidad del evaluador; se trata de una métrica interna del autor, no de un benchmark estándar.
- Las configuraciones de muestreo importan: los valores por defecto de llama.cpp (temperatura 0,8, top-k 40, min-p 0,05) producen textos más planos y más detectables por clasificadores de IA que los recomendados (temperatura 1,0, top-p 0,95, top-k 0, min-p 0).
- Requiere llama.cpp b12774 o superior por el soporte de Qwen3.5; versiones anteriores pueden fallar al cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el uso para cuentas falsas o para inundar respuestas; conviene revisar la model card del modelo base para los términos completos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa por parte de la comunidad.
- No se documentan sesgos específicos más allá de los inherentes al corpus de entrenamiento, que no se detalla.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/BuildWithAdrian/Mynah-4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/BuildWithAdrian/Mynah-4B
- Documentación de uso (USAGE.md): https://huggingface.co/BuildWithAdrian/Mynah-4B/blob/main/docs/USAGE.md
- Toolkit de verificación: https://huggingface.co/BuildWithAdrian/Mynah-4B/tree/main/toolkit
