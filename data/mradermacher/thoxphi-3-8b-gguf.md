# mradermacher/ThoxPhi-3.8B-GGUF

## Resumen

ThoxPhi-3.8B-GGUF es la version cuantizada en formato GGUF del modelo ThoxPhi-3.8B, un modelo de lenguaje de 3.836.021.856 parametros (3,8B) desarrollado por Thox-ai y convertido a GGUF por mradermacher. La model card lo describe como un modelo de tipo "flagship" de la familia Thox, ajustado mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5 y con etiquetas que apuntan a un enfoque "local-first" y de ejecucion en dispositivos ("on-device", "edge-ai").

Su relevancia practica radica en que distribuye pesos listos para llama.cpp y Ollama, con cuantizaciones desde Q2_K (1,8 GB) hasta f16 (7,8 GB), lo que permite desplegar un modelo de ~3,8B en hardware de consumo y en entornos de borde. El modelo esta orientado a conversacion y solo declara soporte de ingles.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio de cuantizaciones; no se dispone de informacion sobre arquitectura interna, longitud de contexto ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "phi" en los tags; arquitectura interna no detallada) |
| Parametros totales | 3.836.021.856 (3,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (ademas de variantes i1/imatrix en el repo hermano) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors y otros formatos en el repo base Thox-ai/ThoxPhi-3.8B, segun metadatos de transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Los metadatos indican que deriva del modelo base Thox-ai/ThoxPhi-3.8B, que pertenece a la libreria transformers y lleva el tag "phi", lo que sugiere una arquitectura de la familia Phi aplicada a ~3,8B de parametros. El proceso de obtencion de esta version es una conversion de pesos HF a GGUF realizada por mradermacher (convert_type: hf) y una cuantizacion estatica (quantize_version 2, output_tensor_quantised: 1).

En cuanto al entrenamiento, los tag y metadatos indican que el modelo base es un modelo "merged" ajustado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5. No se indica el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card de la version GGUF solo anade utilidades de cuantizacion y una advertencia sobre la eleccion de cuantizaciones (los IQ-quants suelen ser preferibles a cuantizaciones no-IQ de tamano similar).

## Capacidades

- Generacion de texto y conversacion multi-turno (el modelo esta etiquetado como "conversational").
- Ejecucion local en llama.cpp, Ollama y entornos de borde (tags "llama.cpp", "ollama", "on-device", "edge-ai", "local-first").
- Integracion con la libreria transformers y con endpoints compatibles (tag "endpoints_compatible").
- Pensada para despliegue en hardware con recursos limitados mediante cuantizaciones de 1,8 a 7,8 GB.
- No se documentan de forma explicita capacidades de tool calling, agentes, vision, audio, modo "thinking" ni otras funciones especiales.

## Casos de uso

- Asistente conversacional local en escritorio: con cuantizaciones Q4_K_M (2,6 GB) el modelo cabe en una GPU de consumo de 6-8 GB o en una CPU moderna con memoria RAM suficiente, permitiendo un chatbot de uso personal sin conexion.
- Aplicaciones de borde en dispositivos limitados: las variantes Q3_K_S (2,0 GB) o IQ4_XS (2,3 GB) facilitan su despliegue en mini-PC, Raspberry Pi con suficiente RAM o portatiles sin GPU dedicada, usando llama.cpp u Ollama.
- Prototipado rapido con endpoints compatibles: al llevar el tag "endpoints_compatible", se puede servir con servidores tipo llama.cpp server y consumir como API local para pruebas de integracion en aplicaciones.
- Generacion de texto en entornos con privacidad: las cuantizaciones oficiales permiten ejecutar el modelo en local sin enviar datos a servicios externos, adecuado para borradores y resumenes de texto en ingles.
- Experimentos de evaluacion de cuantizaciones: el repositorio incluye 12 variantes GGUF, lo que permite comparar calidad y velocidad entre Q2_K y Q8_0/f16 en un mismo modelo base.
- Base para ajuste fino o destilacion interna: el modelo base (Thox-ai/ThoxPhi-3.8B) puede cargarse con transformers para explorar adaptaciones, dado su tamano manejable y su licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta tamanos de archivo y notas cualitativas por cuantizacion:

| Cuantizacion | Tamano (GB) | Notas de la model card |
|---|---:|---|
| Q2_K | 1,8 | sin nota |
| Q3_K_S | 2,0 | sin nota |
| Q3_K_M | 2,2 | calidad inferior |
| IQ4_XS | 2,3 | sin nota |
| Q3_K_L | 2,4 | sin nota |
| Q4_K_S | 2,4 | rapida, recomendada |
| Q4_K_M | 2,6 | rapida, recomendada |
| Q5_K_S | 2,8 | sin nota |
| Q5_K_M | 2,9 | sin nota |
| Q6_K | 3,3 | calidad muy buena |
| Q8_0 | 4,2 | rapida, mejor calidad |
| f16 | 7,8 | 16 bpw, excesiva |

## Requisitos de hardware

- VRAM/Minima estimada para inferencia (peso de archivo mas margen de contexto y allocacion de llama.cpp):
  - Q2_K: ~1,8-2,5 GB
  - Q4_K_M: ~2,6-3,5 GB
  - Q8_0: ~4,2-5,5 GB
  - f16: ~7,8-9 GB (los 16 bpw se consideran "overkill" por el autor)
- GPU recomendadas: no hay recomendacion oficial. Por el tamano de los archivos, funciona en GPUs de consumo con 8 GB o mas (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090) y en GPUs profesionales (A10, L4, A100/H100) sin necesidad de repartir pesos.
- Tambien es viable en CPU: los archivos de 1,8-2,9 GB pueden ejecutarse en RAM de sistemas x86 y en equipos de borde, siempre que el entorno tenga llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, repositorios GGUF en formatos para clientes de inferencia local y el repo hermano en cuantizaciones i1/imatrix. No se indica soporte de vLLM ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La tabla recoge la comparacion con el modelo base y el repo hermano:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/ThoxPhi-3.8B-GGUF (este) | 3,836B | no disponible | sin datos | MIT | GGUF, llama.cpp, Ollama |
| mradermacher/ThoxPhi-3.8B-i1-GGUF | 3,836B | no disponible | sin datos | MIT | GGUF con cuantizaciones i1/imatrix |
| Thox-ai/ThoxPhi-3.8B | 3,836B | no disponible | sin datos | MIT (segun metadatos del Hub) | Pesos HF (transformers) |

Para alternativas de la misma categoria (~3-4B, GGUF para ejecucion local) no hay datos en la informacion disponible que permitan una comparativa fundamentada.

## Limitaciones y advertencias

- Solo declara soporte de ingles ("en"); el rendimiento en castellano no esta documentado.
- No se ha publicado la longitud de contexto; no conviene asumir ventanas largas hasta verificarlo con la configuracion del modelo base.
- Los datos de calidad son escasos: no hay benchmarks; la calidad en tareas de codigo, matematicas o razonamiento no esta verificada.
- Riesgo de alucinacion habitual en modelos finos de ~3,8B: requiere validacion en entornos de produccion.
- Las cuantizaciones Q2_K y Q3_* degradan calidad; la model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M y Q8_0 segun necesidades de velocidad o calidad.
- Licencia MIT: permite uso comercial, pero es imprescindible revisar la licencia del modelo base y de los datos de SFT (Thox-ai/thox-factory-sft-v5) antes de un despliegue comercial.
- No se documentan sesgos; al ser un modelo afinado y sin evaluacion publica, no hay garantias de neutralidad.
- El tamano del repo (35,6 GB) incluye todas las variantes: no descargar el repo completo sin seleccionar un archivo concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThoxPhi-3.8B-GGUF
- Repositorio de cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/ThoxPhi-3.8B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Pagina de descargas del autor: https://hf.tst.eu/model#ThoxPhi-3.8B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Patrocinador del trabajo: https://www.nethype.de/
