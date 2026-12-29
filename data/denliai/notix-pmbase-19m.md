# DENLIAI/Notix-PMbase-19M

## Resumen
Notix-PMbase-19M (también denominado NOTEIX-PMbase-20M en la model card) es un modelo generativo de música para piano que transforma descripciones textuales en inglés en archivos MIDI. Lo desarrolla DENLIAI y se publica bajo licencia MIT en Hugging Face con el pipeline `text-to-audio`. El modelo está pensado para entornos con pocos recursos: con 19,5 millones de parámetros cabe en una GPU de consumo e incluso puede ejecutarse en CPU.

Se trata de un transformer decoder-only de 6 capas, dimensión de embedding 512, 8 cabezas de atención y dimensión feed-forward 2048, con una longitud de contexto de 512 tokens. La salida se representa mediante el tokenizador REMI de MIDI (vocabulario de 422 tokens) y el texto de entrada se codifica a nivel de carácter. El modelo se entrenó sobre el dataset MAESTRO v3.0.0, orientado a interpretaciones de piano clásico.

Su relevancia actual radica en que demuestra que la generación condicional de música simbólica (texto a MIDI) es viable con modelos de menos de 20 millones de parámetros, lo que facilita su uso educativo, la experimentación rápida y el despliegue en equipos modestos. La contrapartida es una calidad y duración limitadas: según el autor, genera fragmentos de entre 33 segundos y 1 minuto y puede producir notas incoherentes en piezas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 19.494.912 (aprox. 19,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia: 706; longitud máxima de texto: 192) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch fp32/fp16 estándar; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`, `latest.pt`); tokenizador REMI en JSON (`remi_tokenizer.json`) |

Otros parámetros de la arquitectura: dimensión de embedding 512, 6 capas transformer, 8 cabezas de atención, dimensión feed-forward 2048. Tokenizador MIDI REMI con vocabulario de 422 tokens, rango de pitch 21-109, resolución de beat 8 y 4, 32 niveles de velocity, tempo 40-250 BPM, soporte de compás, pedal de sustain y silencios.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only autoregresivo de 19,5 M de parámetros. La entrada de texto se procesa mediante una codificación a nivel de carácter (el mapa `char_to_id` debe recuperarse tal como se usó durante el entrenamiento), y la salida musical se serializa con el tokenizador REMI de `miditok` (versión 3.0.6 en el entorno de ejecución documentado). La generación es autoregresiva token a token sobre el vocabulario REMI de 422 entradas.

El entrenamiento se realizó sobre el dataset `projectlosangeles/maestro-v3.0.0` (MAESTRO v3.0.0), compuesto por interpretaciones de piano clásico. La model card indica que el entrenamiento se llevó a cabo en Google Colab con una GPU Tesla T4 de 14,56 GB. No se documentan el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; la condicionalidad texto-MIDI parece aprenderse directamente a partir de pares texto-MIDI derivados de MAESTRO. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de música de piano en formato MIDI a partir de descripciones textuales en inglés.
- Generación de melodías nuevas e independientes (no es un modelo de continuación sobre audio existente, sino condicional sobre texto).
- Control de la creatividad mediante muestreo: temperatura, Top-K, Top-P, penalización de repetición y bloqueo de n-gramas repetidos.
- Generación de múltiples variaciones de una misma petición (por defecto 3 en el estudio documentado).
- Salida MIDI editable y conversión posterior a WAV (FluidSynth) y MP3 (FFmpeg).
- Reproducción directa del audio en Google Colab.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; tampoco visión ni audio de entrada.
- Capacidad multilingüe limitada al inglés; la model card recomienda explícitamente usar prompts en inglés.

## Casos de uso
- Prototipado educativo de generación musical: usar el modelo en un cuaderno de Colab para que estudiantes de música o de machine learning exploren cómo un transformer decoder-only aprende a mapear descripciones textuales a eventos MIDI, dado su tamaño reducido y su licencia MIT.
- Generación de ideas melódicas para compositores: introducir una descripción (por ejemplo, "emotional solo piano with gentle harmonies") y obtener tres variantes MIDI que el compositor puede editar en un DAW, aprovechando el control de temperatura y Top-P para ajustar la diversidad.
- Música de fondo para vídeos cortos o demos: generar clips de 30-60 segundos, convertir MIDI a WAV con FluidSynth y a MP3 con FFmpeg, y usarlos como banda sonora provisional en vídeos de menos de un minuto, donde la duración limitada del modelo no es un problema.
- Pruebas de infraestructura de pipelines texto-a-MIDI: integrar el modelo en un flujo de CI/CD que verifique que el checkpoint carga, que el tokenizador REMI produce secuencias válidas y que la conversión a audio funciona en un entorno limpio (Colab o contenedor con Python 3 y PyTorch).
- Aumento de datos sintéticos para investigación musical: generar pares texto-MIDI adicionales a partir de prompts variados para entrenar o evaluar modelos de etiquetado musical o de recuperación texto-MIDI, teniendo en cuenta que el modelo solo cubre piano y el estilo clásico de MAESTRO.
- Demostraciones interactivas en entornos sin GPU: al tener 19,5 M de parámetros, el modelo puede ejecutarse en CPU en un portátil, lo que permite desplegar una demo ligera de generación de piano a partir de texto sin infraestructura de GPU.
- Evaluación de estrategias de muestreo: servir como banco de pruebas para comparar temperatura, Top-K, Top-P, penalización de repetición y no-repeat n-gram en un modelo pequeño y determinista antes de aplicar esas configuraciones a modelos musicales más grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (FAD, precisión de pitch, similitud con MAESTRO, etc.) ni comparaciones cuantitativas con otros modelos; solo afirma cualitativamente que el modelo puede generar notas incoherentes en piezas largas y que su rango de generación práctica es de 33 segundos a 1 minuto.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (19,5 M de parámetros, aprox. 78 MB de pesos) más el estado del KV cache para 512 tokens, despreciable en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una Tesla T4 de 14,56 GB, pero para inferencia basta una GPU integrada o una RTX de gama baja.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX, Apple Silicon o GPU integrada; también funciona en CPU.
- Opciones de despliegue: no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI. El único flujo documentado es cargar el checkpoint `.pt` en PyTorch (con código de arquitectura compatible) y usar `miditok==3.0.6` para el tokenizador REMI; la conversión a audio requiere `fluidsynth`, `fluid-soundfont-gm` y `ffmpeg`.
- Latencia y throughput estimados: no disponibles. La model card no proporciona tiempos de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Notix-PMbase-19M | 19,5 M | 512 tokens | Texto a MIDI (piano) | MIT | Hugging Face (DENLIAI) | Checkpoint PyTorch, tokenizador REMI, requiere código de arquitectura externo |
| Music Transformer (Huang et al.) | no disponible | no disponible | Generación simbólica continua | no disponible | Repositorios académicos | No condicional por texto; referencia clásica en modelado simbólico |
| Pop Music Transformer | no disponible | no disponible | Generación simbólica de música pop | no disponible | Repositorios académicos | Enfoque REMI similar, sin condicionalidad textual documentada |
| MusicGen (Meta) | disponible en varias tallas (300 M a 3,3 G) | no disponible | Texto a audio musical | Licencia propia de Meta | Hugging Face, repositorios oficiales | Genera audio directamente, no MIDI; mucho más pesado |

La comparativa cuantitativa con benchmarks no está disponible porque la model card no publica métricas ni comparaciones frente a otros modelos.

## Limitaciones y advertencias
- Sesgos conocidos: el entrenamiento se limita a MAESTRO v3.0.0 (piano clásico), por lo que el modelo reproducirá sesgos de ese corpus en estilo, armonía y estructura; no cubre otros instrumentos, géneros modernos ni música no occidental.
- Riesgo de alucinación: la model card advierte de que en piezas largas el modelo puede generar notas incoherentes; el rango práctico de calidad se sitúa entre 33 segundos y 1 minuto.
- Limitaciones de idioma y contexto: los prompts solo funcionan bien en inglés, con una longitud máxima de texto de 192 tokens y una ventana de contexto de 512 tokens; la secuencia MIDI máxima es de 706 tokens.
- Restricciones de licencia: el modelo se publica bajo MIT, permisiva para uso comercial, pero el dataset MAESTRO v3.0.0 tiene su propia licencia y condiciones que deben revisarse antes de usos comerciales derivados.
- Empaquetado incompleto: el repositorio solo incluye `best_model.pt`, `latest.pt` y `remi_tokenizer.json`; no se proporciona el código de arquitectura ni el script de carga, por lo que el usuario debe implementar una arquitectura compatible con el checkpoint y recuperar el mapa `char_to_id` tal como se usó en entrenamiento.
- Dependencias de audio: la conversión MIDI a WAV y MP3 requiere FluidSynth, el soundfont GM y FFmpeg instalados en el entorno.
- Inconsistencia de nombre: el identificador del repositorio es `Notix-PMbase-19M`, mientras que la model card usa `NOTEIX-PMbase-20M`; conviene verificar el nombre al referenciarlo en documentación o scripts.
- Valoración cautelosa en producción: con 0 descargas y 1 like en el momento de la consulta, el modelo no tiene un historial de uso público que permita avalar su estabilidad; se recomienda validarlo internamente antes de integrarlo en flujos automatizados.

## Enlaces
- Hugging Face: https://huggingface.co/DENLIAI/Notix-PMbase-19M
- Dataset MAESTRO v3.0.0: https://huggingface.co/datasets/projectlosangeles/maestro-v3.0.0
- Librería miditok (tokenizador REMI): https://github.com/Natooz/MidiTok
- FluidSynth: https://www.fluidsynth.org/
- FFmpeg: https://ffmpeg.org/
