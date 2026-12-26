# Blackboat/blitztext-cohere-nano-int8

## Resumen

blitztext-cohere-nano-int8 es una exportación a ONNX con cuantización int8 del modelo de reconocimiento automático de voz Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs y adaptado por Blackboat para su aplicación Blitztext for Windows. El modelo toma audio mono a 16 kHz y devuelve texto con puntuación y mayúsculas, y está pensado para dictado y transcripción en equipos de sobremesa con CPU.

La adaptación no es un simple volcado de pesos: Blackboat exportó el modelo a tres grafos ONNX (frontend de audio, encoder y decoder con caché clave/valor), cuantizó las multiplicaciones matriciales a int8 por canal y rediseñó la cuantización de activaciones para usar una escala por paso temporal, lo que reduce drásticamente los errores en audio con picos de volumen. El resultado ocupa 0,6 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra una vía práctica de despliegue local de ASR neuronal de calidad competitiva en Windows sin GPU: 3,90 % de WER en alemán sobre FLEURS con dos hilos de CPU. El precio es una integración acoplada a una aplicación concreta, sin código de inferencia autónomo ni soporte para uso fuera de Blitztext.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer exportado a ONNX (tres grafos: frontend de audio, encoder y decoder con caché clave/valor) |
| Parametros totales | no disponible (tamaño del repo: 0,6 GB; `encoder.data` 496,5 MB y `decoder.data` 142,7 MB en int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base cubre 14 idiomas; `cohere.json` define límites para audio largo) |
| Tipos de cuantizacion | Pesos int8 con signo por canal; activaciones uint8 simétricas alrededor de 128 cuantizadas en tiempo de ejecución con una escala por paso temporal (`v2`) |
| Idiomas soportados | Alemán (de) y inglés (en) configurados en `cohere.json`; el modelo original cubre 14 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`frontend.onnx`, `encoder.onnx`, `decoder.onnx`) con ficheros `.data` asociados, más `tokenizer.json` y `cohere.json` |

## Arquitectura y entrenamiento

El modelo base, Cohere Transcribe 2.0 Nano (revisión `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`), es un sistema ASR encoder-decoder de Cohere y Cohere Labs. Blackboat lo exportó a ONNX como tres grafos encadenados: un frontend de audio (1,18 MB de pesos), un encoder (496,5 MB) y un decoder con caché clave/valor (142,7 MB), cada fichero `.onnx` acompañado de su `.data` homónimo en la misma carpeta.

La cuantización aplica int8 por canal a las multiplicaciones matriciales de encoder y decoder y uint8 simétrico a las activaciones en tiempo de ejecución. La innovación principal de la revisión `v2` es usar una escala de activación por paso temporal en lugar de una sola escala por tensor: en audio real, unos pocos pasos pueden ser hasta cien veces más fuertes que el resto y fijaban la escala global, dejando al resto con muy pocos de los 256 niveles disponibles. Con `v2`, el WER alemán bajó del 7,35 % al 3,90 % a cambio de entre un 5 % y un 12 % más de tiempo de dictado según el procesador. También se eliminó la cabeza de timestamps por palabra y se añadió `cohere.json` con los tokens de prompt para alemán e inglés y límites de audio largo.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz con salida de texto en minúsculas/mayúsculas y con puntuación, a partir de audio mono a 16 kHz.
- Soporte de alemán e inglés configurado explícitamente mediante tokens de prompt en `cohere.json`; el modelo base cubre 14 idiomas.
- Gestión de audio largo mediante los límites definidos en `cohere.json`.
- Decodificación greedy sobre CPU con ONNX Runtime.
- No incluye cabeza de timestamps por palabra (eliminada en la exportación).
- Detección de integridad de ficheros: la aplicación verifica tamaño y SHA-256 de cada archivo.
- No es un modelo de propósito general: no ofrece tool calling, razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Dictado en escritorio Windows: transcripción en tiempo real de voz a texto con puntuación automática, usada directamente por Blitztext for Windows; el modelo está optimizado para CPU con dos hilos y no requiere GPU.
- Transcripción de reuniones o notas de voz en alemán: con una ventana de audio gestionada vía `cohere.json`, se procesan grabaciones mono a 16 kHz y se obtiene texto con puntuación listo para revisión.
- Accesibilidad y entrada de texto por voz: en equipos sin GPU dedicada, el consumo de 0,6 GB de pesos permite integrar ASR en aplicaciones de accesibilidad con hardware modesto.
- Procesado por lotes de grabaciones cortas en entornos con limitación de recursos: el formato ONNX int8 con decodificación greedy es adecuado para servidores sin aceleradores donde no se requiere timestamps por palabra.
- Transcripción en inglés o alemán en aplicaciones de terceros: siempre que el desarrollador parta del modelo original de Cohere para construir su propia integración, ya que esta exportación está atada a la aplicación Blitztext.
- Verificación de la degradación de cuantización: el repositorio publica WER medidos con y sin VNNI, lo que sirve como referencia para evaluar si una cuantización int8 por paso temporal es aceptable en un pipeline propio.
- Evaluación de robustez en audio con dinámica amplia: la cuantización `v2` con escala por paso temporal está pensada para grabaciones donde algunos segmentos son mucho más fuertes, como dictado con picos de volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá del WER en alemán reportado por el autor.

| Benchmark | Modelo | Hardware / configuración | Resultado |
|---|---|---|---|
| FLEURS de (862 grabaciones, 18.664 palabras, 3,15 h) | blitztext-cohere-nano-int8 `v2` | Windows Server 2025 x64, Intel Xeon 6973P-C, 2 hilos | WER 3,90 % (IC 95 %: 3,52–4,30) |
| FLEURS de | blitztext-cohere-nano-int8 `v1` | mismo entorno | WER 7,35 % (IC 95 %: 6,79–7,92) |
| FLEURS de | blitztext-cohere-nano-int8 `v2` | AMD EPYC 7763 sin VNNI, audio 16 bits, `session.x64quantprecision=1` | WER 3,91 % (IC 95 %: 3,52–4,30) |
| FLEURS de | blitztext-cohere-nano-int8 `v1` | AMD EPYC 7763 sin VNNI | WER 7,46 % |

El WER se calcula sobre todas las palabras tras normalización de texto alemán, en la salida bruta del modelo, con decodificación greedy en CPU y con intervalos obtenidos por 10.000 muestras bootstrap de las grabaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el repositorio ocupa 0,6 GB y los pesos suman en torno a 640 MB (496,5 MB del encoder + 142,7 MB del decoder + 1,18 MB del frontend). El consumo de RAM adicional de ONNX Runtime y del estado de inferencia no está especificado.
- GPU recomendadas: no aplica; la exportación está diseñada para CPU con ONNX Runtime (el autor no distribuye código para ejecutarlo en GPU).
- Cabe en cualquier PC con varios GB de RAM libre; no requiere GPU de consumo.
- Procesadores con y sin VNNI: con VNNI funciona por defecto; sin VNNI es obligatorio el ajuste `session.x64quantprecision=1`, o ONNX Runtime calcula productos incorrectos.
- Opciones de despliegue: Blitztext for Windows (0.1.6 en adelante para `v2`, 0.1.3–0.1.5 para `v1`), que carga los ficheros con ONNX Runtime y comprueba tamaño y SHA-256. No se distribuye código de inferencia independiente ni se adapta para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que un dictado tarda entre un 5 % y un 12 % más en `v2` que en `v1` según el procesador, y las pruebas se hicieron con dos hilos.

## Comparativa con modelos similares

No se han publicado datos comparativos frente a modelos de la misma categoría en la información disponible. La única referencia interna es la propia revisión `v1` del mismo modelo, con WER alemán de 7,35 % frente al 3,90 % de `v2`. Se recomienda partir del modelo base CohereLabs/cohere-transcribe-2.0-nano para cualquier comparación con alternativas de ASR.

## Limitaciones y advertencias

- Integración exclusiva con la aplicación Blitztext for Windows: los nombres de fichero, el diseño de `cohere.json` y las etiquetas siguen lo que espera la app, y el autor indica expresamente que no hay código listo para ejecutar los ficheros en otros sitios ni se da soporte para ello.
- Idiomas limitados en esta exportación: solo alemán e inglés están configurados, frente a los 14 idiomas del modelo original.
- Sin timestamps por palabra: la cabeza correspondiente se eliminó en la exportación.
- Sin soporte de GPU en la exportación entregada.
- Requisito de ajuste obligatorio en CPU sin VNNI: sin `session.x64quantprecision=1`, ONNX Runtime calcula productos incorrectos.
- WER medido sobre habla leída de FLEURS; el propio autor advierte de que el habla leída es más fácil que el dictado real, por lo que los números empeorarán con grabaciones propias.
- Sin cifras de latencia ni throughput absolutas: solo la penalización relativa del 5–12 % de `v2` frente a `v1`.
- Licencia Apache 2.0, compatible con uso comercial, pero con obligación de atribución; el autor aclara que Cohere no respalda ni esta exportación ni Blitztext.
- El autor solicita SHA-256 de cada fichero para verificar integridad, lo que conviene replicar en cualquier uso propio.
- Sesgos conocidos y riesgo de alucinación en transcripción no documentados en la información disponible.
- Uso compartido de hardware: los benchmarks se midieron con dos hilos, por lo que los tiempos pueden variar según la carga del procesador.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Blackboat/blitztext-cohere-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Dataset FLEURS usado en la evaluación: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
