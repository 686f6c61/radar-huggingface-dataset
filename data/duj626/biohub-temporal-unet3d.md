# duj626/biohub-temporal-unet3d

## Resumen

BioHub Temporal UNet3D es un modelo neuronal especializado en el seguimiento de células (cell tracking) sobre volúmenes de microscopía 3D a lo largo del tiempo. Lo publica el usuario duj626 en Hugging Face como un paquete de compatibilidad que restaura un checkpoint de la comunidad a una interfaz de submódulos neuronales inspeccionable. El modelo combina un codificador temporal 3D U-Net con un transformador de enlace de nodos, de modo que un par de volúmenes normalizados produce logits de detección y características, y posiciones celulares seleccionadas por el llamador producen logits de arista (edge logits) que indican qué células se corresponden entre fotogramas.

El interés actual del modelo no reside en su tamaño, sino en su función: con apenas 2.076.706 parámetros aprendibles y 136 tensores en el checkpoint, ofrece una pieza reutilizable para pipelines de tracking de células en imágenes de microscopía, un problema central en biología celular y análisis de imagen biomédica. El paquete conserva los valores exactos del checkpoint original en Safetensors, junto con la configuración de origen y el historial de entrenamiento registrado.

Se trata de un modelo de propósito muy específico, no de un modelo de lenguaje: no genera texto ni razona de forma general. Su relevancia está en la reproducibilidad y en la trazabilidad del checkpoint, y está pensado para integrarse en un tracker evaluado por separado, no como sistema autónomo de seguimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador temporal 3D U-Net (anchos de canal 32/64/128) + transformador de enlace de nodos de cuatro bloques (ancho oculto 128, cuatro cabezas) |
| Parametros totales | 2.076.706 parametros aprendibles; 2.077.996 valores incluyendo buffers; 136 tensores en el checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa pares de volumenes 3D; no hay ventana de tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision original; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de vision 3D; la model card declara en) |
| Licencia | other; nombre declarado cc0-weights-bsd-source-mit-integration, con terminos en COMPONENT_TERMS.md |
| Formato de pesos | safetensors (model.safetensors), cargado con PyTorch |
| Entrada | Dos fotogramas 3D monocanal normalizados |
| Estado del checkpoint | 136 tensores, coincidencia estricta de state-dictionary |
| Libreria | pytorch |

## Arquitectura y entrenamiento

La arquitectura consta de dos componentes. El primero es un codificador temporal 3D U-Net con anchos de canal 32, 64 y 128, que procesa pares de fotogramas de microscopía monocanal normalizados y produce logits de detección y características por nodo. El segundo es un transformador de enlace de nodos de cuatro bloques, con ancho oculto 128 y cuatro cabezas de atención, que recibe las posiciones celulares seleccionadas por el llamador (coordenadas float32 en la rejilla submuestreada) y emite logits de arista que indican la correspondencia entre células de origen y destino. La arquitectura procede de la implementación de Royer Lab, bajo licencia BSD-3-Clause, con la atribución de componentes conservada.

El paquete no introduce entrenamiento nuevo: es una recuperación del checkpoint original y su conversión a formato seguro. El archivo de historial contiene 400 épocas registradas; la mejor `validation_score` registrada es 0.9779747766406395 en la época 381, definida como precisión de pares de arista multiplicada por el recall de nodos emparejados. Este valor procede de un conjunto de monitorización solapado (los 40 conjuntos de test/validación con nombre de origen están incluidos en los 199 conjuntos de entrenamiento), por lo que no constituye rendimiento independiente en held-out ni una puntuación oficial de competición. El objetivo de 500 épocas y el ajuste `eval_max_batches=200` no prueban su ejecución, ya que el entrenador recuperado carece del registro de historial y de la implementación del límite de evaluación presentes en los metadatos guardados.

El preprocesado del adaptador sigue la ruta de predicción recuperada: submuestreo por stride antes del redimensionado trilineal opcional, normalización con cuantiles globales del dataset 0.001 y 0.999, épsilon de denominador 1e-6 y recorte inferior a cero, conservando valores por encima de uno. La búsqueda de características trunca las coordenadas hacia cero y las limita a la rejilla; el transformador recibe coordenadas en vóxeles originales escaladas por (1,4,4), y los embeddings posicionales usan tiempo relativo a la ventana y coordenadas de rejilla. No se reclama equivalencia con el preprocesado del cargador de entrenamiento, que normaliza y recorta antes del redimensionado opcional y devuelve float16.

## Capacidades

- Detección de células en volúmenes 3D de microscopía: genera logits de detección y características a partir de pares de fotogramas normalizados.
- Enlace de nodos entre fotogramas: dado un conjunto de posiciones celulares de origen y destino, produce logits de arista para decidir correspondencias.
- Procesamiento por lotes: admite varios miembros de batch, con nodos reales empaquetados al inicio de cada fila y máscaras booleanas por nodo.
- Soporte de padding y máscaras: conserva logits de arista rellenados y expone `edge_valid_mask` para seleccionar solo posiciones válidas.
- Manejo de formas de volumen pares e impares, dos tamaños de batch, indexación fraccionaria y fuera de rango, padding de prefijo y chunking de aristas (según la verificación registrada en CPU).
- Detección de un solo fotograma.
- No dispone de tool calling, function calling, razonamiento multi-paso general, capacidades multilingües ni modos de pensamiento: es un modelo de visión 3D de propósito específico.

## Casos de uso

- Seguimiento de linajes celulares en time-lapse de microscopía: el modelo enlaza células entre fotogramas consecutivos mediante logits de arista, lo que permite reconstruir trayectorias y divisiones en experimentos de biología celular.
- Integración en un tracker propio: el paquete expone una interfaz de submódulos (detección y enlace) para que un tracker externo, evaluado por separado, consuma las características y los logits sin depender de código remoto ejecutable.
- Análisis de imágenes de microscopía de alto contenido: con solo 2 millones de parámetros y pesos en safetensors, se puede inspeccionar y ejecutar en CPU para validar representaciones aprendidas antes de desplegar.
- Reproducibilidad de experimentos: la conservación exacta de los 136 tensores (incluidos contadores de batch normalization) permite comparar salidas de referencia con las del paquete convertido.
- Auditoría de checkpoints de la comunidad: el historial de entrenamiento y el registro de solapamiento de conjuntos permiten documentar el origen y las limitaciones de un checkpoint recuperado.
- Prototipado en pipelines de imagen biomédica: el ejemplo offline con entradas sintéticas guardadas sirve para verificar la instalación y la interfaz antes de conectar datos reales.
- Investigación en segmentación y detección 3D: el codificador U-Net temporal puede reutilizarse como extractor de características para tareas relacionadas con volúmenes de microscopía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato registrado es la `validation_score` máxima de 0.9779747766406395 en la época 381, calculada sobre un conjunto de monitorización solapado con el entrenamiento, por lo que no equivale a rendimiento en held-out ni a una puntuación oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 2.076.706 parámetros aprendibles, los pesos ocupan del orden de unos pocos megabytes en precisión original, y la memoria dominante será la de los volúmenes de entrada y las activaciones intermedias.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se documentan requisitos específicos. La verificación registrada se realizó en CPU.
- Cabe en GPU de consumo: sí, con margen amplio, incluidas GPU de gama baja, dado el tamaño del modelo.
- Opciones de despliegue: PyTorch con safetensors y carga estricta de state-dictionary; el paquete incluye `inference.py`, `examples/inspect_saved_pair.py` y `verify.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del tamaño de los volúmenes, del submuestreo y del número de nodos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de seguimiento celular 3D con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona de forma general y no admite tool calling ni agentes.
- El valor de validación registrado procede de un conjunto de monitorización solapado con el entrenamiento; no debe interpretarse como rendimiento independiente.
- El paquete no constituye una reconstrucción ejecutable completa del entrenamiento histórico: faltan el registro de historial y la implementación del límite de evaluación en el entrenador recuperado.
- No se reclama equivalencia entre el preprocesado del adaptador (ruta de predicción) y el del cargador de entrenamiento.
- Cada miembro del batch debe tener al menos un nodo de origen y uno de destino válidos; los pares vacíos deben gestionarse en el tracker llamador.
- La búsqueda de características trunca coordenadas hacia cero y las limita a la rejilla, lo que puede introducir discrepancias si no se selecciona la rejilla de nodos y la escala de forma coherente con el pipeline de origen.
- La normalización usa cuantiles globales del dataset; la API no estima cuantiles por ventana, por lo que es necesario aportar los cuantiles existentes.
- Licencia compleja: pesos CC0, código fuente BSD y componente de integración MIT, con términos en COMPONENT_TERMS.md; conviene revisarlos antes de uso comercial.
- El modelo declara únicamente inglés en metadatos, aunque su naturaleza es de visión 3D y no lingüística.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de detecciones o enlaces espurios en regiones de baja calidad de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duj626/biohub-temporal-unet3d
- Términos de componentes: https://huggingface.co/duj626/biohub-temporal-unet3d/blob/main/COMPONENT_TERMS.md
- Dataset de origen: https://www.kaggle.com/datasets/pilkwang/biohub-temporal-unet3d-seed314159-v1/versions/2
- Implementación upstream de Royer Lab: no disponible como enlace en la información proporcionada
