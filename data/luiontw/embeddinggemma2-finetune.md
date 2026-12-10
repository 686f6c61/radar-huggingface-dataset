# LuionTW/embeddinggemma2-finetune

## Resumen

EmbeddingGemma 2 scam classifier es un modelo de clasificación de texto derivado de google/embeddinggemma-2, afinado por el usuario LuionTW para detectar mensajes fraudulentos (smishing, estafas por SMS y correo electrónico) directamente en el dispositivo. El modelo parte de un codificador de texto EmbeddingGemma 2 al que se le añade una cabeza lineal de 768 a 1 y una calibración de Platt, y se convierte a Core ML con pesos cuantizados a int8 para ejecutarse en la CPU del iPhone en aproximadamente 0,05 segundos por mensaje.

El problema que resuelve es concreto: clasificar en tiempo real notificaciones, mensajes cortos y previsualizaciones de correo como potencialmente fraudulentos sin enviar datos a la nube. El modelo está pensado para tres idiomas (japonés, chino tradicional e inglés) y tres unidades de entrada (mensaje, conversación y correo electrónico), cada una con su propia salida calibrada y sus propios umbrales de alerta por idioma.

Es relevante por su enfoque de despliegue en el borde: un codificador de 768 dimensiones convertido a un programa multifunción de Core ML de unos 277 MB de pesos int8, con umbrales ajustados sobre las puntuaciones reales del modelo cuantizado en Swift y no sobre las de PyTorch. La licencia CC BY-NC 4.0 restringe el uso comercial, lo que limita su adopción en productos de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer (EmbeddingGemma 2) con cabeza lineal 768 a 1 y calibración de Platt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128, 512 o 1024 tokens según la función de Core ML (L128, L512, L1024) |
| Tipos de cuantizacion | int8 (pesos); float16 desaconsejado por deriva de salida |
| Idiomas soportados | zh (chino tradicional), ja (japonés), en (inglés) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | Core ML compilado (.mlmodelc), tokenizer JSON |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de texto de google/embeddinggemma-2 (revisión f9972ac22e696a105c482202646979e33e4b5a1e) y le añade una cabeza lineal de 768 a 1 dimensiones. El ajuste fino cubre las últimas 4 capas del codificador y la cabeza, con parada temprana sobre el conjunto de desarrollo y posterior ajuste de calibración de Platt sobre ese mismo conjunto. Los hiperparámetros son: tasa de aprendizaje 2e-5 para el codificador y 1e-3 para la cabeza, tamaño de lote 16, 5 % de calentamiento con decaimiento coseno, mensajes de hasta 256 tokens y ventanas de conversación de hasta 1024 tokens.

Los datos de entrenamiento combinan fuentes reales y sintéticas en los tres idiomas: mensajes LINE de Cofacts (zh-TW, etiquetas débiles por temas), UCI SMS Spam Collection (en), Smishing-Dataset-IMC25 (en, ja, zh), RealPersonaChat (ja), paulkm/chinese_conversation_and_spam (zh convertido a tradicional), ScamBench (sintético), diálogos de estafa de BothBosu, phishing SMS de Mendeley y correos de Phishing Email Curated Datasets (Zenodo 8339691), además de estafas y negativos difíciles generados con un LLM (OTP bancario, avisos de entrega legítimos similares). La conversión a Core ML produce un programa multifunción con tres longitudes de entrada fijas que comparten pesos, cuantización int8 y requisito mínimo de iOS 18.

## Capacidades

- Clasificación binaria de fraude con probabilidad calibrada para tres unidades de entrada: mensaje único, conversación (hasta 10 mensajes entrantes recientes) y previsualización de correo.
- Salidas múltiples por inferencia: `p_message`, `p_conversation`, `p_email`, `logit` sin calibrar y `embedding` de 768 dimensiones normalizado.
- Umbrales por idioma y unidad (`ja`, `zh`, `en` × `message`, `conversation`, `email`) con cuatro niveles: `monitor` (1 % de falsos positivos sobre mensajes normales), `alertBalanced` (0,3 %), `alert` (0,1 %, 0,3 % para zh) y `trustedAlert` (0,01 %).
- Ejecución en el dispositivo en la CPU del iPhone (`MLComputeUnits.cpuOnly`) en torno a 0,05 s por mensaje.
- Soporte de tokenizador Gemma incluido en el repositorio y manifiesto de descarga con verificación SHA-256.
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Filtrado de smishing en una app de mensajería iOS: el modelo puntúa cada SMS entrante con `p_message` y activa la alerta según el umbral del idioma, sin salir del dispositivo y con latencia de decenas de milisegundos.
- Detección de estafas en conversaciones multi-turno: usando la función L1024 y la salida `p_conversation` sobre los últimos mensajes entrantes, se detectan patrones que solo emergen tras varios intercambios (por ejemplo, una falsa entidad bancaria que pide un OTP).
- Aviso en previsualizaciones de correo: la salida `p_email` permite marcar notificaciones de correo sospechosas antes de que el usuario abra el mensaje, con la entrada limitada a los primeros 300 caracteres normalizados.
- Moderación en apps de chat para usuarios vulnerables: el nivel `trustedAlert` (0,01 % de falsos positivos) reduce las alertas para remitentes marcados como de confianza y evita fatiga de notificaciones.
- Búsqueda semántica local complementaria: el `embedding` de 768 dimensiones permite indexar mensajes en el dispositivo para recuperación por similitud sin enviar texto a servidores.
- Investigación sobre detección de fraude multilingüe: el repositorio incluye tokenizador, umbrales y manifiesto verificable, lo que facilita reproducir la evaluación en japonés, chino tradicional e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU de iPhone (requisito mínimo iOS 18); el autor reporta unos 0,05 s por mensaje.
- Pesos int8 de aproximadamente 277 MB dentro de un repositorio de 2,0 GB.
- Ejecución forzada en CPU (`MLComputeUnits.cpuOnly`); con float16 en la Neural Engine la similitud coseno respecto a la referencia cae a aproximadamente 0,89, por lo que se desaconseja.
- No está pensado para GPU de servidor ni para despliegue con vLLM, llama.cpp, Ollama o TGI; el formato es Core ML compilado.
- Las puntuaciones int8 difieren de las de PyTorch hasta 0,14 en algunas muestras, por lo que los umbrales se fijaron sobre las puntuaciones int8 calculadas en Swift.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| LuionTW/embeddinggemma2-finetune | Clasificador de fraude sobre EmbeddingGemma 2 | zh, ja, en | 128/512/1024 | CC BY-NC 4.0 | Core ML en dispositivo |
| google/embeddinggemma-2 | Codificador de embeddings general | multilingüe | no disponible | no disponible | PyTorch, etc. |
| Clasificadores de spam SMS clásicos (p. ej. sobre UCI SMS Spam) | Modelos supervisados ligeros | normalmente en | corto | variable | CPU/servidor |

La comparación con alternativas de la misma categoría (clasificadores de fraude en dispositivo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; no es apta para productos de pago sin licencia adicional.
- Solo cubre chino tradicional, japonés e inglés; el rendimiento en otros idiomas o en variantes no evaluadas no está documentado.
- Las puntuaciones no son comparables entre idiomas ni entre unidades: el umbral de alerta para mensajes es aproximadamente 0,88 en japonés y 0,97 en chino, por lo que hay que usar siempre los valores por idioma y unidad.
- Los umbrales se calibraron con una tasa de falsos positivos objetivo sobre mensajes normales reales, pero también con un tope sobre mensajes sintéticos similares a normales (3 % para `alert`, 10 % para `monitor`); pueden aparecer falsos positivos y negativos en dominios no representados.
- Parte de los datos de entrenamiento son sintéticos y las etiquetas de Cofacts son débiles (derivadas de etiquetas de tema), lo que puede introducir sesgos y ruido.
- La cuantización int8 introduce desviaciones de hasta 0,14 frente a PyTorch; las probabilidades no deben interpretarse como calibradas fuera del entorno Swift/Core ML.
- El modelo clasifica, no explica: no ofrece justificación textual de la alerta ni detección de nuevas tácticas de fraude fuera de la distribución de entrenamiento.
- Requiere iOS 18 o superior y ejecución en CPU; la Neural Engine en float16 degrada la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuionTW/embeddinggemma2-finetune
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Cofacts LINE messages: https://huggingface.co/datasets/Cofacts/line-msg-fact-check-tw
- UCI SMS Spam Collection: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Smishing-Dataset-IMC25: https://github.com/reportsmishing/Smishing-Dataset-IMC25
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- paulkm/chinese_conversation_and_spam: https://huggingface.co/datasets/paulkm/chinese_conversation_and_spam
- ScamBench: https://huggingface.co/datasets/shaw/scambench-training
- BothBosu scam dialogues: https://huggingface.co/datasets/BothBosu/scam-dialogue
- BothBosu multi-agent: https://huggingface.co/datasets/BothBosu/multi-agent-scam-conversation
- Mendeley SMS phishing: https://data.mendeley.com/datasets/vmg875v4xs/1
- Phishing Email Curated Datasets: https://zenodo.org/records/8339691
