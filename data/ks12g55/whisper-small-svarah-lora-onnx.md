# ks12G55/whisper-small-svarah-lora-onnx

## Resumen

`whisper-small-svarah-lora-onnx` es una exportación a ONNX con cuantización dinámica de 8 bits del modelo `openai/whisper-small`, en la que se ha fusionado previamente el adaptador LoRA `ks12G55/whisper-small-svarah-lora` (denominado "svara-tune" por el autor). El resultado es un modelo de reconocimiento automático del habla (ASR) listo para ejecutarse en el navegador mediante `transformers.js`, sin necesidad de servidor ni GPU dedicada.

Lo publica el usuario `ks12G55` bajo licencia MIT, con un tamaño de repositorio de 0,4 GB y únicamente ficheros `*_quantized.onnx` (QUInt8, cuantización dinámica de pesos MatMul/Gemm mediante `onnxruntime.quantize_dynamic`). No se proporcionan detalles sobre el dataset de ajuste, los idiomas cubiertos ni métricas de evaluación.

Su relevancia es práctica: demuestra un flujo completo de ajuste fino con LoRA, fusión de pesos, exportación con `optimum` y cuantización para inferencia en cliente (navegador), un patrón habitual para aplicaciones de transcripción de bajo coste y privacidad por diseño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de OpenAI, base `openai/whisper-small` |
| Parámetros totales | No disponible en la información proporcionada (el modelo base Whisper small tiene ~244 M, dato no confirmado en la ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small base admite ventanas de audio de 30 s; no confirmado en la información) |
| Tipos de cuantización | ONNX QUInt8 con cuantización dinámica de pesos MatMul/Gemm (`dtype: 'q8'` en transformers.js) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado (`*_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder para ASR entrenado por OpenAI sobre audio débilmente supervisado a gran escala. Sobre esa base se aplicó un adaptador LoRA denominado "svara-tune" (`ks12G55/whisper-small-svarah-lora`), cuyos pesos se fusionaron en el modelo base. Posteriormente se exportó a ONNX con la librería `optimum` y se aplicó cuantización dinámica de 8 bits sobre las operaciones MatMul/Gemm con `onnxruntime.quantize_dynamic` en formato QUInt8.

No se dispone de información sobre el número de tokens de audio utilizados en el ajuste LoRA, la composición del dataset, el idioma o dominio objetivo del adaptador, ni si se emplearon técnicas de refuerzo o preferencias. Tampoco se documenta ningún mecanismo adicional como decodificación especulativa o atención lineal. El único artefacto distribuido son los ficheros ONNX cuantizados, pensados para su carga en `transformers.js` con `dtype: 'q8'`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Ejecución en navegador a través de `transformers.js` con pesos ONNX cuantizados en 8 bits.
- Ajuste específico al dominio o idioma del adaptador "svara-tune" (no se detalla cuál).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no aplica a un modelo ASR.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Modo "thinking", visión o audio adicional: no disponible.

## Casos de uso

- Transcripción en el navegador sin backend: el modelo se carga con `transformers.js` y `dtype: 'q8'`, de modo que la inferencia ocurre en el cliente y el audio no sale del dispositivo, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Página de comparación de modelos ASR: el autor indica que se usa en la página de comparación en navegador del proyecto `svara-tune`, comparando variantes de Whisper ajustadas.
- Subtitulado de vídeo o audio en aplicaciones web estáticas: al no requerir servidor, puede integrarse en sitios estáticos o extensiones de navegador para generar transcripciones bajo demanda.
- Prototipado rápido de ASR en dominio específico: sirve como punto de partida para evaluar si el adaptador LoRA mejora la transcripción en el dominio "svara" antes de desplegar en producción.
- Transcripción de notas de voz en aplicaciones PWA: el tamaño reducido del repo (0,4 GB) y la cuantización de 8 bits facilitan la carga inicial en dispositivos con recursos limitados.
- Evaluación de pipelines de cuantización ONNX: útil como referencia reproducible para medir la pérdida de precisión (WER) al pasar de Whisper small en fp32 a QUInt8 en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB en disco con pesos ONNX QUInt8, por lo que la huella en memoria debería ser del orden de cientos de MB, aunque no se confirma.
- GPU recomendadas: no disponible. El modelo está orientado a ejecución en CPU/navegador vía `transformers.js`; no se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers.js` (principal, con `dtype: 'q8'`); también podría cargarse con ONNX Runtime en Python/JS, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ks12G55/whisper-small-svarah-lora-onnx` | No disponible (base Whisper small) | No disponible | ONNX QUInt8 | MIT | Hugging Face (0 descargas, 0 likes) |
| `openai/whisper-small` | ~244 M (dato no confirmado en la ficha) | 30 s (no confirmado) | Safetensors/PyTorch | MIT | Hugging Face |
| `ks12G55/whisper-small-svarah-lora` | No disponible | No disponible | LoRA (adaptador) | No disponible | Hugging Face (referenciado) |

No se dispone de datos de rendimiento (WER u otras métricas) para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de sesgos del adaptador LoRA.
- Riesgo de alucinación: Whisper es propenso a generar texto plausible en segmentos con silencio o ruido; no se indica si el ajuste LoRA mitiga este comportamiento.
- Idiomas soportados no disponibles: no se puede confirmar si el adaptador está especializado en un idioma concreto ni cómo afecta al resto.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del adaptador LoRA original y del modelo base.
- Solo se distribuyen ficheros `*_quantized.onnx`; no hay pesos en fp32 ni safetensors en este repositorio, lo que impide reproducir la cuantización o evaluar la pérdida de precisión sin acudir al modelo base y al adaptador.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia comunitaria de uso en producción.
- No hay información sobre el dataset de ajuste ni sobre el dominio "svara", lo que limita la evaluación de su generalización.

## Enlaces

- Hugging Face: https://huggingface.co/ks12G55/whisper-small-svarah-lora-onnx
- Modelo base: https://huggingface.co/openai/whisper-small
- Adaptador LoRA referenciado: https://huggingface.co/ks12G55/whisper-small-svarah-lora
- Proyecto svara-tune: https://github.com/kumarswamyg2005/svara-tune
