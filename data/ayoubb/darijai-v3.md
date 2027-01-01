# ayoubb/darijai-v3

## Resumen

DarijAI V3 es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario ayoubb (que firma el proyecto como DarijAI), destilado a partir del modelo base CohereLabs/cohere-transcribe-2.0-nano. Su objetivo concreto es transcribir darija marroquí, incluyendo conversaciones con cambio de código entre darija, francés, inglés y español, un caso habitual en Marruecos que la mayoría de ASR multilingües genéricos resuelven mal.

La versión publicada en el repositorio es E1, un modelo ONNX cuantizado a 4 bits de aproximadamente 0,3 GB de peso total, pensado para inferencia en dispositivo (navegador con WebGPU o CPU con ONNX Runtime). Se archivó y desplegó el 15 de diciembre de 2026 y se subió a Hugging Face el 31 de diciembre de 2026.

Es relevante ahora porque demuestra que un ASR de darija utilizable cabe en ~294 MB descargables en un navegador y que puede ejecutarse sin servidor, algo poco común para una lengua de bajos recursos como la darija. El modelo no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base CohereLabs/cohere-transcribe-2.0-nano; transformador de audio a texto, detalles no publicados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio: clips de 0,25 a 35 s en el script de Python; la demo segmenta audio largo) |
| Tipos de cuantización | ONNX 4 bits (variante E1) |
| Idiomas soportados | ary (darija marroquí), ar, fr, en, es |
| Licencia | no disponible |
| Formato de pesos | ONNX (scripts de Python y JavaScript; la demo carga el encoder/decoder en WebGPU o WASM) |

## Arquitectura y entrenamiento

DarijAI V3 E1 es un fine-tune en dos pasos sobre CohereLabs/cohere-transcribe-2.0-nano: primero DarijAI V1, un ajuste de darija marroquí del modelo base de Cohere, y después la versión cuantizada a 4 bits en ONNX que constituye E1. La model card solo conserva el principio de la sección de entrenamiento, por lo que no se dispone del número de horas o tokens de entrenamiento, ni de la composición del dataset, ni de si se aplicó RLHF, DPO o refuerzo posterior.

La innovación técnica relevante no está en la arquitectura, sino en la cadena de despliegue: el repositorio incluye los pesos ONNX en `browser/` y los ficheros de soporte de la demo (motor `MoulsotNano` con `NanoEngine`, `transcribeFile`, detector de voz Silero v6 y runtime ONNX WebGPU/WASM). El pipeline decodifica el audio a 16 kHz mono, segmenta por detección de voz (Silero v6), ejecuta el encoder en WebGPU (con opción `encoder: "direct"`) o WASM y decodifica de forma voraz. El ejemplo de Python usa decodificación voraz simple, mezcla estéreo a mono, remuestrea a 16 kHz y **prescinde** del detector de voz, la segmentación de audio largo y los chequeos de repetición de la demo.

## Capacidades

- Transcripción automática de voz en darija marroquí (ary) con soporte de code-switching con francés, inglés y español.
- Selección automática de idioma (`language="auto"`) además de transcripción en arabe estándar (ar), francés (fr), inglés (en) y español (es).
- Ejecución en navegador mediante WebGPU o WASM (Chrome con WebGPU habilitado), con transcripción por segmentos conforme se van completando.
- Detección de voz integrada (Silero v6) en la demo para separar segmentos de habla y evitar pasos sobre silencio.
- Procesamiento de audio largo en la demo (por segmentacion en clips); el ejemplo de Python está restringido a clips de 0,25–35 s.
- Funciones de segmentación, chequeo de repeticiones y copia al portapapeles en la interfaz de la demo.
- No hay evidencia de soporte de tool calling, agentes, visión fuera de audio o modo de razonamiento.

## Casos de uso

- **Transcripción de notas de voz en WhatsApp**: el caso diseñado por el autor; un clip de 0,25 a 35 s se transcribe con `transcribe("voice.wav", language="auto")` en CPU vía ONNX Runtime, útil para crear un bot que archive o resuma mensajes de voz en darija sin enviar el audio a la nube.
- **Transcripción de reuniones con code-switching darija-francés**: el modelo está ajustado para alternar entre darija, francés, inglés y español, lo que permite transcribir conversaciones reales de oficina o comercio en Marruecos.
- **Atención al cliente por voz en el portal móvil**: al ejecutarse en el navegador con WebGPU, el modelo puede transcribir en cliente sin subir grabaciones a un servidor, lo que reduce el coste por llamada y los problemas de privacidad.
- **Subtítulos locales para contenido audiovisual**: la demo admite archivos de audio largos segmentados por Silero v6, y el modo `segment` emite cada línea conforme termina; es adecuado para videos de radio o entrevistas a partir de grabaciones de audio.
- **Estadísticas de telecomunicaciones o radio**: con las métricas publicadas (U Radio, 192 clips, WER 29,86 %; grabaciones telefónicas, 61 clips, WER 27,13 %) el modelo es útil para transcribir grabaciones de radio y telefonía a escala, aunque los errores son notables.
- **Integración en edición de audio en tiempo real**: el ejemplo JavaScript permite colocar la transcripción junto a un reproductor o editor local, reutilizando el modelo cargado entre archivos y sin instalar nada en el servidor.
- **Prototipos de ASR para investigadores en lenguas de bajos recursos**: el paquete ONNX + script de Python provide una referencia reproducible en CPU (Python 3.12, `onnxruntime==1.32.0`) para evaluar y ajustar darija contra el conjunto `DarijaCS-asr-eval`.

## Benchmarks y rendimiento

Los únicos datos de precisión publicados son del propio autor, en la demo (Chrome, WebGPU, idioma automático), sobre el conjunto DarijaCS-asr-eval (`Morocco-MITNRA-Labs/DarijaCS-asr-eval`):

| Conjunto | Grabaciones | Clips | WER |
|---|---:|---:|---:|
| DarijaCS, ambos subconjuntos | 466 | 11.151 palabras de referencia | 21,43 % |
| ↳ Probe | 109 | — | 23,02 % |
| ↳ Prism | 357 | — | 21,13 % |
| U Radio | 192 | — | 29,86 % |
| Grabaciones telefónicas | 61 | — | 27,13 % |

En DarijaCS, E1 produjo 2.390 ediciones de palabra sobre 11.151 palabras de referencia. Prueba adicional de números: de 45 clips con cifras, reprodujo las secuencias de dígitos en orden en 11; se cuenta como fallo si el número aparece escrito con palabras aunque el valor sea correcto. En 24 clips solo con música, generó texto en dos ocasiones. No hay comparativa publicada frente a otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM**: no disponible como cifra oficial; el modelo ocupa 0,3 GB en disco (≈294 MB de primera descarga en la demo). En ONNX 4 bits cabe con holgura en GPU de consumo con más de 1–2 GB libres.
- **GPU recomendadas**: cualquier GPU de consumo con WebGPU (RTX 4090, RTX 3080, RTX 4070, etc.) y, en el caso del navegador, también GPU integrada reciente; en servidor, CPU con ONNX Runtime es la alternativa documentada.
- **¿Cabe en GPU de consumo?**: sí, el tamaño de pesos (≈0,3 GB) es muy inferior al de cualquier GPU consumer, por lo que la limitación real es el soporte de WebGPU/WASM y la VRAM disponible para el encoder.
- **Opciones de despliegue**: ONNX Runtime 1.32.0 en Python (CPU), ONNX Runtime Web/WASM y WebGPU en navegador (Chrome con WebGPU), servidor local con `python3 -m http.server 8765 --bind 127.0.0.1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; el autor no publica medidas. El primer arranque en navegador descarga ≈294 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| DarijAI V3 (E1) | ASR ONNX 4 bits | no disponible | audio 0,25–35 s por clip en script | ary, ar, fr, en, es | no disponible | WER 21,43 % en DarijaCS |
| CohereLabs/cohere-transcribe-2.0-nano | ASR (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| DarijAI V1 | ASR fine-tune de darija | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Cohere Transcribe 2.0 Nano y la versión previa DarijAI V1 son los dos puntos de comparación citados por el autor; no se dispone de datos de parámetros, licencia ni benchmarks de ninguno de los dos en la información aportada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- **Licencia no disponible**: no se especifica la licencia del modelo, por lo que no se puede confirmar su uso comercial ni sus condiciones de redistribución; hay que consultar el repositorio antes de producción. Los ficheros del motor incluyen `LICENSE-earshot.txt` y `LICENSE-silero.txt` para componentes de terceros.
- **WER elevado**: 21,43 % global en DarijaCS, con picos de 29,86 % en U Radio y 27,13 % en grabaciones telefónicas; no es adecuado para transcripciones legales o médicas sin revisión humana.
- **Huecos concretos**: pierde voz bajita con frecuencia, falla en números (solo 11 de 45 clips de cifras reproducidos correctamente y se penaliza escribir cifras con palabras) y en 24 clips solo de música generó texto en 2 casos.
- **Alucinación en silencio o música**: el modelo puede emitir texto sin habla; el script de Python omite el detector de voz, la segmentación y los chequeos de repetición de la demo, por lo que hay que añadirlos por separado si se procesan audios largos.
- **Restricciones de formato**: el script de Python exige audio de 16 kHz mono y clips de 0,25 a 35 s, sin gestión de audio largo; la ejecución en navegador requiere Chrome con WebGPU y servir los tres directorios desde el mismo origen HTTPS (abrir el HTML desde disco impide cargar el worker).
- **Idiomas y code-switching**: aunque los tags declaran ary, ar, fr, en y es, la evaluación publicada es solo sobre darija; el rendimiento en español o inglés no está documentado.
- **Sesgos**: no disponibles en la información proporcionada.
- **Mantenimiento y tracción**: repositorio sin descargas ni likes y creado el 31 de diciembre de 2026; no hay un historial de versiones ni garantías de soporte más allá de la demo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ayoubb/darijai-v3
- Demo E1: https://darijai-v3.vercel.app/?model=e1
- Demo principal: https://darijai-v3.vercel.app/
- Script de Python (`darijai.py`): https://huggingface.co/ayoubb/darijai-v3/blob/main/darijai.py
- Conjunto de evaluación DarijaCS: https://huggingface.co/datasets/Morocco-MITNRA-Labs/DarijaCS-asr-eval
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
