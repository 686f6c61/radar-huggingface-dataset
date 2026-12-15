# gatilin/kanana-2-o-1.3b-audio-encoder

## Resumen

`gatilin/kanana-2-o-1.3b-audio-encoder` es una extracción no oficial del componente de audio (torre de audio más proyector) del modelo multimodal `kakaocorp/kanana-2-o-1.3b`, desarrollado originalmente por Kakao Corp. El repositorio contiene únicamente los 268 tensores con prefijo `model.audio_tower.`, preservando nombres y valores de la revisión `5112669c1f031c13c2e648c23fdaaa6e33ad88e3` del checkpoint original.

Se trata de un componente de 132.996.224 parámetros (aproximadamente 133 M) que convierte entradas de audio preprocesadas en representaciones de dimensión 1280. No incluye el modelo de lenguaje ni permite inferencia multimodal completa por sí solo; está pensado para investigadores que quieran reutilizar la torre de audio de Kanana-2-o en sus propios pipelines o para auditar el componente de forma aislada.

Su relevancia es acotada: no es un modelo listo para producción, sino un artefacto de ingeniería inversa/extraction con verificación de procedencia documentada (hashes SHA-256, comparación tensor a tensor con el encoder oficial y smoke test en CPU FP32). Resulta útil para estudiar la arquitectura de audio de Kanana-2-o y para integrar el encoder en proyectos que ya dispongan del resto del stack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio (audio tower) con proyector, extraída de un modelo multimodal transformer; implementación nativa de Transformers |
| Parametros totales | 132.996.224 (268 tensores con prefijo `model.audio_tower.`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es un encoder de audio, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el smoke test se ejecutó en CPU FP32) |
| Idiomas soportados | no disponible |
| Licencia | kanana-open-license (upstream Kanana Open License) |
| Formato de pesos | safetensors |
| Dimension de salida | 1280 (ancho de los tokens de salida del encoder) |
| Tamano del repo | 0,3 GB |
| Modelo base | kakaocorp/kanana-2-o-1.3b (revisión 5112669c1f031c13c2e648c23fdaaa6e33ad88e3) |

## Arquitectura y entrenamiento

El componente corresponde a la torre de audio y su proyector del modelo multimodal Kanana-2-o-1.3B de Kakao. La extracción conserva 268 tensores con el prefijo `model.audio_tower.` y mantiene la implementación nativa y la configuración del modelo original, de modo que la interfaz `forward` acepta entradas de audio ya preprocesadas (no medios en bruto). El proyector mapea las representaciones del encoder a la dimensión esperada por el modelo de lenguaje, que en este repositorio no está incluido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card documenta únicamente la procedencia y la verificación: los 268 tensores se cargaron estrictamente en la implementación nativa fijada y una pasada forward en CPU FP32 produjo valores finitos; un WAV real de 0,95 s a 16 kHz generó 12 tokens de salida de ancho 1280 usando un filtro mel triangular HTK aproximado. De los 225 tensores del encoder compartidos con el encoder oficial Kanana-2 Audio Encoder Tiny, 203 difieren en contenido de bytes aunque coinciden en nombre, forma y dtype. La comparación con ModelScope se limitó a rangos de bytes seleccionados, no al checkpoint completo.

## Capacidades

- Codificación de audio: transforma entradas de audio preprocesadas en secuencias de tokens de dimensión 1280.
- Proyector incluido: la salida del encoder se proyecta a la dimensión de entrada del modelo de lenguaje de Kanana-2-o.
- Integración con la implementación nativa de Transformers del modelo base (configuración y processor incluidos en el repositorio).
- No incluye el modelo de lenguaje, por lo que no realiza generación de texto, razonamiento, código ni matemáticas por sí solo.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el componente es un encoder de audio).
- Capacidades especiales: no disponibles más allá de la codificación de audio; no hay modo thinking, visión ni salida de audio.

## Casos de uso

- Reutilización en pipelines propios de audio: investigadores que ya dispongan de un LLM compatible pueden cargar este encoder y su proyector para construir un sistema multimodal de audio a texto, aprovechando la dimensión de salida de 1280 tokens.
- Auditoría y estudio de la arquitectura de Kanana-2-o: el repositorio permite inspeccionar tensor a tensor la torre de audio sin descargar el checkpoint completo, útil para análisis de arquitectura o comparativas con el encoder oficial Tiny.
- Verificación de procedencia en entornos regulados: los ficheros `validation.json`, `encoder_comparison.json`, `split.json` y `extraction.json` documentan hashes y comparaciones, lo que facilita auditorías de integridad en proyectos con requisitos de trazabilidad.
- Prototipado de clasificación de audio: usando la salida de 12 tokens por 0,95 s de audio a 16 kHz como características, se pueden entrenar cabezas ligeras para tareas de clasificación o detección sobre audio corto.
- Base para fine-tuning del encoder: al ser un componente aislado de 133 M de parámetros, es viable ajustarlo con datasets propios de audio en GPUs de gama media, sin cargar el modelo completo.
- Investigación sobre alineación audio-texto: combinado con un LLM externo y un proyector entrenado, sirve para experimentos de adaptación de encoders de audio a modelos de lenguaje.
- Docencia y formación: ejemplo práctico de cómo se estructura un componente multimodal (encoder más proyector) dentro de un modelo transformer grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es el smoke test: un WAV de 0,95 s a 16 kHz produjo 12 tokens de salida de ancho 1280 en una pasada forward en CPU FP32 con valores finitos. No se reportan métricas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (133 M de parámetros) y alrededor de 0,27 GB en FP16/BF16; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU, como demuestra el smoke test en CPU FP32.
- Opciones de despliegue: carga mediante el helper `component.load_component(".")` incluido en el repositorio, con `torch`, `transformers`, `safetensors` y `numpy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El helper usa inicialización en meta-device y `load_state_dict(..., assign=True)`, por lo que requiere una versión compatible de PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/kanana-2-o-1.3b-audio-encoder | 133 M (solo torre de audio y proyector) | no disponible | smoke test en CPU FP32; sin benchmarks | kanana-open-license | Hugging Face (extracción no oficial) |
| Kanana-2 Audio Encoder Tiny (oficial) | no disponible | no disponible | no disponible | kanana-open-license | oficial de Kakao; 203 de 225 tensores difieren en bytes del componente aquí descrito |
| kakaocorp/kanana-2-o-1.3b (modelo completo) | no disponible (1.3 B según nombre) | no disponible | no disponible | kanana-open-license | Hugging Face (oficial) |

No se dispone de datos suficientes para comparar con otros encoders de audio de la misma categoría (por ejemplo, Whisper encoder o Qwen-Audio encoder) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo completo: no incluye el modelo de lenguaje y no permite inferencia multimodal de extremo a extremo.
- Extracción no oficial: el repositorio no es una publicación de Kakao y no cuenta con soporte del autor original.
- Interfaz de entrada preprocesada: el `forward` espera audio ya procesado; el smoke test usó un filtro mel triangular HTK aproximado, lo que no garantiza paridad con el processor oficial.
- Sin benchmarks de calidad: no hay métricas de precisión, latencia ni throughput publicadas.
- Diferencia con el encoder oficial: 203 de 225 tensores del encoder difieren en bytes respecto al Kanana-2 Audio Encoder Tiny oficial, aunque coinciden en nombre, forma y dtype; el impacto en rendimiento downstream no se ha evaluado.
- Verificación parcial de procedencia: la comparación con el espejo de ModelScope se limitó a rangos de bytes seleccionados; el checkpoint completo no se descargó ni se hasheó de forma independiente.
- Licencia: se aplica la Kanana Open License del modelo upstream; es necesario revisar sus términos antes de cualquier uso comercial.
- Dependencia de versión: el helper requiere una versión de PyTorch compatible con `load_state_dict(..., assign=True)` y la inicialización en meta-device.
- Sesgos y alucinaciones: no disponibles, al no ser un modelo generativo.
- Idiomas y contexto: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/kanana-2-o-1.3b-audio-encoder
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia upstream: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/5112669c1f031c13c2e648c23fdaaa6e33ad88e3/LICENSE
