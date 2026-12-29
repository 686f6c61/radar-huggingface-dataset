# HorizonRobotics/HWM-0-Bench2Dex

## Resumen
HWM-0-Bench2Dex es un conjunto de pesos de política (policy weights) de HWM-0, un modelo transformer orientado a robótica publicado por HorizonRobotics bajo el pipeline `robotics` y la librería `hwm`. El checkpoint está diseñado para evaluación simulada en Bench2Dex sobre 12 configuraciones de robot (embodiments), es decir, resuelve el problema de transferir una política entre morfologías robóticas distintas sin reentrenar desde cero.

La instantánea incluye el transformer HWM-0 en formato Safetensors, un encoder de texto congelado, un VAE de vídeo congelado, junto con los ajustes de scheduler y processor, y un `model_index.json` que enumera los componentes del pipeline. El repositorio ocupa 27,4 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial de los pesos con las obligaciones habituales de atribución.

Su relevancia actual reside en la combinación de un modelo generativo multimodal (texto + vídeo VAE) con políticas robóticas multi-embodiment, un enfoque poco común frente a políticas específicas por robot. El modelo cuenta con 67 descargas y 0 likes, y fue actualizado el 28 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer HWM-0 con encoder de texto congelado y VAE de vídeo congelado (pipeline `hwm`) |
| Parámetros totales | No disponible (repo de 27,4 GB en Safetensors, incluye VAE y encoder de texto) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos en Safetensors, sin variantes GGUF indicadas) |
| Idiomas soportados | No disponible (incluye encoder de texto, pero no se listan idiomas) |
| Licencia | Apache 2.0 (pesos); no cubre datasets de benchmark, simuladores ni assets de robots |
| Formato de pesos | Safetensors (+ `model_index.json`, scheduler y processor settings) |

## Arquitectura y entrenamiento
HWM-0 es un transformer con componentes adicionales de tipo difusión/generativo: un encoder de texto congelado y un VAE de vídeo congelado, gestionados a través de un pipeline definido en `model_index.json`. La instantánea proporciona la política de HWM-0 para evaluación simulada Bench2Dex en 12 morfologías de robot distintas, lo que sugiere un entrenamiento (o al menos una evaluación) multi-embodiment.

No se dispone de información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). Tampoco se detalla la naturaleza exacta de la cabeza política (acción continua, difusión de trayectorias, etc.).

## Capacidades
- Generación de políticas de control robótico para 12 configuraciones de robot (embodiments) en el benchmark simulado Bench2Dex.
- Procesamiento de entradas de texto mediante el encoder de texto congelado incluido.
- Procesamiento de vídeo mediante el VAE de vídeo congelado incluido.
- Evaluación en simulación con el pipeline `hwm` (scheduler y processor configurables incluidos).
- Integración con el ecosistema `diffusers` (tag `diffusers`) y con la librería `hwm`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingualidad explícita.

## Casos de uso
- Evaluación de políticas robóticas en simulación: usar el checkpoint para reproducir resultados de Bench2Dex sobre las 12 morfologías declaradas, verificando la integridad del snapshot con `sha256sum --check SHA256SUMS`.
- Transferencia entre robots (multi-embodiment): aplicar la misma política HWM-0 a distintos robots simulados para comparar rendimiento sin reentrenamiento específico por morfología.
- Investigación en políticas condicionadas por texto: aprovechar el encoder de texto congelado para estudiar cómo las instrucciones en lenguaje natural modulan las acciones generadas.
- Investigación en políticas condicionadas por vídeo: emplear el VAE de vídeo congelado para experimentar con observaciones visuales como entrada de la política.
- Desarrollo de pipelines de evaluación reproducibles: integrar `model_index.json`, scheduler y processor en un entorno `diffusers`/`hwm` para estandarizar pruebas de políticas.
- Punto de partida para ajuste fino (fine-tuning): usar los pesos Apache 2.0 como base para adaptar la política a un robot concreto o a una tarea específica no cubierta por Bench2Dex.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara que el checkpoint es para evaluación simulada Bench2Dex sobre 12 embodiments, sin cifras de éxito, recompensa ni comparativas numéricas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo Safetensors ocupa 27,4 GB, por lo que la inferencia en precisión completa requerirá previsiblemente al menos ~28-32 GB de VRAM (estimación orientativa a partir del tamaño del repo, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamaño, GPUs de 40-80 GB (A100 40/80 GB, H100) serían las candidatas naturales, aunque el autor no las especifica.
- GPU de consumo: no confirmado; cabría en GPUs de 32 GB o más (p. ej. RTX 5090) si el modelo se ejecuta en BF16/FP16, pero no hay dato oficial.
- Opciones de despliegue: pipeline `hwm` (librería `hwm`) y compatibilidad con `diffusers` según los tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas multi-embodiment) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias
- No hay datos de rendimiento, sesgos ni evaluaciones de robustez publicados en la model card.
- La licencia Apache 2.0 cubre únicamente los pesos del modelo; no concede derechos sobre los datasets del benchmark, los simuladores ni los assets de robots. Para uso en producción con esos componentes habrá que revisar sus licencias por separado.
- El modelo está orientado a evaluación simulada en Bench2Dex; no hay evidencia en la información disponible de validación en robots reales.
- El contexto máximo, los idiomas del encoder de texto y los tipos de cuantización no están documentados, lo que dificulta planificar despliegues con restricciones de memoria o multilingües.
- El repositorio es reciente (creado el 16 de diciembre de 2026, actualizado el 28 de diciembre de 2026) y tiene muy poca tracción (67 descargas, 0 likes); conviene verificar la integridad con `SHA256SUMS` antes de usarlo.
- Al redistribuir los pesos o derivados deben incluirse la licencia, marcar los archivos modificados y conservar los avisos de copyright y atribución de `NOTICE.md`.

## Enlaces
- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex
- Licencia Apache 2.0 (referenciada en la model card): https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex/blob/main/LICENSE
- Aviso de atribución (referenciado en la model card): https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex/blob/main/NOTICE.md
- Sumas de verificación (referenciado en la model card): https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex/blob/main/SHA256SUMS
