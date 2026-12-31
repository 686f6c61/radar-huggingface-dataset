# Bochkov/BVV-TKN-Tri-16K-Protocol-v1

## Resumen

BVV-TKN-Tri-16K-Protocol-v1 es un tokenizador multilingüe de nivel de byte (ByteLevel BPE) desarrollado por Bochkov, acompañado de una especificación experimental de tokens de control denominada BVV Protocol v1. Se distribuye a través de la librería `tokenizers` de Hugging Face y está orientado a ruso, inglés y chino. Su vocabulario total es de 16.384 entradas: 16.128 identificadores ordinarios y 256 posiciones reservadas para el protocolo de control.

El problema que aborda es la definición de una interfaz fija y reproducible de posiciones de control (control tokens) para modelos de lenguaje compactos, separando el contenido ordinario del usuario de los identificadores estructurales del protocolo. La model card subraya de forma explícita que el repositorio no contiene pesos de red neuronal preentrenados: es únicamente un tokenizador y una especificación de protocolo.

Su relevancia actual es de carácter de investigación y educativo. El autor indica que el entrenamiento de frecuencias adicional es nulo ("corpus-free synthesis") y que el tokenizador se evaluó directamente sobre el corpus de prueba congelado de Wikipedia de noviembre de 2023, obteniendo una eficiencia intrínseca de 3,150730 BPT macro en sus tres idiomas principales, con reconstrucción exacta (0 fallos) en todos los documentos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (nivel de byte); no incluye arquitectura neural ni pesos de modelo |
| Parametros totales | No disponible (el repositorio no contiene pesos de red neuronal preentrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (un tokenizador no define ventana de contexto; el sufijo "16K" refiere al tamaño de vocabulario) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Ruso (ru), inglés (en), chino (zh) |
| Licencia | No disponible (campo de licencia no informado en la ficha de Hugging Face) |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); ficheros auxiliares `protocol.json`, `protocol.csv`, `PROTOCOL.md` |

Datos adicionales de vocabulario:

| Propiedad | Valor |
|---|---|
| Vocabulario ordinario | 16.128 (IDs 0-16127) |
| Posiciones de protocolo | 256 (IDs 16128-16383) |
| Posiciones funcionales con nombre | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 16.384 |
| Merges BPE binarios | 15.872 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | Identity |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |
| Entrenamiento adicional de frecuencias | Ninguno |
| Pesos neuronales preentrenados | No incluidos |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE con un alfabeto inicial de 256 bytes, 15.872 merges binarios y normalización de identidad (no se aplica NFC, NFKC ni preprocesado equivalente). La síntesis del vocabulario es "corpus-free", es decir, el autor no reporta entrenamiento adicional de frecuencias sobre un corpus.

Sobre el tokenizador se define BVV Protocol v1, una interfaz fija de 256 posiciones de control. Las categorías documentadas son: control de secuencia (offsets 0-15), conversación y roles (16-31), razonamiento y canales (32-47), herramientas y salida estructurada (48-79), código y fill-in-the-middle (80-95), marcadores de visión (96-127), marcadores de audio (128-143), marcadores de vídeo (144-159), documentos y anotaciones (160-191) y reserva futura (192-255). Identificadores concretos: BOS = 16128, EOS = 16129, PAD = 16130, fin de mensaje = 16145 y fin de turno = 16152.

La model card advierte de dos puntos críticos para la integración: el registro de un identificador especial no aporta la capacidad aprendida correspondiente (los marcadores de visión, audio o herramientas son solo posiciones vacías), y un modelo inicializado desde cero debe reservar al menos 16.384 filas de embedding, sin reutilizar matrices de embedding de modelos preentrenados existentes. El protocolo no añade automáticamente una plantilla de conversación entrenada; el contenido del usuario se codifica por separado de los identificadores de control.

## Capacidades

- Codificación y decodificación de texto en ruso, inglés y chino con nivel de byte y reconstrucción exacta verificada (0 fallos de reconstrucción).
- Vocabulario total de 16.384 identificadores: 16.128 ordinarios más 256 de protocolo.
- Interfaz de tokens especiales registrados en Hugging Face con 88 posiciones funcionales con nombre y 168 reservadas.
- Categorías de control para secuencia, roles de conversación, canales de razonamiento, herramientas y salida estructurada, código y fill-in-the-middle, y marcadores de visión, audio y vídeo.
- Codificación de texto ordinario independiente de los identificadores de protocolo (modo de texto ordinario).
- Equivalencia exacta con el tokenizador BPE ordinario original: los 9.919 documentos evaluados producen secuencias de IDs idénticas en modo de texto ordinario.
- No dispone de capacidades generativas, de razonamiento, de tool calling efectivo ni multimodales: las posiciones de visión, audio, vídeo y herramientas son marcadores sin capacidad aprendida asociada.
- No es un modelo de lenguaje: no genera texto, no razona y no realiza llamadas a funciones.

## Casos de uso

- Inicialización de modelos compactos desde cero: proporciona un vocabulario fijo de 16.384 filas de embedding y una convención de identificadores de control ya definida, lo que evita diseñar a mano un esquema de tokens especiales para modelos experimentales pequeños.
- Investigación en protocolos de tokens de control: permite comparar esquemas alternativos de identificación estructural (roles, canales de razonamiento, herramientas) sobre una base byte-level reproducible y con especificación versionada en `protocol.json` y `protocol.csv`.
- Tokenización multilingüe ruso-inglés-chino en entornos de byte-level: útil cuando se necesita una segmentación sin normalización (Identity) y con cobertura garantizada de cualquier secuencia UTF-8, incluidos textos mixtos como "Hello, мир! 你好！".
- Replicación de experimentos de tokenización: el corpus de evaluación congelado (Wikipedia de noviembre de 2023, 1.437 documentos y 6.299.068 bytes UTF-8 para TRI) permite reproducir las métricas de BPT macro y micro.
- Material educativo sobre BPE y tokens especiales: la model card incluye un ejemplo ejecutable de carga con `snapshot_download`, codificación sin tokens especiales, decodificación y construcción de un mensaje estructurado con BOS, inicio de mensaje, rol y fin de mensaje.
- Integración en pipelines de tokenización de código con fill-in-the-middle: el rango 80-95 reserva posiciones para FIM, de modo que un modelo futuro puede entrenarse sobre esas posiciones sin cambiar el vocabulario ni los IDs.
- Preprocesado de corpus para entrenamiento de modelos de tres idiomas: la eficiencia medida (4,397885 bytes/token en ruso, 3,249062 en inglés y 2,398099 en chino) permite estimar el coste de secuencia de un corpus antes de entrenar.

## Benchmarks y rendimiento

Evaluación del tokenizador sobre los corpus de prueba congelados de Wikipedia de noviembre de 2023, sin inyectar marcadores de protocolo en los documentos ordinarios.

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.999.866 | 19.965.289 |
| BPT macro | 3,150730 | 2,173200 |
| BPT micro | 3.149745 | 2,163836 |
| Fallos de reconstruccion | 0 | 0 |

Eficiencia por idioma principal (bytes por token):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 4,397885 |
| Ingles | 3,249062 |
| Chino | 2,398099 |

Verificación de ingeniería reportada por el autor:

| Propiedad | Resultado |
|---|---|
| Estado de cualificación | PASS |
| Perfil de cualificación | full |
| Grupos de comprobaciones superados | 27 |
| Posiciones de protocolo comprobadas | 256 |
| Alfabeto de bytes ordinario | 256 |
| Equivalencia con el tokenizador BPE ordinario original | 9.919 documentos con secuencias de IDs identicas |

El BPT macro se define como el recíproco del coste medio en tokens por byte UTF-8 por idioma; un BPT mayor indica representaciones más cortas para una cantidad fija de bytes de entrada. El autor advierte de que estas medidas conciernen la eficiencia intrínseca de la tokenización, no la calidad de un modelo de lenguaje aguas abajo.

## Requisitos de hardware

- VRAM para inferencia: no aplica. El repositorio no contiene pesos neuronales; solo requiere cargar `tokenizer.json` y, opcionalmente, `protocol.json` en memoria de CPU.
- GPU recomendadas: ninguna. La tokenización con la librería `tokenizers` se ejecuta en CPU; no se reportan requisitos de aceleración.
- GPU de consumo: irrelevante para este artefacto. Un modelo que se entrenara con este vocabulario necesitaría al menos 16.384 filas de embedding, pero el tamaño del modelo no está definido en la información disponible.
- Opciones de despliegue: la única vía documentada es `tokenizers` con `huggingface_hub.snapshot_download` y `Tokenizer.from_file("tokenizer.json")`. Para el camino alternativo se indica comprobar `editable.compile()` y usar `encode_special_tokens=True`; en runtimes sin `compile` se exige `no_padding()`, `no_truncation()` y el atributo `encode_special_tokens`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo de tokenización ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BVV-TKN-Tri-16K-Protocol-v1 | Tokenizador ByteLevel BPE + protocolo de control | No aplica (sin pesos) | No aplica | BPT macro 3,150730 en 3 idiomas | No disponible | Hugging Face, 0 descargas, 0 likes |
| BVV-TKN XL40 (variante citada en la model card) | Tokenizador ByteLevel BPE | No aplica (sin pesos) | No aplica | BPT macro 2,173200 en 40 idiomas; 19.965.289 tokens sobre 43.201.608 bytes | No disponible | Referenciado en la model card del repositorio |
| Otros tokenizadores multilingües de ~16K de vocabulario | Byte-level BPE | No aplica | No aplica | No disponible | No disponible | No disponible |

Nota: la model card únicamente proporciona datos comparativos frente a la variante XL40 del mismo autor. No se han incluido comparaciones con otros tokenizadores de terceros porque la información disponible no aporta métricas de esos modelos.

## Limitaciones y advertencias

- El repositorio no contiene pesos de red neuronal preentrenados: no puede usarse como modelo de generación ni evaluarse en MMLU, HumanEval, GSM8K u otros benchmarks de modelos de lenguaje.
- Los 256 identificadores de protocolo son posiciones de control sin capacidad aprendida; disponer de marcadores de visión, audio, vídeo o herramientas no dota al artefacto de esas capacidades.
- Un modelo inicializado desde cero con este tokenizador necesita al menos 16.384 filas de embedding; usar solo la longitud del vocabulario ordinario (16.128) daría lugar a errores de índice. Tampoco debe asumirse compatibilidad con matrices de embedding de modelos preentrenados existentes.
- Las filas de padding adicionales, si se asignan, deben excluirse de la generación salvo que se les atribuya un significado explícito.
- El protocolo no aporta una plantilla de conversación entrenada: el autor indica que el contenido del usuario se codifica por separado de los identificadores de control y que no se añade plantilla automáticamente.
- Cobertura idiomática restringida a ruso, inglés y chino. El comportamiento de eficiencia en otros idiomas no está documentado.
- Normalización Identity: no se corrige ni unifica Unicode, de modo que variantes de composición de caracteres producen secuencias de bytes distintas.
- Licencia no informada en la ficha de Hugging Face: no puede confirmarse el permiso de uso comercial ni las condiciones de redistribución.
- Riesgo de alucinación: no aplica a este artefacto, pero cualquier modelo que se entrene con él heredará los sesgos del corpus que se utilice, no los del tokenizador.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 2026-12-31: no existe historial de uso en producción.
- La referencia a arXiv:2612.48750 figura en las etiquetas del repositorio; no se ha verificado el contenido de ese artículo en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-16K-Protocol-v1
- Documentación del protocolo en el repositorio: `PROTOCOL.md` (referenciado en la model card)
- Versiones legibles por máquina: `protocol.json` y `protocol.csv` (referenciados en la model card)
- Conjunto de datos de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia de arXiv en las etiquetas del repositorio: arXiv:2612.48750 (sin enlace directo en la información disponible)
