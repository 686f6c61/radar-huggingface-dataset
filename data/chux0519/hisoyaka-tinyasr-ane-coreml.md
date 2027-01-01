# chux0519/hisoyaka-tinyasr-ane-coreml

## Resumen

Hisoyaka TinyASR ANE (Core ML) Packs es un repositorio de conversiones a Core ML de los modelos de reconocimiento automatico del habla (ASR) TinyASR, originalmente publicados por TelegramMessenger bajo licencia Apache-2.0. El autor, chux0519, empaqueta codificadores Core ML optimizados para la Apple Neural Engine (ANE) junto con contenedores de decodificador en formato propietario `TZFD1` (extension `.tzfd`), orientados a inferencia local en dispositivos Apple.

El repositorio esta organizado en subdirectorios autocontenidos, cada uno correspondiente a un idioma, con ficheros fijados por SHA de commit y SHA-256 por fichero dentro del catalogo de modelos de Hisoyaka. En la informacion disponible solo aparece el paquete de coreano (`ko/`), que combina un encoder `Zapformer v10` en formato multifuncion `w8` (`encoder-multi-w8.mlmodelc`) y un decodificador `ko.tzfd`, con un tamano aproximado de 71,5 MB.

Su relevancia radica en que permite ejecutar ASR de baja latencia directamente sobre la Neural Engine de Apple sin depender de la nube, lo que resulta util para aplicaciones iOS/macOS con requisitos de privacidad estrictos. No se dispone de informacion detallada sobre arquitectura interna, numero de parametros ni metricas de rendimiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (Zapformer v10 en el paquete coreano); conversion a Core ML para Apple Neural Engine |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8 (encoder multifuncion), w9/w16 mencionados en la descripcion; el decodificador se distribuye en formato `.tzfd` |
| Idiomas soportados | coreano (`ko/`) en la informacion disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`) y contenedor `TZFD1` (`.tzfd`) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo original TinyASR mas alla de indicar que el encoder del paquete coreano corresponde a "Zapformer v10" y que se ha convertido a Core ML con funcionalidades `w9`/`w16` y `w8` multifuncion para la Apple Neural Engine. El decodificador se empaqueta como contenedor "decoder-only" en formato `TZFD1` (`.tzfd`), lo que sugiere un diseno encoder-decoder donde la parte decodificadora ha sido reempaquetada por Hisoyaka.

No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO. La model card remite a la atribucion upstream de TinyASR y YODAS (ver ficheros `LICENSE` y `NOTICE`), pero no detalla el proceso de entrenamiento. La conversion a Core ML constituye la modificacion principal documentada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano, segun el unico paquete publicado (`ko/`).
- Ejecucion acelerada en la Apple Neural Engine mediante Core ML.
- Empaquetado de encoder y decodificador por separado para facilitar la integracion en aplicaciones nativas de Apple.
- Fijado por SHA de commit y SHA-256 por fichero para trazabilidad en el catalogo de modelos de Hisoyaka.
- Soporte de multiples variantes numericas (`w9`/`w16` y `w8` multifuncion) segun la descripcion del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional (salida sonora) ni razonamiento multi-paso; esta informacion no esta disponible.

## Casos de uso

- Transcripcion local en aplicaciones iOS/macOS de notas de voz: el modelo puede convertir grabaciones de audio coreano en texto directamente en el dispositivo usando la Neural Engine, evitando el envio de audio a servidores externos y reduciendo el consumo de red.
- Subtitulacion offline para contenido en coreano: al ejecutarse sobre hardware Apple, permite generar subtitulos sin conexion en reproductores o herramientas de edicion, con privacidad total sobre el material audiovisual.
- Asistentes e interfaces de voz con requisitos de privacidad: util para aplicaciones sanitarias o corporativas donde el audio no puede salir del dispositivo; el paquete `.mlmodelc` y `.tzfd` se integra en pipelines nativos de Apple.
- Automatizacion de transcripciones en macOS para flujos documentales: por ejemplo, convertir grabaciones de reuniones en coreano a texto para indexar o clasificar documentos en una aplicacion de escritorio.
- Integracion en apps de accesibilidad auditiva: la ejecucion local en ANE ofrece baja latencia percibida en dispositivos Apple compatibles, lo que resulta adecuado para transcripcion casi en tiempo real.
- Prototipado de investigacion en ASR sobre Apple Silicon: el formato Core ML permite evaluar modelos TinyASR sin GPU dedicada, usando la NPU integrada de los chips M-series.
- Pipelines de datos en coreano en entornos con restricciones de red: la conversion a Core ML permite procesar lotes de audio de forma local, controlada por SHA-256 por fichero, lo que aporta trazabilidad en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente, ya que el modelo esta orientado a la Apple Neural Engine (memoria unificada de los chips Apple Silicon).
- Tamano del paquete de coreano: aproximadamente 71,5 MB segun la model card, lo que facilita su inclusion en aplicaciones de tamano comedido.
- GPU recomendadas: chips Apple con Neural Engine (M1 en adelante, A12 o superiores en iPhone/iPad); no se documentan requisitos para GPUs NVIDIA/AMD en el repositorio.
- Compatibilidad con GPU consumer: no disponible; el formato Core ML esta orientado a hardware Apple.
- Opciones de despliegue: integracion via Core ML en apps de Apple (Xcode, Create ML); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser formato estandar de servidor de modelos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| chux0519/hisoyaka-tinyasr-ane-coreml | no disponible | no disponible | coreano (en la informacion disponible) | Apache-2.0 | Core ML (`.mlmodelc`) y `TZFD1` (`.tzfd`) | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| TelegramMessenger/TinyASR | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | no disponible | Hugging Face (referenciado como upstream) |
| Otros modelos ASR Core ML | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar cuantitativamente con modelos ASR alternativos en parametros, contexto o rendimiento. La comparativa con el modelo original (TelegramMessenger/TinyASR) se limita a que este repositorio contiene conversiones a Core ML con modificaciones documentadas en `LICENSE` y `NOTICE`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento original de TinyASR se atribuye a YODAS, cuyos sesgos y cobertura linguisticas no se detallan aqui.
- Riesgo de alucinacion: aplicable a modelos ASR en forma de transcripciones inexactas o sustituciones de palabras, aunque no se aportan tasas de error (WER).
- Cobertura de idiomas: en la informacion disponible solo se publica el subdirectorio `ko/` (coreano); el soporte para otros idiomas no esta documentado en esta version del repositorio.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero requiere conservar avisos de licencia y atribucion (`LICENSE` y `NOTICE`); el autor indica que el codigo upstream pertenece a TelegramMessenger/TinyASR y los datos a YODAS, por lo que deben respetarse las condiciones de atribucion correspondientes.
- Naturaleza del contenedor `.tzfd`: es un formato propietario de Hisoyaka (`TZFD1`), por lo que su carga requiere las herramientas del proyecto Hisoyaka, no Core ML estandar.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la consulta) y modificado en un intervalo de un minuto; no hay validacion de calidad de la conversion documentada mas alla del fijado por SHA.
- La model card no especifica versiones minimas de iOS/macOS, requisitos de memoria en inferencia ni tolerancia a ruido del audio, datos relevantes para llevar el modelo a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chux0519/hisoyaka-tinyasr-ane-coreml
- Modelo upstream TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Ficheros de licencia y atribucion: `LICENSE` y `NOTICE` en la raiz del repositorio de Hugging Face
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
