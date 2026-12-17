# Ikbola/chessboard-vision-cnn

## Resumen

Chessboard Vision es una red neuronal convolucional (CNN) muy compacta, desarrollada por Ikbola, que clasifica una única pieza de ajedrez recortada y orientada en vertical. Predice simultáneamente el color (negro o blanco) y el tipo de pieza (alfil, rey, caballo, peón, dama o torre), lo que da un total de 12 clases de salida. El modelo se publica en PyTorch con 10.328 parámetros entrenables y una entrada fija de 24 × 32 píxeles RGB normalizada al rango [-1, 1].

Su relevancia es acotada pero clara: es un componente de visión para pipelines de reconocimiento de tableros de ajedrez, pensado para integrarse tras un detector de piezas o un segmentador de casillas. No detecta piezas, no descarta casillas vacías, no infiere jugadas ni reconoce un tablero completo. Se entrenó con 2.107 recortes anotados procedentes de 202 fotografías del dataset Francesco/chess-pieces-mjzgj, y el autor reporta un 94,39 % de acierto (macro F1 0,9412) sobre un conjunto de test muy pequeño y correlacionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) en PyTorch |
| Parametros totales | 10.328 parámetros entrenables |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en float32 little-endian codificados en base64 |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | Fichero `pieces.b64` con valores float32 little-endian codificados en base64 (no pickle) |
| Entrada | Recorte RGB de 24 × 32 píxeles escalado a [-1, 1] |
| Salida | 12 clases: negro y blanco, en orden bishop, king, knight, pawn, queen, rook |
| Libreria | PyTorch |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura es una CNN pequeña implementada en PyTorch, con 10.328 parámetros entrenables. El modelo consume un recorte RGB de 24 × 32 píxeles normalizado a [-1, 1] y produce 12 logits correspondientes a las combinaciones de color y tipo de pieza. Los pesos se distribuyen como valores float32 little-endian codificados en base64 en el fichero `pieces.b64`, cargados mediante la función `load_weights` del módulo `pieces.py` incluido en el repositorio. La inferencia se ejecuta con `torch.inference_mode()`.

El entrenamiento utilizó 2.107 recortes anotados extraídos de 202 fotografías del dataset Francesco/chess-pieces-mjzgj. Las aumentaciones aplicadas incluyeron volteo horizontal, traslación, rotación, cambios de contraste y brillo, transformaciones de perspectiva y oclusión sintética. La partición de test excluyó fotografías que compartían una lista ordenada de identificadores de pieza con las de entrenamiento, lo que dejó únicamente 8 fotografías con 107 piezas etiquetadas. Esas mismas fotografías se reutilizaron durante el desarrollo del modelo. No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un clasificador de visión de este tamaño.

## Capacidades

- Clasificación de una única pieza de ajedrez recortada y orientada en vertical, prediciendo color y tipo entre 12 clases.
- Entrada de imagen RGB de 24 × 32 píxeles normalizada a [-1, 1].
- Inferencia en CPU o GPU con PyTorch mediante `torch.inference_mode()`.
- Carga de pesos desde un fichero base64 de float32 little-endian, sin uso de pickle.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No detecta piezas, no rechaza casillas vacías, no infiere jugadas y no reconoce tableros completos.

## Casos de uso

- Clasificación de piezas en un pipeline de digitalización de partidas: tras un detector de piezas o un segmentador de casillas, el modelo etiqueta cada recorte como color y tipo, permitiendo reconstruir la posición del tablero a partir de una fotografía.
- Anotación asistida de datasets de ajedrez: el modelo puede preetiquetar recortes de piezas extraídos de fotografías nuevas para acelerar la revisión manual, dado su coste computacional mínimo (10.328 parámetros).
- Aplicaciones educativas de reconocimiento de piezas: integrado en una app que muestra una pieza recortada y pide al usuario identificar color y tipo, el modelo actúa como verificador en tiempo real.
- Verificación en sistemas de análisis de tableros: como etapa de comprobación cruzada frente a otro clasificador o a la salida de un motor de visión, marcando discrepancias en recortes concretos.
- Prototipado rápido en entornos sin GPU: al ocupar apenas unos kilobytes de pesos en float32, cabe en cualquier dispositivo y permite ejecutar la clasificación en CPU con latencia muy baja.
- Filtrado de recortes en herramientas de visión de ajedrez: descartar o marcar recortes cuya predicción tenga baja confianza antes de pasarlos a etapas más costosas del pipeline.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Acierto en test | 101/107 (94,39 %) | 8 fotografías, 107 piezas etiquetadas |
| Macro F1 | 0,9412 | Mismo conjunto de test |
| Parametros entrenables | 10.328 | — |

El autor advierte que el conjunto de test es muy pequeño y que las fotografías se reutilizaron durante el desarrollo, por lo que estos resultados no establecen la precisión del modelo sobre conjuntos de ajedrez no vistos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float32 (10.328 parámetros × 4 bytes ≈ 41 KB) más el overhead de PyTorch; cabe holgadamente en cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU con soporte PyTorch (RTX 4090, A100, H100, etc.) es sobrada.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (script `pieces.py` con `load_weights`, `net`, `tensor`, `names`); no se documentan exportaciones a ONNX, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño (10.328 parámetros y entrada de 24 × 32), se espera una latencia muy baja en CPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, este modelo se sitúa en la categoría de clasificadores CNN de piezas de ajedrez de tamaño mínimo (10.328 parámetros), pero no se dispone de cifras de parámetros, contexto ni rendimiento de alternativas para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo solo clasifica un recorte de una única pieza orientada en vertical; no detecta piezas, no rechaza casillas vacías, no infiere jugadas ni reconoce tableros completos.
- El conjunto de test es muy pequeño (8 fotografías, 107 piezas) y las fotografías se reutilizaron durante el desarrollo; la precisión reportada (94,39 %) no garantiza generalización a conjuntos de ajedrez no vistos.
- Los recortes ajustados, los ángulos de cámara y las oclusiones pueden alterar las predicciones.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Los pesos se distribuyen en un formato propio (float32 little-endian en base64), no en safetensors ni GGUF; requiere el módulo `pieces.py` del repositorio para cargarlos.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero sí existe riesgo de clasificación errónea en condiciones de imagen distintas a las de entrenamiento.
- No hay información sobre idiomas ni sobre soporte multilingüe porque no aplica a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Ikbola/chessboard-vision-cnn
- Repositorio fuente y reproducción: https://github.com/Ikboloy/chessboard-vision
- Comparación interactiva: https://ikboloy.github.io/chess/
- Dataset: Francesco/chess-pieces-mjzgj (referenciado en la model card, sin URL directa en la información proporcionada)
