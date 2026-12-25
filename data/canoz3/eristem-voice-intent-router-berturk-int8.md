# canoz3/eristem-voice-intent-router-berturk-int8

## Resumen

Eristem-voice-intent-router-berturk-int8 es un clasificador de intenciones de voz en turco con 60 clases, desarrollado por el usuario de Hugging Face `canoz3` para el proyecto ErişSTEM. Su objetivo es permitir que personas ciegas o con baja vision controlen aplicaciones mediante comandos de voz completamente sin conexion, sin mirar la pantalla ni depender de APIs en la nube. Se ha ajustado (fine-tuning) a partir de `dbmdz/bert-base-turkish-cased` (BERT de 110 millones de parametros) y se ha cuantizado a ONNX Dynamic INT8 con un tamano de 106,3 MB.

El modelo recibe la etiqueta de pantalla activa junto con la transcripcion de voz, bajo el formato `[ekran: <etiqueta>] <comando>`, y devuelve la intencion detectada, una confianza y, cuando corresponde, un slot numerico. Las 60 clases incluyen 59 acciones de accesibilidad y estudio mas una clase calibrada `none` para abstencion ante comandos fuera de dominio.

Su relevancia actual reside en que demuestra que un clasificador compacto basado en BERT, ejecutado solo con `onnxruntime` y `tokenizers` sobre una CPU de portatil, obtiene una latencia p50 de 33,7 ms y un uso de RAM de 205 MB, cifras muy por debajo de las de un modelo generativo de 1,5B en Ollama. El modelo se publica con licencia MIT y esta orientado a IA en el borde (edge AI) y tecnologia asistencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base, cased), cuantizado a ONNX Dynamic INT8 |
| Parametros totales | ~110 M (modelo base BERTurk) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT base: 512 tokens de entrada maxima) |
| Tipos de cuantizacion | Dynamic INT8 (ONNX, 106,3 MB) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecucion con onnxruntime; tokenizador con tokenizers) |
| Pipeline | text-classification |
| Clases | 60 (59 acciones + 1 clase `none`) |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `dbmdz/bert-base-turkish-cased`, un transformer encoder BERT en turco con 110 millones de parametros que distingue mayusculas y minusculas (cased). Sobre la salida de clasificacion se ha entrenado una cabeza de 60 clases correspondientes a intenciones de voz con contexto de pantalla. Posteriormente, el grafo se ha exportado a ONNX y cuantizado en modo Dynamic INT8, reduciendo el peso a 106,3 MB sin necesidad de GPU ni de PyTorch en inferencia.

No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO (poco habitual en un encoder de clasificacion). La model card indica que el conjunto de datos sigue un esquema "leak-free" dividido en 4.165 ejemplos de entrenamiento, 534 de validacion, 519 de test held-out y 23 ejemplos adversarios dificiles, con 0 fugas de datos y 0 datos personales. El autor reporta que la inferencia usa un umbral configurable (`threshold=0.55` por defecto, con valor estricto de 0.75 y 0.88 para ajustes sensibles) y que admite filtrar las clases permitidas mediante el parametro `allowed_kinds`, lo que permite reutilizar el modelo en otros proyectos.

## Capacidades

- Clasificacion de intenciones de voz en turco en 60 categorias orientadas a accesibilidad y estudio.
- Reconocimiento del contexto de pantalla, incorporado como prefijo `[ekran: <etiqueta>]`, lo que mejora la desambiguacion de comandos.
- Clase `none` calibrada para rechazar comandos fuera de dominio y evitar acciones erroneas.
- Extraccion de slots numericos (por ejemplo, `slot_number=53` para comandos como "ir a la pagina 53").
- Soporte para restriccion de clases via `allowed_kinds`, util para adaptar el router a otros dominios.
- Ejecucion completamente offline con `onnxruntime` y `tokenizers`, sin dependencias de PyTorch ni de cuentas en la nube.
- No es un modelo generativo: no produce texto libre ni razona en varios pasos; emite una etiqueta y una confianza.
- No soporta tool calling generico, vision ni audio de forma nativa; espera texto transcrito.

## Casos de uso

- Navegacion por voz para personas ciegas: el modelo permite ejecutar acciones como `read_screen`, `where_am_i` o `next_page` a partir de comandos en turco sin mirar la pantalla, con una latencia p50 de 33,7 ms en CPU, lo que resulta adecuado para interfaces asistivas en tiempo real.
- Aplicaciones de estudio y examenes accesibles: las 28 clases de "not, examen y aprendizaje" cubren acciones como `start_exam`, `next_question`, `flag_question` o `ask_hint`, integrables en una app de preparacion de examenes para usuarios con discapacidad visual.
- Control de ajustes de accesibilidad por voz: las clases `text_larger`, `text_smaller`, `toggle_dark`, `toggle_contrast` o `enable_assistant` permiten adaptar la interfaz sin salir del flujo de voz, con un umbral reforzado de 0,88 para ajustes sensibles.
- Router de comandos en aplicaciones de terceros: gracias a `allowed_kinds`, desarrolladores pueden seleccionar subconjuntos de las 60 clases (por ejemplo, solo las 18 de accesibilidad y voz) y reutilizar el modelo en sus propias apps sin reentrenar.
- Inferencia en dispositivos de bajo recurso (edge AI): con 106,3 MB de pesos y 205 MB de RAM en inferencia, puede desplegarse en portatiles, Raspberry Pi o terminales asistivas sin conexion a internet.
- Filtrado de falsos positivos en asistentes de voz: la clase `none` con umbral configurable permite descartar frases coloquiales ("annem yemegue cagiriyor" devuelve `none` con confianza 0,974) y evitar acciones no deseadas en produccion.
- Sistemas de dictado o control para entornos sin red: al no depender de APIs en la nube, es valido en entornos hospitalarios, educativos o institucionales con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card). No verificados externamente.

| Metrica | Valor | Umbral |
|---|---|---|
| Accuracy (test held-out, n=519) | 0,973 | th=0,55 |
| Macro-F1 (test held-out, n=519) | 0,947 | th=0,55 |
| Accuracy (test held-out, n=519) | 0,9769 | th=0,45 |

Comparativa de la model card (datos del autor):

| Modelo | Tamano / RAM | CPU p50 / p95 | Held-out (n=519) | Set dificil (n=23) | Accion erronea |
|---|---|---|---|---|---|
| qwen2.5:1.5b (Ollama Q4_K_M) | 986 MB / ~1,1 GB | 755 ms / 7.123 ms | No disponible | 26,1 % (6/23) | 1/3 |
| BILGEM-AI/Bilge-embedding-1B (LoRA) | ~1.213 MB | 346 ms / 515 ms | 96,72 % (F1 0,959) | 69,6 % (16/23) | 0/3 |
| BERTurk 110M ONNX INT8 (th=0,55) | 106,3 MB / 205 MB | 33,7 ms / 35,6 ms | 97,30 % (F1 0,947) | 65,2 % (15/23) | 0/3 |
| BERTurk 110M ONNX INT8 (th=0,35) | 106,3 MB / 205 MB | 33,7 ms / 35,6 ms | 97,30 % (F1 0,930) | 73,9 % (17/23) | 1/3 |

Entorno de medicion: CPU AMD Ryzen 7 5700U y, segun el autor, tambien Google Colab con GPU L4. El autor indica que, con umbral 0,75, se obtiene rechazo del 41/41 en pruebas de rechazo de entorno.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. Ejecucion en CPU con ~205 MB de RAM durante inferencia.
- GPU recomendadas: no aplica; el modelo esta cuantizado para CPU. Cualquier CPU x86-64 con AVX2 es adecuada.
- Cabe en GPU de consumo: si, aunque no es necesario; el peso de 106,3 MB cabe en cualquier GPU moderna si se desea acelerar con ONNX Runtime GPU.
- Opciones de despliegue: `onnxruntime` (CPU), `onnxruntime-gpu` con proveedores CUDA/TensorRT, `tokenizers` para el tokenizador; no se distribuye en formato GGUF, por lo que no esta pensado para llama.cpp ni Ollama directamente.
- Latencia y throughput estimados: p50 de 33,7 ms y p95 de 35,6 ms en AMD Ryzen 7 5700U segun el autor. El throughput no se indica en la informacion disponible.
- Dependencias: `onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub` (segun el ejemplo de inicio rapido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eristem BERTurk 110M INT8 | ~110 M | No disponible (BERT base 512) | 97,30 % acc / 0,947 F1 | MIT | Hugging Face, ONNX |
| BILGEM-AI/Bilge-embedding-1B (LoRA) | ~1 B | No disponible | 96,72 % acc / 0,959 F1 | No disponible en la informacion | Hugging Face |
| qwen2.5:1.5b (Ollama Q4_K_M, referencia generativa) | 1,5 B | No disponible | No disponible (26,1 % en set dificil) | No disponible en la informacion | Ollama |

No hay otros clasificadores comparables descritos en la informacion proporcionada. Los dos modelos anteriores actuan como referencias de la model card, no como alternativas equivalentes de clasificacion.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo; el corpus procede de un dataset propio en turco limitado al dominio ErişSTEM, por lo que generalizara peor en otros dominios.
- Alucinacion: al ser un clasificador discriminativo, no alucina texto, pero puede asignar etiquetas erroneas con alta confianza; se recomienda umbral estricto (0,75) o 0,88 para ajustes sensibles.
- Contexto e idioma: solo turco y solo texto transcrito; no procesa audio directo ni tiene ventana extensa. Frases muy indirectas pueden caer en la clase `none` por seguridad.
- Calibracion: los umbrales 0,55/0,45/0,35 se han validado sobre un set pequeno (n=519 y n=23); la variabilidad en produccion puede ser mayor.
- Uso comercial: licencia MIT permisiva, sin restricciones de uso comercial segun la model card. El modelo base conserva su propia licencia (no disponible en esta informacion).
- Despliegue: no hay versiones GGUF ni Ollama; la integracion exige ONNX Runtime. El `inference.py` del repo implementa logica adicional de thresholds que conviene revisar antes de reutilizar en produccion.
- Advertencia de evaluacion: los resultados de benchmark estan declarados por el autor y no han sido verificados externamente.

## Enlaces

- Hugging Face: https://huggingface.co/canoz3/eristem-voice-intent-router-berturk-int8
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Grafica de benchmark del repo: ./assets/benchmark_tr.svg (relativa al repositorio de Hugging Face)
- No se han facilitado enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
