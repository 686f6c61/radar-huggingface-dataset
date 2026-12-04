# Khoadev886/OmniUI-YOLO26m

## Resumen

OmniUI-YOLO26m es un detector de objetos especializado en la localizacion de elementos de interfaz grafica (GUI grounding), desarrollado por el usuario Khoadev886 y publicado en Hugging Face. Se trata de un modelo de la familia YOLO26 en su variante "m" (medium), entrenado para identificar diez clases universales de elementos interactivos de interfaz: button, input, text, image, icon, card, toolbar, list_item, checkbox y modal. Su proposito es servir como componente de percepcion en agentes de uso de ordenador (computer-use agents), pipelines de generacion de codigo a partir de interfaces y tecnicas de Set-of-Mark prompting.

El modelo se distribuye en formato Ultralytics PyTorch (.pt) y ONNX (FP32 e INT8), con un peso de repositorio de 1,2 GB que incluye los distintos artefactos. Fue entrenado sobre 10.000 capturas reales de interfaces procedentes del conjunto RICO-SCA, redimensionadas a 800x800, y evaluado sobre 1.000 pantallas de validacion. La licencia es Apache 2.0, lo que permite uso comercial.

Es relevante en el contexto actual de agentes autonomos que operan sobre entornos graficos, donde la deteccion fiable de elementos interactivos es un paso previo imprescindible para la accion (clic, escritura, seleccion). Su caracteristica NMS-Free elimina la necesidad de post-procesado de supresion de no-maximos, simplificando el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante medium), deteccion de objetos NMS-Free |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 800x800) |
| Tipos de cuantizacion | FP32, INT8 dinamica (ONNX) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma de la UI) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (FP32 opset 17, INT8) |

## Arquitectura y entrenamiento

OmniUI-YOLO26m emplea la arquitectura YOLO26 en su variante medium, un detector de objetos de una sola etapa con diseno NMS-Free, lo que implica que el modelo produce directamente las detecciones finales sin requerir supresion de no-maximos en el post-procesado. La entrada se estandariza a 800x800 pixeles, coherente con la resolucion del conjunto de entrenamiento.

El entrenamiento se realizo sobre 10.000 capturas reales de pantallas de interfaz del conjunto RICO-SCA, etiquetadas con diez clases universales de elementos interactivos. No se especifica en la informacion disponible el numero de epocas, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. La validacion se efectuo sobre 1.000 pantallas independientes.

## Capacidades

- Deteccion de objetos en capturas de pantalla de interfaces graficas, con diez clases: button, input, text, image, icon, card, toolbar, list_item, checkbox y modal.
- Localizacion con cajas delimitadoras de elementos interactivos, apta para grounding en agentes de uso de ordenador.
- Soporte de Set-of-Mark prompting: las detecciones pueden usarse para anotar la pantalla con marcas numeradas que un modelo de lenguaje pueda referenciar.
- Integracion en pipelines de UI-to-Code: las cajas detectadas permiten mapear la estructura visual a componentes de codigo.
- Inferencia en CPU y edge mediante el modelo ONNX INT8 cuantizado.
- Despliegue sin post-procesado NMS gracias al diseno NMS-Free.
- No soporta tool calling, generacion de texto ni razonamiento multi-paso: es exclusivamente un modelo de vision por deteccion.

## Casos de uso

- Agentes de uso de ordenador (computer-use): el modelo actua como modulo de percepcion que localiza botones, campos de entrada y checkboxes en la pantalla, permitiendo al agente decidir donde hacer clic o escribir. Su mAP50 del 97,5% sobre clases interactivas lo hace adecuado para este bucle de percepcion-accion.
- Set-of-Mark prompting para modelos multimodales: se generan marcas numeradas sobre cada elemento detectado y se pasan junto con la captura a un VLM, que puede referenciar los elementos por indice. La clase modal con mAP50 del 99,6% facilita la deteccion de dialogos superpuestos.
- Generacion de codigo a partir de interfaces (UI-to-Code): las cajas y clases detectadas se traducen a una jerarquia de componentes (botones, listas, tarjetas, barras de herramientas) que sirve como borrador de estructura HTML o de framework.
- Automatizacion de pruebas de interfaz (UI testing): el detector localiza elementos en capturas durante pruebas end-to-end y verifica su presencia o posicion, sustituyendo selectores fragiles basados en DOM.
- Extraccion de datos de capturas de aplicaciones: la deteccion de text, card y list_item permite segmentar regiones de interes para posterior OCR o extraccion estructurada.
- Despliegue en edge o entornos sin GPU: la variante ONNX INT8 de 21 MB permite ejecutar la deteccion en CPU con baja latencia, adecuada para herramientas de escritorio o entornos con recursos limitados.
- Accesibilidad: localizacion de controles interactivos para asistentes que ayudan a usuarios con dificultades motoras a identificar elementos pulsables en pantalla.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.000 pantallas de validacion:

| Metrica | Valor |
|---|---|
| mAP50 global | 97,5% |
| mAP50-95 global | 92,8% |
| Precision | 97,4% |
| Recall | 95,1% |

| Clase de elemento UI | mAP50 |
|---|---|
| button | 98,7% |
| input | 98,6% |
| text | 97,6% |
| image | 96,2% |
| icon | 97,5% |
| card | 95,3% |
| toolbar | 95,4% |
| list_item | 98,7% |
| checkbox | 97,8% |
| modal | 99,6% |

No se han publicado comparaciones con otros detectores de UI en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los artefactos (44 MB en PyTorch, 82 MB en ONNX FP32, 21 MB en ONNX INT8), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores no presentan problema. Para lotes grandes o alta concurrencia, A100 o H100 aportan mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU mediante la variante INT8.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime (FP32 o INT8), y por extension cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniUI-YOLO26m | YOLO26m NMS-Free | 10 clases UI | 800x800 | Apache 2.0 | Hugging Face |
| OmniParser (Microsoft) | Pipeline deteccion + captioning | multi-clase UI | variable | MIT (segun publicacion) | GitHub / Hugging Face |
| YOLOv8/YOLO11 (genericos) | Detector de objetos general | 80 clases COCO | 640x640 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales; los resultados de mAP de OmniUI-YOLO26m no son directamente comparables con los de detectores entrenados en COCO por diferir el dominio y las clases.

## Limitaciones y advertencias

- El modelo fue entrenado exclusivamente sobre el conjunto RICO-SCA (pantallas de aplicaciones moviles y web); su generalizacion a otros dominios de interfaz (escritorio nativo, videojuegos, interfaces industriales) no esta validada.
- No se especifican sesgos conocidos en la informacion disponible; al tratarse de un detector entrenado sobre capturas reales, puede heredar sesgos de representacion del dataset de origen.
- Riesgo de alucinacion: como detector, puede producir falsos positivos en regiones que se parezcan visualmente a elementos interactivos sin serlo, y falsos negativos en elementos con estilos poco comunes.
- Limitacion de idioma: no aplica directamente, pero el reconocimiento de la clase text no implica comprension del contenido textual; para ello se requiere OCR adicional.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del dataset RICO-SCA subyacente si redistribuye derivados.
- El modelo no incluye capacidades de razonamiento ni generacion; debe combinarse con un VLM o LLM para construir un agente completo.
- No se han publicado resultados de benchmarks independientes; las metricas presentadas son las del autor y no han sido replicadas externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Khoadev886/OmniUI-YOLO26m
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) asociados a este modelo.
