# Chrissstopher/witness

## Resumen
Witness es un paquete de modelos de texto a voz (TTS) empaquetado en formato propietario `.cbw` para el programa Witness, un reproductor y generador de voz que carga los pesos sin necesidad de PyTorch. El autor del repositorio, Chrissstopher, no ha entrenado ningún modelo: ha convertido y reorganizado los pesos de los modelos Chatterbox de Resemble AI (v2, v3, Turbo, Nano, variantes multilingües y Phonon 31M de Gradium) para que el programa Witness pueda leerlos. La relevancia de este repositorio es que agrupa en un único lugar los modelos base, los módulos de flujo, vocoder, codificador de voz y el watermarker Perth, con conversiones a Vulkan y Metal para ejecución en GPU de consumo.

Al tratarse de una redistribución de pesos existentes en un formato propio, las capacidades reales (idiomas, clonación de voz, calidad) provienen de los modelos Chatterbox subyacentes: arquitectura TTS autoregresiva con clonación por prompt, 23 idiomas en las variantes v2/v3 y watermark Perth integrado en la síntesis. El repositorio ocupa 28,2 GB y aloja múltiples archivos separados por componente (LM de texto a tokens de voz, flujo, vocoder, vocabulario, detector de voz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autoregresivo por componentes (LM de texto a tokens de voz, flow matching para espectrograma, vocoder neuronal); pesos en formato propio `.cbw` |
| Parametros totales | No disponible (suma de LM Chatterbox + flujo + vocoder + encoders de voz; no desglosados en la información) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | Pesos en 16 bits (t3.cbw); `t3-v3-split.cbw` y `metal/t3-v3-split.cbw` con números divididos en partes equivalentes para GPU Vulkan y Metal |
| Idiomas soportados | ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh (cobertura de 23 idiomas en v2/v3; variantes específicas para es-ES, es-MX-Latam, pt-BR, pt-PT, hi, zh-cmn) |
| Licencia | MIT para los archivos convertidos, con componentes bajo otras licencias (`mit-and-others`, detalle en LICENSES.txt); vocabulario de Turbo/Nano bajo Modified MIT |
| Formato de pesos | `.cbw` (formato propio de Witness); originales redistribuidos en safetensors, JSON y tokenizer |

## Arquitectura y entrenamiento
Witness no entrena modelos: empaqueta los pesos de Resemble AI Chatterbox (Chatterbox base, Turbo, Nano, y las variantes multilingües zh-cmn, pt-br, hi, es-es, es-mx-latam, pt-pt) y Phonon 31M de Gradium. Cada archivo `.cbw` corresponde a un componente del pipeline de síntesis: `t3` (transformador de texto a tokens de voz), `flow`/`flow_turbo` (modelo de flujo matching que convierte tokens de voz en espectrograma), `vocoder`/`vocoder-v3` (que convierte el espectrograma en audio), `voice`/`voice_turbo` (tokenizador de voz, encoder de hablante y encoder de voz para clonación por prompt) y `watermark`/`detector` (codificador y decodificador de Perth).

Las transformaciones aplicadas a los originales son estructurales, no de valores: reordenación de tensores, almacenamiento en 16 bits para el modelo inglés (`t3.cbw`), división de números en partes equivalentes para las variantes Vulkan/Metal, multiplicación de pesos y normas en el vocoder, y tablas precalculadas de transformada de Fourier y cambio de frecuencia de muestreo para el watermarker. No hay información disponible sobre los conjuntos de entrenamiento, número de tokens, ni procesos de alineación (RLHF/DPO) de los modelos base, porque el autor no los modifica.

## Capacidades
- Generación de voz a partir de texto (text-to-speech) en 23 idiomas.
- Clonación de voz mediante prompt de audio (lectura de un hablante desde una grabación a través del componente `voice`).
- Variantes específicas para español de España, español de Latinoamérica, portugués de Brasil, portugués de Portugal, hindi y mandarín.
- Modelos optimizados de tres tamaños: Chatbbox base, `turbo` (dos pasos de flujo, más rápido) y `nano` (menor tamaño).
- Aplicación automática de watermark Perth a toda la síntesis generada con Chatterbox.
- Detección de watermark mediante el componente `detector`.
- Generación por lotes y salida a WAV mediante la CLI de Witness (`witness "texto" -o salida.wav`).
- Ejecución en GPUs consumidoras mediante bins Vulkan y Metal (`t3-v3-split.cbw`).
- No incluye tool calling, agentes, razonamiento multietapa ni visión: es una suite puramente de síntesis de voz.

## Casos de uso
- Locución de audiolibros y narración de contenidos largos: el modelo TTS convierte capítulos de texto en audio con voz consistente; las variantes es-ES y es-MX-Latam permiten escoger variedad dialectal sin reentrenar.
- Atención telefónica y agentes de voz en local: integrando el pipeline las empresas pueden sintetizar respuestas en tiempo real sin depender de APIs de terceros, usando Turbo para baja latencia y Nano para dispositivos con poca VRAM.
- Audiolibros y podcast multilingües: la cobertura de 23 idiomas permite adaptar el mismo guion a múltiples mercados con un único despliegue y un archivo de voz por idioma.
- Accesibilidad para lectura de documentos: conversión de PDFs, correos y noticias a audio para personas con discapacidad visual, ejecutada íntegramente en la máquina del usuario.
- Prototipado de personajes y doblaje en videojuegos: clonación de voces desde muestras cortas y generación rápida de diálogos de prueba con el modelo Turbo.
- Verificación de integridad de audio en producción: el componente `detector.cbw` permite comprobar que una grabación salió de Chatterbox gracias al watermark Perth, útil para políticas anti-suplantación.
- Investigación sobre TTS sin PyTorch: el formato `.cbw` y los bins Vulkan/Metal facilitan la evaluación comparativa de los modelos Chatterbox en entornos minimalistas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MOS, WER ni comparativas de rendimiento de los archivos convertidos.

## Requisitos de hardware
- El repositorio ocupa 28,2 GB en total, pero cada ejecución solo carga los componentes necesarios (`t3*`, `flow*`, `vocoder*`, `voice*`, `watermark*`).
- Los bins `t3-v3-split.cbw` y `metal/t3-v3-split.cbw` están preparados para GPUs con Vulkan y para la GPU de Mac (Metal), lo que señala como objetivo principal hardware de consumo (Apple Silicon y tarjetas con Vulkan).
- Tamaño de VRAM por componente: no disponible. Al ser un TTS con LM tipo transformer y flujo, se espera uso inferior a una RTX 4090/RTX 3090 (24 GB) pero no hay cifra confirmada en la información.
- No se detalla compatibilidad con CUDA, vLLM, llama.cpp, Ollama ni TGI; el único runtime soportado es Witness (`witness get v3`).
- Latencia y throughput: no disponibles; la variante `flow_turbo` (dos pasos) sugiere un objetivo de mayor velocidad frente a `flow.cbw`.
- Los modelos originales safetensors de Resemble AI y Phonon pueden usarse con sus propias herramientas si el usuario prefiere un stack estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Witness (Chrissstopher) | Paquete TTS con T3 + flow + vocoder + watermark | 23 | MIT y otras | `.cbw` propio | Hugging Face, 0 descargas, 0 likes |
| Resemble AI Chatterbox (base original) | TTS con clonación de voz | 1 + variantes multilingües | MIT | safetensors | Hugging Face ResembleAI |
| Resemble AI Chatterbox Multilingual (v2/v3) | TTS multilingüe | 23 | MIT | safetensors | Hugging Face ResembleAI |
| Gradium Phonon 31M | TTS ligero | inglés (phonon-31m-en) | no disponible | safetensors | Hugging Face gradium |

El paquete Witness no aporta calidad propia: su utilidad frente a los originales es la unificación en un único formato y la disponibilidad de bins Vulkan/Metal para el runtime Witness. Para un despliegue estándar con Python, los repositorios de Resemble AI y Gradium son la opción preferente.

## Limitaciones y advertencias
- El código de Witness y los `.cbw` no son compatibles con el ecosistema PyTorch/Hugging Face `transformers`; para usarlos hay que instalar Witness desde el repositorio de GitHub del autor.
- No hay datos de entrenamiento, benchmarks ni evaluación de calidad publicados en el repositorio.
- La licencia es una combinación de MIT y otras (vocabularios bajo Modified MIT, componentes de Perth/MIT, redes de terceros señaladas en `LICENSES.txt`); antes de uso comercial hay que revisar el archivo de licencias completo para confirmar restricciones de cada componente.
- Todos los audios generados con Chatterbox llevan watermark Perth, lo que puede no ser deseable en algunos usos comerciales o de doblaje.
- Al no haber sido entrenado ni ajustado por Chrissstopher, los sesgos y la alucinación (pronunciación errónea, voces inestables) heredan los de los modelos base; no se documentan en el repositorio.
- El modelo es TTS: no procesa razonamiento, código ni contexto largo de texto, y no se especifica cobertura prosódica ni capacidad de control de emoción/estilo.
- El proyecto tiene 0 descargas y 0 likes, sin evidencia de adopción ni mantenimiento continuado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Chrissstopher/witness
- Archivo de licencias: https://huggingface.co/Chrissstopher/witness/blob/main/LICENSES.txt
- Programa Witness (GitHub): https://github.com/chris9154/witness
- Chatterbox (Resemble AI): https://huggingface.co/ResembleAI
- Whisperer de watermark Perth: https://github.com/resemble-ai/Perth
- Phonon (Gradium): https://huggingface.co/gradium
