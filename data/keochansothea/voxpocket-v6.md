# keochansothea/VoxPocket-v6

## Resumen

VoxPocket v6 (publicado como v6.3 en la model card) es un modelo de síntesis de voz (text-to-speech) de 0,89 B de parámetros y 44,1 kHz desarrollado por Ing Muyleang (keochansothea en Hugging Face), especializado en jemer (khmer) e inglés, incluyendo texto mixto jemer-inglés. Está afinado a partir de VoxCPM 1.5 de OpenBMB y se distribuye con licencia Apache-2.0.

Su valor diferencial es el clonado de voz sin transcripción: basta con subir un clip de audio de referencia limpio (sin necesidad de texto asociado) para generar voz en 11 estilos, incluyendo emoción y texto largo en una sola llamada mediante la utilidad `generate_long()`. Frente a VoxCPM2 (2,38 B), el modelo reporta un error medio de 2,7 % en clips cortos y 3,4 % en texto largo, con un factor de tiempo real de 0,28 y un pico de VRAM de 5,0 GB en una RTX 5090.

El modelo se entrenó con 1.256 horas de audio en jemer, inglés y mezcla de ambos, y es relevante para el ecosistema de TTS de bajo recurso, donde existen pocas alternativas abiertas de calidad para jemer con soporte de code-mixing y clonado de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune de VoxCPM 1.5; librería `voxcpm`, con VAE de audio `audiovae.pth`) |
| Parametros totales | 0,89 B (801.729.856 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; se recomienda hasta ~600 letras por llamada y `generate_long()` para textos mayores |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card reporta bf16 en PyTorch) |
| Idiomas soportados | Jemer (km) e inglés (en), incluido texto mixto jemer-inglés |
| Licencia | Apache-2.0 (con acceso restringido mediante formulario en el Hub) |
| Formato de pesos | safetensors (`model.safetensors`) + `audiovae.pth`, tokenizer y `config.json` |
| Frecuencia de muestreo | 44,1 kHz |
| Tamano del repositorio | 3,6 GB |
| Modelo base | openbmb/VoxCPM1.5 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base VoxCPM 1.5 ni del fine-tune. Los artefactos publicados indican que el pipeline incluye un modelo principal en `model.safetensors`, un VAE de audio (`audiovae.pth`) para la representación y reconstrucción de la señal, y un tokenizer con `config.json`. El repositorio incluye además código (`code/`) con el modo de referencia "solo clip de voz" necesario para el clonado sin transcripción, y el script `voxpocket_long.py` con `generate_long()` para síntesis de texto largo.

El entrenamiento se realizó sobre 1.256 horas de audio en jemer, inglés y habla mixta jemer-inglés, según el dataset público VoxPocket-TTS-Khmer-Data. La model card no especifica el número de tokens de texto, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La inferencia se evalúa con cfg 2,0, 10 pasos y semilla 0, y el autor aplica un reconocedor propio ("Sota") para medir el error de letras en los benchmarks.

## Capacidades

- Síntesis de voz en jemer, inglés y texto mixto jemer-inglés a 44,1 kHz.
- Clonado de voz sin transcripción: se aporta un clip de referencia limpio y el modelo replica la voz sin necesitar su texto.
- 11 estilos de habla, incluyendo control de emoción.
- Generación de texto largo en una sola llamada mediante `generate_long()` (10 párrafos de 320-475 letras en la evaluación publicada).
- Diseño de voz (voice design), según la evaluación de clips cortos.
- Inferencia en bf16 con PyTorch a través de la librería `voxcpm`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del clip de referencia para clonado.

## Casos de uso

- Audiolibros y narración en jemer: `generate_long()` permite sintetizar párrafos de 320-475 letras en una sola llamada con 0 frases omitidas en la evaluación de 174 frases, lo que lo hace adecuado para narración de contenidos largos sin fragmentación manual.
- Atención al cliente en jemer con voz de marca: el clonado sin transcripción permite registrar un clip de un locutor autorizado y generar respuestas habladas con esa voz en un flujo de IVR o asistente telefónico.
- Contenido educativo bilingüe: el soporte de code-mixing jemer-inglés (error del 3,1 % en la evaluación mixta) encaja con materiales didácticos que alternan términos técnicos en inglés dentro de frases en jemer.
- Doblaje y locución para vídeo corto: con 11 estilos y control de emoción, el modelo puede generar variantes de una misma frase para redes sociales y elegir la mejor toma sin regrabar.
- Accesibilidad y lectura de pantalla: la baja huella de memoria (2,0 GB tras carga, 5,0 GB de pico) permite desplegarlo en equipos modestos para leer contenido en voz alta en aplicaciones de accesibilidad en jemer.
- Prototipado de asistentes de voz en investigación: al estar bajo Apache-2.0 y con un modelo de 0,89 B, es viable ejecutar experimentos de TTS en una GPU de consumo y comparar estilos o referencias de voz de forma reproducible (cfg 2,0, 10 pasos, semilla fija).
- Generación de avisos y notificaciones de voz en aplicaciones: con hasta ~600 letras por llamada y un factor de tiempo real de 0,28, se pueden sintetizar mensajes cortos en tiempo casi real dentro de un backend.

## Benchmarks y rendimiento

Clips cortos (283 clips: 3 voces × 11 estilos × jemer/inglés/mixto, más diseño de voz). Error de letras medido con el reconocedor Sota:

| Modelo | Error medio | Perfectos | Clips malos | Inglés | Jemer | Mixto |
|---|---|---|---|---|---|---|
| VoxCPM2 | 6,5 % | 129 | 16 | 11,3 % | 0,8 % | 3,1 % |
| VoxPocket v6.1 | 2,3 % | 160 | 0 | 3,0 % | 0,3 % | 3,0 % |
| VoxPocket v6.2 | 4,0 % | 154 | 6 | 6,4 % | 0,4 % | 3,1 % |
| VoxPocket v6.3 | 2,7 % | 161 | 3 | 3,8 % | 0,3 % | 3,1 % |

Texto largo en una llamada (10 párrafos de 320-475 letras × 3 voces, 174 frases):

| Modelo | Error medio | Mediana | Frases omitidas |
|---|---|---|---|
| VoxCPM2 | 2,9 % | 2,6 % | 1 / 174 |
| VoxPocket v6.1 | 15,1 % | 13,9 % | 26 / 174 |
| VoxPocket v6.2 | 2,8 % | 2,4 % | 1 / 174 |
| VoxPocket v6.3 | 3,4 % | 2,5 % | 0 / 174 |

Longitud de texto por llamada (3 voces, RTX 5090), error de letras según número de letras:

| Letras | 50 | 100 | 200 | 400 | 600 | 800 | 1.000 |
|---|---|---|---|---|---|---|---|
| VoxCPM2 | 5,3 % | 4,7 % | 3,6 % | 1,9 % | 2,5 % | 12,3 % | 110 % |
| VoxPocket v6.2 | 4,7 % | 4,4 % | 2,5 % | 3,2 % | 3,4 % | 9,4 % | 83 % |
| VoxPocket v6.3 | 4,1 % | 4,1 % | 2,4 % | 2,6 % | 6,5 % | 37,5 % | 65 % |

Recursos en RTX 5090 con PyTorch bf16 y los mismos ajustes:

| Metrica | VoxPocket v6.3 | VoxCPM2 |
|---|---|---|
| Parametros | 0,89 B | 2,38 B |
| VRAM tras carga | 2,0 GB | 5,0 GB |
| VRAM pico en generacion | 5,0 GB | 24,1 GB |
| RAM pico | 6,3 GB | 10,7 GB |
| Tiempo de carga | 10 s | 18 s |
| Factor de tiempo real | 0,28 | 0,38 |

## Requisitos de hardware

- VRAM estimada: 2,0 GB tras la carga y 5,0 GB de pico durante la generación en bf16 (medido en RTX 5090).
- RAM: 6,3 GB de pico.
- GPU recomendadas: el autor reporta mediciones en RTX 5090; por huella de memoria (5,0 GB de pico) cabe en GPUs de consumo con 8 GB o más, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, con 5,0 GB de pico en bf16.
- Opciones de despliegue: la librería `voxcpm` con PyTorch (vía `snapshot_download` de Hugging Face) y el script `voxpocket_long.py`; la model card no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,28 (un 26 % más rápido que VoxCPM2, 0,38); tiempo de carga de 10 s. No se publican cifras de throughput en caracteres por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto por llamada | Error medio (clips cortos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxPocket v6.3 | 0,89 B | Jemer, inglés, mixto | ~600 letras seguras; `generate_long()` | 2,7 % | Apache-2.0 (acceso con formulario) | Hugging Face (`keochansothea/VoxPocket-v6`, `muyleanging/VoxPocket-v6`) |
| VoxCPM2 | 2,38 B | No detallado en la informacion | ~600 letras seguras | 6,5 % | No disponible | No disponible |
| VoxCPM 1.5 | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (`openbmb/VoxCPM1.5`) |
| VoxPocket v6.1 | 0,89 B | Jemer, inglés, mixto | No disponible | 2,3 % | Apache-2.0 | No disponible |

VoxCPM 1.5 es el modelo base del que deriva este fine-tune; VoxCPM2 es la alternativa de mayor tamaño contra la que el autor publica todos los benchmarks. VoxPocket v6.1 obtiene el mejor error medio en clips cortos (2,3 %), pero falla en texto largo (15,1 % de error y 26 de 174 frases omitidas), mientras que v6.3 prioriza la estabilidad en texto largo (0 frases omitidas).

## Limitaciones y advertencias

- Riesgo de alucinación y degradación en textos largos: todos los modelos comparados, incluido VoxCPM2, se degradan por encima de ~800 letras en una sola llamada; el error de v6.3 sube al 37,5 % con 800 letras y al 65 % con 1.000. Por encima de ~600 letras es necesario usar `generate_long()`.
- Idiomas limitados a jemer e inglés; no hay soporte documentado para otras lenguas.
- El clonado de voz sin transcripción exige un clip de referencia limpio (la model card menciona clips de 4 s como referencia), y el autor restringe su uso a voces con permiso explícito.
- Riesgo de uso indebido: la model card prohíbe expresamente suplantar identidades y generar audio engañoso; no se documentan mecanismos técnicos de marca de agua o detección.
- Licencia Apache-2.0, pero el acceso está condicionado a un formulario con compromisos de atribución ("VoxPocket, Ing Muyleang") y de uso ético; conviene revisar esas condiciones antes de integrarlo en producción.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- El autor es una única persona y el modelo tiene un historial de versiones con regresiones entre versiones (v6.1 a v6.2 empeora en clips cortos), por lo que se recomienda fijar la versión exacta en producción.
- El repositorio incluye código propio (`code/`, `voxpocket_long.py`) que debe añadirse al `sys.path`; no es un pipeline estándar de transformers.
- Los benchmarks son autoinformados por el autor con su propio reconocedor ("Sota") y un dataset privado, por lo que no son directamente comparables con métricas publicadas de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keochansothea/VoxPocket-v6
- Modelo base VoxCPM 1.5: https://huggingface.co/openbmb/VoxCPM1.5
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-v6-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data
- Dataset de benchmark: https://huggingface.co/datasets/muyleanging/VoxPocket-v6-Benchmark
- Vídeo demo: https://huggingface.co/spaces/muyleanging/VoxPocket-v6-Demo/resolve/main/media/voxpocket_v6_facebook.mp4
- Página de donaciones del autor: https://muyleanging.github.io/sota-web/#donate
