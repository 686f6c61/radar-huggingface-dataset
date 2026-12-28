# iForge-Technologies/Orin-TTS

## Resumen

Orin TTS v1.0.0 es un modelo neuronal de síntesis de voz (text-to-speech) desarrollado por iForge Technologies LLP, diseñado para inferencia en dispositivo con un paquete ONNX de solo 192,4 MB en precisión mixta FP16/FP32. Su propuesta principal es ofrecer síntesis expresiva y multilingüe en 31 idiomas con 10 voces predefinidas y audio a 44,1 kHz, manteniendo un factor de tiempo real (RTF) de 0,64 en CPU, lo que permite generar aproximadamente 2,6 veces más rápido que el tiempo real con las voces predefinidas.

El modelo emplea una arquitectura modular de flow matching para la generación acústica, combinada con un codificador de texto multilingüe y un predictor de duración en FP32 para estabilidad numérica. Incorpora control de emoción, eventos acústicos en línea, control de velocidad y semilla determinista, lo que lo hace adecuado para entornos donde la latencia baja y la privacidad (inferencia offline) son requisitos críticos.

Su relevancia actual radica en que cubre un hueco poco habitual: TTS multilingüe de calidad con tamaño reducido y ejecución en CPU sin GPU, lo que facilita el despliegue en dispositivos de borde, aplicaciones de escritorio y servicios con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Síntesis de voz neuronal con flow matching (codificador de texto + predictor de duración + estimador vectorial de flow matching + decodificador de audio) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS; la longitud depende del texto de entrada) |
| Tipos de cuantizacion | FP16/FP32 mixto (pesos FP16 optimizados, predictor de duración en FP32); no se detallan otras cuantizaciones |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | Apache 2.0 (sujeta a verificación de procedencia de modelo y datos) |
| Formato de pesos | ONNX (runtime onnxruntime), precision mixta FP16/FP32 |

## Arquitectura y entrenamiento

Orin TTS se organiza en cuatro componentes neuronales principales. El codificador de texto multilingüe procesa tokens lingüísticos normalizados (con normalización Unicode) y genera representaciones contextuales, incorporando condicionamiento de emoción y eventos acústicos; opera en FP16 optimizado. El predictor de duración estima la temporización fonética y la duración del habla en FP32 para mantener estabilidad numérica y alineamiento consistente. El estimador vectorial de flow matching genera las representaciones acústicas mediante un proceso iterativo de flow matching con 8 pasos de inferencia por defecto (configurables), usando compresión de pesos FP16 a nivel de peso para reducir tamaño sin perder compatibilidad numérica. El cuarto componente es el decodificador de audio, que sintetiza la onda a 44,1 kHz.

La documentación disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incorpora control de emoción, eventos acústicos en línea, control de velocidad y semilla determinista, además de inferencia offline y en CPU. La compresión FP16 reduce el tamaño del paquete de 379,6 MB (FP32) a 192,4 MB, una reducción del 49,3 %, con una similitud coseno máxima de 0,9999 entre formas de onda FP32 y FP16 y una deriva de duración de 0 segundos.

## Capacidades

- Generación de voz a partir de texto en 31 idiomas, con 10 voces predefinidas a 44,1 kHz.
- Control de emoción en la síntesis.
- Control de eventos acústicos en línea.
- Control de velocidad del habla.
- Control de semilla determinista para reproducibilidad.
- Inferencia offline y en CPU sin necesidad de GPU.
- Inferencia optimizada con ONNX Runtime en precisión mixta FP16/FP32.
- Síntesis rápida: RTF medio en CPU de 0,640 y RTF medio de voces predefinidas de 0,388 (aproximadamente 2,6 veces el tiempo real).
- No se documentan capacidades de clonación de voz, tool calling, razonamiento multi-paso ni procesamiento de audio de entrada.

## Casos de uso

- Asistentes de voz en dispositivo: el modelo puede ejecutarse en CPU con un paquete ONNX de 192,4 MB, lo que permite integrar síntesis de voz local en aplicaciones de escritorio o móviles sin depender de la nube y con inferencia offline.
- Sistemas de accesibilidad: la lectura en voz alta de contenido en 31 idiomas con control de velocidad y emoción facilita interfaces para personas con discapacidad visual en entornos con recursos de cómputo limitados.
- Atención al cliente automatizada: el soporte multilingüe (31 idiomas) y el control de emoción permiten generar respuestas de voz naturales en centros de contacto, con RTF de 0,640 en CPU que posibilita despliegue en servidores sin GPU dedicada.
- Aplicaciones interactivas y videojuegos: la síntesis a 44,1 kHz con 10 voces y control de eventos acústicos en línea encaja en diálogos dinámicos de juegos o experiencias interactivas donde se requiere baja latencia y ejecución local.
- Sistemas de navegación y anuncios públicos: el control de velocidad y la inferencia determinista (semilla fija) permiten generar avisos de voz reproducibles y consistentes en dispositivos de borde.
- Infraestructura de voz empresarial: el licenciamiento Apache 2.0 (sujeto a verificación de procedencia) y la ejecución en CPU facilitan despliegues en entornos corporativos con requisitos de privacidad y sin GPU.
- Prototipado rápido de aplicaciones de voz: el tamaño reducido (192,4 MB en FP16 y 180,6 MB comprimido) y el runtime ONNX permiten iterar rápidamente en equipos de desarrollo convencionales.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados, según el model-index):

| Metrica | Valor |
|---|---|
| Mean CPU Real-Time Factor (FP16, 8 pasos) | 0,640 |
| Mean Voice Preset RTF | 0,388 (aproximadamente 2,6 veces el tiempo real) |
| Mean High-Frequency Spectral Energy | 0,78 |
| Total ONNX Bundle Size (FP16) | 192,4 MB |
| Máxima similitud coseno FP32 vs FP16 (forma de onda) | 0,9999 |
| Deriva de duración FP32 vs FP16 | 0 s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta, ya que el modelo está optimizado para CPU; el paquete ONNX ocupa 192,4 MB en FP16 (379,6 MB en FP32).
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU, por lo que cualquier GPU compatible con ONNX Runtime sería opcional.
- Cabe en GPU de consumo: sí, por tamaño (192,4 MB), aunque el diseño apunta a CPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (runtime oficial declarado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: RTF medio en CPU de 0,640 con 8 pasos de inferencia en FP16; RTF medio de voces predefinidas de 0,388 (aproximadamente 2,6 veces el tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orin TTS v1.0.0 | No disponible (paquete ONNX de 192,4 MB) | No disponible (TTS; 8 pasos por defecto) | 31 | Apache 2.0 (sujeta a verificación de procedencia) | Hugging Face, ONNX Runtime |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un TTS multilingüe, existe riesgo de sesgos de pronunciación y prosodia dependientes del idioma y de los datos de entrenamiento no detallados.
- Riesgo de alucinación acústica o errores de pronunciación en textos fuera de dominio, aunque no se cuantifica en la documentación.
- La licencia Apache 2.0 está expresamente sujeta a verificación de procedencia del modelo y de los datos, lo que introduce una caveat para uso comercial en producción.
- El model-index marca los resultados como no verificados; los números de RTF y tamaño deben tratarse como declaraciones del autor.
- No se especifica longitud máxima de texto de entrada ni segmentación recomendada.
- El tamaño del repositorio (0,2 GB) y la falta de documentación sobre el decodificador y el dataset de entrenamiento limitan la reproducibilidad completa.
- No se documentan capacidades de clonación de voz ni de control fino de prosodia más allá de emoción, eventos acústicos y velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/iForge-Technologies/Orin-TTS
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
