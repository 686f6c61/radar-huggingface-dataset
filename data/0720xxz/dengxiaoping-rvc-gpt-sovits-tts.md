# 0720xxz/Dengxiaoping-RVC-GPT-SoVITS-TTS

## Resumen

Dengxiaoping-RVC-GPT-SoVITS-TTS es un paquete de clonación de voz publicado por el usuario 0720xxz que reproduce la voz del actor que interpreta a Deng Xiaoping en una serie de televisión china. Incluye dos familias de pesos complementarias: GPT-SoVITS V2ProPlus para síntesis de voz a partir de texto (TTS) y RVC v2 para conversión de voz. El repositorio ocupa 5,4 GB y también distribuye paquetes de voz `.gsvm` listos para cargar en la aplicación Android GSV Mobile 3.2.1, con variantes para CPU y NPU (QNN).

El autor declara explícitamente que el modelo está destinado a investigación defensiva: detección de deepfakes, verificación de identidad vocal, antifraude y seguridad de contenidos. La model card incluye informes de entrenamiento, evaluación y reproducibilidad, además de sumas SHA256. La relevancia de esta ficha radica en que sirve como caso de estudio de un modelo de voz clonada de una figura pública, con fines defensivos declarados, licencia MIT y documentación técnica sobre su entrenamiento.

El modelo solo trabaja con chino (zh), se entrenó con 1909 segmentos de audio (VAD y transcripción automática con funasr paraformer-zh), y alcanza una similitud de voz medida con resemblyzer de 0,8543 en la versión v1, frente a una línea base de 0,8977 para grabaciones reales de la misma persona.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (AR + VITS) y RVC v2 (conversión de voz) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto por fragmentos; el límite lo fija GPT-SoVITS) |
| Tipos de cuantización | no disponible (pesos `.pth` / `.ckpt` en precisión de entrenamiento; paquetes `.gsvm` optimizados para CPU y NPU/QNN) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), `.gsvm` (paquetes Android GSV Mobile) |

## Arquitectura y entrenamiento

El paquete combina dos sistemas. GPT-SoVITS V2ProPlus es un modelo de síntesis de voz que empareja un módulo autorregresivo de tipo GPT con un decodificador SoVITS de tipo VITS; genera características vocales a 32 kHz y las convierte en audio. Los pesos entregados son `drama-e16.ckpt` (16 epochs) y `Dplus_e16_s368.pth` (época 16, paso 368). Por su parte, RVC v2 aporta conversión de voz a 48 kHz, entrenada en una A800 de 80 GB, complementando al TTS en tareas de transformación de timbre.

El entrenamiento se realizó sobre una RTX 4090D de 24 GB, con un consumo de entre 5 y 8 GB, bajo torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0 y librosa 0.10.2. Los datos proceden de discursos públicos y grabaciones de la serie, segmentados con VAD y etiquetados automáticamente con funasr paraformer-zh, sumando 1909 segmentos (1517 en el conjunto de referencia de timbre). No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO): no disponible.

## Capacidades

- Síntesis de voz a partir de texto (TTS) en chino con la voz entrenada.
- Conversión de voz (voice-to-voice) mediante RVC v2 a 48 kHz.
- Clonación de timbre condicionada a un audio de referencia.
- Control de velocidad de habla en escritorio (recomendado 0,85×); el modo QNN solo admite 1,0×.
- Despliegue en escritorio con el entorno GPT-SoVITS y en Android con GSV Mobile 3.2.1 (CPU y NPU/QNN).
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio general, tool calling ni agentes: no disponible.

## Casos de uso

- Detección de deepfakes de voz: usar las muestras sintéticas del modelo como conjunto positivo etiquetado para entrenar o validar clasificadores de audio falso, aprovechando que se conoce exactamente la fuente y los parámetros de síntesis.
- Verificación de identidad vocal (antifraude): generar pruebas de ataque de suplantación específicas contra sistemas de reconocimiento de hablante y medir tasas de falsa aceptación.
- Evaluación de sistemas de marcas de agua y de detección de audio generado por IA: sintetizar audio con y sin marcas y comprobar la fiabilidad del detector.
- Investigación forense comparativa: reproducir la línea base de similitud (resemblyzer 0,8543 frente a 0,8977 real) para calibrar umbrales de autenticidad.
- Pruebas de plagio y desinformación en entornos controlados: validar la eficacia de moderación de contenidos en plataformas antes de producir contenido falso de forma maliciosa.
- Estudio académico sobre regulación de contenidos sintéticos: analizar el cumplimiento de requisitos de etiquetado de la normativa china de deep synthesis en un caso realista de figura pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la similitud de voz con resemblyzer: 0,8543 en la versión v1 del modelo, frente a un valor de referencia de 0,8977 en grabaciones reales de la persona.

## Requisitos de hardware

- Inferencia de escritorio: entrenamiento con RTX 4090D de 24 GB consumiendo 5-8 GB; la inferencia de GPT-SoVITS cabe en GPUs de consumo (se recomienda 6-8 GB VRAM o más para audio fluido, aunque no se aporta medida oficial).
- RVC v2 se entrenó en A800 de 80 GB; la inferencia de conversión es más ligera y viable en GPUs de consumo, sin cifras oficiales.
- Android: paquetes `.gsvm` específicos para CPU y NPU/QNN.
- Despliegue: entorno GPT-SoVITS para escritorio y GSV Mobile 3.2.1 para Android; vLLM, llama.cpp, Ollama y TGI no son aplicables a este tipo de modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dengxiaoping-RVC-GPT-SoVITS-TTS | TTS + conversión de voz (GPT-SoVITS + RVC) | chino | MIT | Hugging Face, 5,4 GB |
| GPT-SoVITS V2ProPlus base | TTS con la misma arquitectura | multilingüe | MIT | público |
| RVC v2 base | Conversión de voz | multilingüe | MIT | público |

El paquete es un fine-tune sobre estas dos bases; no se encontraron comparativas publicadas con otros modelos de clonación de figuras públicas. Datos faltantes: parámetros y contexto de las alternativas, no disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo reproduce la voz de una figura pública real; su uso para suplantación, fraude, fabricación de declaraciones o difusión de desinformación está prohibido explícitamente.
- Los audio sintetizados son deep synthesis; su publicación externa debe llevar etiquetado visible según la normativa china sobre contenido sintético, así como las normas equivalentes de la UE y de otros países.
- Restricción de idioma: solo chino.
- No disponible información sobre sesgos, tasas de alucinación de texto (el módulo de texto puede generar artefactos o prosodia incorrecta) ni métricas objetivas de inteligibilidad.
- Los entrenamientos usan material de discursos y series de televisión; el autor no representa a los titulares de derechos y se compromete a retirar el repositorio si la parte legitima lo solicita.
- Limitaciones conocidas en la entrega: el modo NPU/QNN solo sintetiza a 1,0× de velocidad; la documentación menciona un archivo incompleto excluido del repositorio.
- La licencia MIT no incluye la declaración de uso; su cumplimiento en productos comerciales exige una evaluación legal y de imagen, no disponible como garantía.
- El repositorio tiene 0 descargas y 1 like en Hugging Face: verificación externa insuficiente y sin avales de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/0720xxz/Dengxiaoping-RVC-GPT-SoVITS-TTS
- Documentación interna citada en la model card: `MODEL_EVALUATION.md`, `TRAINING_REPORT.md`, `EVALUATION_REPORT.md`, `REPRODUCIBILITY.md`, `SHA256SUMS.txt`, `GSV-INDEX.md`, `GSV-SPEED.txt`, `LICENSE`
- Repositorio de código: no disponible (se menciona un repositorio GitHub en el propio texto sin enlace explícito)
