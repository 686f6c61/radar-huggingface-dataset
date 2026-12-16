# mobilint/YOLO12l-face

## Resumen

YOLO12l-face es un modelo de deteccion de rostros derivado de la familia YOLO12 en su variante grande (l), adaptado y cuantizado por Mobilint para su despliegue en aceleradores propietarios de la serie Aries-RB. El modelo parte del trabajo open source de akanametov/yolo-face y se distribuye en formato MXQv7, un formato de pesos cuantizados propio de la toolchain de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El modelo resuelve la tarea de deteccion de rostros en imagenes, evaluada sobre el conjunto WiderFace con un `hard_ap` de 0,85074 sobre 3226 muestras, con una retencion del 99,26 % respecto al modelo de referencia tras la cuantizacion. Su relevancia radica en que ofrece un pipeline de deteccion facial optimizado para hardware de inferencia dedicado, con artefactos verificables (hash SHA-256, run de release check y toolchain documentados).

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es un detector de objetos especializado en rostros, con licencia GPL-3.0 y un tamano de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12 (variante l) adaptada a deteccion facial, cuantizada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQ (MXQv7), 41 451 335 bytes |

Datos adicionales del artefacto: SHA-256 `b6e13c4ae09ec2a9d96965bad4766d4585c8f1705748f65a184aa63526c6966c`, variante `bias-corr-postact`, release check 1.5.1, run `20261205T091500Z-42e46535`, toolchain `2ce0bc8a4676`.

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO12 en su variante grande, tomada del proyecto `akanametov/yolo-face`, que adapta la familia YOLO a la deteccion de rostros. Sobre esa base, Mobilint aplica un proceso de cuantizacion y compilacion hacia su formato MXQv7, con una variante denominada `bias-corr-postact` y un esquema de inferencia `all`. El modelo soporta cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que corresponden a distintas configuraciones de paralelismo o agregacion en el acelerador Aries-RB.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento original ni sobre si hubo etapas de ajuste fino especificas mas alla de la adaptacion a rostros del proyecto yolo-face. Tampoco se documenta el uso de tecnicas como decodificacion especulativa o atencion lineal, que no aplican a un detector de objetos. La innovacion tecnica destacable es la propia cuantizacion MXQv7 con retencion declarada del 99,26 % en `hard_ap` respecto al modelo sin cuantizar.

## Capacidades

- Deteccion de rostros en imagenes, con evaluacion oficial sobre WiderFace (protocolo `widerface/widerface-hard-ap@1`).
- Salida de cajas delimitadoras con puntuacion de confianza, propia de la pipeline `object-detection`.
- Ejecucion en cuatro modos de inferencia (`single`, `multi`, `global4`, `global8`) para adaptarse a distintas configuraciones del acelerador Aries-RB.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general mas alla de la deteccion facial.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues ni modo de pensamiento (thinking).
- No procesa audio ni video de forma nativa; el procesamiento de video requeriria aplicar el detector fotograma a fotograma desde un pipeline externo.

## Casos de uso

- Control de acceso biometrico en entornos corporativos: el modelo detecta rostros en la imagen capturada por la camara y entrega las cajas al sistema de reconocimiento posterior; su `hard_ap` de 0,85074 en WiderFace lo hace adecuado para escenarios con rostros pequenos o parcialmente ocluidos.
- Moderacion y anonimizacion de imagenes: integrado en un pipeline de preprocesado, permite localizar rostros para aplicar desenfoque antes de publicar contenido en plataformas o medios.
- Analitica de aforo y presencia: combinado con un tracker externo, permite contar personas en grabaciones de vigilancia o retail procesando cada fotograma con el modo de inferencia adecuado al hardware.
- Automatizacion de flujos documentales: deteccion de la region facial en documentos de identidad para recortar y normalizar la foto antes de pasarla a un OCR o a un verificador de identidad.
- Preprocesado para modelos de reconocimiento facial: actua como etapa de deteccion previa que recorta y alinea rostros antes de alimentar un modelo de embedding facial, reduciendo el coste computacional del pipeline completo.
- Edicion fotografica automatizada: localizacion de rostros para aplicar retoque selectivo, etiquetado o recorte inteligente en herramientas de procesado por lotes.
- Investigacion en vision por computador: punto de partida cuantizado y verificable (hash y run de release documentados) para reproducir experimentos de deteccion facial en hardware Aries-RB.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| hard_ap | 0,85074 | WiderFace (val, all) | 3226 |
| Retencion hard_ap tras cuantizacion | 99,26 % | WiderFace | 3226 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo easy_ap, medium_ap, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo). Tampoco se proporcionan comparativas con otros detectores faciales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El artefacto MXQ ocupa 41 451 335 bytes (aproximadamente 40 MB), por lo que el peso en memoria es reducido; el consumo real depende del runtime de Mobilint y del modo de inferencia.
- GPU recomendadas: el modelo esta compilado para aceleradores Aries-RB de Mobilint; no se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) ni para otras plataformas.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es propietario y no se indica compatibilidad con CUDA ni con llama.cpp/Ollama.
- Opciones de despliegue: runtime de Mobilint con la libreria `mobilint` (campo `library_name: mobilint`). No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo deriva de `akanametov/yolo-face` (YOLO12l adaptado a rostros), pero no se han publicado en esta ficha metricas de ese proyecto ni de alternativas como RetinaFace o SCRFD que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO12l-face | no disponible | no aplica | hard_ap 0,85074 (WiderFace) | GPL-3.0 | Hugging Face, formato MXQ |
| akanametov/yolo-face (base) | no disponible | no aplica | no disponible | no disponible | GitHub |
| Alternativas (RetinaFace, SCRFD) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demograficos ni de iluminacion, pero al ser un detector facial entrenado sobre WiderFace es esperable un rendimiento inferior en rostros con oclusiones severas, angulos extremos o resoluciones muy bajas; no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos y falsos negativos propios de un detector; el `hard_ap` de 0,85074 implica una tasa de error no despreciable en el subconjunto dificil.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene componente linguistico.
- Restricciones de licencia: GPL-3.0, lo que impone obligaciones de copyleft en caso de distribucion de obras derivadas; conviene revisar la compatibilidad con el uso comercial previsto antes de integrarlo en productos propietarios.
- Caveat para produccion: el formato MXQv7 y los modos de inferencia estan ligados al runtime y a los aceleradores Aries-RB de Mobilint; no hay evidencia de portabilidad a GPUs estandar, lo que limita el despliegue fuera de ese ecosistema.
- El modelo tiene 3 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion comunitaria.
- No se documenta el numero de parametros ni la arquitectura exacta de la variante l, lo que dificulta estimar coste computacional y comparar con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLO12l-face
- Proyecto base yolo-face: https://github.com/akanametov/yolo-face
- Repositorio de artefactos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLO12l_face
