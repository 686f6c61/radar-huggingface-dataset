# chibubu/gelatin-base-mellow

## Resumen

Gelatin Base - Mellow v0 es un checkpoint pretrained de un modelo audio-lenguaje (audio-language model) desarrollado por chibubu, concebido como punto de partida para los experimentos del trabajo "Does Learned Boundary Prediction Improve Audio Tokenization?", presentado en ICASSP 2027. El modelo combina un codificador de audio HTSAT-AudioSet de 768 dimensiones con un proyector lineal hacia 576 dimensiones y un modelo de lenguaje SmolLM2-135M, formando un pipeline de audio-text-to-text.

Su relevancia radica en que sirve como linea base reproducible para investigar si la prediccion aprendida de fronteras mejora la tokenizacion de audio. En esta version, el pooling es fijo (8x average pooling, 128 tokens), lo que permite aislar el efecto de las tecnicas de boundary prediction en las variantes posteriores (v1 Pred-Only y v1 Zero-Shot). El modelo esta etiquetado como baseline y su licencia es MIT.

El checkpoint ocupa 0.8 GB en el repositorio e incluye los pesos del modelo Mellow (640 MB) y del codificador HTSAT (122 MB). Esta orientado a investigacion en tokenizacion de audio y evaluacion en tareas como MMAU, AudioCaps y Clotho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model: codificador HTSAT-AudioSet + proyector lineal + LLM SmolLM2-135M |
| Parametros totales | No disponible (el LLM base tiene 135M; total del conjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.ckpt): mellow-v0.ckpt (640 MB) y htsat_encoder.ckpt (122 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura modular de audio-lenguaje. El codificador de audio es HTSAT-AudioSet con representaciones de 768 dimensiones. La salida del codificador se reduce mediante un pooling fijo de 8x average pooling hasta un presupuesto de 128 tokens. Un proyector lineal transforma las representaciones de 768 a 576 dimensiones para alinearlas con el espacio de entrada del modelo de lenguaje SmolLM2-135M, que genera la respuesta textual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El dataset citado en la model card es reasonaqa y la metrica declarada es accuracy. La innovacion tecnica principal de esta version es precisamente su caracter de linea base: el pooling fijo de 128 tokens permite comparar frente a variantes con prediccion aprendida de fronteras en el trabajo de ICASSP 2027.

## Capacidades

- Generacion de texto condicionada por audio (audio-text-to-text).
- Descripcion de audio y captioning, evaluado en AudioCaps y Clotho.
- Razonamiento sobre contenido auditivo, evaluado en MMAU.
- Comprension de audio en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documentan modos especiales como thinking mode, vision o audio de salida.

## Casos de uso

- Investigacion en tokenizacion de audio: el modelo sirve como linea base reproducible para medir el impacto de tecnicas de boundary prediction frente al pooling fijo de 128 tokens.
- Descripcion automatica de audio (audio captioning): genera descripciones textuales de clips de audio, evaluable con metricas CIDEr sobre AudioCaps y Clotho.
- Razonamiento sobre escenas sonoras: responde preguntas sobre eventos auditivos, util en benchmarks como MMAU para medir comprension audio-texto.
- Prototipado academico de modelos audio-lenguaje: su tamano reducido (LLM de 135M) permite iterar rapidamente en experimentos de alineacion modalidad audio-texto.
- Evaluacion comparativa de arquitecturas de pooling: permite contrastar el pooling fijo 8x frente a mecanismos aprendidos en condiciones controladas.
- Docencia y reproduccion de resultados: al ser un checkpoint abierto con licencia MIT y codigo en GitHub, facilita la reproduccion de experimentos de tokenizacion de audio en entornos academicos.

## Benchmarks y rendimiento

| Metrica | Resultado (baseline) |
|---|---|
| MMAU Accuracy | 35.2% |
| AudioCaps CIDEr | 0.379 |
| Clotho CIDEr | 0.246 |
| Token Budget | 128 (fijo) |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.8 GB y el LLM base tiene 135M de parametros, por lo que la inferencia en precision completa cabe holgadamente en GPU consumer.
- GPU recomendadas: no especificadas; por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) deberia ser suficiente.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como checkpoints PyTorch (.ckpt) y requiere cargarlos con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros LLM | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gelatin Base - Mellow v0 | SmolLM2-135M | No disponible | MMAU 35.2%, AudioCaps CIDEr 0.379 | MIT | Hugging Face |
| Gelatin v1 Pred-Only | No disponible | No disponible | No disponible | No disponible | Hugging Face (chibubu/gelatin-v1-pred-only) |
| Gelatin v1 Zero-Shot | No disponible | No disponible | No disponible | No disponible | Hugging Face (chibubu/gelatin-v1-zero-shot) |

No se dispone de datos de otros modelos comparables de audio-lenguaje en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo baseline de investigacion: no esta pensado para produccion y su rendimiento en tareas reales es limitado (MMAU 35.2%).
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion inherente a modelos de lenguaje pequenos como SmolLM2-135M.
- No se documentan sesgos conocidos, pero el entrenamiento sobre datasets especificos puede introducir sesgos no caracterizados.
- La licencia MIT permite uso comercial, pero el modelo se presenta como checkpoint experimental sin garantias de robustez.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, safetensors), lo que limita su despliegue en herramientas estandar.
- La longitud de contexto no esta especificada, lo que dificulta planificar casos de uso con entradas largas.
- El checkpoint esta asociado a un paper en ICASSP 2027; los resultados deben interpretarse en el contexto de ese estudio.

## Enlaces

- Hugging Face: https://huggingface.co/chibubu/gelatin-base-mellow
- GitHub: https://github.com/unruli/Gelatin
- Gelatin v1 Pred-Only: https://huggingface.co/chibubu/gelatin-v1-pred-only
- Gelatin v1 Zero-Shot: https://huggingface.co/chibubu/gelatin-v1-zero-shot
