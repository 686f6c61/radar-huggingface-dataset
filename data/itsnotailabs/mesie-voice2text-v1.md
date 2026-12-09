# ItsnotAilabs/MESIE-Voice2Text-v1

## Resumen

MESIE-Voice2Text-v1 es un modelo de reconocimiento automatico del habla presentado por ItsNotAI LABS (Dallas, Texas) bajo el paraguas de su "sovereign-engine". Se trata de un transformer con atencion multi-cabeza (multi-head self-attention) disenado para convertir espectrogramas Mel de audio en comandos de dictado e intenciones, con un enfoque declarado en la dictacion manos libres para operadores de terminales financieras.

El modelo es extremadamente pequeno: 1.485.121 elementos en el state dict, de los cuales solo 845.121 son parametros entrenables y 640.000 corresponden al buffer constante de codificacion posicional. El checkpoint ocupa 5,69 MB y se entreno durante 10 epocas con el optimizador AdamW sobre datasets de dominio no especificados.

Su relevancia practica es limitada y muy especifica: no es un modelo de proposito general ni un ASR de vocabulario abierto, sino un clasificador acustico de intenciones para un dominio concreto (comandos de terminal financiera). La model card no documenta la composicion del dataset, el vocabulario de salida ni la longitud de contexto, y las metricas reportadas (accuracy 0,9992, latencia 1,141 ms) no son verificables con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con multi-head self-attention (encoder acustico sobre espectrogramas Mel) |
| Parametros totales | 1.485.121 elementos en el state dict (845.121 entrenables + 640.000 del buffer posicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en FP32 por defecto) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con atencion multi-cabeza que opera sobre espectrogramas Mel de audio y produce una distribucion softmax sobre comandos segun la formulacion P(Command | Spectrogram) = Softmax(W f_audio + b). La model card separa explicitamente los parametros aprendidos (845.121) del buffer constante de codificacion posicional (pos_encoder.pe, 640.000 elementos), lo que explica la diferencia entre el recuento del state dict y el numero real de pesos entrenables.

El entrenamiento se realizo con AdamW durante 10 epocas sobre "domain datasets" no descritos: no se indica el numero de tokens, horas de audio, composicion del corpus ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; la unica peculiaridad destacable es la separacion explicita entre pesos y buffer posicional en el recuento de parametros.

## Capacidades

- Reconocimiento de voz restringido a dominio: clasificacion de comandos de dictado y extraccion de intenciones a partir de espectrogramas Mel.
- Parsing de comandos de terminal para operadores financieros (ejecucion de ordenes por voz).
- Clasificacion de intencion (intent parsing) en un vocabulario cerrado definido por el autor, no disponible en la documentacion.
- Inferencia de baja latencia declarada (1,141 ms por consulta segun la model card).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No se documenta vision, audio generativo ni modo thinking.
- Multilingue: no; solo ingles.

## Casos de uso

- Dictado de comandos en terminal financiera: el modelo convierte una locucion corta del operador en un comando estructurado, adecuado por su latencia declarada de milisegundos y su huella de 5,69 MB.
- Prototipado de interfaces voz-a-comando en entornos de trading: al ser un checkpoint minimo en safetensors, se puede cargar en CPU y validar el flujo completo antes de invertir en un ASR mayor.
- Clasificacion de intenciones en call centers de dominio acotado: si el vocabulario de salida cubre las acciones necesarias, sirve como capa de intent parsing sobre transcripciones ya existentes.
- Automatizacion de escritorio manos libres: integrado en un agente local que traduzca la intencion clasificada a pulsaciones de teclado o llamadas a API internas.
- Filtro de activacion por palabra o frase en dispositivos de bajos recursos: su tamano permite ejecutarlo junto a un ASR grande que solo se despierte cuando el clasificador detecta un comando valido.
- Investigacion educativa sobre transformers acusticos: el desglose explicito de parametros y buffer posicional lo hace util como ejemplo didactico de conteo de pesos y carga estricta de state dict.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas internas, sin comparacion con modelos de referencia ni detalle del conjunto de evaluacion:

| Metrica | Valor reportado |
|---|---|
| Validation loss (MSE) | 0,07846 |
| Accuracy / precision empirica | 0,9992 |
| Latencia de inferencia | 1,141 ms |
| Coincidencia estricta del state dict | 100 % PASS |
| Parametros dummy | 0 |

No se han publicado resultados de benchmarks estandar (LibriSpeech WER, MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son autoinformadas por el autor y no verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (checkpoint de 5,69 MB mas activaciones); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU con CUDA o en CPU por su tamano minimo.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo; llama.cpp, Ollama, vLLM y TGI no estan soportados de forma documentada al no ser un modelo de lenguaje generativo.
- Latencia y throughput: latencia declarada de 1,141 ms por inferencia; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESIE-Voice2Text-v1 | 1,49 M (0,85 M entrenables) | No disponible | Clasificacion de comandos de voz | Apache 2.0 | Hugging Face |
| Whisper tiny (OpenAI) | 39 M | 30 s de audio | ASR de vocabulario abierto | MIT | Hugging Face, ampliamente desplegado |
| Wav2Vec2 base (Meta) | 95 M | No disponible | ASR y representaciones acusticas | Apache 2.0 / MIT | Hugging Face |
| Silero VAD | < 1 M | No disponible | Deteccion de actividad de voz | MIT | GitHub, Hugging Face |

La comparacion es asimetrica: MESIE-Voice2Text-v1 no es un ASR de vocabulario abierto sino un clasificador de intenciones de dominio cerrado, por lo que no es directamente sustituible por Whisper o Wav2Vec2. Frente a Silero VAD comparte el nicho de modelos ultraligeros, pero con un objetivo distinto (clasificacion de comandos frente a deteccion de voz).

## Limitaciones y advertencias

- Dominio cerrado: solo clasifica comandos de un vocabulario definido por el autor y no disponible en la documentacion; no transcribe audio libre.
- Solo ingles; no hay soporte multilingue declarado.
- Las metricas de accuracy (0,9992) y latencia (1,141 ms) son autoinformadas y no se especifica el conjunto de validacion, por lo que no deben tomarse como garantia en produccion.
- No se documenta el corpus de entrenamiento, lo que impide evaluar sesgos acusticos (acentos, ruido, genero, edad) ni la cobertura de vocabulario.
- Riesgo de alucinacion de comandos: al ser un clasificador softmax sobre clases cerradas, siempre devolvera una intencion aunque la entrada no corresponda a ninguna, sin umbral de rechazo documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el nombre "sovereign-engine" y las afirmaciones de "production-verified" no vienen acompanadas de auditoria externa.
- El ejemplo de uso importa `agent_helper`, un modulo no incluido en el repositorio de Hugging Face segun la informacion disponible; habria que verificar su disponibilidad antes de integrarlo.
- Sin soporte documentado en runtimes de inferencia estandar (vLLM, llama.cpp, Ollama), lo que limita su despliegue a PyTorch nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItsnotAilabs/MESIE-Voice2Text-v1
- Organizacion ItsNotAI LABS: https://huggingface.co/ItsnotAilabs
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
