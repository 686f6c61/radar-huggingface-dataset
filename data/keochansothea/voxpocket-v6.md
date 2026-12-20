# keochansothea/VoxPocket-v6

## Resumen

VoxPocket v6.3 es un modelo de síntesis de voz (text-to-speech) de 0,89 mil millones de parámetros especializado en jemer (khmer) e inglés, incluyendo mezcla de código entre ambos idiomas. Lo desarrolla Ing Muyleang y se distribuye como un ajuste fino (fine-tune) del modelo base VoxCPM 1.5 de OpenBMB, publicado en Hugging Face bajo licencia Apache-2.0 con acceso controlado (gated) mediante formulario.

El modelo resuelve un problema concreto: la síntesis de voz de calidad en jemer, un idioma con recursos limitados en el ecosistema TTS open source, junto con la capacidad de clonar una voz a partir de un clip de audio sin necesidad de transcripción previa. Genera audio a 44,1 kHz y admite 11 estilos de habla, además de texto largo mediante una función auxiliar `generate_long()`.

Es relevante ahora porque demuestra que un modelo de menos de 1.000 millones de parámetros, entrenado con 1.256 horas de datos (jemer, inglés y mezcla), puede superar en precisión de transcripción a modelos casi tres veces más grandes como VoxCPM2 (2,38 B) en su caso de uso específico, con un consumo de VRAM pico de 5,0 GB frente a 24,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM (TTS neuronal con VAE de audio `audiovae.pth`); detalles internos no disponibles |
| Parametros totales | 801.729.856 (aproximadamente 0,89 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; en la practica admite hasta unas 600 letras por llamada y texto largo por párrafos con `generate_long()` |
| Tipos de cuantizacion | No disponible (pesos en bf16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Jemer (km) e inglés (en), incluida mezcla jemer-inglés |
| Licencia | Apache-2.0 (con acceso gated y condiciones de atribución) |
| Formato de pesos | safetensors (`model.safetensors`) + `audiovae.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de VoxCPM 1.5 (OpenBMB), una arquitectura de síntesis de voz que combina el modelo TTS con un VAE de audio (`audiovae.pth`) para generar audio a 44,1 kHz. El repositorio incluye código propio (`code/`) que añade el modo de clonación por clip de voz sin transcripción (voice-clip-only / reference mode), necesario para clonar una voz subiendo únicamente un audio de referencia limpio de 4 segundos o más.

El entrenamiento se realizó sobre 1.256 horas de audio que cubren jemer, inglés y habla mezclada jemer-inglés, según el dataset público VoxPocket-TTS-Khmer-Data del mismo autor. No se documentan en la información disponible detalles sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el modo de clonación sin transcripción y la función `generate_long()` para procesar texto largo en una sola llamada sin saltarse frases.

## Capacidades

- Síntesis de voz (text-to-speech) en jemer, inglés y mezcla de código jemer-inglés.
- Clonación de voz a partir de un clip de audio de referencia sin necesidad de transcripción.
- 11 estilos de habla, incluyendo control de emoción según las etiquetas del modelo.
- Generación de texto largo en una sola llamada mediante `generate_long()`.
- Salida de audio a 44,1 kHz.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del clip de referencia para clonación.
- Capacidades multilingües limitadas a los dos idiomas soportados (km, en).

## Casos de uso

- Atención al cliente en jemer: el modelo puede generar respuestas habladas en jemer o en jemer-inglés para usuarios de servicios bancarios o de telecomunicaciones, con clonación de una voz corporativa autorizada a partir de un clip de referencia.
- Audiolibros y narración de texto largo: usando `generate_long()`, se pueden narrar párrafos de 320-475 letras por llamada sin saltarse frases (0/174 frases omitidas en el benchmark del autor), adecuado para contenido editorial en jemer.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de lectura para personas con discapacidad visual que necesiten síntesis en jemer a 44,1 kHz con baja latencia (RTF de 0,28 en RTX 5090).
- Educación y aprendizaje de idiomas: generación de material de audio en jemer e inglés con mezcla de código para estudiantes bilingües, aprovechando los 11 estilos de habla.
- Doblaje y locución con voz personalizada: clonación de la propia voz del creador (con permiso) para generar locuciones en jemer sin grabar cada frase.
- Prototipado de asistentes de voz en local: con 2,0 GB de VRAM tras la carga y 5,0 GB de pico, se puede desplegar en una GPU de consumo para pruebas de integración en pipelines de voz.
- Generación de contenido para redes sociales: producción de clips de audio en jemer e inglés con control de emoción para vídeos cortos.

## Benchmarks y rendimiento

Los datos provienen del benchmark del propio autor, evaluado con su reconocedor de voz Sota (error de letra sin espacios ni puntuación) sobre 283 clips cortos (3 voces × 11 estilos × jemer/inglés/mezcla, más diseño de voz) y texto largo (10 párrafos de 320-475 letras × 3 voces, 174 frases), con los mismos ajustes (cfg 2.0, 10 pasos, seed 0).

| Modelo | Error medio (corto) | Perfectos | Clips malos | Inglés | Jemer | Mezcla |
|---|---|---|---|---|---|---|
| VoxCPM2 | 6,5% | 129 | 16 | 11,3% | 0,8% | 3,1% |
| VoxPocket v6.1 | 2,3% | 160 | 0 | 3,0% | 0,3% | 3,0% |
| VoxPocket v6.2 | 4,0% | 154 | 6 | 6,4% | 0,4% | 3,1% |
| VoxPocket v6.3 | 2,7% | 161 | 3 | 3,8% | 0,3% | 3,1% |

| Modelo | Error medio (largo) | Mediana | Frases omitidas |
|---|---|---|---|
| VoxCPM2 | 2,9% | 2,6% | 1/174 |
| VoxPocket v6.1 | 15,1% | 13,9% | 26/174 |
| VoxPocket v6.2 | 2,8% | 2,4% | 1/174 |
| VoxPocket v6.3 | 3,4% | 2,5% | 0/174 |

Barrido de longitud (letras por llamada, 3 voces, RTX 5090):

| Letras | 50 | 100 | 200 | 400 | 600 | 800 | 1.000 |
|---|---|---|---|---|---|---|---|
| VoxCPM2 | 5,3% | 4,7% | 3,6% | 1,9% | 2,5% | 12,3% | 110% |
| VoxPocket v6.2 | 4,7% | 4,4% | 2,5% | 3,2% | 3,4% | 9,4% | 83% |
| VoxPocket v6.3 | 4,1% | 4,1% | 2,4% | 2,6% | 6,5% | 37,5% | 65% |

Recursos (RTX 5090, PyTorch bf16):

| Metrica | VoxPocket v6.3 | VoxCPM2 |
|---|---|---|
| Parametros | 0,89 B | 2,38 B |
| VRAM tras carga | 2,0 GB | 5,0 GB |
| VRAM pico en generacion | 5,0 GB | 24,1 GB |
| RAM pico | 6,3 GB | 10,7 GB |
| Tiempo de carga | 10 s | 18 s |
| Real-time factor | 0,28 | 0,38 |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,0 GB tras la carga y 5,0 GB de pico en generación (medido en RTX 5090 con PyTorch bf16).
- GPU recomendadas: RTX 5090 (medición oficial); cualquier GPU con al menos 6 GB de VRAM debería ser suficiente dada la huella pico de 5,0 GB.
- Cabe en GPU de consumo: sí, con 6 GB o más de VRAM; no se documenta ejecución en CPU.
- Opciones de despliegue: librería `voxcpm` (incluida en el repositorio), PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: real-time factor de 0,28 en RTX 5090 (aproximadamente 26% más rápido que VoxCPM2 con RTF 0,38); tiempo de carga de 10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / longitud | Rendimiento (error medio corto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxPocket v6.3 | 0,89 B | Hasta ~600 letras por llamada; texto largo con `generate_long()` | 2,7% | Apache-2.0 (gated) | Hugging Face |
| VoxCPM2 | 2,38 B | Similar, falla por encima de ~800 letras | 6,5% | No disponible en la informacion | Hugging Face |
| VoxCPM 1.5 (base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (openbmb/VoxCPM1.5) |
| VoxPocket v6.1 | 0,89 B (misma arquitectura) | Similar | 2,3% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado con 1.256 horas de audio en jemer e inglés, el rendimiento fuera de esos idiomas no está evaluado.
- Riesgo de alucinación: en TTS se manifiesta como errores de pronunciación o frases omitidas; el modelo rompe por encima de unas 800 letras por llamada (error del 37,5% a 800 letras y 65% a 1.000 letras), por lo que se recomienda usar `generate_long()` para textos largos.
- Limitaciones de contexto o idioma: solo jemer e inglés (incluida mezcla); no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache-2.0, pero el acceso está controlado (gated) con condiciones: atribuir "VoxPocket, Ing Muyleang", clonar solo voces con permiso y no usarlo para suplantación ni audio engañoso.
- Caveats para producción: el autor indica que hasta unas 600 letras por llamada es seguro; el modelo requiere el código incluido en el repositorio (`code/`) para el modo de clonación sin transcripción; no se documentan cuantizaciones para reducir huella en hardware más limitado.

## Enlaces

- Hugging Face: https://huggingface.co/keochansothea/VoxPocket-v6
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
- Demo en Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-v6-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data
- Dataset de benchmark: https://huggingface.co/datasets/muyleanging/VoxPocket-v6-Benchmark
- Página de donaciones: https://muyleanging.github.io/sota-web/#donate
