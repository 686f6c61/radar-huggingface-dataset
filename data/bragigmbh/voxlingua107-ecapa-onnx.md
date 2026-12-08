# bragigmbh/voxlingua107-ecapa-onnx

## Resumen

VoxLingua107 ECAPA ONNX es una conversion al formato ONNX del clasificador de identificacion de idioma `speechbrain/lang-id-voxlingua107-ecapa`, desarrollado originalmente por SpeechBrain y exportado por Bragi GmbH. El modelo resuelve una tarea concreta: dado un fragmento de audio de voz, determinar en que idioma se esta hablando entre un conjunto cerrado de 107 lenguas. No es un modelo generativo, sino un clasificador de audio que devuelve log-probabilidades por idioma y un embedding de locutor/utterance de 256 dimensiones.

La arquitectura es ECAPA-TDNN, una red neuronal convolucional con atencion y agregacion estadistica, pensada para tareas de reconocimiento de locutor y verificacion, adaptada aqui a la identificacion de idioma. El export contiene unicamente el clasificador: la extraccion de caracteristicas (Fbank de 60 canales mel con normalizacion por frase) debe realizarla el usuario fuera del grafo, lo que condiciona su integracion en produccion.

Es relevante para desarrolladores que necesitan un identificador de idioma ligero, determinista y sin dependencias de PyTorch, desplegable en entornos ONNX Runtime (CPU, GPU o edge). El artefacto pesa unos 85 MB en fp32 y mantiene una fidelidad numerica muy alta respecto al original (diferencia maxima absoluta de 1,3e-5), lo que lo hace adecuado para pipelines de enrutamiento de audio, preprocesado de ASR o filtrado de datasets multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (clasificador de idioma sobre embeddings) |
| Parametros totales | no disponible (peso del artefacto ONNX: 85 347 034 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio con T dinamico (frames Fbank) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | 107 idiomas (conjunto cerrado VoxLingua107); lista en `voxlingua107_labels.json` |
| Licencia | Apache-2.0 (pesos originales de SpeechBrain; dataset VoxLingua107 bajo CC-BY-4.0) |
| Formato de pesos | ONNX (`voxlingua107_ecapa.onnx`) + JSON de etiquetas |

## Arquitectura y entrenamiento

El modelo base es ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una arquitectura convolucional 1D con bloques residuales, atencion por canales y agregacion estadistica que produce un embedding de 256 dimensiones. Sobre ese embedding, una capa de clasificacion proyecta a 107 logits (uno por idioma). El grafo ONNX exportado contiene exclusivamente el clasificador: recibe `feats` con forma `[1, T, 60]` (Fbank de 60 mel con normalizacion de media por frase) y devuelve `logprobs` `[1, 107]` y `embedding` `[1, 256]`, ambos float32. La dimension temporal T es dinamica.

El entrenamiento original se realizo sobre VoxLingua107, un corpus de voz multilingue de YouTube con 107 idiomas, publicado bajo CC-BY-4.0. La model card no detalla el numero de horas, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales; esos datos deben consultarse en la model card del modelo base. La exportacion se realizo con torch 2.15 y speechbrain 1.0.3 sobre la revision `0253049ae131d6a4be1c4f0d8b0ff483a0f8c8e9`, y no es reproducible byte a byte, por lo que el sha256 publicado fija el artefacto concreto. La innovacion practica del export es la eliminacion de la dependencia de PyTorch en inferencia, manteniendo una fidelidad numerica de 1,3e-5 frente al original.

## Capacidades

- Identificacion de idioma en audio de voz con conjunto cerrado de 107 lenguas.
- Salida de log-probabilidades por idioma (`[1, 107]`), apta para umbrales de confianza y decisiones de rechazo.
- Salida de embedding de utterance de 256 dimensiones, reutilizable para tareas auxiliares (clustering, similitud, verificacion aproximada).
- Entrada con longitud temporal dinamica: admite clips de distinta duracion sin recompilar el grafo.
- Inferencia via ONNX Runtime, sin dependencia de PyTorch ni de SpeechBrain en el grafo.
- No soporta tool calling, function calling, agentes, vision ni audio generativo: es un clasificador puro.
- Capacidad multilingue limitada al conjunto cerrado de 107 idiomas; fuera de ese conjunto el modelo asigna probabilidad a la clase mas cercana sin garantia.

## Casos de uso

- Enrutamiento de llamadas en atencion al cliente: clasificar el idioma del cliente al inicio de la llamada y derivar al agente o cola adecuada, usando la salida de log-probabilidades para descartar casos de baja confianza.
- Preprocesado de pipelines ASR multilingues: seleccionar el modelo de reconocimiento de voz correcto antes de transcribir, reduciendo coste y errores de decodificacion en idioma equivocado.
- Filtrado y curacion de datasets de audio: etiquetar automaticamente grandes volumenes de grabaciones por idioma para construir corpus de entrenamiento o evaluacion.
- Moderacion y cumplimiento: detectar el idioma de contenido de audio subido por usuarios para aplicar politicas por region o idioma.
- Analitica de producto: medir la distribucion linguistica de interacciones de voz en una aplicacion para priorizar localizacion.
- Despliegue en edge: al ser un grafo ONNX de unos 85 MB ejecutable en CPU, puede integrarse en dispositivos con recursos limitados para clasificacion local sin enviar audio a la nube.
- Verificacion de calidad en doblaje y subtitulado: comprobar que la pista de audio corresponde al idioma esperado antes de publicar.

## Benchmarks y rendimiento

La model card reporta una evaluacion de conjunto cerrado sobre FLEURS restringida a cinco idiomas (en, de, fr, es, zh; indices 20/18/28/22/106):

| Metrica | Valor |
|---|---|
| Precision, clips de 2 s | 97,2 % |
| Precision, clips de 3 s | 98,4 % |
| Diferencia maxima absoluta vs. SpeechBrain | 1,3e-5 |

No se han publicado resultados de benchmarks completos sobre los 107 idiomas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el grafo (85 MB de pesos mas activaciones); en CPU el consumo es minimo.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT); no requiere A100/H100, una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer y en CPU: si, sin problema; tambien en dispositivos edge.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT), integracion en servicios Python/Java/C++, o conversion adicional a otros runtimes ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada. La latencia dependera del backend y de la duracion del clip; con clips cortos y CPU moderna se espera un coste bajo, pero no hay cifras publicadas.
- Nota critica: el usuario debe implementar fuera del grafo el frontend Fbank de SpeechBrain 1.0.3 (`n_mels=60`, `n_fft=400`, `hop=160`, `win=400`, ventana Hamming periodica, filtro triangular 0-8 kHz, `10*log10` con `amin=1e-10` y `top_db=80`) y la `InputNormalization(norm_type="sentence", std_norm=False)`. Sin ese frontend exacto, la fidelidad no se mantiene.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| bragigmbh/voxlingua107-ecapa-onnx | no disponible (85 MB fp32) | 107 | ONNX | Apache-2.0 | Export del clasificador; frontend Fbank externo |
| speechbrain/lang-id-voxlingua107-ecapa | no disponible | 107 | PyTorch/SpeechBrain | Apache-2.0 | Modelo original; requiere PyTorch y SpeechBrain |
| whisper (large-v3) | ~1550 M | ~99 | PyTorch/ONNX | MIT | Modelo generativo ASR con deteccion de idioma integrada; mucho mas pesado |
| VoxLingua107 clasicos (otros exports) | no disponible | 107 | variable | variable | Existen otros formatos comunitarios; no verificados aqui |

La comparativa con Whisper es orientativa: Whisper realiza identificacion de idioma como subproducto de la transcripcion, con mayor coste computacional, mientras que este modelo esta especializado y es mucho mas ligero.

## Limitaciones y advertencias

- Es un clasificador de conjunto cerrado: si el audio esta en un idioma no presente en los 107, el modelo devolvera una etiqueta incorrecta con posible alta confianza.
- El frontend de caracteristicas no esta incluido en el grafo; una implementacion distinta del Fbank de SpeechBrain degrada la precision sin aviso.
- Rendimiento dependiente de la duracion: la precision cae en clips de 2 s (97,2 %) frente a 3 s (98,4 %) en la evaluacion de cinco idiomas; para clips muy cortos o ruidosos el resultado es menos fiable.
- Sesgos del dataset VoxLingua107: al provenir de YouTube, puede infrarrepresentar variedades dialectales, acentos o registros formales, y sobrerrepresentar ciertos dominios.
- Riesgo de confusion entre lenguas cercanas (p. ej., variedades ibericas o eslavas) no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento VoxLingua107 es CC-BY-4.0 y requiere atribucion; la model card exige citar a SpeechBrain y a Bragi GmbH.
- La exportacion no es reproducible byte a byte; verificar el sha256 del artefacto antes de desplegar.
- No disponible: informacion sobre cuantizacion, latencia, throughput y evaluacion completa sobre los 107 idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/bragigmbh/voxlingua107-ecapa-onnx
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- SpeechBrain: https://speechbrain.github.io/
- Dataset VoxLingua107 (CC-BY-4.0): no disponible en la informacion proporcionada
- Paper ECAPA-TDNN: no disponible en la informacion proporcionada
