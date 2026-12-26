# Ace0005/cartverdict-nli

## Resumen

CartVerdict NLI es un modelo de clasificacion de texto en ingles especializado en inferencia de lenguaje natural (NLI) aplicada a fichas de producto de comercio electronico. Desarrollado por el usuario Ace0005, parte de `cross-encoder/nli-deberta-v3-xsmall` y se ha ajustado (fine-tuning) para decidir si una linea de una pagina de producto respalda una necesidad del comprador (entailment), la contradice (contradiction) o no guarda relacion (neutral). Su proposito es servir de nucleo de inferencia a CartVerdict, una extension de Chrome que se ejecuta en el dispositivo del usuario.

El modelo se distribuye unicamente en formato ONNX de 8 bits para la libreria Transformers.js, lo que permite ejecutarlo en el navegador o en entornos JavaScript sin GPU dedicada. El repositorio ocupa aproximadamente 0,1 GB. La arquitectura subyacente es DeBERTa-v2 en configuracion xsmall (cross-encoder), por lo que hereda las capacidades multilingues limitadas del modelo base pero el autor declara soporte solo para ingles.

Su relevancia actual radica en el nicho: un clasificador NLI muy pequeno, cuantizado, empaquetado para inferencia local en cliente, entrenado con datos de Amazon Berkeley Objects y WANLI propios de dominios de producto. No es un modelo generalista, sino un componente de pipeline con una etiqueta y un dominio muy acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (cross-encoder, transformer encoder) |
| Parametros totales | no disponible (el modelo base es xsmall; el autor no publica el conteo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit ONNX (unico formato publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (8-bit, para Transformers.js) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `cross-encoder/nli-deberta-v3-xsmall`, una variante DeBERTa-v2 de tamano xsmall. Recibe un par de textos (linea de producto y necesidad del comprador) y devuelve tres etiquetas: 0 contradiction, 1 entailment, 2 neutral. La distribucion se limita a la version ONNX de 8 bits, orientada a Transformers.js y a ejecucion en cliente.

El ajuste se realizo con pares linea-necesidad generados a partir de tres fuentes: Amazon Berkeley Objects (CC BY 4.0), transformado en pares mediante un script; el dataset WANLI (CC BY 4.0), generado originalmente por GPT-3 y revisado por personas; y lineas de producto reformuladas por Claude especificamente para el proyecto. No se indica el numero de tokens ni de pasos de entrenamiento, ni si se emplearon metodos como RLHF o DPO. El autor senala que ninguno de los pares etiquetados de test se uso en entrenamiento.

## Capacidades

- Clasificacion NLI de pares de texto (linea de producto, necesidad del comprador) con tres etiquetas: contradiction, entailment y neutral.
- Inferencia local en navegador o entorno JavaScript mediante Transformers.js y ONNX de 8 bits.
- Integracion como componente de un pipeline mayor (reglas + busqueda + este modelo) en una extension de Chrome.
- Dominio especifico de comercio electronico y fichas de producto.
- No dispone de tool calling, generacion de codigo, capacidades de agente, vision ni audio segun la informacion disponible.
- Solo ingles.

## Casos de uso

- Verificacion de necesidades en una extension de navegador: el modelo recibe una linea de la ficha de producto y la necesidad expresa del usuario y devuelve entailment, contradiction o neutral, directamente en el dispositivo sin enviar datos a un servidor. Es el caso de uso principal declarado por el autor.
- Asistentes de compra en cliente: clasificar afirmaciones de la ficha contra requisitos del comprador (impermeabilidad, compatibilidad, tamanos) y mostrar la linea original junto al veredicto para que el usuario juzgue. Apropiado por el tamano reducido y el formato ONNX.
- Filtrado previo en pipelines de busqueda: usar el modelo como etapa de reordenacion o descarte de fragmentos de producto que no satisfacen una necesidad antes de pasarlos a un modelo mayor.
- Extraccion de requisitos en comparadores de producto: combinar reglas y el clasificador para agrupar lineas que contradicen o respaldan una lista de necesites.
- Control de calidad de catalogos: detectar afirmaciones contradictorias entre lineas de una ficha mediante NLI par a par.
- Demos y pruebas de concepto de inferencia local en JS: el modelo cabe en el repositorio (0,1 GB) y corre con Transformers.js, adecuado para experimentos sin infraestructura.

## Benchmarks y rendimiento

Macro F1 del pipeline completo (reglas, busqueda y este modelo) sobre 85 necesidades etiquetadas de 17 productos no usados en ajuste:

| Modelo | Macro F1 |
|---|---|
| cross-encoder/nli-deberta-v3-xsmall (8-bit) | 0.773 |
| Este modelo (CartVerdict NLI) | 0.818 |

El autor advierte de que la prueba es pequena y la diferencia es incierta. La mayoria de las etiquetas fueron redactadas por Claude y revisadas por el autor.

## Requisitos de hardware

- El repositorio ocupa unos 0,1 GB y se distribuye en ONNX de 8 bits: inferencia en CPU es viable.
- Tiene sentido para GPU consumer (RTX 4090, etc.) solo si se ejecuta en servidor; en su caso de uso declarado corre en el dispositivo del usuario, sin GPU dedicada.
- Opciones de despliegue: Transformers.js (navegador y Node.js) con ONNX Runtime. No se publican pesos GGUF ni safetensors, por lo que llama.cpp y Ollama no son compatibles de forma directa.
- No hay datos publicados de latencia ni throughput.
- El servidor de Hugging Face no requiere infraestructura propia: el modelo se descarga en cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CartVerdict NLI | xsmall (base DeBERTa-v2) | no disponible | Macro F1 0.818 (pipeline, test de 85 pares) | Apache 2.0 | ONNX 8-bit en Transformers.js |
| cross-encoder/nli-deberta-v3-xsmall | xsmall | no disponible | Macro F1 0.773 (pipeline, mismo test) | Apache 2.0 | descargable en HF |
| Otros cross-encoders NLI generalistas | no disponible | no disponible | no disponible | variable | no disponible |

La unica comparativa publicada es contra el modelo base en el mismo test; cualquier otra alternativa de la misma categoria (NLI cross-encoder en ingles) carece de datos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona en ingles; no hay soporte declarado para otros idiomas.
- El autor advierte de que el modelo a menudo responde neutral cuando una linea contradice una necesidad sin compartir las mismas palabras.
- El test de 85 necesidades etiquetadas es muy pequeno y la mayoria de etiquetas fueron redactadas por Claude: el rendimiento real puede variar, especialmente fuera del dominio de producto.
- No se publican conteo de parametros, longitud de contexto ni tamanos de entrenamiento: dificil reproducir o auditar el ajuste.
- El autor recomienda mostrar siempre la linea de producto junto al veredicto, ya que el modelo puede equivocarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (WANLI y Amazon Berkeley Objects son CC BY 4.0, que exige atribucion).
- Repositorio con 0 descargas y 0 likes: no hay senales de uso en produccion ni validacion externa.
- No hay pesos en safetensors ni GGUF: solo sirve con Transformers.js y ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/Ace0005/cartverdict-nli
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-xsmall
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Amazon Berkeley Objects: https://amazon-berkeley-objects.s3.amazonaws.com/index.html
