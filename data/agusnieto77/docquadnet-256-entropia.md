# agusnieto77/docquadnet-256-entropia

## Resumen

DocQuadNet-256 · EntropIA es un detector de esquinas de pagina (page-corner detector) empaquetado como modelo ONNX y publicado por el usuario agusnieto77. Se trata de un derivado afinado (fine-tuned) de DocQuadNet-256 del proyecto MakeACopy, y su funcion concreta es proponer el recorte (crop) de documentos fotografiados en archivos: libros abiertos y volumenes encuadernados sostenidos a mano, hojas sueltas, portadas, periodicos, revistas y hojas apoyadas sobre mesas, manteles o telas estampadas. Lo utiliza la aplicacion EntropIA (HLab, Mar del Plata).

La arquitectura y el contrato de entrada/salida se mantienen sin cambios respecto al original: MobileNetV3-Large con FPN, entrada de 256x256 pixeles y dos cabezas, una de mapas de calor de esquinas (corner-heatmap) y otra de mascara de pagina (page-mask). El repositorio contiene dos pesos ONNX de 13.317.188 bytes cada uno (v3 y v4), con licencia Apache-2.0.

Su relevancia es de nicho: no es un modelo de lenguaje ni un modelo generativo, sino un componente de vision por computador para digitalizacion de patrimonio documental. La informacion publicada se centra en la evaluacion cualitativa de la politica de recorte de la aplicacion, no en benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large + FPN (detector de esquinas con cabezas de corner-heatmap y page-mask) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 256x256) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`docquadnet256-entropia-v4.onnx`, `docquadnet256-entropia-v3.onnx`) |

## Arquitectura y entrenamiento

El modelo es un detector de esquinas de pagina basado en un backbone MobileNetV3-Large con una red piramidal de caracteristicas (FPN), que produce dos salidas: un mapa de calor de esquinas y una mascara de pagina. La entrada es una imagen de 256x256 y la salida es un cuadrilatero (cuatro esquinas) que delimita el documento. No realiza aplanado de pagina (page flattening); solo detecta el cuadrilatero.

El afinado parte de DocQuadNet-256 de MakeACopy (commit `a72a7cfd9edeec888f6d02efad4f74790fc80777`, Apache-2.0). La version v3 se entreno sobre fotos de archivo anotadas a mano con el criterio "recortar el documento que se esta registrando, no la pila de debajo ni el escritorio", mas escenas sinteticas (doble pagina con canto interior o gutter, dedos en los bordes, esquinas dobladas, escritorios). La version v4 se afino a partir de v3 sobre un conjunto anotado a mano mayor que anade hojas sobre mesas de madera, manteles y telas estampadas, ademas de fondos sinteticos de cuadros, rayas, flores y tejidos. Se aplico destilacion desde los pesos anteriores para conservar el comportamiento en paginas planas. Las fotos de entrenamiento son privadas y no se distribuyen. No se documenta el numero de tokens ni de imagenes de entrenamiento, ni el uso de RLHF/DPO (no aplica).

## Capacidades

- Deteccion de esquinas de pagina y propuesta de recorte (crop) en imagenes de documentos.
- Segmentacion de pagina mediante mascara (page-mask) ademas del cuadrilatero de esquinas.
- Manejo de escenarios de archivo: libros abiertos con canto interior, volumenes encuadernados sostenidos a mano, dedos en los bordes, esquinas dobladas.
- Deteccion sobre hojas sueltas, portadas, periodicos, revistas y hojas apoyadas en mesas, manteles o telas estampadas.
- Inferencia via ONNX Runtime (libreria declarada: onnxruntime).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de fondos de archivo: el modelo propone el recorte del documento fotografiado, lo que permite a un pipeline posterior enderezar y almacenar la imagen; es adecuado porque se entreno especificamente con el criterio de recortar el documento registrado y no la pila o el escritorio.
- Escaneo movil de libros abiertos: detecta las esquinas de la doble pagina con canto interior (gutter) en volumenes encuadernados sostenidos a mano, util para aplicaciones de captura en bibliotecas.
- Procesado de periodicos y revistas: propone el recorte de portadas y paginas sueltas sobre superficies variadas (mesas, manteles), reduciendo la intervencion manual en lotes de digitalizacion.
- Preprocesado en pipelines OCR: al aislar el cuadrilatero de la pagina antes de pasarla a un motor OCR, mejora la calidad de entrada; encaja como etapa previa en lote via ONNX Runtime.
- Aplicacion de captura en dispositivos: al ser un modelo ONNX de unos 13 MB, puede integrarse en aplicaciones de escritorio o moviles para sugerir el recorte en tiempo de captura.
- Control de calidad en digitalizacion masiva: la mascara de pagina y el cuadrilatero permiten detectar imagenes mal encuadradas o documentos no detectados para su revision manual.
- Investigacion en vision documental: sirve como punto de partida afinable para otras colecciones de archivo, dado que la arquitectura y el contrato de E/S son los del DocQuadNet-256 original.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos estandar (MMLU, HumanEval, etc., no aplican). Presenta una evaluacion propia held-out con validacion cruzada de 5 pliegues y un lote nunca visto, medida a traves de la politica de recorte real de EntropIA en su nivel mas decisivo:

| Escenario | Metrica | Antes | Despues (v4) |
|---|---|---|---|
| Hojas sobre tela (42 fotos) | Recortes aplicados | 11 | 29 |
| Hojas sobre tela (42 fotos) | Recortes correctos | 9 | 22 |
| Lote nunca visto de 30 hojas sobre tela estampada | Recortes aplicados | 6 | 10 |
| ~250 fotos (cualquier nivel o tipo de documento) | Perdida de margen | — | en 4 fotos se recorta 1,3–1,9 % del margen (sin perdida de texto) |

Ademas se indica que ningun recorte pierde mas del 3 % del documento en ningun nivel ni tipo de documento. No se ofrecen cifras de precision/recall, IoU ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del archivo ONNX (unos 13,3 MB) y la entrada de 256x256, el modelo es muy ligero y cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente (desde RTX 4090 hasta integradas). Tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: ONNX Runtime (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo original DocQuadNet-256 de MakeACopy comparte arquitectura, entrada 256x256 y contrato de E/S, y licencia Apache-2.0; este derivado se distingue por el afinado sobre material de archivo propio y por la version v4 con mayor cobertura de fondos estampados. No se dispone de datos de otros detectores de esquinas de pagina comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DocQuadNet-256 · EntropIA (este) | no disponible | imagen 256x256 | apache-2.0 | Hugging Face (ONNX) |
| DocQuadNet-256 (MakeACopy, original) | no disponible | imagen 256x256 | apache-2.0 | GitHub MakeACopy |
| Otros detectores de esquinas de pagina | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo detecta cuadrilateros; no realiza aplanado de pagina (page flattening).
- Las hojas sobre telas estampadas con mucho patron aun se pierden con frecuencia.
- La evaluacion se hizo sobre el material de un unico archivo; otras colecciones pueden comportarse de forma distinta.
- El modelo no procesa texto ni lenguaje: no tiene capacidades multilingues ni de generacion; cualquier expectativa en ese sentido es erronea.
- Las fotos de entrenamiento son privadas y no se distribuyen, lo que limita la reproducibilidad del afinado.
- La escala de confianza de v4 es mas alta que la de v3, por lo que EntropIA usa una tabla de umbral (gate) separada para cada version; mezclar versiones sin ajustar umbrales puede degradar el recorte.
- Riesgo de sesgo: al entrenarse con material de un archivo concreto, puede generalizar peor a condiciones de iluminacion, soportes o tipos de documento no representados.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar los avisos de copyright; obra original de los contribuidores de MakeACopy y modificaciones de HLab (hlab.com.ar), 2026.
- No se documentan cuantizaciones ni requisitos de hardware, por lo que el despliegue en produccion debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agusnieto77/docquadnet-256-entropia
- Proyecto original MakeACopy: https://github.com/egdels/makeacopy
- HLab: https://hlab.com.ar
