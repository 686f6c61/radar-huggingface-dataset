# ArifiLabs/LavaSR-v2-GGUF

## Resumen

LavaSR v2 (GGUF) es una cuantizacion en formato GGUF del modelo LavaSR de Yatharth Sharma, un restaurador neuronal de ancho de banda para voz a 48 kHz de solo 14,07 millones de parametros. Lo publica ArifiLabs para su runtime nativo en C++20 sobre ggml, `llama-voice.cpp`, de modo que el modelo pueda ejecutarse sin Python y sin GPU. Su funcion es reconstruir las frecuencias altas (hasta 48 kHz) de audio de voz degradado o generado a menor frecuencia de muestreo, preservando el timbre del hablante original.

El repo ofrece dos pesos: `lavasr-v2-q8_0.gguf` (14,95 MiB) y `lavasr-v2-f16.gguf` (27,13 MiB, correlacion 0,99985 frente al original). Segun la model card, el Q8_0 alcanza 310,9x tiempo real en Vulkan y 153,8x en CPU pura con 0 MiB de VRAM, lo que lo situa como opcion de baja latencia para entornos de voz en tiempo real como asistentes domesticos o chats de voz, donde el coste computacional y la huella de memoria son criticos.

La relevancia actual del modelo radica en su tamano minimo y su licencia Apache-2.0, combinados con un rendimiento de decenas o cientos de veces tiempo real. No obstante, la propia model card anuncia que el runtime `llama-voice.cpp` sera sustituido por Sada, un motor Vulkan de audio, y que estos ficheros Q8_0 y Q5_0 quedaran marcados como archivo historico; el repositorio permanece online para no romper a usuarios de `llama-voice.cpp v0.7.3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta de restauracion de ancho de banda de voz (detalle de capas no disponible) |
| Parametros totales | 14.071.378 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (14,95 MiB), F16 (27,13 MiB) |
| Idiomas soportados | no disponible (procesa voz, independiente del idioma) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

LavaSR es una red neuronal compacta de 14,07 millones de parametros disenada para la restauracion de ancho de banda de senal de voz, es decir, para reconstruir las componentes de alta frecuencia de audio degradado o sintetizado a menor frecuencia de muestreo y llevar la salida a 48 kHz. La model card no detalla la arquitectura interna (tipo de capas, atencion, convolucion o hibridez) ni el dataset de entrenamiento, numero de tokens de audio, ni si hubo fases de refinado supervisado o preferencia. La cuantizacion realizada por ArifiLabs convierte el original a GGUF en C++20 sobre ggml, con un fichero F16 de referencia casi sin perdida (correlacion 0,99985) y un Q8_0 recomendado por defecto.

El runtime emplea la bandera `--tts-restore-cutoff-hz 8500` para limitar la reconstruccion por encima de 8,5 kHz y preservar el timbre del hablante clonado. La model card no indica tecnicas como decodificacion especulativa ni atencion lineal; el unico dato de rendimiento tecnico explicito es la velocidad de inferencia: 310,9x tiempo real en Vulkan (en caliente), 159,1x en arranque frio en GPU, y 153,8x en CPU pura en caliente (91,8x en frio).

## Capacidades

- Restauracion de ancho de banda de voz: reconstruye frecuencias altas para entregar audio a 48 kHz a partir de entradas de menor muestreo (por ejemplo, 24 kHz).
- Preservacion de timbre: la opcion `--tts-restore-cutoff-hz 8500` mantiene la identidad del hablante en el rango 0-8,5 kHz.
- Procesamiento audio-a-audio: entrada y salida en WAV, integrado en el pipeline de `llama-voice.cpp`.
- Inferencia en tiempo real: baja latencia (la model card menciona menos de 10 ms) y alto factor de tiempo real.
- Ejecucion sin Python: CLI nativa con descarga integrada de modelos.
- Compatibilidad con Vulkan y CPU pura, lo que permite despliegue en dispositivos sin GPU.
- No soporta tool calling, agentes, razonamiento de multiples pasos ni capacidades multilingues de texto, por ser un modelo de procesamiento de audio.

## Casos de uso

- Telefonia VoIP a 48 kHz: las llamadas llegan tipicamente a 8 o 16 kHz; LavaSR reconstruye el rango alto antes de la reproduccion o del archivado, mejorando la claridad percibida con menos de 10 ms de latencia.
- Post-procesado de TTS de 24 kHz: motores de sintesis que trabajan a 24 kHz pueden entregar voz percibida a 48 kHz pasando la salida por LavaSR sin cambiar de modelo TTS.
- Asistentes de voz en tiempo real: con 310,9x tiempo real en Vulkan y 0 MiB de VRAM, cabe en el mismo equipo que gestiona el reconocimiento y la sintesis, incluso en dispositivos sin GPU dedicada.
- Restauracion de archivos de audio historicos: grabaciones digitalizadas con ancho de banda limitado pueden recuperar frecuencias altas para archivo.
- Aplicaciones de domotica y smart-home: la model card apunta explicitamente a este escenario como el uso recomendado frente a alternativas de mayor fidelidad y mayor latencia.
- Mejora de audio en pipelines de podcast o grabacion amateur: audio capturado con microfonos de banda limitada puede enriquecerse antes de la mezcla final.
- Integracion en `llama-voice.cpp`: la CLI permite enlazar directamente sobre la salida de otros modelos de voz del proyecto (por ejemplo DPDFNet-8 48 kHz), como demuestra el ejemplo de la model card.

## Benchmarks y rendimiento

La model card no publica benchmarks en el sentido habitual (MMLU, HumanEval, etc.), pero si resultados operativos y metricas de calidad subjetiva con un ejemplo concreto:

| Metrica | Valor |
|---|---|
| Velocidad en Vulkan (caliente) | 310,9x tiempo real |
| Velocidad en Vulkan (frio) | 159,1x tiempo real |
| Velocidad en CPU (caliente) | 153,8x tiempo real |
| Velocidad en CPU (frio) | 91,8x tiempo real |
| Correlacion F16 vs. original | 0,99985 |
| VRAM en CPU | 0 MiB |
| Tiempo de procesado (ejemplo TTS 24 kHz a 48 kHz) | ~10 ms |

Ejemplo de audio reportado: entrada con ruido de ventilador a +5 dB (DNSMOS OVRL 1,08), tras DPDFNet-8 48 kHz Natural Mode v3 (DNSMOS OVRL 3,28) y tras DPDFNet-8 + LavaSR v2 (DNSMOS OVRL 3,29). La mejora atribuida a LavaSR en esa cadena es de 0,01 en DNSMOS OVRL, dentro del margen de medicion de dicha metrica. No hay comparativa cuantitativa con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada: 0 MiB en modo CPU; en GPU Vulkan, el Q8_0 de 14,95 MiB cabe en practicamente cualquier GPU con soporte Vulkan.
- GPU recomendadas: cualquiera con Vulkan (integrada o dedicada); no se citan modelos concretos como A100, H100 o RTX 4090, y por tamano son innecesarios.
- Cabe en cualquier GPU consumer actual y tambien en CPU exclusivamente (rendimiento de 153,8x tiempo real en caliente).
- Opciones de despliegue: `llama-voice.cpp v0.7.3` (CLI nativa con descarga integrada); no hay soporte documentado para vLLM, llama.cpp estandar, Ollama ni TGI, ya que el modelo es de audio y su runtime es especifico.
- Latencia y throughput estimados: menos de 10 ms por clip en el ejemplo TTS de 24 kHz a 48 kHz segun la model card; 310,9x tiempo real en Vulkan caliente y 153,8x en CPU caliente.
- Almacenamiento: 14,95 MiB (Q8_0) o 27,13 MiB (F16).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Muestreo | Enfoque | Runtime |
|---|---|---|---|---|---|---|
| LavaSR v2 (GGUF) | 14,07 M | GGUF | Apache-2.0 | 48 kHz | Restauracion de ancho de banda | llama-voice.cpp (Vulkan/CPU) |
| AP-BWE-GGUF | no disponible | GGUF | no disponible | no disponible | Restauracion de ancho de banda (fidelidad maxima) | llama-voice.cpp |
| Overtone-GGUF | no disponible | GGUF | no disponible | no disponible | Restauracion de ancho de banda (fidelidad maxima) | llama-voice.cpp |
| YatharthS/LavaSR (original) | 14,07 M | PyTorch | Apache-2.0 | 48 kHz | Restauracion de ancho de banda | Python |

La model card sugiere elegir LavaSR v2 cuando priman la latencia y el tamano (entorno en vivo), y AP-BWE-GGUF u Overtone-GGUF para mastering offline con maxima fidelidad. Los datos de parametros y licencia de estos dos ultimos no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al trabajar sobre senal de voz hereda las caracteristicas del dataset de entrenamiento original, no documentado.
- Riesgo de artefactos: la reconstruccion puede generar contenido de alta frecuencia no presente en la senal original, audible como siseo o "caramelo" en casos extremos; el cutoff a 8,5 kHz mitiga pero no elimina el riesgo.
- Gama de frecuencias: la model card solo reporta resultados a 48 kHz y con cutoff de 8,5 kHz; no hay datos sobre rendimiento con otras tasas de muestreo o contenido no vocal (musica, ruido).
- Licencia: pesos bajo Apache-2.0, pero el runtime `llama-voice.cpp` y los scripts de conversion de ArifiLabs usan MITNC-1.0, que no es Apache-2.0; quien integre el runtime deberia revisar esas clausulas.
- Deprecacion anunciada: la model card indica que `llama-voice.cpp` sera reemplazado por Sada (motor Vulkan de audio) y que los ficheros Q8_0 y Q5_0 quedaran como archivo historico; no se fija fecha, pero el aviso es explicito.
- Idiomas: no documentados; al ser un modelo de audio, no hay evaluacion por idioma.
- Integracion: no funciona con los runtimes LLM estandar (vLLM, Ollama, llama.cpp), solo con `llama-voice.cpp` (o el futuro Sada).

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- Modelo original: https://huggingface.co/YatharthS/LavaSR
- Repositorio del runtime: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion completa de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
