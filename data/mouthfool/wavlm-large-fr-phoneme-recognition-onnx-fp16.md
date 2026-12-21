# mouthfool/wavlm-large-fr-phoneme-recognition-onnx-fp16

## Resumen

mouthfool/wavlm-large-fr-phoneme-recognition-onnx-fp16 es una exportación a ONNX con pesos en precisión media (fp16) del modelo imenba6/wavlm-large-fr-phoneme-recognition, un reconocedor de fonemas del francés construido sobre microsoft/wavlm-large. El modelo original está orientado a la transcripción fonémica (phone recognition) de audio en francés a 16 kHz, y esta variante se preparó específicamente para su uso en el juego de pronunciación Mouthful en dispositivos móviles, sin cambios funcionales respecto al modelo base.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y portable para tareas de reconocimiento fonémico en francés: al estar en formato ONNX con pesos fp16, el repositorio ocupa aproximadamente 0,6 GB y puede ejecutarse con ONNX Runtime en CPU, GPU o entornos móviles, sin necesidad de infraestructura de deep learning completa. Se distribuye bajo licencia CC BY-SA 3.0, heredada del modelo base WavLM de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-large (transformer encoder para audio, preentrenado por Microsoft) |
| Parametros totales | no disponible (WavLM-large tiene ~317 M según el modelo base de Microsoft, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; salida con un frame cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en precisión media); el modelo base es cuantizado según los tags |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de fonemas basado en WavLM-large, un encoder transformer preentrenado por Microsoft para representaciones de voz. La salida es una matriz de logits de forma (1, frames, vocab) con un frame cada 20 ms, lo que corresponde a un esquema de clasificación por frame típico de CTC (la model card indica que `pad_token_id` en `config.json` es el blank de CTC). La entrada es una forma de onda float32 de forma (1, muestras) a 16 kHz, normalizada a media cero y varianza unitaria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base imenba6/wavlm-large-fr-phoneme-recognition se distribuye con licencia MIT, mientras que WavLM de Microsoft está bajo CC BY-SA 3.0; esta exportación mantiene la licencia CC BY-SA 3.0 por requisito del modelo base. La única modificación respecto al modelo original es la exportación a ONNX con pesos fp16.

## Capacidades

- Reconocimiento de fonemas en francés a partir de audio a 16 kHz.
- Clasificación por frame con resolución temporal de 20 ms (útil para alineamiento fonémico).
- Entrada de audio en forma de onda normalizada; salida de logits por frame y vocabulario en `vocab.json` (incluye los tokens `<s>` y `</s>`).
- Ejecución portable mediante ONNX Runtime en CPU, GPU y entornos móviles.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Evaluación de pronunciación en aplicaciones de aprendizaje de idiomas: el modelo genera logits por frame cada 20 ms, lo que permite comparar la secuencia fonémica producida por el usuario con la esperada y detectar errores de pronunciación concretos en francés.
- Juegos de pronunciación en móvil (caso de uso declarado por el autor): al estar en ONNX fp16 y ocupar ~0,6 GB, puede integrarse en apps móviles con ONNX Runtime para reconocer fonemas localmente sin conexión.
- Alineamiento fonémico forzado: la resolución de 20 ms por frame facilita la segmentación temporal de fonemas en corpus de audio en francés.
- Transcripción fonémica para investigación lingüística: útil para anotar corpus de habla francesa con etiquetas fonémicas a nivel de frame.
- Preprocesamiento para sistemas TTS o ASR: la salida fonémica puede servir como representación intermedia en pipelines de síntesis o reconocimiento de voz en francés.
- Detección de errores de articulación en logopedia: el modelo puede señalar frames con fonemas inesperados para apoyar la evaluación de trastornos del habla en francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: ~0,6 GB (pesos fp16 en ONNX).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio, el modelo cabe en GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: no especificadas; al ser ONNX, puede ejecutarse en cualquier GPU compatible con ONNX Runtime (CUDA/TensorRT) o en CPU.
- Cabe en GPU consumer: previsiblemente sí (el repositorio es de 0,6 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, móvil); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wavlm-large-fr-phoneme-recognition-onnx-fp16 | no disponible (~317 M según WavLM-large) | no disponible | no disponible | CC BY-SA 3.0 | Hugging Face, ONNX fp16 |
| imenba6/wavlm-large-fr-phoneme-recognition (modelo base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| microsoft/wavlm-large | ~317 M (según Microsoft) | no disponible | no disponible | CC BY-SA 3.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta francés; no se documenta multilingüismo.
- No se han publicado benchmarks ni métricas de precisión (PER, WER fonémico), por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y errores de clasificación fonémica no cuantificado.
- La licencia CC BY-SA 3.0 impone obligaciones de atribución y compartir-igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El modelo base de Microsoft (WavLM) está bajo CC BY-SA 3.0, lo que condiciona la licencia de esta exportación.
- Es una exportación sin cambios funcionales; no se han validado posibles diferencias numéricas por la conversión a fp16.
- No se documentan requisitos de normalización más allá de media cero y varianza unitaria a 16 kHz; usar otra frecuencia de muestreo o normalización puede degradar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wavlm-large-fr-phoneme-recognition-onnx-fp16
- Modelo base: https://huggingface.co/imenba6/wavlm-large-fr-phoneme-recognition
- WavLM (Microsoft): https://huggingface.co/microsoft/wavlm-large
- Licencia WavLM (UniSpeech): https://github.com/microsoft/UniSpeech/blob/main/LICENSE
