# jasonholtdigital/searchlight-e5-small

## Resumen

searchlight-e5-small es un paquete de distribucion del modelo de embeddings intfloat/multilingual-e5-small, publicado por jasonholtdigital. No se trata de un modelo entrenado desde cero, sino de una copia empaquetada del export ONNX cuantizado a int8 que Xenova realizo del original de Microsoft, junto con un tokenizador compacto propio y la licencia MIT. Su proposito es servir como espejo de descarga para la libreria searchlight_semantic y la aplicacion Tome Keeper, de modo que las aplicaciones puedan recuperar el archivo desde un commit fijado cuando el host principal no este disponible.

El modelo subyacente es un encoder transformer de tipo sentence-embeddings, disenado para generar representaciones vectoriales densas de texto multilingue con fines de busqueda semantica y recuperacion de informacion. Con unos 118 millones de parametros, es un modelo pequeno pensado para ejecutarse en dispositivo (on-device), sin GPU dedicada y con requisitos de memoria muy bajos.

Su relevancia es practica: al estar empaquetado en ONNX int8 y acompanado de un tokenizador reducido, permite integrar busqueda semantica multilingue en aplicaciones de escritorio o moviles con un archivo de unos 84 MB. La ficha se centra en lo que declara el repositorio; los detalles de entrenamiento, benchmarks o rendimiento del modelo original no se incluyen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (sentence-embeddings), exportado a ONNX |
| Parametros totales | no disponible (el modelo base multilingual-e5-small tiene ~118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (model_quantized.onnx) |
| Idiomas soportados | multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (model_quantized.onnx), empaquetado en tar.gz junto a tokenizer.e5tk |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna ni el proceso de entrenamiento. Lo que si se declara es que el contenido es una copia sin modificar del export ONNX int8 de Xenova/multilingual-e5-small, en la revision 761b726dd34fb83930e26aab4e9ac3899aa1fa78, que a su vez deriva de intfloat/multilingual-e5-small. El modelo original es un encoder transformer de la familia E5, orientado a producir embeddings de frases y pasajes para recuperacion semantica multilingue, segun la referencia "Multilingual E5 Text Embeddings: A Technical Report" (Liang Wang et al., Microsoft, 2024).

La innovacion de este paquete no esta en el modelo sino en el empaquetado: un archivo tar.gz de 84.440.881 bytes con SHA-256 fijado, que contiene el ONNX cuantizado, un tokenizador compacto (tokenizer.e5tk) construido a partir del tokenizador del mismo modelo para searchlight_semantic, y la licencia MIT. Las rutas versionadas no se reemplazan nunca; cualquier nuevo modelo o formato recibe una ruta distinta, lo que garantiza reproducibilidad en las descargas. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion.
- Representaciones multilingues, segun el campo language de la model card.
- Ejecucion on-device mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con la libreria searchlight_semantic y la aplicacion Tome Keeper como fuente de descarga de respaldo.
- Uso como modelo de embeddings en pipelines de similitud vectorial (indexado y consulta).
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo thinking.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio: integrar el ONNX int8 en Tome Keeper o en searchlight_semantic para indexar y consultar documentos localmente, con un archivo de 84 MB y sin conexion a servicios externos.
- Recuperacion aumentada en local: usar los embeddings para construir un indice vectorial de una base de conocimiento y recuperar pasajes relevantes antes de pasarlos a un modelo generativo.
- Clasificacion y agrupamiento de textos multilingues: calcular similitudes entre frases para deduplicar, etiquetar o agrupar contenido en varios idiomas.
- Distribucion reproducible de modelos: emplear el repositorio como espejo con commit fijado y SHA-256 verificado para que las aplicaciones descarguen siempre la misma version del modelo.
- Filtrado de contenido en pipelines de datos: comparar embeddings de consultas y candidatos para descartar resultados irrelevantes antes de un ranking mas costoso.
- Prototipado rapido de funciones de busqueda: al ser ONNX int8 y ligero, permite validar la calidad de la recuperacion semantica en un portatil antes de invertir en infraestructura mayor.
- Aplicaciones moviles o embebidas: el formato ONNX y el tamano reducido facilitan el despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo ONNX int8 esta pensado para CPU. En GPU, la huella seria inferior a 1 GB.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime serviria, aunque el diseno es para ejecucion en CPU.
- Compatibilidad con GPU de consumo: si, incluidas RTX 4090 y modelos inferiores, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (formato nativo del paquete), integracion via searchlight_semantic; no se declaran soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| searchlight-e5-small | no disponible (~118 M en el base) | no disponible | ONNX int8 empaquetado | MIT | Espejo de descarga con tokenizador propio |
| intfloat/multilingual-e5-small | ~118 M (no confirmado en la informacion) | no disponible | safetensors/PyTorch | MIT | Modelo original de Microsoft |
| Xenova/multilingual-e5-small | ~118 M (no confirmado) | no disponible | ONNX | MIT | Export ONNX del que deriva este paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- El repositorio es un espejo de descarga, no un modelo nuevo; cualquier mejora o correccion depende del modelo base y del export de Xenova.
- No se documentan sesgos del modelo original en la informacion disponible; al ser multilingue, cabe esperar variacion de calidad entre idiomas, pero no se cuantifica.
- Riesgo de alucinacion no aplica a la generacion, pero la recuperacion semantica puede devolver resultados poco relevantes si el corpus o las consultas estan fuera de dominio.
- No se especifican la longitud de contexto ni el limite de tokens de entrada; conviene consultar la documentacion del modelo base antes de usarlo en produccion.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright y credito a Microsoft, Xenova y el autor del empaquetado.
- El archivo se distribuye con SHA-256 fijado; conviene verificar la integridad tras la descarga.
- El tokenizador tokenizer.e5tk es especifico de searchlight_semantic y puede no ser compatible con otros frameworks sin adaptacion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jasonholtdigital/searchlight-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Export ONNX de referencia: https://huggingface.co/Xenova/multilingual-e5-small
- Libreria searchlight_semantic: https://github.com/Jason-Holt-Digital/searchlight_semantic
- Paper de referencia citado: "Multilingual E5 Text Embeddings: A Technical Report" (Liang Wang et al., Microsoft, 2024)
