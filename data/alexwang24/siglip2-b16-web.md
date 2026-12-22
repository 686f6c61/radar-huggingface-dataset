# alexwang24/siglip2-b16-web

## Resumen

SigLIP 2 base (patch 16, 224) es un modelo de vision-lenguaje desarrollado por Google, publicado bajo licencia Apache 2.0, orientado a tareas de clasificacion de imagenes zero-shot y recuperacion multimodal. Esta variante concreta, `alexwang24/siglip2-b16-web`, es una exportacion a ONNX con cuantizacion de pesos (int8 para el codificador de texto, int4 para el codificador de vision) disenada para ejecucion en navegador y CPU, manteniendo el calculo en fp32 en la mayoria de las rutas para preservar la fidelidad numerica del modelo original.

El modelo parte de `google/siglip2-base-patch16-224` y del export ONNX `onnx-community/siglip2-base-patch16-224-ONNX` en fp32, y aplica cuantizacion de pesos con reconstruccion mediante nodos constantes de ONNX Runtime. El objetivo es reducir el tamano en disco (de 371,8 MB a 57,7 MB en el codificador de vision; de 1.129,5 MB a 296,3 MB en el de texto) sin degradar apenas la calidad de las representaciones. Es relevante ahora porque permite desplegar recuperacion y clasificacion de imagenes zero-shot en entornos sin GPU, incluidos navegadores con WebAssembly o WebGPU.

La arquitectura es un ViT-B/16 con parches de 16x16 a 224x224, con codificadores separados de vision y texto que producen embeddings de 768 dimensiones comparables por producto escalar. El modelo base tiene aproximadamente 86 millones de parametros en el codificador de vision y 303 millones en el de texto (cifras derivadas del tamano de los ficheros fp32 indicados en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (vision) + transformer de texto SigLIP 2, codificadores duales |
| Parametros totales | No disponible como cifra oficial; el export fp32 ocupa 371,8 MB (vision) + 1.129,5 MB (texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (padding fijo a 64 en el export) |
| Tipos de cuantizacion | int4 simetrico (vision, bloques de 32), int8 simetrico (texto, bloques de 64), fp16 opcional en vision |
| Idiomas soportados | No disponibles (la evaluacion del autor usa consultas en ocho idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 14 y 17), tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo es un SigLIP 2 base con backbone ViT-B/16 a resolucion 224x224. SigLIP 2 mejora el entrenamiento contrastivo original de SigLIP con objetivos de tipo sigmoid loss, destilacion y tecnicas de entrenamiento multilingue; el paper de referencia es arXiv:2502.14786. Los detalles completos de datos de entrenamiento, numero de tokens y composicion del dataset no se incluyen en la informacion proporcionada y deben consultarse en la model card del modelo base de Google.

La innovacion de esta variante es la cuantizacion de pesos con calculo en fp32. En el codificador de vision, los 76 pesos MatMul se almacenan en 4 bits simetricos (-7 a 7) con una escala fp16 por bloque de 32 filas por columna de salida, reconstruidos mediante nodos constantes (Cast, Div, Floor, Sub, Unsqueeze, Concat, Reshape, Mul) compatibles con opset 14. El patch embedding, los position embeddings, la sonda de la cabeza, las normas y los sesgos permanecen en fp32. Existe una variante `w4nb` que usa el operador `MatMulNBits` de ONNX Runtime (com.microsoft), que mantiene los pesos en 4 bits en memoria (unos 0,3 GB en ONNX Runtime Web frente a 3,9 GB para `w4b32`), y una variante `w4nb-f16` que calcula en fp16 para GPUs con `shader-f16` de WebGPU. En el codificador de texto, los 72 pesos MatMul se almacenan en int8 simetrico con escala fp32 por bloque de 64 filas por columna, y la tabla de embeddings de tokens (256.000 x 768) en int8 con escala fp16 por bloque de 64 valores.

## Capacidades

- Clasificacion de imagenes zero-shot: compara embeddings de imagen y texto normalizados por L2 mediante producto escalar, con la escala y sesgo logit de SigLIP 2 (exp 4,7245 y -16,7717) para obtener la probabilidad de coincidencia.
- Recuperacion multimodal imagen-texto: busqueda de fotos por descripcion textual y viceversa.
- Representaciones de imagen de 768 dimensiones (`pooler_output`, N x 768) y de texto de 768 dimensiones.
- Procesamiento de texto tokenizado con el tokenizer de Gemma, en minusculas, con `<eos>` (1) anadido y padding a 64 tokens con `<pad>` (0).
- Evaluacion multilingue: el autor evaluo con consultas en ocho idiomas, aunque no se especifica la lista completa.
- Ejecucion en navegador (WebAssembly y WebGPU) y en CPU x86 y Arm mediante ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; es un modelo de representacion dual, no un modelo generativo.

## Casos de uso

- Busqueda de fotos en una biblioteca personal por descripcion textual: el codificador de vision se ejecuta en el navegador del usuario (con `w4nb-f16` en WebGPU o `w4nb` en CPU) y el codificador de texto en servidor, como hace Afterlux; el modelo es adecuado porque la cuantizacion mantiene un mAP de 91,1 en consultas en ingles, identico al fp32.
- Clasificacion zero-shot de imagenes en el cliente sin servidor: para aplicaciones web que necesitan etiquetar imagenes sin enviar datos a un backend, el export de vision de 57,7 MB cabe en una descarga razonable y se ejecuta en WebAssembly.
- Moderacion o filtrado de contenido visual en el borde: al comparar la imagen contra una lista de descripciones textuales predefinidas, se puede detectar contenido no deseado sin GPU ni infraestructura dedicada.
- Sistemas de recomendacion visual: generar embeddings de imagen de 768 dimensiones para indexar un catalogo y recuperar elementos similares o filtrar por descripcion textual.
- Etiquetado automatico de activos digitales en pipelines de gestion documental o DAM (digital asset management): asignar etiquetas textuales a imagenes nuevas mediante clasificacion zero-shot, sin reentrenamiento.
- Prototipado de aplicaciones de accesibilidad: describir o categorizar imagenes en el navegador para usuarios con discapacidad visual, aprovechando la ejecucion local y la ausencia de dependencia de GPU.
- Evaluacion de fidelidad de cuantizacion en entornos de investigacion: las variantes `w4b32`, `w4nb` y `w4nb-f16` permiten comparar coste de memoria, latencia y calidad de representacion (coseno 0,959 en vision, 0,9999 en texto frente a fp32).

## Benchmarks y rendimiento

El autor publica una evaluacion con 577 fotos y 203 consultas en ocho idiomas, de las cuales 46 consultas en ingles tienen fotos relevantes etiquetadas a mano. Las filas de vision usan el codificador de texto fp32; las de texto, el codificador de vision fp32.

| Variante | Coseno al vector fp32 propio (mediana / minimo) | mAP en consultas en ingles | Fotos correctas en el top 10 |
|---|---|---|---|
| Vision fp32 | 1 / 1 | 91,1 | 93,6 % |
| Vision w4b32, w4nb (esta) | 0,959 / 0,886 | 91,1 | 94,3 % |
| Vision q4f16 (del export) | 0,57 / 0,40 | 87,5 | 90,7 % |
| Texto fp32 | 1 / 1 | 91,1 | 93,6 % |
| Texto w8b64 (esta) | 0,9999 / 0,9994 | 91,3 | 94,0 % |

Datos adicionales de la model card: `w4nb-f16` alcanza un coseno de 0,9999 (mediana; minimo 0,998) frente a `w4b32` y ordena las fotos por debajo de las mismas; en un Apple M5 tarda 27 ms por foto frente a 40-50 ms de `w4nb`, con aproximadamente la mitad de energia. El modelo de texto int8 dinamico del export original dio un coseno de 0,998 frente a fp32 en ONNX Runtime para Node en CPU Apple M-series, y de 0,96 (minimo 0,80) en WebAssembly de ONNX Runtime Web.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta disenado para CPU y navegador. En memoria, los ficheros `w4b32` y el modelo de texto ocupan el equivalente a fp32 tras el constant folding de ONNX Runtime (el modelo de texto mantiene la tabla de tokens en int8, 197 MB frente a 786 MB en fp32). La variante `w4nb` mantiene los pesos en 4 bits en memoria: unos 0,3 GB en ONNX Runtime Web frente a 3,9 GB para `w4b32`.
- GPU recomendadas: no se especifican; la variante `w4nb-f16` esta pensada para GPUs con `shader-f16` de WebGPU (probada en Apple M5).
- Cabe en GPU de consumo: si, en cualquier GPU con soporte de WebGPU o mediante ONNX Runtime en CPU; no requiere VRAM dedicada significativa.
- Opciones de despliegue: ONNX Runtime (WebAssembly, WebGPU, Node, CPU x86 y Arm), ONNX Runtime Web; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 27 ms por foto en Apple M5 con `w4nb-f16`; 40-50 ms por foto con `w4nb` en el mismo hardware. No hay datos de throughput para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros (aprox.) | Contexto de texto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SigLIP 2 base patch16-224 (Google, fp32) | ~86 M vision + ~303 M texto | 64 tokens | Apache 2.0 | PyTorch / ONNX | Referencia de calidad; 371,8 MB + 1.129,5 MB |
| SigLIP 2 base patch16-224 ONNX (onnx-community) | Igual | 64 tokens | Apache 2.0 | ONNX fp32 y q4f16 | q4f16 con coseno 0,57 en vision |
| Esta variante (alexwang24) | Igual | 64 tokens | Apache 2.0 | ONNX int4/int8 | 57,7 MB + 296,3 MB; coseno 0,959 vision, 0,9999 texto |
| CLIP ViT-B/32 | ~151 M totales | 77 tokens | MIT (segun version) | PyTorch / ONNX | Alternativa clasica; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de CLIP u otros modelos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio SigLIP 2 base.

## Limitaciones y advertencias

- La cuantizacion de vision en int4 reduce el coseno frente a fp32 a 0,959 de mediana (minimo 0,886), lo que puede afectar a tareas de recuperacion fina aunque el mAP se mantenga en 91,1 en la evaluacion del autor.
- El contexto de texto esta fijado a 64 tokens con padding; no sirve para descripciones largas ni documentos extensos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El comportamiento del modelo de texto int8 puede variar segun la implementacion de aritmetica int8 de cada maquina (coseno 0,998 en Node/CPU Apple frente a 0,96 en WebAssembly).
- La evaluacion se realizo con 577 fotos y 203 consultas; es un conjunto pequeno y no cubre dominios especializados (medico, satelite, etc.).
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento; deben consultarse en la documentacion del modelo base de Google.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que el modelo esta modificado respecto al original y que la licencia aplicable es la de SigLIP 2.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en clasificacion zero-shot cuando las etiquetas textuales son ambiguas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexwang24/siglip2-b16-web
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Export ONNX de referencia: https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- Aplicacion que lo usa (Afterlux): https://afterlux.app
