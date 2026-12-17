# 0720xxz/XiJinping-RVC-GPT-SoVITS-TTS

## Resumen

XiJinping-RVC-GPT-SoVITS-TTS es un paquete de pesos de clonacion de voz publicado por el usuario 0720xxz en Hugging Face, orientado explicitamente a investigacion defensiva (deteccion de deepfakes, verificacion de identidad de voz y seguridad de contenidos). El repositorio no contiene un modelo de lenguaje generativo, sino dos sistemas de sintesis de voz: por un lado, pesos GPT-SoVITS V2ProPlus (checkpoint GPT `wen3-e16.ckpt` y modelo SoVITS `Xi_e12_s2292.pth`), y por otro, un modelo RVC v2 a 48 kHz. Ademas incluye paquetes de voz `.gsvm` para la aplicacion movil GSV Mobile 3.2.1 en Android, con variante CPU y variante acelerada por NPU mediante QNN.

El modelo clona la voz de una persona real (Xi Jinping) a partir de grabaciones publicas, y el propio autor restringe su uso a fines defensivos, prohibiendo su empleo para suplantacion, fraude o desinformacion. El repositorio ocupa 5,4 GB y solo declara soporte para chino (`zh`). Su relevancia actual es doble: por un lado, como material de referencia para entrenar y evaluar detectores de audio sintetico; por otro, como ejemplo de las tensiones eticas y legales que rodean la clonacion de voz de figuras publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (checkpoint GPT + modelo SoVITS) y RVC v2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en `.ckpt`, `.pth` y paquetes `.gsvm`; el paquete QNN `.qnn.gsvm` implica cuantizacion para NPU, sin detalle de precision) |
| Idiomas soportados | chino (`zh`) |
| Licencia | `defensive-research-only` (campo `license: other`) |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), `.gsvm` y `.qnn.gsvm` (Android); WAV de muestra y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El sistema combina dos pipelines de sintesis de voz. El primero es GPT-SoVITS V2ProPlus, que empareja un checkpoint GPT (modelo autorregresivo de tokens semanticos) con un modelo SoVITS que convierte las representaciones semanticas en audio a 32 kHz. El segundo es RVC v2, un modelo de conversion de voz a 48 kHz. En ambos casos se trata de modelos acusticos de sintesis/clonacion, no de modelos de lenguaje de gran escala, por lo que no aplican conceptos como ventana de contexto o parametros activos.

El entrenamiento se realizo sobre grabaciones publicas de discursos, segmentadas con deteccion de actividad vocal (VAD) y etiquetadas automaticamente con `funasr paraformer-zh`. El conjunto v3 consta de 1517 segmentos, frente a los 1909 segmentos del conjunto de control de otra voz. La fase GPT-SoVITS se ejecuto en una RTX 4090D de 24 GB (con 5-8 GB de uso), y la fase RVC en una A800 de 80 GB. El entorno emplea torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0 y librosa 0.10.2. Los pesos entregados son el checkpoint GPT `wen3-e16.ckpt` (16 epocas) y el SoVITS `Xi_e12_s2292.pth` (epoca 12, paso 2292). Como metrica de similitud de voz, el autor reporta una similitud coseno de 0,8206 con resemblyzer en desarrollo, frente a una linea base intra-hablante de 0,8962 con grabaciones reales de la misma persona.

## Capacidades

- Clonacion de voz de un hablante concreto en chino a partir de texto (GPT-SoVITS) y conversion de voz (RVC).
- Sintesis a 32 kHz mediante GPT-SoVITS y a 48 kHz mediante RVC.
- Empaquetado para movil: paquetes `.gsvm` para GSV Mobile 3.2.1 en Android, con version CPU (`Xi_e12.gsvm`) y version NPU (`Xi_e12.qnn.gsvm`).
- Ajuste de velocidad de sintesis documentado en `GSV-SPEED.txt` (el modo QNN solo admite factor 1.0).
- Muestras de audio de prueba incluidos en el repositorio (`Xi_e12-75.wav` y variantes a 0.70, 0.80 y 0.85).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en deteccion de deepfakes: el paquete permite generar audio sintetico controlado para entrenar y validar clasificadores de audio falsificado, comparando caracteristicas espectrales y artefactos de sintesis entre GPT-SoVITS y RVC.
- Verificacion de identidad de voz: sirve como muestra negativa en sistemas de autenticacion por voz, midiendo la tasa de falsos positivos frente a grabaciones reales del hablante (el autor reporta similitud coseno 0,8206 con resemblyzer).
- Pruebas de robustez de sistemas anti-fraude: se pueden sintetizar llamadas o mensajes falsos en entorno controlado para evaluar la capacidad de deteccion de los sistemas de seguridad.
- Auditoria de plataformas de contenido: permite reproducir el tipo de audio que las politicas de moderacion deben detectar y marcar como contenido sintetico.
- Evaluacion de marcas de agua y trazabilidad: util para comprobar si las marcas de agua de audio o los metadatos sobreviven al pipeline GPT-SoVITS/RVC.
- Demostracion educativa sobre riesgos de la clonacion de voz: con las advertencias legales correspondientes, sirve para ilustrar el estado del arte de la tecnologia y sus implicaciones regulatorias.
- Pruebas de despliegue movil: los paquetes `.gsvm` permiten evaluar la inferencia en Android con CPU y NPU (QNN), comparando latencia y calidad de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la similitud de voz con resemblyzer (0,8206 en desarrollo frente a una linea base de 0,8962), que no constituye un benchmark estandar de TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita para inferencia. El autor indica que el entrenamiento GPT-SoVITS uso 5-8 GB en una RTX 4090D de 24 GB; la inferencia deberia requerir menos, aunque no se especifica.
- GPU recomendadas: el entrenamiento se realizo en RTX 4090D (24 GB) y A800 (80 GB); para inferencia no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: probable, dado el uso de 5-8 GB durante el entrenamiento, pero no confirmado para inferencia.
- Opciones de despliegue: GPT-SoVITS (escritorio, con entorno propio) y GSV Mobile 3.2.1 en Android (CPU o NPU mediante QNN).
- Latencia y throughput: no disponibles. El modo QNN solo admite sintesis a 1.0x de velocidad.
- Almacenamiento: el repositorio completo ocupa 5,4 GB; los pesos `.pth` y `.ckpt` se sirven con Git LFS.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| XiJinping-RVC-GPT-SoVITS-TTS | Clonacion de voz (GPT-SoVITS + RVC) | zh | defensive-research-only | Hugging Face, 5,4 GB |
| GPT-SoVITS V2ProPlus (base) | Framework TTS/clonacion | multiidioma (segun version) | MIT (segun proyecto original) | GitHub y Hugging Face |
| RVC v2 (base) | Conversion de voz | multiidioma | MIT (segun proyecto original) | GitHub |
| Modelos de deteccion de deepfake (p. ej. AASIST) | Clasificador de audio | no aplica | variable | Hugging Face / GitHub |

La comparativa con modelos de la misma categoria (clonacion de voz de un hablante concreto) no esta disponible en la informacion proporcionada. Frente a los frameworks base GPT-SoVITS y RVC, este repositorio aporta pesos afinados para un unico hablante y paquetes para movil, pero no anade arquitectura nueva.

## Limitaciones y advertencias

- Uso restringido: la licencia `defensive-research-only` prohibe expresamente su uso para suplantacion, fraude, falsificacion de declaraciones o difusion de desinformacion.
- Riesgo legal: la sintesis de la voz de una persona real puede infringir derechos de imagen, voz y normativa de contenido sintetico; el autor indica que retirara el repositorio si el titular lo solicita.
- Obligacion de etiquetado: el autor recuerda que el audio sintetico debe marcarse de forma visible conforme a normativas como las disposiciones chinas sobre informacion sintetica.
- Sesgos y calidad: el modelo se entrena solo con chino y con grabaciones de discursos publicos; el rendimiento fuera de ese dominio (otros idiomas, ruido, emociones) no esta documentado.
- Similitud imperfecta: la similitud de voz medida (0,8206) es inferior a la linea base de grabaciones reales (0,8962), por lo que la deteccion automatica puede distinguirlo en algunos casos.
- Sin datos de benchmarks ni de latencia, lo que dificulta evaluar su calidad objetiva.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; soporte y mantenimiento no garantizados.
- La variante QNN solo sintetiza a velocidad 1.0x, lo que limita su uso en movil.

## Enlaces

- Hugging Face: https://huggingface.co/0720xxz/XiJinping-RVC-GPT-SoVITS-TTS
- GPT-SoVITS (proyecto base): https://github.com/RVC-Boss/GPT-SoVITS
- RVC (proyecto base): https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- FunASR (etiquetado automatico): https://github.com/modelscope/FunASR
- Resemblyzer (metrica de similitud de voz): https://github.com/resemble-ai/Resemblyzer
