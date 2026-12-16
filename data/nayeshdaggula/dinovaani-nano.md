# nayeshdaggula/DinoVaani-Nano

## Resumen

DinoVaani Nano es un modelo de síntesis de voz (text-to-speech) en telugu publicado por Nayesh Daggula y TechDino como vista previa de investigación. Combina un transformer acústico compacto con un vocoder espectral entrenado por separado, y genera audio mono a 24 kHz. Su objetivo declarado es producir voz local inteligible en CPU y GPU, lo que lo sitúa en la categoría de TTS ligero para idiomas de bajos recursos.

El modelo se distribuye en formato ONNX (librería `onnxruntime`) con dos exportaciones: FP32 e INT8, esta última con pesos acústicos cuantizados y vocoder almacenado en FP16. El repositorio ocupa 0,2 GB y se ejecuta mediante un script de inferencia autónomo (`run.py`) que solo requiere NumPy, regex y ONNX Runtime, además de `huggingface_hub` para la descarga.

Es relevante porque cubre un hueco poco poblado: TTS en telugu ejecutable en hardware modesto y con artefactos ONNX listos para integrarse en aplicaciones locales, móviles o navegador. No obstante, se trata de un preview de investigación: no hay resultados publicados de inteligibilidad humana, naturalidad ni rendimiento en GPU, y la licencia no está disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer acústico compacto + vocoder espectral separado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | FP32 e INT8 (acústico cuantizado, vocoder en FP16) |
| Idiomas soportados | Telugu (`te`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportaciones FP32 e INT8) |
| Frecuencia de muestreo | 24 kHz, mono |
| Librería de inferencia | onnxruntime |
| Tamaño del repositorio | 0,2 GB |
| Proveedores de ejecución | CPU (probado); CUDA disponible con build GPU de ONNX Runtime |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes: un transformer acústico compacto que convierte texto en representaciones acústicas y un vocoder espectral entrenado de forma independiente que reconstruye la onda a 24 kHz. La inferencia se realiza íntegramente en ONNX Runtime, con un bucle de síntesis hospedado en `run.py`. El runner verifica sumas de comprobación del grafo antes de cargar, acepta los IDs de voz listados en `artifact.json` y usa por defecto habla conversacional.

Los datos de entrenamiento provienen de dos fuentes en telugu: AI4Bharat Rasa (dataset `ai4bharat/Rasa`, revisión `632f55c7ac590219d41cd7adffce5b440e4604f5`) y el subconjunto de demostración Hima Telugu (`Prahaladha/hima-finetune-demo-voices`), que atribuye crédito a Rasa. DinoVaani combina clips seleccionados, remuestrea el audio y calcula características acústicas. Los publicadores de los datasets declaran licencia CC BY 4.0. La model card cita el trabajo "Rasa: Building Expressive Speech Synthesis Systems for Indian Languages in Low-resource Settings" (Interspeech 2024), de Praveen Srinivasa Varadhan, Ashwin Sankar, Giri Raju y Mitesh M. Khapra. No se especifican el número de horas de audio, el número de tokens ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Síntesis de voz en telugu a partir de texto, con salida de audio mono a 24 kHz.
- Selección de voz mediante IDs declarados en `artifact.json`.
- Estilo de habla conversacional por defecto.
- Ejecución en CPU con ONNX Runtime; soporte de GPU NVIDIA mediante `--provider cuda` con una instalación de ONNX Runtime GPU compatible con CUDA y cuDNN.
- Exportación INT8 para CPU con menor huella y mayor velocidad.
- Integración en móvil y navegador mediante builds compatibles de ONNX Runtime y el bucle de síntesis de `run.py`.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling ni razonamiento multilingüe.

## Casos de uso

- Lectura de notificaciones y avisos en telugu en aplicaciones locales: el modelo sintetiza frases cortas en CPU sin depender de servicios en la nube, lo que encaja con su diseño de bajo consumo y su exportación INT8.
- Asistentes de voz embebidos en dispositivos: la salida a 24 kHz mono y el tamaño de 0,2 GB permiten integrar el modelo en dispositivos con recursos limitados usando ONNX Runtime.
- Accesibilidad para personas con discapacidad visual: lectura de contenido en telugu en aplicaciones de escritorio o móvil mediante el bucle de síntesis de `run.py`.
- Generación de audio para contenidos educativos en telugu: síntesis por lotes de lecciones o material de aprendizaje usando los IDs de voz disponibles.
- Prototipado de interfaces conversacionales en telugu: evaluación de flujos de diálogo con habla conversacional antes de invertir en un sistema TTS comercial.
- Investigación en TTS para idiomas de bajos recursos: el modelo sirve como línea base reproducible en ONNX para comparar cuantizaciones FP32 frente a INT8 y proveedores de ejecución.
- Integración web o móvil experimental: con un build compatible de ONNX Runtime y el bucle de `run.py`, se puede llevar la síntesis a navegador o aplicación móvil, aunque el autor indica que esta integración requiere trabajo adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, inteligibilidad, WER) en la información disponible. La model card remite a `benchmarks.json`, que identifica los checkpoints acústico y de vocoder, los tamaños de grafo y los tiempos de CPU para dos prompts de telugu emparejados. La prueba de humo en CPU de Apple Silicon produjo audio finito, no silencioso y sin clipping en ambas exportaciones. El autor indica explícitamente que la inteligibilidad humana, la naturalidad, la compatibilidad de dispositivos y el rendimiento en GPU necesitan más evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican modelos concretos; se documenta soporte para GPU NVIDIA mediante `--provider cuda` con ONNX Runtime GPU compatible con CUDA y cuDNN.
- Compatibilidad con GPU de consumo: no confirmada; el autor solo probó el proveedor de ejecución CPU.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), script `run.py`, y builds de ONNX Runtime para móvil y navegador.
- Latencia y throughput: no disponibles; los tiempos de CPU para dos prompts están en `benchmarks.json`, pero no se han reproducido en esta ficha.
- Prueba de humo documentada: CPU de Apple Silicon, audio finito y sin clipping en FP32 e INT8.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Los modelos TTS multilingües de referencia para idiomas indios (por ejemplo, los sistemas derivados de Rasa o de otras familias TTS open source) no aparecen con métricas en esta ficha, por lo que no se puede establecer una comparación cuantitativa de parámetros, contexto, rendimiento ni licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DinoVaani Nano | no disponible | no disponible | sin benchmarks publicados | no disponible | ONNX en Hugging Face |
| Alternativas TTS para telugu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Vista previa de investigación: el autor la destina a evaluación, no a producción.
- Licencia no disponible: los derechos de despliegue comercial de voces están "bajo revisión" según la model card, lo que impide asumir uso comercial.
- Idiomas: solo telugu (`te`); no hay soporte multilingüe documentado.
- Calidad: no hay evaluación humana publicada de inteligibilidad ni naturalidad; solo una prueba de humo en CPU de Apple Silicon.
- Hardware: el rendimiento en GPU y la compatibilidad con dispositivos móviles y navegador no están verificados.
- Sesgos: no se documentan sesgos, pero el entrenamiento con datasets limitados de telugu puede reflejar sesgos de los hablantes y dominios presentes en Rasa y Hima.
- Alucinación: en TTS el riesgo se manifiesta como pronunciación incorrecta o audio anómalo en texto fuera de dominio; no hay métricas publicadas al respecto.
- Dependencias: requiere Python 3.11 o superior, NumPy, regex, ONNX Runtime y `huggingface_hub`; la integración móvil o web exige builds compatibles de ONNX Runtime y el bucle de síntesis de `run.py`.
- Atribución obligatoria: los datasets de origen declaran CC BY 4.0, por lo que la atribución a AI4Bharat Rasa y al subconjunto Hima Telugu debe mantenerse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nayeshdaggula/DinoVaani-Nano
- Repositorio del proyecto: https://github.com/nayeshdaggula/DinoVaani
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa/tree/632f55c7ac590219d41cd7adffce5b440e4604f5
- Dataset Hima Telugu: https://huggingface.co/datasets/Prahaladha/hima-finetune-demo-voices
- Documentación de execution providers de ONNX Runtime: https://onnxruntime.ai/docs/execution-providers/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Benchmarks del repositorio: ./benchmarks.json (referenciado en la model card)
