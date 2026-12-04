# JaiJaya/telugu-tiny-voca

## Resumen

Telugu Tiny-Voca es un modelo de síntesis de voz (text-to-speech) en telugu, desarrollado por el usuario JaiJaya, que convierte texto en audio de forma end-to-end. Se trata de un modelo extremadamente compacto, con solo 4,49 millones de parámetros (un archivo `best.pt` de 18 MB), entrenado desde cero sobre voz humana a 24 kHz. Su diseño se inspira en `n4ze3m/tiny-voca` y combina un backbone transformer con RoPE y un sintetizador NSF-iSTFT de fase continua, lo que le permite generar audio de alta calidad con un coste computacional mínimo.

El modelo resuelve el problema de la síntesis de voz en un idioma de bajos recursos como el telugu, donde las soluciones comerciales suelen ser escasas o costosas. Al ser tan pequeño, puede desplegarse en entornos con recursos limitados, incluso en CPU, lo que lo hace atractivo para aplicaciones de accesibilidad, lectura de texto y asistentes de voz en dispositivos locales.

Es relevante ahora porque demuestra que es posible entrenar TTS de calidad aceptable con muy pocos parámetros y un dataset reducido (15,74 horas), abriendo la puerta a modelos especializados en idiomas minoritarios sin necesidad de infraestructura de gran escala. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con RoPE + sintetizador NSF-iSTFT de fase continua |
| Parametros totales | 4,49 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura end-to-end compuesta por un backbone transformer con codificación posicional rotatoria (RoPE) y un sintetizador NSF-iSTFT (Neural Source Filter con iSTFT de fase continua). Esta combinación permite generar formas de onda directamente a partir de texto, sin necesidad de vocoders externos, y mantener coherencia de fase en la señal de audio. El NSF-iSTFT es una técnica que modela la fuente glotal y el filtro espectral de forma diferenciable, lo que facilita el entrenamiento desde cero.

El entrenamiento se realizó sobre 15,74 horas de voz femenina de estudio en telugu, procedente del dataset AI4Bharat/Rasa. No se dispone de información sobre el número total de tokens de texto, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. El modelo se entrenó desde cero, sin inicialización a partir de otros pesos, según indica la model card.

## Capacidades

- Generación de voz en telugu a partir de texto, con una frecuencia de muestreo de 24 kHz.
- Síntesis end-to-end sin vocoder externo, gracias al sintetizador NSF-iSTFT integrado.
- Modelo compacto (4,49 M de parámetros) adecuado para inferencia en CPU y dispositivos de bajos recursos.
- Entrenado específicamente con voz femenina de estudio, lo que condiciona el timbre de salida.
- No se ha documentado soporte para tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingüe; solo telugu.
- No se ha documentado modo thinking, visión ni audio de entrada.

## Casos de uso

- Lectura de texto en voz alta para personas con discapacidad visual: el modelo puede convertir artículos o documentos en audio telugu con una calidad razonable y sin depender de servicios en la nube, gracias a su reducido tamaño.
- Asistentes de voz locales en dispositivos embebidos: al ocupar solo 18 MB, puede integrarse en Raspberry Pi o móviles para responder en telugu sin conexión.
- Audiolibros y contenido educativo: permite generar narraciones en telugu de forma automática a partir de textos, con la ventaja de que el modelo es ligero y se puede ejecutar en lotes.
- Sistemas de anuncios públicos: para aeropuertos, estaciones o comercios que necesiten mensajes hablados en telugu, el modelo puede sintetizar frases cortas en tiempo real.
- Prototipado rápido de interfaces de voz: investigadores y desarrolladores pueden experimentar con TTS en telugu sin grandes recursos, gracias a la licencia Apache 2.0 y al formato PyTorch.
- Generación de contenido para redes sociales o vídeos: creadores que necesiten voces en telugu pueden usar el modelo para doblar o narrar contenido de forma económica.
- Pruebas de concepto en investigación de TTS de bajos recursos: el modelo sirve como base para experimentos de destilación o adaptación a otros idiomas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (el modelo pesa 18 MB en FP32; en la práctica, la memoria necesaria es mínima).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1050, RTX 3050 o superiores; también funciona en CPU.
- Cabe en cualquier GPU consumer actual e incluso en sistemas embebidos.
- Opciones de despliegue: al ser un modelo PyTorch personalizado, requiere el código del repositorio de GitHub; no se ha documentado soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles, pero dado el tamaño, se espera una latencia baja en CPU y muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telugu Tiny-Voca | 4,49 M | no disponible | Telugu | Apache 2.0 | Hugging Face |
| n4ze3m/tiny-voca | no disponible | no disponible | Inglés (presumible) | no disponible | Hugging Face |
| Modelos TTS comerciales (p. ej., Google Cloud TTS) | no disponible | no disponible | Multilingüe | Propietaria | API de pago |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con voz femenina de estudio, por lo que la voz generada será siempre femenina y con un estilo concreto; no hay control de género ni de emoción.
- El dataset de entrenamiento es reducido (15,74 horas), lo que puede provocar una cobertura limitada de fonemas y prosodia, y mayor riesgo de errores en palabras poco frecuentes.
- Riesgo de alucinación en la pronunciación: el modelo puede generar sonidos incorrectos o ininteligibles para textos fuera del dominio de entrenamiento.
- Solo soporta telugu; no se ha evaluado su comportamiento con otros idiomas o con mezcla de idiomas.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la calidad o idoneidad del modelo.
- No se han documentado sesgos específicos, pero al entrenarse con una única voz femenina, puede perpetuar un sesgo de género en la síntesis.
- El formato de pesos es un checkpoint de PyTorch personalizado, lo que puede dificultar la integración con herramientas estándar de TTS.
- No se ha publicado información sobre la longitud máxima de texto de entrada ni sobre el manejo de textos largos.

## Enlaces

- [Hugging Face: JaiJaya/telugu-tiny-voca](https://huggingface.co/JaiJaya/telugu-tiny-voca)
- [GitHub: Jaya325/telugu-tiny-voca](https://github.com/Jaya325/telugu-tiny-voca)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/JaiJaya/telugu-tiny-voca-demo)
- [Dataset AI4Bharat/Rasa](https://huggingface.co/datasets/ai4bharat/Rasa)
