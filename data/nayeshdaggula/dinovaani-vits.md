# nayeshdaggula/DinoVaani-VITS

## Resumen

DinoVaani-VITS es un checkpoint público de entrenamiento de un modelo de síntesis de voz (text-to-speech) en telugu, desarrollado por el usuario nayeshdaggula dentro del proyecto DinoVaani. Se trata de la voz denominada "Anjali", implementada sobre la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que produce audio a partir de texto sin necesidad de un vocoder separado. El repositorio contiene el estado completo del entrenamiento en el paso 40.979, incluyendo pesos del modelo, estado del optimizador y estado del generador de números aleatorios, lo que permite reanudar el entrenamiento.

El modelo está entrenado desde inicialización aleatoria (sin pesos preentrenados) y genera audio a 24 kHz. Es relevante porque el telugu es un idioma con recursos limitados en el ecosistema TTS open source, y este checkpoint documenta de forma transparente la curva de pérdidas (mel, KL y duración) a lo largo del entrenamiento, lo que facilita la reproducibilidad y el análisis del proceso. El repositorio ocupa 64,1 GB, lo que refleja que se trata de un checkpoint de entrenamiento completo y no únicamente de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada de texto) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en FP32; el bundle de inferencia indica safetensors FP32) |
| Idiomas soportados | telugu (te) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) para el checkpoint de entrenamiento; safetensors FP32 en el bundle de inferencia DinoVaani-Nano |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para generar formas de onda directamente. El entrenamiento se realizó desde inicialización aleatoria (todos los pesos entrenados desde cero) y alcanzó el paso 40.979 con una velocidad de 2,05 pasos por segundo. El autor estima un consumo de 276 créditos de cómputo (5,99 horas × 46).

Las métricas finales registradas en el paso 40.979 son: pérdida mel de 0,4094, pérdida KL de 1,7718 y pérdida de duración de 0,2589. El historial de pérdidas se publica cada 5 minutos desde el paso 16.950 hasta el 40.950, mostrando una tendencia general a la baja en mel (de ~0,37 a ~0,41 con oscilaciones) y en duración (de ~0,37 a ~0,26), mientras que la KL se mantiene en el rango 1,55-2,03. El repositorio incluye muestras de audio en el paso 40.000 (dos frases de entrenamiento, dos frases reservadas y un prompt fijo) para evaluar cualitativamente la síntesis.

## Capacidades

- Síntesis de voz (text-to-speech) en telugu a 24 kHz.
- Generación de audio end-to-end a partir de texto, sin vocoder externo.
- Reanudación de entrenamiento: el checkpoint incluye modelo, optimizador y estado del RNG.
- Verificación de integridad mediante manifiesto con SHA-256.
- Evaluación cualitativa mediante muestras de audio publicadas (frases de entrenamiento, held-out y prompt fijo).
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (es un modelo TTS puro).
- Capacidad multilingüe limitada al telugu (código `te`).

## Casos de uso

- Audiolibros y narración en telugu: el modelo convierte texto telugu en voz sintética a 24 kHz, adecuada para narración de contenidos largos con calidad de audio aceptable para consumo.
- Sistemas de atención al cliente en telugu: integración en IVR o asistentes telefónicos para leer respuestas dinámicas generadas por un LLM, aprovechando que el modelo sintetiza texto arbitrario en tiempo de ejecución.
- Accesibilidad para personas con discapacidad visual: lectura de noticias, documentos o interfaces en telugu mediante la generación de audio a partir de texto.
- Generación de contenido educativo: creación de material didáctico en telugu (lecciones, ejercicios) con locución sintética para plataformas de e-learning.
- Doblaje y locución automatizada: producción de pistas de voz para vídeos, presentaciones o anuncios en telugu sin necesidad de un locutor humano.
- Investigación en TTS para idiomas de bajos recursos: el checkpoint y su historial de pérdidas sirven como referencia reproducible para estudiar el entrenamiento de VITS desde cero en telugu.
- Prototipado de asistentes de voz: integración en pipelines de voz (ASR + LLM + TTS) para demostraciones en telugu, usando el bundle de inferencia con runner CPU/CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos publicados son las métricas de entrenamiento en el paso 40.979: mel 0,4094, KL 1,7718, duración 0,2589 y 2,05 pasos por segundo. No hay comparación con otros sistemas TTS ni métricas objetivas de calidad (MOS, WER, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El bundle de inferencia DinoVaani-Nano incluye safetensors en FP32 y un runner para CPU y CUDA; el tamaño del modelo de inferencia no se detalla, pero el repositorio de entrenamiento ocupa 64,1 GB (incluye optimizador y estado RNG).
- GPU recomendadas: no disponible. El runner soporta CPU y CUDA, por lo que puede ejecutarse en GPU consumer, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, según la indicación de soporte CPU/CUDA del bundle de inferencia, aunque no se detalla el modelo mínimo.
- Opciones de despliegue: runner propio CPU/CUDA incluido en el bundle DinoVaani-Nano; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS VITS).
- Latencia y throughput estimados: no disponible para inferencia. Durante el entrenamiento se registró una velocidad de 2,05 pasos por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia categórica, los sistemas TTS open source comparables serían modelos como VITS multilingüe de Coqui o MMS-TTS de Meta, pero no se han proporcionado datos de parámetros, contexto, rendimiento ni licencia de esos sistemas en la información disponible para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DinoVaani-VITS (Anjali) | no disponible | no aplica (TTS) | mel 0,4094 / KL 1,7718 / dur 0,2589 (entrenamiento) | no disponible | Hugging Face (checkpoint público) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial está permitido. Es un riesgo relevante para producción.
- Sesgos conocidos: no se documentan sesgos, pero al ser un modelo entrenado desde cero con datos no descritos, puede reflejar sesgos del corpus de entrenamiento (no especificado).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un TTS puede producir artefactos, pronunciaciones incorrectas o inestabilidad en entradas fuera de distribución.
- Limitaciones de idioma: solo telugu (`te`); no soporta otros idiomas.
- Limitaciones de contexto: no aplica ventana de contexto; la calidad puede degradarse en textos muy largos o con caracteres fuera del alfabeto telugu.
- Es un checkpoint de entrenamiento (no un modelo final de producción): incluye estado del optimizador y RNG, y el autor remite al bundle de inferencia DinoVaani-Nano para síntesis.
- Repositorio de 64,1 GB: requiere espacio de almacenamiento considerable y no está pensado para descarga ligera.
- Sin métricas objetivas de calidad (MOS, WER) ni benchmarks publicados: la evaluación se limita a muestras de audio y pérdidas de entrenamiento.
- El autor indica que todos los pesos se entrenaron desde inicialización aleatoria, sin preentrenamiento, lo que puede limitar la calidad frente a modelos preentrenados a gran escala.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/nayeshdaggula/DinoVaani-VITS
- Bundle de inferencia DinoVaani-Nano (VITS): https://huggingface.co/nayeshdaggula/DinoVaani-Nano/tree/main/vits
