# dtang555/card-grader

## Resumen

Card-grader es un modelo de regresion de imagenes publicado por el usuario dtang555 en Hugging Face, disenado para estimar una nota de condicion de 1 a 10 de cartas coleccionables (trading cards, con enfasis en cartas Pokemon) a partir de fotografias del anverso y el reverso. El modelo combina dos vistas de la carta mediante una unica ResNet18 preentrenada en ImageNet: las caracteristicas de ambas imagenes se concatenan y se pasan por un MLP pequeno que produce la puntuacion final.

El modelo se entrena con una funcion de perdida Smooth L1 ponderada por clase, lo que busca compensar el desbalanceo tipico de los conjuntos de datos de grados (muchas cartas en condiciones medias y pocas en los extremos). Segun la model card, sobre un conjunto de test de 2.587 cartas alcanza un MAE de 0,673, un MAE balanceado de 1,218, una tasa de acierto exacto del 52,0 % y un 89,6 % de predicciones dentro de un grado de diferencia.

Es relevante como ejemplo de pipeline de vision por computador de bajo coste para un caso de uso de nicho (tasacion preliminar de cartas) y como punto de partida reproducible: el autor publica codigo, preparacion de datos y evaluacion en un repositorio de GitHub. El repositorio de Hugging Face tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet18 (dos ramas de vista compartiendo pesos) + MLP de regresion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagenes; sin capacidades linguisticas descritas) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria declarada: pytorch) |

## Arquitectura y entrenamiento

El modelo utiliza una ResNet18 preentrenada en ImageNet como extractor de caracteristicas compartido entre dos vistas: la foto del anverso y la foto del reverso de la carta pasan por la misma red, sus representaciones se concatenan y un MLP pequeno regresa un valor continuo en la escala 1-10. La eleccion de una unica ResNet18 con pesos compartidos reduce el numero de parametros y permite entrenar con un dataset relativamente pequeno (2.587 cartas en el split de test).

El entrenamiento emplea una perdida Smooth L1 ponderada por clase, una decision coherente con la distribucion desbalanceada de notas de condicion. La model card no detalla el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o ajuste fino por etapas. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.); se trata de un enfoque clasico de vision por computador supervisada.

## Capacidades

- Regresion de imagenes: predice una nota continua de condicion de 1 a 10 a partir de dos fotografias (anverso y reverso).
- Procesamiento de pares de imagenes: requiere ambas vistas para producir la estimacion; no se documenta el comportamiento con una sola vista.
- Especifico de dominio: orientado a cartas coleccionables, con mencion explicita a cartas Pokemon en la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Tasacion preliminar de cartas en marketplaces: el modelo puede asignar una nota estimada a partir de las fotos que sube un vendedor, ofreciendo una referencia rapida antes de recurrir a un servicio de gradacion profesional.
- Filtrado y triaje en inventarios: en una coleccion grande, el modelo permite priorizar que cartas merecen una revision manual o un envio a gradacion, usando el MAE y el intervalo de un grado como criterio de cribado.
- Control de calidad en compras online: un comprador puede comparar la nota estimada por el modelo con la nota anunciada por el vendedor para detectar discrepancias.
- Automatizacion de catalogacion: integrar el modelo en un pipeline que procese lotes de fotos de anverso y reverso y almacene la nota estimada junto a los metadatos de cada carta.
- Educacion y transparencia en gradacion: mostrar a los usuarios una estimacion automatica y explicar en que rango de incertidumbre se mueve (dentro de un grado en el 89,6 % de los casos segun la model card).
- Investigacion y prototipado: servir como linea base reproducible (codigo y evaluacion publicados en GitHub) para experimentar con arquitecturas de vision aplicadas a gradacion de objetos.
- Deteccion de anomalias en subastas: marcar cartas cuya nota estimada difiere mucho de la descripcion del lote para revision humana.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un split de test de 2.587 cartas:

| Metrica | Valor |
|---|---|
| MAE | 0,673 |
| MAE balanceado | 1,218 |
| Acierto exacto | 52,0 % |
| Predicciones dentro de un grado | 89,6 % |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la arquitectura (ResNet18 + MLP pequeno) el modelo es ligero y cabe con holgura en cualquier GPU consumer, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superiores) deberia ser suficiente para inferencia.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano reducido de ResNet18; no se documenta el tamano exacto del checkpoint (el repo figura con 0,0 GB).
- Opciones de despliegue: PyTorch (libreria declarada); no se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Se trata de un modelo de nicho para regresion de grados de cartas coleccionables y la model card no cita alternativas ni comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dtang555/card-grader | no disponible | no aplica (vision) | MAE 0,673 en test de 2.587 cartas | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no esta afiliado ni respaldado por ninguna empresa de gradacion y que las salidas son estimaciones.
- El MAE balanceado (1,218) es casi el doble que el MAE global (0,673), lo que sugiere un peor rendimiento en las clases menos representadas (grados extremos).
- Solo el 52,0 % de las predicciones coinciden exactamente con la nota real; un 10,4 % se alejan mas de un grado.
- Requiere dos vistas (anverso y reverso); no se documenta el comportamiento con una sola imagen.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion (es un modelo de regresion, no generativo).
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia alguna por parte del autor.
- El repositorio no registra descargas ni likes y el tamano figura como 0,0 GB, por lo que conviene verificar la disponibilidad real de los pesos antes de integrarlo en produccion.
- No se documentan requisitos de preprocesado (resolucion de entrada, normalizacion) en la informacion disponible; habria que consultar el repositorio de GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/dtang555/card-grader
- Codigo, preparacion de datos y evaluacion: https://github.com/dtang555/image-analysis
