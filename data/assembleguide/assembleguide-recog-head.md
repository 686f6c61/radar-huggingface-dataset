# assembleguide/assembleguide-recog-head

## Resumen

AssembleGuide recog head es una cabeza de embeddings pequena disenada para el reconocimiento de bloques LEGO en el contexto de una aplicacion de asistencia a montaje mediante realidad aumentada. La desarrolla el proyecto AssembleGuide, vinculado a un proyecto academico de practicas profesionales de IA de la Universidad de Gachon (Corea del Sur), y resuelve un problema concreto: reconocer bloques nuevos sin reentrenar el modelo, anadiendo solo entre 3 y 5 fotos por bloque.

Tecnicamente no es un modelo generativo ni un transformer de lenguaje, sino una cabeza MLP de dos capas que se apoya en un backbone congelado (DINOv2 ViT-S/14 o ResNet18) y produce un vector de 128 dimensiones normalizado en L2. Se entrena con perdida prototipica sobre un conjunto de bloques existente y luego se usa en modo few-shot mediante prototipos calculados como la media de las caracteristicas de las fotos registradas.

Es relevante como ejemplo practico de metric learning aplicado a vision industrial ligera: la cabeza anade solo 0,1 ms de latencia sobre las 257 ms que tarda DINOv2 en procesar tres imagenes en una CPU de portatil, y alcanza un 92,0 % de acierto en bloques nuevos con K=5 en su configuracion final. El repositorio no contiene pesos en formato estandar de transformers (safetensors o GGUF), sino checkpoints de PyTorch y ficheros NumPy con prototipos precalculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MLP de 2 capas sobre backbone congelado (DINOv2 ViT-S/14 o ResNet18) |
| Parametros totales | No disponible (dimensiones 384→256→128 para DINOv2; 512→256→128 para ResNet18) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en coma flotante) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` y NumPy `.npz` para los registros de prototipos |
| Dimension del embedding de salida | 128 (normalizado L2) |
| Backbones soportados | DINOv2 ViT-S/14 (CLS) y ResNet18 (ImageNet) |
| Entrada de imagen | Recortes cenitales de bloques Duplo (2x el tamano de LEGO estandar) |

## Arquitectura y entrenamiento

La cabeza es un perceptron multicapa de dos capas (384→256→128 para DINOv2 y 512→256→128 para ResNet18) que se aplica sobre caracteristicas congeladas del backbone. La salida se normaliza en L2 para permitir comparacion por similitud coseno. El backbone no se reentrena: en la configuracion final se usa DINOv2 ViT-S/14 en su variante CLS; la version con ResNet18 se incluye solo a efectos comparativos y el autor recomienda usar ResNet18 sin cabeza.

El entrenamiento emplea perdida prototipica con temperatura 0,1 y aumentacion de datos basada en cuatro rotaciones y volteo horizontal (8 variantes por imagen). Los datos provienen del conjunto de Kaggle "Images of LEGO Bricks" (20 clases) en una configuracion estricta que excluye todas las piezas inclinadas y los componentes tecnicos, asi como del conjunto propio D1 de seis bloques (R2x2, R2x4, B2x2, B2x4, Y2x2, Y2x8), del que solo se usa el 40 % de las colocaciones para entrenamiento. Los bloques nuevos R2x2S y B2x2S (2x2 inclinados) no se usaron ni en entrenamiento ni en validacion. El peso relativo de la perdida entre Kaggle y D1 y el numero de imagenes de entrenamiento se eligieron mediante validacion leave-one-class-out. El entrenamiento se hizo con seed 0 en una GPU Kaggle T4; la variacion entre las seeds 0, 1 y 2 es de ±0,2 puntos porcentuales. El codigo de entrenamiento esta en `experiments/exp2_recog/d1_head_joint.py` (commit 89ca75b).

## Capacidades

- Reconocimiento de bloques LEGO/Duplo mediante comparacion de embeddings con prototipos precalculados.
- Aprendizaje few-shot sin reentrenamiento: registro de bloques nuevos con 3 a 5 fotos.
- Calculo de prototipos como media de las caracteristicas de las fotos registradas.
- Combinacion de la senal visual con color HSV y area en mm² para desambiguar bloques de forma similar.
- Normalizacion de brillo y uso de cuatro rotaciones de registro con representante por rotacion (configuracion final del 5 de diciembre).
- Inferencia en CPU de portatil con latencia de 0,1 ms para la cabeza y 257 ms para DINOv2 con tres imagenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modulo de vision, no un modelo de lenguaje.

## Casos de uso

- Asistencia a montaje con realidad aumentada: la aplicacion captura un recorte cenital del bloque que el usuario tiene en la mano, calcula su embedding y lo compara con los prototipos registrados para indicar si es la pieza correcta en el paso actual. La latencia de 0,1 ms de la cabeza permite validacion en tiempo real sobre el flujo de video.
- Ampliacion del catalogo sin reentrenar: cuando el equipo anade una referencia nueva al inventario, basta con registrar 3 a 5 fotos del bloque; el prototipo se calcula en el momento y queda disponible para la aplicacion sin tocar los pesos.
- Control de calidad en inventario fisico: comparar piezas sueltas contra un catalogo de referencia para detectar sustituciones o piezas equivocadas en un kit, usando el area en mm² como filtro previo.
- Clasificacion de piezas en linea de montaje: integrar el reconocedor en una camara fija sobre la cinta para verificar que la pieza colocada coincide con la esperada, aprovechando la robustez de DINOv2 frente a cambios de iluminacion moderados.
- Prototipado rapido de clasificadores visuales de bajo coste: reutilizar la cabeza como plantilla para otros dominios de objetos pequenos con pocas muestras por clase, sustituyendo el backbone por otro congelado.
- Docencia y experimentacion en metric learning: el repositorio incluye 30 checkpoints de seeds y configuraciones alternativas (d1only, joint_diverse, k20only) para reproducir la tabla de resultados y estudiar el efecto del few-shot.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto D1 en configuracion de campo (seis bloques existentes preregistrados y dos nuevos registrados con K imagenes, combinando color y area):

| Metodo | Existentes (antes → despues del registro) | Nuevos K=5 | Media por bloque K=5 |
|---|---|---|---|
| Regla HSV color + area | 100 → 77,1 | 49,2 | 70,7 |
| ResNet18 sin cabeza | 100 → 97,2 | 84,8 | 94,1 |
| DINOv2 + esta cabeza (4 dic) | 100 → 99,3 | 84,7 | 95,5 ± 0,2 |
| DINOv2 + cabeza + rotacion de registro 4 + normalizacion de brillo + representante por rotacion (5 dic, final) | 100 → 97,6 | 92,0 | 96,1 ± 0,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de vision como ImageNet) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los backbones (DINOv2 ViT-S/14 y ResNet18) es del orden de cientos de MB en FP32, aunque la model card no lo cuantifica.
- GPU recomendadas: el entrenamiento se hizo en una Kaggle T4. Para inferencia no se requiere GPU: la medicion oficial es en CPU de portatil (Intel i7-1165G7).
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2 GB de VRAM puede ejecutar el backbone y la cabeza; tambien funciona en CPU.
- Opciones de despliegue: PyTorch nativo con el paquete `assembleguide` (clase `Recognizer`), que descarga automaticamente la cabeza y los ficheros de registro si no estan presentes. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput: 257 ms por inferencia con DINOv2 sobre tres imagenes y 0,1 ms para la cabeza, medidos en CPU i7-1165G7. El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AssembleGuide recog head (DINOv2) | Cabeza MLP few-shot sobre backbone congelado | No disponible (384→256→128) | No aplica | 96,1 % medio K=5 en D1 | MIT | Hugging Face |
| ResNet18 sin cabeza | Backbone de clasificacion congelado | ~11,7 M | No aplica | 94,1 % medio K=5 en D1 | BSD-3-Clause (torchvision) | Amplia |
| DINOv2 ViT-S/14 sin cabeza | Backbone auto-supervisado | ~22 M | No aplica | No reportado en la model card | Apache 2.0 (segun el proyecto original) | Amplia |

La comparacion se limita a los metodos incluidos en la propia model card; no se dispone de datos de otros sistemas de reconocimiento de bloques LEGO para establecer una comparativa externa.

## Limitaciones y advertencias

- La precision de los bloques existentes se midio en el mismo entorno de captura que el entrenamiento (misma placa, iluminacion y camara); en otros entornos puede degradarse.
- La precision en bloques nuevos con K=5 es del 92,0 %; el error principal es la confusion entre bloques del mismo color y tamano con y sin inclinacion (R2x2S confundido con R2x2 en un 14 % de los casos).
- El conjunto D1 se capturo con videos separados por bloque y con exposicion automatica variable; se aplico normalizacion de brillo como correccion y queda pendiente una nueva captura con exposicion fija.
- El modelo esta especializado en recortes cenitales de bloques Duplo (doble tamano que el LEGO estandar); no se ha validado con otras escalas ni con perspectivas oblicuas.
- Los ficheros de registro solo son legibles con la misma configuracion (`brightness_norm`, `target_l`, `register_views` y cabeza) con la que se generaron; si se cambia la configuracion hay que regenerarlos con `scripts/build_registry.py`.
- La licencia MIT permite uso comercial, pero la model card no documenta sesgos, comportamiento fuera de dominio ni pruebas de robustez frente a oclusiones o fondos no controlados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado en Hugging Face; la integracion depende del paquete `assembleguide` del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assembleguide/assembleguide-recog-head
- Repositorio del proyecto (referenciado en la model card, ruta `experiments/exp2_recog/d1_head_joint.py`, commit 89ca75b): no disponible como URL publica en la informacion proporcionada
- Conjunto de datos de entrenamiento: Kaggle "Images of LEGO Bricks" (no se incluye URL directa en la model card)
- Paper o blog tecnico: no disponible
