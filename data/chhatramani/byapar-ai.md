# chhatramani/byapar-ai

## Resumen

Byapar AI es un modelo de clasificación de tokens (token classification) muy pequeno, entrenado desde cero por Chhatramani Yadav como proyecto experimental v0.1. Su proposito es parsear peticiones de pedidos en nepalí dentro de un contexto de comercio social, identificando etiquetas de tokens (por ejemplo, producto, cantidad, color) e intenciones a nivel de secuencia a partir de mensajes cortos.

El modelo es un transformer encoder de dos bloques, anchura 224, cuatro cabezas de atencion, FFN de 896 y 1.266.733 parametros totales, con embeddings posicionales aprendidos. Se distribuye en formato ONNX (FP32) para ejecucion en navegador mediante `onnxruntime`, con un vocabulario y configuracion que acompanan al fichero de pesos. Su relevancia es limitada: se trata de una prueba de concepto para un caso de uso muy acotado (mensajes de hasta 47 tokens, catalogo cerrado) y no de un modelo generalista.

El autor advierte explicitamente de que las metricas reportadas provienen de plantillas sinteticas y no establecen rendimiento en conversaciones reales. El modelo no realiza pedidos automaticamente; solo devuelve logits que deben combinarse con un decodificador de referencia para obtener campos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 2 bloques, anchura 224, 4 cabezas, FFN 896, posiciones aprendidas |
| Parametros totales | 1.266.733 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 tokens de entrada (uso efectivo limitado a 47 tokens) |
| Tipos de cuantizacion | no disponible (solo FP32 ONNX) |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx), con config.json asociado |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos bloques con anchura 224, cuatro cabezas de atencion y FFN de 896, usando embeddings posicionales aprendidos. La entrada son IDs enteros de tipo int64 con forma `[batch, 48]`, con CLS=2, padding=0 y unknown=1. La salida consta de logits por token para nueve etiquetas y logits de CLS para cuatro intenciones.

El entrenamiento se realizo desde cero sobre 180.000 peticiones minoristas generadas sinteticamente, durante una epoca con AdamW en CPU, batch 128 y learning rate 0.0007. No se menciona uso de RLHF, DPO ni datos reales. Las plantillas controladas comparten vocabulario entre los splits de entrenamiento y prueba, lo que explica las metricas altas reportadas pero limita su validez fuera de ese dominio.

## Capacidades

- Clasificacion de tokens para extraer campos de un mensaje de pedido (producto, cantidad, atributos) mediante nueve etiquetas.
- Clasificacion de intencion a nivel de secuencia entre cuatro clases.
- Procesamiento de mensajes cortos de hasta 47 tokens en nepalí, con soporte de digitos decimales normalizados segun config.json.
- Ejecucion en navegador mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre.
- No incluye decodificacion de campos por si solo: el fichero ONNX devuelve logits y requiere el decodificador de referencia del repositorio para agrupar campos, mapear al catalogo, marcar revisiones y aplicar anulaciones de intencion.

## Casos de uso

- Parsing de pedidos en chats de comercio social: el modelo clasifica tokens e intencion de mensajes cortos en nepalí, permitiendo extraer producto y cantidad antes de pasarlos a un sistema de gestion de pedidos. Es adecuado por su bajo coste de inferencia en navegador.
- Extension de navegador para vendedores: al ejecutarse en ONNX Runtime dentro del navegador, puede integrarse en una extension que prellena formularios de pedido a partir de mensajes recibidos, sin enviar datos a un servidor.
- Clasificacion previa de intenciones en un flujo de atencion al cliente: las cuatro clases de intencion permiten enrutar mensajes entrantes (consulta, pedido, etc.) hacia el modulo correspondiente antes de un procesamiento mas profundo.
- Normalizacion de catalogo en prototipos: combinado con el decodificador de referencia y el catalogo incluido, sirve para mapear menciones de productos a entradas concretas del catalogo en pruebas de concepto.
- Filtrado y marcado de revision: las banderas de revision del decodificador permiten senalar mensajes ambiguos para que un humano los valide antes de crear un pedido.
- Base para fine-tuning en otros dominios minoristas: al ser un modelo de 1,27 M de parametros entrenado desde cero, puede reentrenarse rapidamente en CPU con datos propios de un catalogo o idioma concreto.
- Demostracion educativa de pipelines ONNX en navegador: sirve como ejemplo reproducible de token classification con ONNX Runtime y un decodificador en JavaScript.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision de intencion | 100% | 10.000 ejemplos sinteticos de prueba |
| Precision conjunta de intencion y secuencia completa de etiquetas | 99,06% | 10.000 ejemplos sinteticos de prueba |
| Micro F1 en tokens no-O | 99,89% | 10.000 ejemplos sinteticos de prueba |
| Salidas completas exactas con catalogo y reglas | 9.975 de 10.000 | 10.000 ejemplos sinteticos de prueba |

El autor indica que las plantillas controladas comparten vocabulario entre splits y que estas cifras no establecen rendimiento en conversaciones reales.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 1,27 M de parametros en FP32 (unos 5 MB de pesos) y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna y en navegador mediante ONNX Runtime.
- Cabe en cualquier GPU consumer, aunque no es necesario su uso.
- Opciones de despliegue: ONNX Runtime (Python y JavaScript/navegador) y el decodificador de referencia en `extension/parser.mjs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un modelo experimental de 1,27 M de parametros para token classification en nepalí, sin alternativas equivalentes documentadas en la ficha.

## Limitaciones y advertencias

- Las metricas reportadas se obtuvieron sobre datos sinteticos con plantillas que comparten vocabulario entre splits; no hay evaluacion en conversaciones reales.
- Limitado al catalogo incluido, a borradores de un solo mensaje y a 47 tokens de entrada.
- No realiza pedidos automaticamente; requiere revision humana y el decodificador de referencia para producir campos estructurados.
- El fichero ONNX por si solo devuelve logits, no campos ni intenciones finales.
- Entrenado en una sola epoca sobre datos generados; posible sobreajuste a las plantillas.
- Cobertura linguistica limitada a nepalí e ingles; no se documenta comportamiento en otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de rendimiento en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/byapar-ai
- Decodificador de referencia: https://github.com/chhatramani01/byapar-ai/blob/main/extension/parser.mjs
