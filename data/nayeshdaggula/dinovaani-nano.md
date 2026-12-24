# nayeshdaggula/DinoVaani-Nano

## Resumen

DinoVaani-Nano es un modelo de síntesis de voz (text-to-speech) en telugu publicado por Nayesh Daggula como vista previa de investigación. El modelo activo en el repositorio es DinoVaani VITS, una red VITS (Kim et al., 2021) entrenada de extremo a extremo sobre aproximadamente 9 horas de voz leída neutra de una única hablante (Anjali) procedente del corpus AI4Bharat Rasa. Convierte texto en telugu a fonemas mediante reglas propias del proyecto y aprende su propia alineación texto-audio, generando audio mono a 24 kHz.

El checkpoint publicado corresponde al paso 100.000 de entrenamiento y cuenta con 28,1 millones de parámetros en inferencia (112 MB en safetensors FP32). Sustituye a un modelo acústico anterior (Nano ONNX con Vocos) que, según el autor, no producía telugu inteligible. El repositorio incluye además ese preview ONNX anterior (carpetas `fp32/` e `int8/`) para comparación y experimentos con ONNX Runtime.

Su relevancia radica en ser una implementación VITS ligera, entrenada desde inicialización aleatoria sin pesos preentrenados, para un idioma de bajos recursos como el telugu, con evaluación publicada mediante un reconocedor Whisper-base en telugu y checkpoints de entrenamiento abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red text-to-speech end-to-end con aprendizaje adversarial; variante del modelo de Kim et al., 2021) |
| Parametros totales | 28,1 millones (en inferencia, checkpoint VITS paso 100.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | FP32 safetensors en el modelo VITS; el preview ONNX anterior incluye FP32 e INT8 |
| Idiomas soportados | Telugu (`te`) |
| Licencia | no disponible (el autor indica que la vista previa es para evaluación y que los derechos de despliegue comercial de la voz siguen en revisión) |
| Formato de pesos | safetensors (FP32, 112 MB) en `vits/`; ONNX (FP32 e INT8) en el preview anterior; checkpoint `.pt` público en el repositorio DinoVaani-VITS |

## Arquitectura y entrenamiento

El modelo es una red VITS, un sistema de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador de audio y un discriminador entrenado con aprendizaje adversarial. El pipeline convierte texto en telugu a fonemas con reglas propias de DinoVaani y aprende la alineación texto-audio de forma implícita, sin necesidad de un aligner externo. El código VITS está adaptado de `jaywalnut310/vits` (licencia MIT, copyright 2021 Jaehyeon Kim).

El entrenamiento se realizó desde inicialización aleatoria (sin pesos preentrenados) sobre aproximadamente 9 horas de voz leída neutra de una hablante (Anjali) del corpus AI4Bharat Rasa (revisión `632f55c7ac59`). El preview Nano anterior usó además el subconjunto Hima Telugu demo, que acredita a Rasa. El checkpoint publicado corresponde al paso 100.000; el autor mantiene público el checkpoint completo con estado del optimizador y del generador de números aleatorios para reanudar entrenamiento. No se indica en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores.

## Capacidades

- Síntesis de voz en telugu a partir de texto en escritura telugu, con salida mono a 24 kHz.
- Voz única: Anjali (femenina), voz leída neutra.
- Control de velocidad mediante el parámetro `length-scale` (por ejemplo, `1.1` para hablar más despacio).
- Verificación de integridad de pesos mediante SHA-256 antes de cargar el modelo.
- Ejecución en CPU o GPU NVIDIA con Python 3.10 o superior y PyTorch.
- No acepta dígitos ni letras latinas en la entrada: los números deben escribirse como palabras en telugu.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.
- El preview ONNX anterior permite experimentos con ONNX Runtime en FP32 e INT8.

## Casos de uso

- Lectura de contenidos en telugu: convertir artículos, noticias o documentación a audio para consumo en movilidad, aprovechando la salida a 24 kHz y el control de velocidad para ajustar la locución.
- Accesibilidad para personas con discapacidad visual: generar audiolibros o avisos hablados en telugu a partir de texto, con la ventaja de que el modelo es ligero (28,1 M de parámetros) y puede ejecutarse en CPU.
- Locuciones para vídeo y formación: producir narraciones en telugu para tutoriales o material educativo, usando `length-scale` para sincronizar la duración con el vídeo.
- Prototipado de asistentes de voz en telugu: integrar el modelo como capa TTS en un pipeline de reconocimiento y respuesta, con la salvedad de que la entrada debe estar en escritura telugu y sin dígitos.
- Evaluación de investigación en TTS de bajos recursos: servir como línea base reproducible para comparar arquitecturas VITS en telugu, con checkpoints y métricas de evaluación públicos.
- Experimentos de despliegue en el borde: el preview ONNX en INT8 permite probar inferencia optimizada en entornos con recursos limitados mediante ONNX Runtime.
- Generación de avisos y mensajes cortos: anuncios de sistema, recordatorios o mensajes de atención al cliente en telugu, siempre que el texto se normalice previamente a palabras.

## Benchmarks y rendimiento

Evaluación con un reconocedor Whisper-base en telugu (`vasista22/whisper-telugu-base`) bajo las mismas condiciones de decodificación y puntuación. La tabla reporta ediciones de caracteres sobre 10 prompts reservados del entrenamiento y, para las dos últimas versiones, sobre 100 frases adicionales reservadas.

| Modelo | 10 prompts | 100 frases |
|---|---|---|
| DinoVaani VITS, paso 100.000 | 77 / 348 (22,1 %) | 3107 / 6370 (48,8 %) |
| DinoVaani VITS anterior, paso 40.979 | 102 / 348 (29,3 %) | 3253 / 6370 (51,1 %) |
| DinoVaani VITS anterior, paso 15.137 | 173 / 348 (49,7 %) | no evaluado |

El autor advierte de que la prueba cubre un conjunto pequeño de prompts en telugu y recomienda escuchar las muestras y revisar los resultados por frase en `vits/evaluation.json` y `vits/heldout-evaluation.json`. No se han publicado resultados de benchmarks estándar (MOS, MCD, WER con otros reconocedores) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 28,1 M de parámetros en FP32 (112 MB de pesos), el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU NVIDIA con soporte PyTorch es suficiente (incluidas RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU consumer con CUDA; también en CPU.
- Opciones de despliegue: PyTorch (script `run.py` incluido) y ONNX Runtime para el preview anterior (FP32 e INT8). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS en telugu en la información disponible. Como referencia interna del propio proyecto, el preview ONNX anterior (acoustic step 9.458 y Vocos step 23.916) no producía telugu inteligible según el autor, mientras que el VITS actual alcanza un 22,1 % de ediciones de caracteres en 10 prompts y un 48,8 % en 100 frases. No se dispone de datos de modelos alternativos (por ejemplo, otros TTS de AI4Bharat o sistemas multilingües) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Voz única (Anjali, femenina) y dominio limitado a voz leída neutra; no hay control de emoción ni de estilo.
- La entrada debe estar en escritura telugu; los dígitos y las letras latinas se rechazan en esta versión, por lo que los números deben escribirse como palabras.
- Calidad todavía limitada: un 48,8 % de ediciones de caracteres en 100 frases reservadas indica errores de pronunciación o inteligibilidad frecuentes; el autor recomienda escuchar las muestras antes de usar el modelo.
- Evaluación sobre un conjunto pequeño de prompts en telugu; los resultados no son extrapolables a otros dominios o estilos.
- Riesgo de alucinación o artefactos de audio no cuantificado en la información disponible.
- Licencia no disponible: el autor indica que la vista previa es para evaluación y que los derechos de despliegue comercial de la voz siguen en revisión; no debe asumirse uso comercial sin confirmación.
- Los datos de entrenamiento (AI4Bharat Rasa) se publican bajo CC BY 4.0, lo que exige atribución a los autores del corpus.
- El preview ONNX anterior se conserva solo para comparación y experimentos; no debe usarse para producción de voz inteligible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nayeshdaggula/DinoVaani-Nano
- Checkpoint VITS público (paso 100.000): https://huggingface.co/nayeshdaggula/DinoVaani-VITS/blob/main/anjali/step-0100000.pt
- Repositorio DinoVaani-VITS: https://huggingface.co/nayeshdaggula/DinoVaani-VITS
- Manifiesto del checkpoint: https://huggingface.co/nayeshdaggula/DinoVaani-VITS/blob/main/anjali/latest.json
- Reconocedor Whisper-base en telugu: https://huggingface.co/vasista22/whisper-telugu-base
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa/tree/632f55c7ac590219d41cd7adffce5b440e4604f5
- Dataset Hima Telugu demo: https://huggingface.co/datasets/Prahaladha/hima-finetune-demo-voices
- Código VITS original: https://github.com/jaywalnut310/vits
- Código fuente del proyecto: https://github.com/nayeshdaggula/DinoVaani
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
