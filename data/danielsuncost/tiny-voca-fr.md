# DanielSuncost/tiny-voca-fr

## Resumen

tiny-voca-fr es un modelo de síntesis de voz (text-to-speech) en francés estándar desarrollado por DanielSuncost como adaptación del modelo original tiny-voca de n4ze3m. Se trata de un modelo extremadamente compacto: 4,5 millones de parámetros y 18 MB de tamaño incluyendo el generador de forma de onda, lo que permite su ejecución en CPU o directamente en el navegador mediante ONNX. Está diseñado para ofrecer una calidad de pronunciación alta en un paquete mínimo, sacrificando flexibilidad (solo dos voces fijas, sin clonación) a cambio de eficiencia.

El modelo resuelve el problema de la síntesis de voz francesa de bajo coste computacional: convierte fonemas (producidos por el front-end eSpeak NG `fr-fr`) en audio a 24 kHz. Es relevante para aplicaciones donde el despliegue en dispositivos sin GPU, la latencia mínima o el tamaño reducido son requisitos críticos, como asistentes embebidos, lectores de pantalla ligeros o interfaces web.

La arquitectura subyacente no se detalla en la model card más allá de su naturaleza TTS y su exportación a ONNX; el entrenamiento se realizó sobre datos sintéticos generados con Qwen3-TTS 1.7B Base, con 14,1 horas de audio efectivo y 100.000 pasos de entrenamiento. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS (text-to-speech) basada en fonemas; detalles internos no disponibles |
| Parametros totales | 4,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | no disponible; exportación ONNX incluida |
| Idiomas soportados | francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx) |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces | 2 fijas (FR_F1 femenina, FR_M1 masculina) |
| Tamano del repositorio | 0,1 GB |
| Front-end de texto | eSpeak NG (fr-fr) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo más allá de indicar que es un sistema TTS que recibe identificadores de fonemas y produce audio a 24 kHz. La exportación ONNX define las entradas `tokens` y `stress` (int64 `[1, n]`, generadas por el front-end eSpeak NG `fr-fr`), `voice` (int64 `[1]`, 0 = FR_F1, 1 = FR_M1), y `speed`, `pitch_shift`, `pitch_range` (float32 `[1]`). Las salidas son `audio` (float32, 24 kHz) y `durations` (frames por token). El modelo incluye un generador de forma de onda (vocoder) integrado, y la voz masculina emplea excitación mixta (mezcla de ruido en la mitad de la potencia de pulso por encima de 1 kHz) sin parámetros adicionales.

El entrenamiento se realizó íntegramente con datos sintéticos: Qwen3-TTS 1.7B Base (Apache-2.0) leyó 9.200 frases en dos voces diseñadas con Qwen3-TTS VoiceDesign. De ellas, 8.000 provienen del recolector de frases de Common Voice (CC0) y 1.200 son plantillas para números, precios, horas y fechas. Los clips se filtraron con Whisper large-v3-turbo y se alinearon con wav2vec2; se utilizaron 14,1 horas para el entrenamiento, que constó de 100.000 pasos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en francés estándar a partir de texto, con conversión previa a fonemas mediante eSpeak NG.
- Dos voces fijas: FR_F1 (femenina, cuarenta y tantos, cálida y clara) y FR_M1 (masculina, cincuenta y tantos, grave y calmada).
- Control de velocidad, desplazamiento de tono y rango de tono mediante parámetros de entrada.
- Ejecución en CPU y en navegador gracias a la exportación ONNX y al reducido tamaño (18 MB con vocoder).
- Manejo de pronunciación de números, precios, horas y fechas gracias a las plantillas de entrenamiento.
- No soporta clonación de voz ni voces adicionales.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente (es un modelo TTS puro).
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Asistentes de voz embebidos en dispositivos sin GPU: el modelo puede ejecutarse en CPU con un consumo mínimo de memoria (18 MB), lo que permite integrarlo en routers, Raspberry Pi o electrodomésticos conectados para leer notificaciones en francés.
- Lectores de pantalla y accesibilidad web: la exportación ONNX permite sintetizar voz directamente en el navegador sin enviar texto a un servidor, reduciendo latencia y preservando la privacidad del usuario.
- Anuncios y avisos en transporte público: las plantillas de números, horas y fechas del entrenamiento facilitan la generación dinámica de mensajes como "el tren de las 14:30 con destino Lyon sale del andén 3".
- Sistemas de respuesta interactiva de voz (IVR) de bajo coste: con dos voces fijas y control de velocidad, puede gestionar menús telefónicos automatizados en francés sin infraestructura GPU.
- Prototipado rápido de aplicaciones TTS: al ser un modelo de 18 MB con licencia Apache-2.0, permite a desarrolladores integrar síntesis de voz francesa en demos y pruebas de concepto sin depender de servicios en la nube.
- Generación de audio para contenidos educativos o podcasts automatizados: la calidad de pronunciación reportada (0 % de WER en frases de prueba no vistas) lo hace adecuado para leer textos largos en francés con una entonación aceptable, aunque con voces no clonables.
- Pruebas de integración en pipelines de CI/CD: su pequeño tamaño y la disponibilidad de ONNX permiten incluirlo en tests automatizados de sistemas de voz sin necesidad de hardware especializado.

## Benchmarks y rendimiento

La model card reporta resultados de tasa de error de palabras (WER) medidos con Whisper large-v3-turbo:

| Prueba | FR_F1 | FR_M1 |
|---|---|---|
| Frases de pronunciación no vistas (liaison, h aspiré, vocales nasales, tu/tout, œuf/œufs) | 0 % | 0 % |
| Frases de test reservadas | 0 % | 4,5 % (igual que el profesor) |

No se han publicado otros resultados de benchmarks (MOS, similitud de hablante, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo ocupa menos de 100 MB, por lo que cualquier GPU con al menos 1 GB de VRAM es suficiente.
- GPU recomendadas: no se requieren; el modelo está diseñado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU de consumo, incluidas las integradas, y en navegadores mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch (checkpoint `.pt`), ONNX Runtime (CPU o web), y el código de inferencia del repositorio de GitHub (`python -m tiny_voca.infer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias de milisegundos en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| tiny-voca-fr | 4,5 M | no aplica | fr | Apache-2.0 | PyTorch, ONNX | Dos voces fijas, 24 kHz, entrenamiento sintético |
| tiny-voca (original) | no disponible | no aplica | en (presumiblemente) | no disponible | no disponible | Modelo base del que deriva; detalles no disponibles en la información |
| Qwen3-TTS 1.7B Base | 1,7 B | no aplica | no disponible | Apache-2.0 | no disponible | Profesor usado para generar los datos; mucho mayor y más costoso |

No se dispone de información sobre otros modelos TTS franceses comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La voz masculina (FR_M1) es menos natural que la femenina; aunque la excitación mixta elimina la mayor parte del zumbido mecánico, puede quedar un rastro leve. Es necesario usar el código actual con estos pesos, ya que versiones anteriores del código los cargan sin la mezcla.
- El front-end eSpeak NG comete errores de liaison (por ejemplo, *comment‿allez*), añade liaisons falsas y pronuncia *fils* (hijo) como [fil].
- Solo hay dos voces fijas; no se soporta clonación de voz ni voces adicionales.
- El modelo está entrenado exclusivamente con datos sintéticos, lo que puede introducir sesgos o artefactos propios del profesor Qwen3-TTS y de las plantillas utilizadas.
- Riesgo de alucinación acústica: al ser un modelo generativo de audio, puede producir artefactos en entradas fuera de distribución (textos muy largos, caracteres especiales, ruido en la tokenización).
- Limitación de idioma: solo francés; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de las dependencias (eSpeak NG, Qwen3-TTS) y de los datos de Common Voice (CC0).
- No se proporcionan métricas de calidad perceptual (MOS) ni evaluaciones de naturalidad más allá del WER, por lo que la idoneidad para producción en aplicaciones de alta exigencia no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielSuncost/tiny-voca-fr
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Código: https://github.com/DanielSuncost/tiny-voca-fr
- Demo: https://www.suncostlabs.com/tinyvocafr
