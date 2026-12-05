# empiriolabsai/canora-polish

## Resumen

Canora Polish es un modelo de síntesis de voz (text-to-speech) específico para el idioma polaco, desarrollado por EmpirioLabs como un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad. El modelo incorpora dos voces: `zofia` (femenina) y `jakub` (masculina), y mantiene el tamaño y la velocidad del modelo base con 82 millones de parámetros. Su relevancia radica en ofrecer una alternativa de código abierto con licencia Apache 2.0 para TTS en polaco, un idioma con menos opciones de calidad que el inglés, y con un rendimiento que supera a las voces de Piper en las pruebas publicadas por el autor.

El modelo destaca por su tratamiento correcto de números, fechas, horas y precios según la forma natural de expresarlos en polaco, y por incluir pesos en formato ONNX (precisión completa, media precisión e int8) para su uso con ONNX Runtime y transformers.js, lo que facilita el despliegue tanto en servidor como en navegador. El archivo int8 ocupa solo 115 MB, lo que lo hace adecuado para entornos con recursos limitados.

La arquitectura subyacente es la de Kokoro-82M, un modelo TTS compacto basado en un transformer con decodificador de estilo, que se carga mediante el paquete estándar `kokoro` de Python. El modelo se distribuye con un módulo de conversión de texto a fonemas específico para polaco (`g2p_pl.py`) que depende de `espeak-ng`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (transformer TTS con decodificador de estilo) |
| Parámetros totales | 82 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, sin contexto de texto; límite práctico de ~500 fonemas por llamada) |
| Tipos de cuantización | ONNX en precisión completa, media precisión e int8 |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (full, half, int8), voces en .pt |

## Arquitectura y entrenamiento

Canora Polish es un ajuste fino de hexgrad/Kokoro-82M, un modelo TTS de 82 millones de parámetros. La arquitectura es la propia de Kokoro: un transformer que genera representaciones de audio a partir de fonemas y un vector de estilo de voz, con un decodificador que produce la forma de onda a 24 kHz. El modelo se carga con la clase `KModel` del paquete `kokoro`, y las voces se seleccionan mediante tensores de estilo (`.pt`) incluidos en el repositorio.

No se dispone de información detallada sobre el conjunto de datos de entrenamiento (número de tokens, composición, horas de audio) ni sobre si se aplicaron técnicas de RLHF o DPO. La model card solo indica que es un finetune del modelo base y que se ha medido su rendimiento en 200 frases polacas no vistas durante el entrenamiento. La innovación principal es la incorporación de un módulo de conversión de texto a fonemas para polaco (`g2p_pl.py`) que normaliza números, fechas, horas y precios, y la inclusión de pesos ONNX cuantizados para despliegue eficiente.

## Capacidades

- Síntesis de voz en polaco con dos voces: `zofia` (femenina) y `jakub` (masculina).
- Lectura correcta de números, fechas, horas y precios según la convención polaca.
- Generación de audio a 24 kHz.
- Carga mediante el paquete estándar `kokoro` de Python.
- Exportación a ONNX Runtime y transformers.js para inferencia en navegador.
- Cuantización int8 para reducir el tamaño del modelo a 115 MB.
- No soporta tool calling, agentes ni razonamiento multi-step (es un modelo TTS).
- No soporta otros idiomas distintos del polaco.
- No incluye capacidades de visión ni audio de entrada.

## Casos de uso

- **Atención al cliente automatizada en polaco**: el modelo puede generar respuestas habladas para sistemas IVR o chatbots de voz, con una latencia baja gracias a su tamaño reducido y a la velocidad de 3,2x en tiempo real con PyTorch y 3,7x con ONNX en CPU.
- **Lectura de noticias y artículos**: integrado en un pipeline de texto a voz para convertir artículos en audio, con manejo correcto de fechas, cifras y precios que aparecen en noticias financieras o deportivas.
- **Sistemas de navegación y transporte**: anuncios de llegadas, salidas y horarios de trenes o autobuses, donde la lectura precisa de horas y números de andén es crítica, como se muestra en los ejemplos de la model card.
- **Accesibilidad para personas con discapacidad visual**: lectura de pantalla en polaco para aplicaciones de escritorio o móviles, con dos voces disponibles para adaptarse a preferencias del usuario.
- **Generación de audiolibros y contenido educativo**: síntesis de textos largos divididos en frases (hasta ~500 fonemas por llamada) para producir audio de forma eficiente en CPU o GPU.
- **Integración en aplicaciones web sin instalación**: mediante transformers.js y los pesos ONNX, se puede ejecutar TTS directamente en el navegador del usuario, como demuestra el Space de demostración.
- **Prototipado rápido de asistentes de voz**: al cargarse con el paquete `kokoro` estándar y requerir solo `espeak-ng`, permite a desarrolladores probar y desplegar un TTS polaco en pocos minutos.

## Benchmarks y rendimiento

Los resultados publicados por EmpirioLabs el 2026-11-20, medidos sobre 200 frases polacas no vistas, con transcripción mediante `openai/whisper-large-v3` y UTMOS como estimación de naturalidad (1-5):

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Polish `zofia` | 2.25% | 4.04 |
| Canora Polish `jakub` | **1.15%** | **4.10** |
| Piper `pl_PL-gosia-medium` | 1.73% | 3.47 |
| Piper `pl_PL-darkman-medium` | 2.51% | 3.40 |
| Piper `pl_PL-mc_speech-medium` | 3.35% | 3.18 |
| Piper `pl_PL-bass-high` | 7.79% | 2.33 |
| Piper `pl_PL-mls_6892-low` | 12.76% | 2.67 |

El archivo ONNX int8 obtiene, en las mismas frases, un WER de 1.88% y UTMOS 3.55 para `zofia`, y 1.31% y 3.67 para `jakub`.

En cuanto a velocidad, medida sobre 60 frases con 4 hilos de un AMD EPYC 7452 de 32 núcleos (segundos de audio por segundo de cómputo): PyTorch 3,2x en tiempo real, ONNX precisión completa 3,7x, ONNX int8 3,5x.

## Requisitos de hardware

- **VRAM estimada**: al ser un modelo de 82M de parámetros, la inferencia en PyTorch requiere aproximadamente 0,5-1 GB de VRAM o RAM; la versión ONNX int8 ocupa 115 MB en disco y puede ejecutarse en CPU.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060 o superior permite inferencia en tiempo real con margen.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer e incluso en CPU. La model card reporta velocidades de 3,2x-3,7x en tiempo real en CPU de servidor.
- **Opciones de despliegue**: paquete `kokoro` de Python con PyTorch, ONNX Runtime (full, half, int8), transformers.js para navegador. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- **Latencia y throughput**: 3,2x en tiempo real con PyTorch y 4 hilos de CPU; 3,7x con ONNX full y 3,5x con int8. La latencia depende del procesador y del número de hilos; en GPU se espera considerablemente mayor throughput, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | WER | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Canora Polish | 82M | polaco | 1,15%-2,25% | 4,04-4,10 | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Piper `pl_PL-gosia-medium` | no disponible | polaco | 1,73% | 3,47 | no disponible en la información | Piper |
| Piper `pl_PL-darkman-medium` | no disponible | polaco | 2,51% | 3,40 | no disponible en la información | Piper |
| Kokoro-82M (base) | 82M | inglés principalmente | no disponible para polaco | no disponible para polaco | Apache 2.0 | Hugging Face, ONNX |

La comparativa se limita a las voces de Piper incluidas en la evaluación del autor y al modelo base Kokoro-82M. No se dispone de datos de otros modelos TTS polacos como MMS o VITS en la información proporcionada.

## Limitaciones y advertencias

- **Idioma único**: solo soporta polaco; no es adecuado para otros idiomas.
- **Sesgos**: no se documentan sesgos específicos, pero al ser un finetune de Kokoro-82M podría heredar sesgos del modelo base y de los datos de entrenamiento no especificados.
- **Riesgo de alucinación**: en TTS, el riesgo se manifiesta como pronunciación incorrecta o entonación anómala en textos fuera del dominio de entrenamiento; la model card no cuantifica este riesgo.
- **Límite de longitud**: se recomienda mantener cada llamada en torno a 500 fonemas; textos más largos deben dividirse en frases y unir el audio, lo que puede introducir discontinuidades.
- **Dependencia de `espeak-ng`**: el módulo de conversión de texto a fonemas requiere la instalación de `espeak-ng`, lo que añade una dependencia externa en el despliegue.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al autor original.
- **Caveat de producción**: las métricas de WER y UTMOS son automáticas y provienen del propio autor; no se han validado de forma independiente. La calidad percibida puede variar según el dominio y el texto de entrada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/empiriolabsai/canora-polish)
- [Sitio web de EmpirioLabs](https://empiriolabs.ai)
- [Todos los modelos de EmpirioLabs](https://huggingface.co/empiriolabsai)
- [Plataforma de EmpirioLabs](https://platform.empiriolabs.ai)
- [Discord de EmpirioLabs](https://discord.gg/bM52azW4ZD)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech)
- [Modelo base Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
