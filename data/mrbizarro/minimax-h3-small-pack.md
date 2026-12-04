# Mrbizarro/minimax-h3-small-pack

## Resumen

MiniMax H3 Small Pack es un paquete de pesos modificados y cuantizados del modelo de generacion de video MiniMax H3, publicado por el usuario Mrbizarro en Hugging Face. No se trata de un modelo original, sino de una redistribucion adaptada para su ejecucion en hardware Apple Silicon mediante el framework MLX, con el objetivo de reducir el tamano de descarga y hacer viable la inferencia local en equipos con memoria unificada. El repositorio ocupa 33,2 GB e incluye un transformer de difusion (DiT) de video cuantizado a 6 bits y un codificador de texto cuantizado a 4 bits.

El paquete se distribuye en dos variantes que comparten el mismo modelo de video: una version "Compact", que emplea el codificador de texto propio de H3 recuantizado a 4 bits, y una version "Smallest", que sustituye dicho codificador por un adaptador de texto que permite usar el modelo Gemma 4 12B de LTX-2.5 como sustituto. Esta segunda via reduce aun mas los requisitos de memoria a costa de introducir una capa de aproximacion entre el texto de entrada y el espacio latente del modelo de video.

La relevancia del paquete radica en que facilita el uso local de un modelo de generacion de video de gran tamano en Macs, un escenario tradicionalmente limitado por VRAM y por la disponibilidad de pesos en formatos eficientes. La licencia es restrictiva y especifica: la MiniMax H3 Community License excluye explicitamente su uso en la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, lo que condiciona fuertemente su adopcion en esos territorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para video, con codificador de texto independiente |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (DiT de video), MLX 4-bit (codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El paquete se organiza en tres componentes. El primero, `h3-dit-q6/`, contiene el transformer de difusion de video FL2VA cuantizado a 6 bits en formato MLX, presente en ambas variantes. El segundo, `text-encoder-q4/`, corresponde al codificador de texto original de H3 con sus capas linguisticas recuantizadas a 4 bits, y solo se incluye en la variante Compact. El tercero, `text-adapter/`, es un adaptador que permite que el modelo de texto Gemma 4 12B de LTX-2.5 sustituya al codificador de texto de H3, y se emplea en la variante Smallest.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF, DPO u otras tecnicas de alineacion. El autor indica que los archivos son versiones modificadas del modelo original y remite a un documento MODIFICATIONS.md para detallar los cambios, si bien su contenido no se incluye en la informacion disponible. La innovacion principal del paquete es la cuantizacion MLX y la sustitucion del codificador de texto mediante un adaptador, orientadas ambas a reducir el consumo de memoria en Apple Silicon.

## Capacidades

- Generacion de video a partir de texto (text-to-video), segun la naturaleza del DiT FL2VA incluido.
- Generacion de video condicionada por imagen inicial (first-last frame to video, FL2VA) segun la denominacion del componente.
- Inferencia local en Apple Silicon mediante MLX.
- Dos niveles de compromiso entre calidad y requisitos de memoria (Compact y Smallest).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica.
- No se documentan modos de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de video local en Mac: el paquete permite ejecutar un DiT de video en equipos Apple Silicon sin GPU dedicada, gracias a la cuantizacion MLX a 6 bits y a la memoria unificada.
- Prototipado de pipelines de video generativo: desarrolladores que quieran integrar generacion de video en aplicaciones de escritorio pueden usar la variante Compact para iterar rapidamente en local antes de escalar a infraestructura mayor.
- Pruebas de concepto en investigacion: el paquete facilita experimentar con un modelo de video de gran tamano en entornos con recursos limitados, comparando las variantes Compact y Smallest.
- Generacion de video condicionada por fotogramas: la arquitectura FL2VA permite producir transiciones entre un primer y un ultimo fotograma, util para animar storyboards o secuencias cortas.
- Evaluacion de adaptadores de texto: la variante Smallest sirve para estudiar como un adaptador permite sustituir un codificador de texto por otro modelo (Gemma 4 12B de LTX-2.5) manteniendo la generacion de video.
- Demostraciones y contenido educativo: al integrarse con la aplicacion Phosphene, que gestiona la aceptacion de la licencia, el paquete puede emplearse en talleres o articulos tecnicos sobre generacion de video en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con memoria unificada (el paquete esta cuantizado en MLX).
- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 33,2 GB, por lo que se requiere un equipo con memoria unificada holgada, previsiblemente en el rango de 32 GB o superior.
- GPU recomendadas: no disponibles; el paquete esta orientado a chips Apple (series M), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo NVIDIA: no documentada.
- Opciones de despliegue: MLX; la integracion prevista es la aplicacion Phosphene (https://phosphene.video). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de generacion de video.

## Limitaciones y advertencias

- Restriccion geografica de licencia: la MiniMax H3 Community License solo permite su uso fuera de la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. El uso en Espana queda por tanto excluido por los terminos de la licencia.
- Las restricciones de uso de la licencia (secciones V y Exhibit A) se aplican a cualquiera que descargue los archivos.
- Se trata de pesos modificados y cuantizados, no del modelo original; la cuantizacion a 6 y 4 bits puede degradar la calidad respecto a los pesos completos.
- La variante Smallest sustituye el codificador de texto original por un adaptador con Gemma 4 12B, lo que introduce una aproximacion adicional y posibles perdidas de fidelidad.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de validacion por parte de la comunidad.
- Para uso comercial es imprescindible revisar el texto completo de la licencia y el documento MODIFICATIONS.md.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mrbizarro/minimax-h3-small-pack
- Aplicacion Phosphene: https://phosphene.video
- Licencia MiniMax H3 Community License: incluida en el repositorio como LICENSE
- Documento de modificaciones: MODIFICATIONS.md (incluido en el repositorio)
