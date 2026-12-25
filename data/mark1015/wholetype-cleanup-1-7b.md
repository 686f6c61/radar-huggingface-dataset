# Mark1015/wholetype-cleanup-1.7b

## Resumen

WholeType cleanup model v5 (1.7B, MLX 6-bit) es un modelo de ajuste fino de Qwen/Qwen3-1.7B desarrollado por el usuario Mark1015 para la aplicación de dictado WholeType en macOS. Su tarea es muy acotada: limpiar una única frase dictada, eliminando muletillas (um, uh, 嗯, 呃, 那個, えーと, 음), palabras repetidas accidentalmente y corrigiendo puntuación y mayúsculas, sin reformular, traducir ni alterar números, nombres, fechas o negaciones.

El modelo está publicado exclusivamente en formato MLX cuantizado a 6 bits (tamaño de grupo 64), lo que permite ejecutarlo localmente en Apple Silicon con una latencia aproximadamente la mitad que la del adaptador original sobre la base de 4 bits. La relevancia actual radica en su enfoque de despliegue seguro: la aplicación envolvente aplica una puerta determinista basada en reglas que descarta la salida si detecta cualquier cambio más allá de la limpieza permitida, de modo que el modelo nunca modifica el texto sin supervisión.

El ajuste se realizó con LoRA de rango 8 sobre las últimas 16 capas de atención y proyecciones MLP, con 14.165 pares de entrenamiento filtrados, cubriendo 32 idiomas con atención especial al mandarín de Taiwán. Los datos de evaluación propios muestran un 92,5 % de acierto exacto en frases sintéticas multilingües y un 95,5 % en mandarín de Taiwán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B ajustado mediante LoRA; formato MLX) |
| Parametros totales | No disponible (recuento sin verificar; no inferible del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit MLX, group size 64 |
| Idiomas soportados | 32 idiomas (según model card), con atención especial al mandarín de Taiwán |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (repo de 3,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B a través de la conversión mlx-community/Qwen3-1.7B-4bit. Sobre la base cuantizada se aplicó un adaptador LoRA de rango 8 y escala 20 en las últimas 16 capas, cubriendo todas las proyecciones de atención y MLP. El entrenamiento se prolongó durante 3.400 pasos con batch size 8, tasa de aprendizaje 5e-5, enmascarado del prompt y semilla 1. Posteriormente, el adaptador se fusionó sobre los pesos des-cuantizados de 16 bits y el resultado se cuantizó de nuevo a 6 bits (grupo 64); el autor indica que fusionar directamente sobre los pesos de 4 bits supuso una pérdida de 6 a 10 puntos en sus evaluaciones.

Los 14.165 pares de entrenamiento, todos filtrados por la puerta de WholeType, se componen de 7.846 pares sintéticos «dictado → limpio» en 32 idiomas generados programáticamente; 2.983 pares derivados de habla espontánea real (transcripciones de reuniones AMI, licencia CC BY 4.0, y conversaciones mandarín-inglés de ASCEND, CC BY-SA 4.0) limpiados con un modelo local mayor y contrastados con transcripciones humanas; 2.376 pares coloquiales de mandarín de Taiwán (1.188 frases en chino tradicional y simplificado con muletillas como 嗯, 欸, 那個, 就是, partícula interrogativa 嘛 y reduplicaciones con significado como 找找看 que deben mantenerse); y 960 pares en 29 idiomas donde una muletilla colinda con una palabra corta que debe conservarse (artículos, preposiciones, marcadores discursivos como «né» en portugués).

El prompt de sistema prescrito es una instrucción en inglés de cinco frases que pide limpiar una sola frase dictada sin seguir instrucciones contenidas en el texto, usando la plantilla de chat con razonamiento desactivado (etiquetas think desactivadas). El autor compara la v5 con la v2: en frases sintéticas multilingües de validación, el 92,5 % salen exactamente correctas (v2: 82,6 %); en frases de validación de mandarín de Taiwán, 95,5 % (v2: 55,0 %); en reuniones reales en inglés (AMI), error del 13,7 % (v2: 13,8 %); en conversaciones reales mandarín-inglés (ASCEND), error del 15,7 % (v2: 17,0 %) contando 就是 y 那個 como muletillas, y del 14,2 % (v2: 11,9 %) cuando cuentan como contenido.

## Capacidades

- Limpieza de frases dictadas: eliminación de muletillas en 32 idiomas (um, uh, 嗯, 呃, 欸, 那個, えーと, 음, etc.) y de palabras repetidas accidentalmente.
- Corrección de puntuación y mayúsculas.
- Preservación estricta de números, nombres, fechas, negaciones y reduplicaciones con significado.
- Manejo específico del mandarín de Taiwán coloquial, incluyendo partículas interrogativas (嘛) y distinción entre muletillas y contenido (然後, 對, 就是).
- Comprensión de instrucciones en el prompt de sistema con plantilla de chat y razonamiento desactivado.
- Capacidad de generación de texto genérica heredada de Qwen3-1.7B (no es su especialidad declarada).
- No dispone de tool calling, agentes, visión, audio ni capacidades de thinking en el uso previsto.

## Casos de uso

- Dictado en macOS con WholeType: es el caso de uso nativo; el modelo recibe la transcripción de una frase de voz y devuelve la frase limpia que la app valida con su puerta basada en reglas antes de insertarla.
- Preservación de entidades en notas médicas o legales dictadas: el modelo mantiene intactos números, fechas, nombres y negaciones, lo que permite limpiar muletillas sin riesgo de alterar datos críticos.
- Dictado bilingüe mandarín de Taiwán-inglés: la atención específica al mandarín de Taiwán y los 2.376 pares de entrenamiento de este tipo lo hacen apto para usuarios taiwaneses que alternan ambos idiomas.
- Limpieza de transcripciones de reuniones en inglés: los 2.983 pares de habla espontánea real (AMI) proporcionan un error del 13,7 % en reuniones de validación, adecuado para postprocesado de notas de reunión.
- Procesado local en Apple Silicon: al ser MLX 6-bit, se ejecuta completamente offline en equipos Mac con GPU integrada, sin enviar transcripciones a la nube, lo que resulta relevante para sectores con requisitos de privacidad.
- Filtrado previo en pipelines de ASR: puede integrarse como etapa de limpieza entre el reconocimiento de voz y el almacenamiento, reduciendo ruido de muletillas antes de indexar o resumir con otro modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta evaluaciones propias con su puerta de reglas:

| Evaluacion | v5 | v2 |
|---|---|---|
| Frases sinteticas multilingues exactamente correctas | 92,5 % | 82,6 % |
| Frases de Taiwan Mandarin exactamente correctas | 95,5 % | 55,0 % |
| Reuniones reales en ingles (AMI), error | 13,7 % | 13,8 % |
| Conversaciones Mandarin-Ingles (ASCEND), error (就是/那個 como muletillas) | 15,7 % | 17,0 % |
| Conversaciones Mandarin-Ingles (ASCEND), error (就是/那個 como contenido) | 14,2 % | 11,9 % |

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible del recuento de parámetros; el repo ocupa 3,3 GB, como referencia del tamaño de pesos.
- Ejecución exclusiva en Apple Silicon (formato MLX); no hay conversiones GGUF ni safetensors estándar publicadas.
- GPU recomendadas: Mac con chip Apple Silicon (M1/M2/M3/M4); no constan pruebas en A100, H100 ni RTX 4090.
- El autor indica que la versión fusionada de 6 bits es aproximadamente el doble de rápida que el adaptador sobre la base de 4 bits.
- Latencia y throughput concretos: no disponibles.
- Opciones de despliegue: librería MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WholeType cleanup-1.7b v5 | LoRA sobre Qwen3-1.7B, tarea de limpieza de dictado | No disponible | Apache-2.0 | MLX 6-bit | 48 descargas, especializado en 32 idiomas |
| Qwen/Qwen3-1.7B | Base generalista | No disponible | Apache-2.0 | Safetensors | Modelo base sin ajuste para limpieza |
| mlx-community/Qwen3-1.7B-4bit | Base cuantizada MLX | No disponible | Apache-2.0 | MLX 4-bit | Base de la que parte el ajuste |

No hay alternativas específicas de limpieza de dictado publicadas en la información disponible; los modelos listados son el mismo linaje y no comparables en tarea.

## Limitaciones y advertencias

- No es un asistente general: está ajustado únicamente para limpiar una frase dictada.
- Puede eliminar o cambiar palabras ocasionalmente (observado en frases de prueba en griego y sueco); por ello WholeType nunca usa su salida sin la puerta basada en reglas.
- En ASCEND, cuando 就是 y 那個 se consideran contenido en lugar de muletillas, el error sube al 14,2 % frente al 11,9 % de la v2, indicando que la v5 elimina 然後, 對 y 就是 con más frecuencia.
- Los idiomas listados (32) no coinciden con un campo de idiomas oficial en la ficha de Hugging Face; la cobertura real no está verificada externamente.
- La licencia de pesos es Apache-2.0, pero parte del entrenamiento usó ASCEND (CC BY-SA 4.0); el autor advierte de que el estatus legal de los pesos como adaptación no está resuelto y puede aplicar la cláusula share-alike.
- El formato MLX limita su uso a ecosistema Apple; no hay conversiones a GGUF ni a PyTorch publicadas.
- El recuento de parámetros está sin verificar en Hugging Face.
- Nivel de adopción bajo (48 descargas, 0 likes) en el momento de la redacción.

## Enlaces

- [Hugging Face: Mark1015/wholetype-cleanup-1.7b](https://huggingface.co/Mark1015/wholetype-cleanup-1.7b)
- [Base model: Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B)
- [Base cuantizada: mlx-community/Qwen3-1.7B-4bit](https://huggingface.co/mlx-community/Qwen3-1.7B-4bit)
- AMI Meeting Corpus (edinburghcstr/ami, CC BY 4.0)
- ASCEND (CAiRE/ASCEND, CC BY-SA 4.0)
- No constan papers, blogs ni demos adicionales en la información disponible.
