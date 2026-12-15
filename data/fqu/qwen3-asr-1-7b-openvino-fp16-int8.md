# FqU/Qwen3-ASR-1.7B-OpenVINO-FP16-INT8

## Resumen
Qwen3-ASR-1.7B-OpenVINO-FP16-INT8 es una conversión comunitaria a OpenVINO IR del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B de Alibaba (Qwen). El autor, FqU, publica los grafos OpenVINO y los tokenizadores necesarios para transcripción offline mediante la aplicación BRT ArcVoice V3, manteniendo el codificador de audio en FP16 y aplicando compresión asimétrica de pesos INT8 (NNCF) al decodificador de texto.

El paquete está pensado para ejecución local en hardware Intel (CPU, iGPU o GPU Arc) sin necesidad de PyTorch en tiempo de inferencia, usando OpenVINO GenAI. Con 2,4 GB en el repositorio y licencia Apache 2.0, es una alternativa ligera para transcripción en escritorio. No se ha publicado ninguna evaluación comparativa de precisión: el autor solo indica una prueba de humo con voz rusa corta en una Intel Arc B580 bajo Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en Qwen3-ASR (codificador de audio + decodificador de texto), exportado a OpenVINO IR |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Codificador de audio en FP16; decodificador de texto con compresión de pesos INT8 asimétrica (NNCF). No se aplicó cuantización adicional |
| Idiomas soportados | No disponibles en la ficha; la model card remite a la del modelo original para cobertura de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (grafos .xml/.bin) y tokenizadores; incluye archivo SHA256SUMS para verificación |

## Arquitectura y entrenamiento
El modelo base Qwen3-ASR-1.7B pertenece a la familia Qwen3-ASR de Alibaba, orientada a reconocimiento automático del habla. La conversión mantiene el codificador de audio en precisión FP16 y comprime únicamente los pesos del decodificador de texto a INT8 asimétrico mediante NNCF 3.4.0, según los metadatos archivados en el IR. El export se realizó con Optimum Intel 2.2.0.dev0+4f1a926.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La revisión exacta del checkpoint original de Qwen3-ASR-1.7B utilizada para la conversión es desconocida según el propio autor. Todos los archivos del repositorio coinciden con los checksums de ArcVoice V3.

## Capacidades
- Reconocimiento automático del habla (transcripción de audio a texto) offline.
- Configuración de idioma explícita en la generación (`config.language`, por ejemplo "Russian").
- Soporte de contexto léxico o prompt de dominio (`config.context`) para sesgar la transcripción hacia nombres propios y términos técnicos.
- Entrada de audio en muestras mono de 16 kHz en float32.
- Ejecución mediante OpenVINO GenAI (versión probada: 2026.4.1.0) sobre dispositivos Intel (CPU, GPU).
- Integración con la aplicación de escritorio BRT ArcVoice V3.
- No se documentan capacidades de visión, tool calling, agentes ni modo de razonamiento en la información disponible.

## Casos de uso
- Transcripción de reuniones y notas de voz en escritorio: el pipeline `ASRPipeline` de OpenVINO GenAI procesa audio mono a 16 kHz localmente, sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Subtitulado de vídeo o pódcasts en local: el modelo puede alimentar un pipeline que convierta audio a texto y genere subtítulos, aprovechando la ejecución en GPU Intel para procesar lotes de segmentos.
- Dictado por voz en aplicaciones de productividad: la API de generación permite fijar el idioma y un contexto léxico con nombres de personas o términos del sector, reduciendo errores en dominios concretos.
- Transcripción de audio técnico con jerga específica: el parámetro `config.context` permite sesgar el decodificador hacia vocabulario como "OpenVINO" o "PipeWire", útil en grabaciones de soporte o formación técnica.
- Procesamiento por lotes de archivos de audio en servidores con CPU Intel: al estar en formato OpenVINO IR, el modelo se despliega sin dependencias de PyTorch y puede integrarse en servicios backend que ya usen OpenVINO.
- Prototipado de asistentes de voz locales: combinado con un TTS y un LLM pequeño, sirve para construir asistentes de voz totalmente offline en equipos con GPU Arc o CPU Intel.
- Verificación de integridad en despliegues: el repositorio incluye SHA256SUMS, lo que permite validar los artefactos antes de desplegarlos en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que solo realizó una prueba de humo con voz rusa corta en una Intel Arc B580 bajo Linux y que no ejecutó ninguna evaluación comparativa de precisión.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el repositorio ocupa 2,4 GB; con el codificador en FP16 y el decodificador en INT8, la huella en memoria debería situarse en torno a 2-3 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: el autor probó el modelo en una Intel Arc B580; al ser OpenVINO IR, es compatible con CPU Intel, iGPU y GPUs Intel Arc. No hay datos de rendimiento en GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU Intel Arc y en CPUs Intel modernas con suficiente RAM; no se confirma compatibilidad con GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.ASRPipeline`), aplicación BRT ArcVoice V3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se menciona que la prueba de humo se realizó con audio corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-OpenVINO-FP16-INT8 (este) | 1,7B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, conversión comunitaria |
| Qwen/Qwen3-ASR-1.7B (original) | 1,7B | No disponible | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Hugging Face, oficial |
| Whisper de OpenAI (tamaños pequeños/medios) | 39M-1,5B | 30 s de audio por ventana | Benchmarks públicos en WER multilingüe | MIT (según versión) | Hugging Face, ampliamente disponible |

La comparación con Whisper es orientativa: no se dispone de datos de precisión del modelo Qwen3-ASR-1.7B en esta ficha, por lo que no puede establecerse una comparación cuantitativa. Frente al modelo original de Qwen, esta versión añade la conversión a OpenVINO IR y la compresión INT8 del decodificador, a cambio de no documentar la revisión exacta del checkpoint fuente.

## Limitaciones y advertencias
- No existe evaluación comparativa de precisión publicada; el autor recomienda verificar nombres, números y términos técnicos antes de confiar en la transcripción.
- La revisión del checkpoint original de Qwen3-ASR-1.7B es desconocida, lo que dificulta reproducir exactamente el proceso de conversión.
- La cobertura de idiomas no se detalla en esta ficha; debe consultarse la model card del modelo original.
- La prueba de humo se limitó a voz rusa corta en una Intel Arc B580 bajo Linux; no hay evidencia de rendimiento en otros idiomas, plataformas o duraciones de audio.
- La compresión INT8 del decodificador puede introducir degradación de precisión frente al modelo en FP16; no se cuantifica en la información disponible.
- Dependencia de OpenVINO GenAI 2026.4.1.0 y de la aplicación BRT ArcVoice V3 para el flujo documentado; no hay integraciones con otros runtimes.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FqU/Qwen3-ASR-1.7B-OpenVINO-FP16-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio BRT ArcVoice: https://github.com/root-keeper/BRT-ArcVoice
