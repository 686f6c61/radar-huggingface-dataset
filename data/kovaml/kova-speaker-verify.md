# KovaML/Kova-Speaker-Verify

## Resumen

Kova-Speaker-Verify es un paquete de verificación de locutor desarrollado por KovaML que combina dos modelos públicos de embeddings de voz en formato ONNX (WeSpeaker ResNet34-LM y 3D-Speaker CAM++) con un banco de embeddings de terceros y sondas de comprobación. Su propósito es construir un perfil de voz personal a partir de unos 2,5 minutos de lectura (20-30 frases), de modo que el filtro "Mi voz" del asistente Kova Assistant reaccione únicamente a su propietario. El paquete incluye los pesos ONNX, un banco de 7.288 fragmentos de voz de FLEURS ru dev, LibriSpeech dev-clean y Kova TTS, 3.342 ejemplos degradados, 836 sondas de inicio de voz y clips de ruido para aumento de datos.

La relevancia del paquete reside en que no es un modelo nuevo, sino un sistema de enrollment y gating sobre modelos de speaker embedding ya existentes, con resultados medidos: un perfil de 147 s acepta el 92,9% de las ventanas del propietario (frente al 94,0% de un perfil manual de 12,8 min) y rechaza el 0% de extraños cercanos y el 0,26% de extraños en habitación contigua simulada. El repositorio ocupa 0,1 GB y está orientado a inferencia local en Mac mediante sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos de speaker embedding: WeSpeaker ResNet34-LM (256-dim) y 3D-Speaker CAM++ (`speech_campplus_sv_zh_en_16k-common_advanced`, 192-dim), ambos exportados a ONNX por sherpa-onnx |
| Parametros totales | No disponible (el paquete no declara el número de parámetros de los modelos ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa fragmentos de audio de 16 kHz mono con features filterbank Kaldi de 80 bins, en ventanas de 2,1 s y cultivos anidados de 2,1/1,1/0,72/0,44 s |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en ONNX; el banco y las sondas usan float16) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | apache-2.0-and-cc-by-4.0 (`license: other`, con `license_name: apache-2.0-and-cc-by-4.0`) |
| Formato de pesos | ONNX (`res34.onnx`, `cam.onnx`), `.npz` para banco, sondas y ruido |

## Arquitectura y entrenamiento

El sistema no entrena un modelo de extremo a extremo. Reutiliza dos modelos de embedding de locutor ya entrenados: WeSpeaker ResNet34-LM (entrenado sobre VoxCeleb, 256 dimensiones) y 3D-Speaker CAM++ (192 dimensiones), ambos exportados a ONNX por sherpa-onnx. La puntuación final de Kova promedia las puntuaciones coseno de los dos modelos. Sobre esa base, el enrollment corta la voz del usuario en piezas de 2,1 s, calcula embeddings de cultivos anidados y de tres copias degradadas de cada pieza (voz de fondo lejana, eco del asistente, limitación de banda) y entrena una regresión logística L2 por modelo contra el banco `bank.npz`.

El banco contiene 7.288 fragmentos de voz (FLEURS ru dev: 2.829; LibriSpeech dev-clean: 3.619; Kova TTS: 840) y 3.342 ejemplos degradados, más 836 sondas de inicio de voz (418 cercanas, 418 de habitación contigua simulada) por 5 ventanas. Tras el entrenamiento, el sistema valida el perfil: exige al menos 25 piezas utilizables, rechaza grabaciones con demasiadas piezas incoherentes (voz de fondo) o con puntuación demasiado alta en `probes.npz` (ruido), y eleva el umbral por perfil si el perfil resulta demasiado genérico. La construcción del perfil tras la última frase tarda 0,18-0,32 s en dos ejecuciones medidas.

## Capacidades

- Verificación de locutor (speaker verification) mediante puntuación coseno promediada de dos embeddings.
- Generación de embeddings de locutor de 256 y 192 dimensiones a partir de audio de 16 kHz mono.
- Enrollment automático de perfil de voz a partir de 20-30 frases cortas (unos 2,5 minutos de lectura).
- Aumento de datos durante el enrollment con copias degradadas (voz lejana, eco, limitación de banda) y cultivos anidados.
- Validación automática del perfil contra un banco de voces de terceros y sondas de ruido.
- Umbral adaptativo por perfil para evitar perfiles demasiado genéricos.
- Soporte de dos idiomas de referencia: ruso e inglés.
- Integración con sherpa-onnx para inferencia local en Mac.

## Casos de uso

- Filtro "Mi voz" en asistente de voz personal: el paquete permite que Kova Assistant ignore otras voces presentes en la sala y solo responda al propietario, con rechazo del 0% de extraños cercanos y del 0,26% en habitación contigua simulada.
- Enrollment rápido en dispositivo local: con 147 s de lectura (32 frases, 45 piezas) se obtiene un 92,9% de aceptación de ventanas del propietario, suficiente para un asistente doméstico sin sesión de dictado extensa.
- Detección de voz de fondo en grabaciones domésticas: el sistema rechaza la grabación de enrollment si demasiadas piezas son incoherentes con el resto, lo que sirve para avisar al usuario de que repita la lectura.
- Control de acceso de baja seguridad en aplicaciones de conveniencia: útil para activar comandos de voz del propietario en un entorno doméstico, siempre que no se use como autenticación.
- Segmentación de reuniones y transcripción con etiquetado de hablante: los embeddings de WeSpeaker y CAM++ pueden reutilizarse para agrupar fragmentos por locutor en audio de 16 kHz.
- Integración en pipelines de audio con sherpa-onnx: los dos ONNX pueden desplegarse en aplicaciones de escritorio o embebidas en Mac sin GPU dedicada, con un pico de 330 MB de RSS durante el enrollment.
- Evaluación de calidad de perfiles de voz: las sondas `probes.npz` permiten comprobar automáticamente si un perfil nuevo es demasiado permisivo antes de activarlo.

## Benchmarks y rendimiento

Resultados publicados en la model card (propietario: un hablante ruso con EarPods; conjunto de prueba: 463 ventanas de 3 s no vistas y 134 comandos de voz; extraños: 388 enunciados de FLEURS ru test, en cercanía y con filtro de habitación contigua simulada):

| Perfil | Ventanas del propietario | Comandos de voz del propietario | Extraños cercanos | Extraños, habitación contigua |
|---|---:|---:|---:|---:|
| Perfil manual, 12,8 min de dictado | 94,0% | 96,3% | 0% | 0,26% |
| Este paquete, 147 s (32 frases, 45 piezas) | 92,9% (peor sesión 92,2%) | 95,2% | 0% | 0,26% |

Prueba de transferencia con 40 hablantes de LibriSpeech test-clean (20 mujeres, 20 hombres, inglés de audiolibro en estudio; 45 piezas por hablante, 11 frases de media):

| Métrica | Resultado |
|---|---:|
| Enunciados propios aceptados, media (mínimo) | 99,9% (96,7%) |
| Hablantes con ≥ 90% de enunciados propios aceptados | 40 de 40 |
| Enunciados de otros hablantes de LibriSpeech aceptados, media | 0,54% |
| Hablantes que aceptan > 2% de otros | 2 (2,0% y 3,3%) |
| Extraños FLEURS ru, cercanos / habitación contigua | 0% / 0% |

Medición en MacBook Pro con Apple M5 Pro (64 GB de memoria unificada, macOS 27.3), Python 3.11, onnxruntime 1.32 con 2 hilos y carga media de fondo de 3-4. La construcción del perfil tras la última frase tardó 0,18 y 0,32 s en dos ejecuciones; el proceso de enrollment alcanzó un pico de 330 MB de RSS y estuvo listo 0,5 s después del arranque.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete ocupa 0,1 GB en disco y el enrollment alcanzó un pico de 330 MB de RSS en CPU.
- GPU recomendadas: no se especifican; el paquete está orientado a inferencia local con onnxruntime en Apple Silicon (medido en Apple M5 Pro). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (0,1 GB en disco), aunque la model card no reporta pruebas en GPU de consumo; la ejecución medida es en CPU con 2 hilos.
- Opciones de despliegue: sherpa-onnx (exportación y runtime de referencia), onnxruntime (Python 3.11, 2 hilos en la medición), y cualquier runtime compatible con ONNX.
- Latencia y throughput: construcción del perfil en 0,18-0,32 s tras la última frase; proceso listo 0,5 s después del arranque; pico de 330 MB de RSS. No se publican cifras de latencia por ventana ni de throughput de embedding.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kova-Speaker-Verify | No disponible (dos ONNX, 256-dim y 192-dim) | Ventanas de 2,1 s, audio 16 kHz mono, 80-bin Kaldi fbank | 92,9% aceptación propietario, 0% extraños cercanos, 0,26% habitación contigua (1 hablante ruso); 99,9% medio en 40 hablantes LibriSpeech | apache-2.0-and-cc-by-4.0 | Hugging Face, 0 descargas, 0 likes |
| WeSpeaker ResNet34-LM (componente) | No disponible | Embeddings de 256 dimensiones, 16 kHz mono | Entrenado en VoxCeleb; sin métricas propias en esta ficha | No disponible en la información proporcionada | ONNX incluido en el paquete; proyecto WeSpeaker en GitHub |
| 3D-Speaker CAM++ (componente) | No disponible | Embeddings de 192 dimensiones, 16 kHz mono | Modelo `speech_campplus_sv_zh_en_16k-common_advanced`; sin métricas propias en esta ficha | No disponible en la información proporcionada | ONNX incluido en el paquete; proyecto 3D-Speaker en GitHub |

No se dispone de datos de benchmarks de otros sistemas de verificación de locutor en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- No es verificación de identidad: es un filtro que ignora otras voces en la sala; una voz similar o una grabación del propietario puede pasar. No debe usarse para autenticación ni control de acceso.
- Un solo hablante real: los umbrales y comprobaciones se ajustaron sobre un hablante ruso y los mismos datos usados aquí, sin prueba independiente. La muestra del propietario se simuló cortando dictados previos, no con una lectura real.
- Transferencia en inglés de estudio: la prueba de 40 hablantes usó LibriSpeech, más fácil que un micrófono doméstico; no se usó ningún conjunto ruso multihablante etiquetado.
- Posible solapamiento de hablantes: FLEURS no tiene etiquetas de hablante, por lo que no se pudo comprobar que ru dev (banco) y ru test estén libres de solapamiento.
- El paquete tiene 0 descargas y 0 likes en Hugging Face, sin validación independiente de la comunidad.
- Licencia compuesta apache-2.0-and-cc-by-4.0: conviene revisar las obligaciones de atribución de CC-BY-4.0 antes de uso comercial.
- Los archivos `.npz` no contienen audio ni embeddings del propietario ni de otros usuarios de Kova; se construyeron solo con FLEURS ru dev, LibriSpeech dev-clean y Kova TTS, sin audio de test.
- Dependencia de sherpa-onnx y de la versión de onnxruntime (medido con 1.32): versiones distintas pueden alterar la latencia y los umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/KovaML/Kova-Speaker-Verify
- Perfil del autor en Hugging Face: https://huggingface.co/KovaML
- WeSpeaker (GitHub): https://github.com/wenet-e2e/wespeaker
- 3D-Speaker (GitHub): https://github.com/modelscope/3D-Speaker
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
- Kova TTS RU 1.7B 4bit MLX: https://huggingface.co/KovaML/Kova-TTS-RU-1.7B-4bit-MLX
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
