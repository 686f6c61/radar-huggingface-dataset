# McSlyver/Kinky-Inkling

## Resumen

Kinky Inkling es una cuantización comunitaria del modelo `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 3.400 millones activos, publicada por el usuario McSlyver. El objetivo del autor es reducir los requisitos de despliegue del modelo original (unos 20 GB de pesos y 32 GB o más de RAM) hasta paquetes de 6,10 y 7,25 GiB que permiten ejecutar 128K de contexto en 16 GB de RAM en hardware de consumo, incluidos Mac con Apple Silicon, PC con Windows vía OpenCL y dispositivos Android con GPU Adreno o Mali.

La ficha se centra en la cuantización y en el motor de inferencia propio que la acompaña (denominado Kinkling Chat), no en el modelo base. El autor reporta mejoras sustanciales frente al modelo sin modificar en una evaluación de 110 prompts retenidos, principalmente por la eliminación de bucles de razonamiento ("thinking loops") mediante un modo de razonamiento controlado. Los pesos se distribuyen con licencia Apache 2.0, mientras que el motor de inferencia incluido se publica bajo AGPL 3.0.

Es relevante ahora porque demuestra que un MoE de 26B con contexto de 128K puede ejecutarse de forma totalmente offline en hardware móvil y de gama media, algo poco habitual. La información disponible proviene íntegramente de la model card del autor; no hay resultados de benchmarks independientes ni verificación externa de las cifras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini), con decodificación especulativa MTP |
| Parámetros totales | 26.400 millones (modelo base) |
| Parámetros activos | 3.400 millones (5.400 millones efectivos con bucle) |
| Longitud de contexto | 128K (hasta 131.072 tokens en el pack de 6,10 GiB; 16.384 por defecto en el de 7,25 GiB según el ejemplo de arranque) |
| Tipos de cuantización | Packs propietarios `fuxmul` (7,25 GiB) y `fuxsmall` (6,10 GiB), formato `.astca` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Pesos Apache 2.0; motor AGPL 3.0 (licencia compuesta `apache-2.0-weights-agpl-3.0-engine`) |
| Formato de pesos | `.astca` (formato propio del motor), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.400 millones de parámetros totales y 3.400 millones activos, según los datos de la model card. La cuantización no altera la arquitectura, sino que reduce la precisión de los pesos a dos packs (`fuxmul` de 7,25 GiB y `fuxsmall` de 6,10 GiB) en un formato propietario `.astca` que requiere el motor incluido para su carga. El motor incorpora decodificación especulativa nativa basada en MTP (multi-token prediction), lo que explica los ratios de decodificación reportados en hardware de consumo.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO. La model card de la cuantización tampoco documenta el proceso de calibración ni los métodos exactos de cuantización empleados. La innovación destacable es el control del razonamiento: el autor introduce un modo "Thinking OFF" y un modo por defecto llamado TRIZ que, según sus mediciones, elimina los bucles de razonamiento y reduce el tiempo de pared sin sacrificar precisión.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos con modo de pensamiento controlable (etiquetas think, con conmutador para desactivarlas).
- Resolución de problemas matemáticos y de lógica (evaluado con GSM8K y "Logic Traps" en la model card).
- Generación de código (evaluado con HumanEval).
- Comprensión lectora y conocimiento general (ARC-C, HellaSwag, MMLU 5-shot).
- Recuperación de información en contexto largo: 128K tokens verificados con prueba de aguja en pajar (NIAH) en 16 GB de RAM.
- Decodificación especulativa MTP para acelerar la inferencia.
- Ejecución offline en escritorio y Android mediante la aplicación Kinkling Chat.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente conversacional offline en móvil: la aplicación Kinkling Chat (APK de 317 KiB más pesos) permite conversaciones multi-turno sin conexión en tablets Android de 12 GB, útil en entornos sin red o con requisitos de privacidad.
- Procesamiento de documentos largos en portátil: con 128K de contexto verificado en 16 GB de RAM, se pueden resumir o consultar contratos, informes o código extenso en un MacBook o PC sin GPU dedicada.
- Generación de código en local para desarrolladores: el modelo cubre HumanEval en las evaluaciones del autor y puede integrarse en editores o scripts de automatización en máquinas de gama media.
- Razonamiento matemático y lógico asistido: el modo TRIZ por defecto reduce los bucles de razonamiento, lo que lo hace adecuado para resolver problemas paso a paso con menor latencia.
- Despliegue en hardware embebido o de bajo consumo: los packs de 6,10 GiB caben en dispositivos con 12 GB de RAM y GPU integrada (Adreno 740, Mali-G78), habilitando asistentes en kioscos, vehículos o equipos industriales.
- Evaluación e investigación de cuantización: sirve como caso de estudio reproducible de cuantización extrema de un MoE de 26B con motor propio y métricas de velocidad y precisión publicadas.
- Prototipado rápido sin infraestructura cloud: al ejecutarse en Windows con OpenCL y en Apple Silicon con Metal, permite probar ideas sin aprovisionar GPUs en la nube.

## Benchmarks y rendimiento

Datos reportados por el autor sobre 110 prompts retenidos (ARC-C, GSM8K, HumanEval, Logic Traps, HellaSwag, MMLU 5-shot), `hard_think_cap = 0`, `max_tokens = 1280` (1024 en HellaSwag y MMLU):

| Configuración | Pack (hardware) | Puntuación | Bucles de razonamiento | Tiempo |
|---|---|---|---|---|
| Vanilla (`effort=high`, `T=0.0`) | 7,25 GiB (M1 Pro) | 83/110 (75,5 %) | 21/110 | 2.583 s |
| Kinky (Thinking OFF, `T=0.0`) | 7,25 GiB (M1 Pro) | 92/110 (83,6 %) | 0/110 | 837 s (3,09×) |
| Kinky (TRIZ por defecto, `T=0.0`) | 7,25 GiB (M1 Pro) | 98/110 (89,1 %) | 0/110 | 1.576 s (1,64×) |
| Kinky (TRIZ por defecto, `T=0.0`) | 6,10 GiB (Radeon 890M) | 92/110 (83,6 %) | 0/110 | 1.277 s |

Muestreo oficial (`T=0.6`, `top_p=0.95`, N=36 en GSM8K, HumanEval y Logic Traps, pack de 7,25 GiB en M1 Pro): Vanilla 28/36 (77,8 %, 7 atascados) frente a Kinky 34/36 (94,4 %, 0 atascados, 1,72× más rápido).

Velocidad y contexto en hardware físico:

| Dispositivo (RAM · backend) | Pack | Decodificación corta | Pico | Prefill | NIAH verificado |
|---|---|---|---|---|---|
| Apple M1 Pro (16 GB · Metal) | 7,25 GiB | 40,4 tok/s | 46,2 tok/s | 110,0 tok/s | 128K PASS (13,1 tok/s) |
| Windows PC (Radeon 890M · 32 GB · OpenCL) | 7,25 GiB | 34,3 tok/s | 39,4 tok/s | 119,9 tok/s | 128K PASS (16,7 tok/s) |
| Windows PC (Radeon 890M · 32 GB · OpenCL) | 6,10 GiB | 37,0 tok/s | 44,0 tok/s | 87,1 tok/s | no disponible |
| Galaxy Tab S9 (Adreno 740 · 12 GB · Android) | 6,10 GiB | 8,2 tok/s | 9,6 tok/s | 16,1 tok/s | 16K PASS (6,6 tok/s) |
| Galaxy S21 Ultra (Mali-G78 · 16 GB · Android) | 6,10 GiB | 5,2 tok/s | 5,7 tok/s | 7,9 tok/s | no disponible |
| Galaxy S21 Ultra (Mali-G78 · 16 GB · Android) | 7,25 GiB | 4,3 tok/s | 6,4 tok/s | 10,1 tok/s | 8K PASS (3,6 tok/s) |

Estos resultados no han sido verificados de forma independiente y proceden exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM/RAM: 16 GB de RAM para el pack de 7,25 GiB con 128K de contexto en Apple Silicon; 12 GB en tablets Android para el pack de 6,10 GiB; 32 GB en el PC Windows probado con Radeon 890M.
- GPU recomendadas: Apple Silicon (M1 Pro y superiores, backend Metal), GPU integradas AMD Radeon 890M (OpenCL), Adreno 740 y Mali-G78 en Android. No se documentan requisitos para A100, H100 ni RTX 4090, ni se menciona soporte CUDA.
- Cabe en GPU de consumo: sí, en iGPU y SoC de consumo; no se especifica compatibilidad con GPU dedicadas NVIDIA.
- Opciones de despliegue: motor propio Kinkling Chat con binarios precompilados para Metal (`.dylib`) y OpenCL (`.dll`), más aplicación Android (`KinklingChat.apk`, alineada a páginas de 16 KB, Android 12–16). Requiere Python 3.10 o superior y los paquetes `numpy` y `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 4,3 y 46,2 tok/s en decodificación según dispositivo y pack; prefill de 7,9 a 119,9 tok/s. En el pack de 7,25 GiB sobre M1 Pro, el modo TRIZ reduce el tiempo de pared a 1,64× frente al modelo vanilla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kinky Inkling (esta ficha) | 26,4B totales / 3,4B activos | 128K | Apache 2.0 (pesos) + AGPL 3.0 (motor) | Hugging Face, ejecución local en escritorio y Android |
| Inkling-2-Mini (modelo base) | 26,4B totales / 3,4B activos | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; no se han incluido cifras de terceros para no inventar datos.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Los benchmarks proceden del propio autor, con N=110 y sin verificación independiente; deben tomarse como indicativos.
- El formato de pesos `.astca` es propietario y requiere el motor incluido; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- La licencia es compuesta: los pesos son Apache 2.0, pero el motor de inferencia es AGPL 3.0, lo que impone obligaciones de copyleft si se modifica o se distribuye el motor en un servicio de red.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; el modelo base tampoco los detalla en la información disponible.
- El contexto máximo práctico depende del pack y del dispositivo: en un Galaxy S21 Ultra con el pack de 7,25 GiB solo se verificaron 8K, y con el de 6,10 GiB en el mismo dispositivo no hubo prueba NIAH.
- El tono y el nombre del repositorio ("Kinky") son informales y pueden no ser adecuados para entornos corporativos; conviene evaluar la idoneidad antes de desplegarlo en producción.
- No se documenta soporte de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines de automatización complejos.
- El modelo se publicó en diciembre de 2026 y cuenta con muy pocas descargas (6) y ningún "like", por lo que la comunidad de usuarios y el soporte son mínimos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/McSlyver/Kinky-Inkling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia compuesta: https://huggingface.co/McSlyver/Kinky-Inkling/blob/main/LICENSING.md
- Benchmarks del autor: https://huggingface.co/McSlyver/Kinky-Inkling/tree/main/benchmarks
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
