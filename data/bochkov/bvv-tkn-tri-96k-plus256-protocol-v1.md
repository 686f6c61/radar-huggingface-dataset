# Bochkov/BVV-TKN-Tri-96K-Plus256-Protocol-v1

## Resumen

BVV-TKN-Tri-96K-Plus256-Protocol-v1 es un tokenizador multilingue experimental publicado por Bochkov en Hugging Face, disenado para ruso, ingles y chino. No contiene pesos de ningun modelo neuronal preentrenado: es exclusivamente un tokenizador de nivel de byte con BPE (ByteLevel BPE) acompanado de un protocolo de tokens de control fijo de 256 posiciones denominado BVV Protocol v1.

El vocabulario ordinario tiene exactamente 98.304 entradas (identificadores 0 a 98303) y se le anaden 256 posiciones de protocolo reservadas para tokens especiales funcionales (BOS, EOS, PAD, fin de mensaje, fin de turno, roles, razonamiento, herramientas, codigo, placeholders de vision, audio y video, documentos y anotaciones), alcanzando un total de 98.560 identificadores. De esas 256 posiciones, 88 estan asignadas con nombre y 168 quedan reservadas. El tokenizador se presenta con normalizacion identidad, 98.048 merges BPE binarios y un alfabeto inicial de 256 bytes.

Su relevancia es metodologica: propone una interfaz de tokens de control estandarizada y sin ambiguedad para modelos de lenguaje desde la fase de inicializacion, con evaluacion reproducible sobre corpus de Wikipedia congelados de noviembre de 2023 y verificacion de reconstruccion exacta en todos los documentos evaluados. Es un recurso de investigacion y educativo, no un modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE con protocolo de tokens de control (no es un modelo neuronal; sin pesos) |
| Parametros totales | no disponible (no contiene pesos preentrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (tokenizador sin ventana de contexto; el protocolo define 256 posiciones de control) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | ruso, ingles, chino (tres idiomas primarios) |
| Licencia | no disponible |
| Formato de pesos | No hay pesos; los ficheros son `tokenizer.json`, `protocol.json`, `protocol.csv` y `PROTOCOL.md` |

Datos adicionales del tokenizador: familia BVV-TKN Tri, vocabulario ordinario de 98.304 entradas, 256 posiciones de protocolo, 88 posiciones funcionales con nombre, 168 reservadas, 98.048 merges BPE binarios, alfabeto inicial de 256 bytes, normalizacion identidad, modo de protocolo con tokens especiales registrados en Hugging Face y sin entrenamiento adicional basado en frecuencia.

## Arquitectura y entrenamiento

No se trata de un modelo de lenguaje sino de un componente de preprocesamiento. El algoritmo es ByteLevel BPE con normalizacion identidad, lo que garantiza que el texto se represente sin Transformaciones Unicode previas y que la reconstruccion byte a byte sea exacta. La etiqueta `corpus-free-synthesis` sugiere que la construccion de los merges no depende de un corpus de entrenamiento convencional, aunque la model card no detalla el procedimiento de sintesis en los fragmentos disponibles.

La innovacion tecnica principal es el BVV Protocol v1: un espacio de 256 posiciones contiguas de tokens especiales que ocupan los identificadores 98304 a 98559 y que se agrupan semanticamente por rangos de offset: 0-15 control de secuencia, 16-31 conversacion y roles, 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 placeholders de vision, 128-143 de audio, 144-159 de video, 160-191 documentos y anotaciones, y 192-255 reserva futura. Entre los tokens con nombre concreto figuran BOS (98304), EOS (98305), PAD (98306), fin de mensaje (98321) y fin de turno (98328).

La model card advierte explicitamente de que el registro de un identificador especial no implica que exista capacidad aprendida asociada: una inicializacion de modelo nueva necesita al menos 98.560 filas de embedding (o 99.328 si se alinea a 1.024) y no debe reutilizar matrices de embedding de modelos preentrenados.

## Capacidades

- Tokenizacion byte-level reversible en ruso, ingles y chino, con reconstruccion exacta verificada: 0 fallos en 1.437 documentos del corpus TRI y 0 fallos en 8.482 documentos del corpus XL40.
- Interfaz determinista de 256 tokens de control para marcar estructura de secuencia, roles de conversacion, canales de razonamiento, llamadas a herramientas, salida estructurada y bloques de codigo.
- Placeholders definidos para vision, audio, video, documentos y anotaciones (no implican capacidad multimodal aprendida).
- Equivalencia verificada con el tokenizador BPE ordinario original: los 9.919 documentos evaluados producen secuencias de identificadores identicas en modo de texto ordinario.
- Soporte de tokens especiales registrados segun la convencion de Hugging Face.
- No incluye plantilla de conversacion entrenada; el protocolo no anade esa plantilla automaticamente.
- No es un modelo generativo: no hace razonamiento, generacion de texto, codigo ni tool calling por si mismo.

## Casos de uso

- Entrenamiento de modelos multilingues ruso-ingles-chino desde cero: util para inicializar la capa de embeddings con 98.560 filas y una interfaz de tokens de control coherente y documentada desde el primer paso, evitando definir tokens especiales ad hoc.
- Estandarizacion de formatos de chat en investigacion: el rango 16-31 (roles) y los tokens de fin de mensaje y fin de turno permiten construir conversaciones multi-turno con delimitadores explicitos y sin ambiguedad, como muestra el ejemplo de la model card.
- Investigacion sobre canales de razonamiento: los offsets 32-47 permiten etiquetar de forma separada contenido de razonamiento y respuesta, lo que facilita experimentos de tipo thinking mode sin mezclar tokens ordinarios con marcadores de control.
- Integracion de tool calling en prototipos: los offsets 48-79 reservan identificadores para llamadas a herramientas y salida estructurada, lo que simplifica el parseo de dialectos de funcion en pipelines propios.
- Analisis de eficiencia de tokenizacion por idioma: con BPT documentado por idioma (ruso 5,749910; ingles 4,185308; chino 3,962594 bytes por token) se puede comparar la longitud de representacion de corpus propios frente al corpus de referencia de Wikipedia.
- Pruebas de compatibilidad y regresion de tokenizadores en CI: la equivalencia verificada en 9.919 documentos frente al tokenizador padre permite usarlo como referencia para detectar regresiones en el pipeline de tokenizacion.
- Docencia: caso de estudio sobre diseno de vocabularios, separacion entre vocabulario ordinario y espacio de protocolo, y verificacion formal de reconstruccion byte-exacta.

## Benchmarks y rendimiento

La model card documenta evaluacion intrinseca del tokenizador (no calidad de modelo, sino eficiencia de tokenizacion) sobre los corpus de test congelados de Wikipedia de noviembre de 2023:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.396.938 | 12.208.825 |
| Macro BPT | 4,509876 | 3,517523 |
| Micro BPT | 4,509197 | 3,538556 |
| Fallos de reconstruccion | 0 | 0 |

Eficiencia por idioma principal (bytes por token):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,749910 |
| Ingles | 4,185308 |
| Chino | 3,962594 |

El macro BPT es el reciproco del coste medio de tokens por byte UTF-8 por idioma; a mayor BPT, representacion mas corta para una cantidad fija de bytes. En verificacion de ingenieria la model card indica estado PASS, perfil completo, 27 grupos de comprobacion superados, 256 posiciones de protocolo verificadas y equivalencia ordinaria en los 9.919 documentos evaluados (1.437 + 8.482). No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) porque no existe modelo de lenguaje asociado.

## Requisitos de hardware

- No requiere GPU ni memoria HBM: es un tokenizador sin pesos neuronales.
- Se ejecuta en CPU con la libreria `tokenizers` de Hugging Face; el coste en memoria es el del vocabulario (98.560 entradas) y la tabla de merges (98.048 merges binarios), del orden de unos pocos megabytes.
- Cabe indistintamente en maquinas consumer: portatil con CPU, Raspberry Pi, entorno de CI (GitHub Actions, GitLab CI), contenedores sin GPU.
- Despliegue: instalacion con `pip install tokenizers huggingface_hub` y carga mediante `Tokenizer.from_file` o `snapshot_download`. No aplica despliegue con vLLM, llama.cpp, Ollama o TGI salvo que se use dentro de un modelo de lenguaje que lo adopte como tokenizador, caso en el que los requisitos de hardware los dictaria dicho modelo.
- Nota de integracion: el ejemplo de la model card usa la API de `tokenizers` que expone `compile()` con `encode_special_tokens=True`, con rama alternativa para versiones sin `compile()`. Las matrices de embedding del modelo que lo consuma deben declarar como minimo 98.560 filas, no 98.304.
- Latencia y throughput: no disponible (no hay mediciones publicadas en la informacion proporcionada).

## Comparativa con modelos similares

No hay datos de otros tokenizadores en la informacion proporcionada, por lo que la comparativa con alternativas concretas no esta disponible.

| Modelo | Tipo | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Tri-96K-Plus256-Protocol-v1 | Tokenizador ByteLevel BPE + protocolo de control | 98.560 (98.304 ordinario + 256 protocolo) | no aplica | no disponible | Hugging Face (Bochkov) |
| Alternativa A | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa B | no disponible | no disponible | no disponible | no disponible | no disponible |

El propio repositorio ofrece una comparacion interna util: el subconjunto TRI (3 idiomas, macro BPT 4,509876) frente al subconjunto XL40 (40 idiomas, macro BPT 3,517523) sobre los mismos corpus, lo que indica que IUNA cobertura menor de idiomas tiende a mejor compresion en los tres idiomas objetivo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos preentrenados ni puede generar texto, razonar, programar ni hacer uso de herramientas por si mismo.
- Los tokens especiales de vision, audio, video, herramientas y razonamiento son solo identificadores registrados; su mera presencia no aporta ninguna capacidad aprendida.
- Requiere construir desde cero la cabecera de modelo: al menos 98.560 filas de embedding (99.328 si se alinea a 1.024). Reutilizar matrices de embedding de modelos preexistentes no es compatible si el vocabulario difiere.
- Las filas de padding no usadas deben excluirse de la generacion salvo que se les asigne un significado explicito.
- El protocolo no incluye plantilla de conversacion entrenada; el ejemplo de la model card muestra como construir mensajes a mano, lo que desplaza la responsabilidad del formato al desarrollador.
- Cobertura linguistica limitada a tres idiomas declarados (ruso, ingles, chino); no hay evidencia publicada para otros idiomas.
- Licencia no disponible: antes de cualquier uso comercial o distribucion derivada hay que consultar al autor, ya que la etiqueta `research` y `educational` sugiere un alcance orientado a investigacion y ensenanza.
- Las metricas publicadas son intrinsecas de tokenizacion (BPT, reconstruccion) y no predicen calidad de un modelo de lenguaje entrenado con este tokenizador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa ni comunidad que haya reportado problemas.
- No aplica la advertencia sobre etiquetas think en la model card; los canales de razonamiento se representan con identificadores numericos de protocolo, no con literales de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-96K-Plus256-Protocol-v1
- Documentacion del protocolo: PROTOCOL.md (en el repositorio de Hugging Face)
- Versiones legibles por maquina del protocolo: protocol.json y protocol.csv (en el repositorio de Hugging Face)
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv etiquetada en el repositorio: arxiv:2612.48750 (sin URL verificable en la informacion proporcionada)
- Libreria `tokenizers`: https://github.com/huggingface/tokenizers
