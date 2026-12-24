# 0720xxz/XiJinping-RVC-GPT-SoVITS-TTS

## Resumen

XiJinping-RVC-GPT-SoVITS-TTS es un paquete de pesos de síntesis de voz (TTS) y clonación de voz publicado por el usuario 0720xxz el 16 de diciembre de 2026. Incluye dos sistemas distintos: un modelo GPT-SoVITS V2ProPlus (checkpoint GPT `wen3-e16.ckpt` de 16 épocas y pesos SoVITS `Xi_e12_s2292.pth` de época 12, paso 2292) y un modelo RVC v2, ambos entrenados para reproducir la voz de una figura pública real (Xi Jinping). El autor declara que el uso previsto es la investigación defensiva: detección de deepfakes, verificación de identidad de voz, antifraude y seguridad de contenidos.

El repositorio ocupa 5,4 GB e incluye, además de los pesos, paquetes de voz `.gsvm` para la aplicación móvil GSV Mobile 3.2.1 en Android (versión CPU y versión con aceleración NPU mediante `.qnn.gsvm`), muestras de audio de prueba y documentación de evaluación, entrenamiento y reproducibilidad. El modelo se entrenó con 1517 segmentos obtenidos por VAD de grabaciones públicas y anotados automáticamente con `funasr paraformer-zh`; la puntuación de similitud de voz medida con `resemblyzer` fue de 0,8206 de coseno, frente a una línea base intragrupo de 0,8962 con grabaciones reales de la misma persona.

Su relevancia es limitada pero ilustrativa: se trata de un ejemplo documentado de un pipeline de clonación de voz de dos etapas (GPT-SoVITS a 32 kHz para TTS y RVC a 48 kHz para conversión de voz) sobre corpus en chino, con artefactos empaquetados para despliegue en móvil. La disponibilidad real es prácticamente nula (0 descargas en el momento de la consulta) y el modelo no publica métricas de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (TTS autorregresivo + SoVITS) y RVC v2 (conversión de voz) |
| Parametros totales | No disponible (repositorio de 5,4 GB con pesos en `.pth`, `.ckpt` y `.gsvm`) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de síntesis de voz, no de texto) |
| Tipos de cuantizacion | No disponible; el paquete NPU `.qnn.gsvm` implica exportación a QNN, pero no se detalla la precisión |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), `.gsvm` y `.qnn.gsvm` (GSV Mobile) |
| Frecuencia de muestreo | 32 kHz en GPT-SoVITS; 48 kHz en RVC |
| Entrenamiento | 16 épocas GPT; época 12 / paso 2292 SoVITS |
| Hardware de entrenamiento | RTX 4090D 24 GB (5-8 GB usados); A800 80 GB en la fase RVC |
| Software de entrenamiento | torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0, librosa 0.10.2 |
| Datos de entrenamiento | 1517 segmentos (VAD), anotación con `funasr paraformer-zh` |

## Arquitectura y entrenamiento

El sistema combina dos modelos. GPT-SoVITS V2ProPlus es un pipeline de TTS zero-shot/few-shot formado por un modelo de lenguaje autorregresivo (GPT) que predice tokens semánticos de voz a partir de texto y una referencia acústica, y SoVITS, un modelo de voz basado en VITS que convierte esos tokens en audio a 32 kHz condicionado por un embedding de timbre. Encima se aplica RVC v2, un modelo de conversión de voz que transforma el audio generado a 48 kHz para acercar el timbre final al objetivo.

El entrenamiento se realizó sobre 1517 segmentos segmentados por VAD y etiquetados automáticamente con `funasr paraformer-zh`, una cifra pequeña para clonación de voz de alta fidelidad, coherente con la similitud final de 0,8206 frente a la línea base de 0,8962. El autor documenta configuración, épocas y problemas conocidos en `TRAINING_REPORT.md` y publica sumas SHA256, entorno e instrucciones de inferencia en `REPRODUCIBILITY.md`. No se menciona RLHF, DPO ni entrenamiento con realimentación humana; los checkpoints entregados son los de las épocas indicadas.

## Capacidades

- Síntesis de voz (TTS) en chino a partir de texto, condicionada por una referencia de audio.
- Clonación de voz con el timbre de un hablante concreto.
- Conversión de voz (RVC v2) a 48 kHz sobre audio fuente.
- Paquete de voz listo para GSV Mobile 3.2.1 en Android, con variante CPU (`Xi_e12.gsvm`) y variante NPU (`Xi_e12.qnn.gsvm`).
- Ajuste de velocidad de síntesis entre 0,70x y 0,85x en modo CPU; la variante QNN solo sintetiza a 1,0x.
- Uso defendido de verificación de audio y detección de deepfakes como referencia de artefactos sintéticos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada fuera de la referencia acústica.

## Casos de uso

- Detección de deepfakes: generar muestras sintéticas etiquetadas con esta voz para entrenar o validar clasificadores de audio falso en chino, donde los corpus de deepfake son escasos.
- Evaluación de sistemas de verificación de hablante: usar los pesos como clase positiva controlada en pruebas de `resemblyzer` u otros modelos de *speaker verification*.
- Investigación en seguridad de contenidos: analizar artefactos espectrales y temporales que deja GPT-SoVITS + RVC en audio de 32 y 48 kHz para construir detectores de fraude telefónico.
- Pruebas de marcas de agua y trazabilidad de audio: inyectar marcas y comprobar su supervivencia a la etapa RVC de conversión de voz.
- Demo móvil de auditoría: empaquetar los `.gsvm` en GSV Mobile 3.2.1 para mostrar en un dispositivo Android cómo se detecta audio sintético en local, sin depender de un servidor.
- Reproducibilidad de pipelines TTS: servir como caso de estudio documentado (informes de entrenamiento, evaluación y reproducibilidad) para equipos que montan un *stack* GPT-SoVITS + RVC con corpus pequeños en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la similitud de voz con `resemblyzer` (coseno 0,8206 en la versión v1 frente a 0,8962 de línea base con grabaciones reales). El autor califica su nivel de evidencia en "L2 → L3" dentro de su propio marco de evaluación.

## Requisitos de hardware

- Inferencia en PC con GPT-SoVITS V2ProPlus: el autor no da cifras de VRAM de inferencia; el entrenamiento ocupó 5-8 GB en una RTX 4090D 24 GB, por lo que cabe con holgura en GPU de consumo de 12 GB o superiores.
- Fase RVC v2: se entrenó en una A800 de 80 GB, pero no se indica el mínimo de VRAM para inferencia.
- GPU recomendadas: RTX 4090 / 4090D para GPT-SoVITS; A100, H800 o similares si se procesa por lotes. No hay datos de latencia ni de throughput.
- En móvil Android: GSV Mobile 3.2.1 con el paquete CPU `Xi_e12.gsvm` (requiere el archivo de tubería `Dplus_e16-pipeline.qnn.gsvm` para el modo NPU).
- Opciones de despliegue: GPT-SoVITS (escritorio), GSV Mobile 3.2.1 (Android). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Descarga del repo: 5,4 GB, con pesos en Git LFS en la copia de GitHub y archivos completos en Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Idioma principal | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| XiJinping-RVC-GPT-SoVITS-TTS | GPT-SoVITS V2ProPlus + RVC v2 (pesos) | MIT | Chino | Investigación defensiva | Repo de 5,4 GB; 0 descargas |
| GPT-SoVITS V2ProPlus (modelo base) | Framework TTS | MIT | Multilingüe | TTS zero-shot general | Ampliamente distribuido |
| RVC v2 (modelo base) | Conversión de voz | MIT | Multilingüe | Conversión de voz general | Ampliamente distribuido |
| XTTS v2 (Coqui) | TTS multilingüe con clonación | Coqui Public Model License | Multilingüe | TTS y clonación | Público en Hugging Face |

No se dispone de comparativas de rendimiento con estos modelos en la información proporcionada; las alternativas se listan por categoría y tipo de licencia, no por métricas.

## Limitaciones y advertencias

- El modelo clona la voz de una persona real. El propio autor prohíbe su uso para suplantación, fraude, falsificación de declaraciones, desinformación o cualquier fin ilegal, y se compromete a retirar el repositorio si el titular de los derechos lo solicita.
- Aunque el repo se publica con licencia MIT, la declaración de uso no forma parte formalmente de la licencia, según el propio autor: la responsabilidad legal de un uso indebido recae enteramente en quien lo haga.
- En la Unión Europea y en España son aplicables el Reglamento de IA (AI Act, obligaciones de transparencia para contenido sintético, artículos 50 y siguientes), el RD-ley 12/2021 sobre desinformación y, en China, las normas sobre contenido sintético profundo que exigen etiquetado visible de audio generado.
- El corpus de entrenamiento es pequeño (1517 segmentos) y la similitud de voz resultante (0,8206) queda por debajo de la línea base real (0,8962); la calidad puede degradarse en registros, volúmenes o emociones no presentes en los datos.
- Idioma único: chino. No se garantiza pronunciación correcta de texto en otros idiomas ni de números o entidades raras.
- La variante NPU de GSV Mobile solo soporta velocidad 1,0x; el resto de velocidades requiere el paquete CPU.
- No hay benchmarks públicos, ni métricas de inteligibilidad (WER/MOS), ni análisis de sesgos o artefactos de voz; el nivel de evidencia del propio autor es intermedio.
- El repositorio se creó y actualizó el 16 de diciembre de 2026 sin descargas registradas: es un artefacto sin validación independiente por parte de la comunidad.
- No debe emplearse en producción sin revisión legal, sin etiquetado del audio generado y sin consentimiento explícito del titular de la voz, que aquí no consta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0720xxz/XiJinping-RVC-GPT-SoVITS-TTS
- Árbol de archivos del repo: https://huggingface.co/0720xxz/XiJinping-RVC-GPT-SoVITS-TTS/tree/main
- Repositorio GitHub de documentación (referenciado en la model card): no disponible como URL directa
- Documentos citados en la model card: `MODEL_EVALUATION.md`, `TRAINING_REPORT.md`, `EVALUATION_REPORT.md`, `REPRODUCIBILITY.md`, `LICENSE`, `SHA256SUMS.txt`, `GSV-INDEX.md`, `GSV-SPEED.txt` (relativos al repo)
- Paper de GPT-SoVITS: no disponible en la información proporcionada
- Paper de RVC v2: no disponible en la información proporcionada
- Demos: no disponibles salvo los WAV de prueba dentro del repositorio
