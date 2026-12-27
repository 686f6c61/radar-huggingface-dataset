# Amoralchik/endless-0.8b

## Resumen

Endless 0.8B es un modelo de lenguaje de 752 millones de parámetros especializado en autocompletado y predicción de la siguiente palabra, desarrollado por Amoralchik. Se trata de un fine-tune con LoRA de Qwen3.5 0.8B Base, fusionado y convertido a GGUF, pensado para funcionar en la CPU mediante llama.cpp dentro de la aplicación Endless Write, donde sugiere las próximas palabras mientras el usuario escribe y completa el resto de la frase en gris.

El modelo cubre inglés, ucraniano y ruso, y se distribuye sin plantilla de chat: funciona mejor cuando recibe directamente el texto escrito hasta el momento. Su relevancia radica en que ofrece asistencia de escritura local y de baja latencia (unos 0,10 s para las siguientes palabras en cuatro hilos de un Ryzen 7 5800X) sin depender de servicios en la nube, un caso de uso poco habitual entre los modelos pequeños actuales.

Al ser una versión de 0,8B, resulta ligero hasta el punto de ejecutarse en CPU, lo que lo hace útil tanto para aplicaciones de escritorio como para entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen3.5 0.8B Base, fusionado) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (501 MB), Q8_0 (812 MB) |
| Idiomas soportados | inglés (en), ucraniano (uk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer de 752 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA y posteriormente se fusionaron los pesos y se convirtieron a GGUF para su uso con llama.cpp. No se detalla la configuración interna de capas ni la longitud de contexto original, que figuran como no disponibles.

Los datos de entrenamiento combinan fuentes públicas y sintéticas: frases de Tatoeba (CC BY 2.0 FR), textos ucranianos corregidos por personas de UA-GEC (Grammarly, CC BY 4.0), el dataset CoEdIT (Grammarly, Apache 2.0) y aproximadamente 66.000 mensajes de chat generados sintéticamente por Mistral 5 Flash (mistralai/mistral-5-flash) a través de OpenRouter. No se utilizó texto escrito por usuarios de Endless Write. No consta el uso de RLHF ni DPO; el ajuste se orienta a la predicción de continuación de texto mediante decodificación voraz durante la evaluación.

## Capacidades

- Predicción de la siguiente palabra y autocompletado de texto en inglés, ucraniano y ruso.
- Completado de frases en modo de texto libre, sin plantilla de chat.
- Generación de texto condicionada al prefijo escrito por el usuario.
- Diseñado para decodificación voraz con filtrado de palabras de alta confianza (estructura de autocompletado de Endless Write).
- Soporte de ejecución local en CPU mediante llama.cpp.
- Multilingüe limitado a inglés, ucraniano y ruso.
- No dispone de soporte documentado de tool calling, agentes, visión ni audio.
- No dispone de modo de razonamiento ni de etiquetas think documentadas.

## Casos de uso

- Autocompletado de escritorio: integrado en Endless Write, el modelo predice las próximas palabras y completa el resto de la frase en gris mientras el usuario escribe, con latencia de unos 0,10 s para las siguientes palabras en CPU.
- Aplicaciones de escritura sin conexión: al ejecutarse en CPU con llama.cpp, permite asistencia de redacción en portátiles y equipos sin GPU, sin enviar texto a servicios externos.
- Redacción de mensajes en inglés, ucraniano y ruso: adecuado para usuarios multilingües que necesitan sugerencias en un chat o correo electrónico.
- Herramientas de baja latencia para teclados virtuales o editores: la ventana de 0,10 s por predicción lo hace apto para sugerencias en tiempo real que no interfieren en la escritura.
- Prototipos de predicción de texto en pipelines de investigación: su tamano reducido (0,8B) permite ensayar experimentos de autocompletado de forma rápida y con recursos mínimos.
- Corrección y mejora de textos multilingües: su entrenamiento con UA-GEC y CoEdIT aporta vocabulario y patrones de edición en ucraniano e inglés, útil para herramientas internas de reescritura.

## Benchmarks y rendimiento

El autor publica una prueba propia de continuaciones con decodificación voraz, midiendo letras guardadas por cada 100 pausas (texto en gris del que el modelo está seguro):

| | Qwen3.5 0.8B Base | Endless 0.8B |
|---|---|---|
| Mensajes de chat en inglés / ucraniano / ruso | 156 / 48 / 67 | 374 / 234 / 275 |
| Texto escrito por personas en inglés / ucraniano / ruso | 223 / 69 / 134 | 225 / 65 / 148 |

El autor advierte de que los mensajes de chat del test fueron escritos por el mismo modelo que los de entrenamiento, lo que favorece a Endless 0.8B. En texto escrito por personas, el rendimiento es aproximadamente igual al del modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 501 MB (Q4_0) y 812 MB (Q8_0), ejecutables completamente en CPU.
- GPU recomendadas: no es necesario GPU; cualquier equipo con al menos unos 2 GB de RAM libre puede ejecutarlo.
- Cabe en cualquier GPU de consumo, incluso las integradas, aunque está optimizado para CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se documentan compatibilidades con vLLM, TGI ni Ollama.
- Latencia medida: aproximadamente 0,10 s para las siguientes palabras y 0,30 s para 14 piezas de texto gris, en cuatro hilos de un Ryzen 7 5800X.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Cuantización | Licencia | Disponibilidad | Rendimiento en autocompletado |
|---|---|---|---|---|---|---|
| Endless 0.8B | 752 millones | en, uk, ru | GGUF | Apache 2.0 | Hugging Face | Mejora la predicción respecto a la base en mensajes de chat; similar en texto humano |
| Qwen3.5 0.8B Base | 0,8B (base de este modelo) | no disponible | no disponible | no disponible | Hugging Face | Referencia del autor: 156/48/67 en chat, 223/69/134 en texto humano |
| Modelos comparables de autocompletado en CPU | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos alternativos equivalentes de autocompletado multilingüe con herramientas comparables; los datos de rendimiento se limitan a la comparación directa con el modelo base Qwen3.5 0.8B.

## Limitaciones y advertencias

- Sesgos: el entrenamiento incluye textos sintéticos generados por Mistral 5 Flash (66.000 mensajes) y datos públicos; pueden heredarse sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo base sin plantilla de chat, no está ajustado para responder preguntas ni para mantener conversaciones coherentes; su uso fuera de autocompletado produce continuaciones poco fiables.
- Limitaciones de idioma: solo inglés, ucraniano y ruso; sin garantías en otros idiomas.
- Rendimiento limitado: en texto escrito por personas apenas supera al modelo base; la mejora se concentra en mensajes de chat similares a los sintéticos del entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias de las fuentes de datos (Tatoeba CC BY 2.0 FR, UA-GEC CC BY 4.0, CoEdIT Apache 2.0) deben respetarse si se redistribuye o se reutiliza el modelo en productos derivados.
- Caveat para producción: no se documenta la longitud de contexto, ni configuración de capas, ni compatibilidad con formatos de chat; se recomienda su uso exclusivo como modelo de continuación de texto en aplikaciones de escritura.
- No se han publicado benchmarks estándar ni evaluaciones independientes.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Amoralchik/endless-0.8b)
- [Modelo base: Qwen3.5 0.8B Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base)
- [Repositorio Endless Write](https://github.com/Amoralchik/endless-write)
- [Scripts de entrenamiento](https://github.com/Amoralchik/endless-write/tree/main/training)
- [Tatoeba](https://tatoeba.org)
- [UA-GEC (Grammarly)](https://github.com/grammarly/ua-gec)
- [CoEdIT (Grammarly)](https://huggingface.co/datasets/grammarly/coedit)
