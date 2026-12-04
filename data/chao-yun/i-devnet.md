# Chao-Yun/I-DevNet

## Resumen

I-DevNet es un modelo neuronal especializado en el diseno interactivo de superficies desarrollables, presentado en el articulo "Interactive Design of Developable Surfaces by Patch-based Learning" publicado en la revista Computer-Aided Design (CAD) en 2025 por Chaoyun Wang, Jianlei Wang, Chengcheng Tang, Nanning Zheng y Caigui Jiang. No es un modelo de lenguaje: se trata de una red convolucional de tipo ResUNet que opera sobre representaciones geometricas normalizadas de malla (imagenes de geometria enmascarada de 64x64x3) para predecir y refinar parches de superficie desarrollable, es decir, superficies que pueden desplegarse sobre un plano sin estiramiento ni compresion, como las que se emplean en fabricacion de chapa, cuero o textil tecnico.

El modelo se distribuye en dos etapas encadenadas: un modelo grueso (coarse) que infiere una primera aproximacion de la superficie a partir de la geometria de entrada, y un modelo fino (fine) que aplica una refinacion residual secundaria para reducir el error de curvatura. Cada checkpoint ocupa aproximadamente 10,8 MB, lo que lo convierte en un modelo extremadamente ligero, apto para ejecucion en CPU mediante ONNX Runtime o en PyTorch, sin necesidad de GPU dedicada.

Su relevancia actual radica en que automatiza una tarea historicamente manual y costosa en el diseno asistido por ordenador: la generacion de superficies desarrollables con curvatura gaussiana practicamente nula. Los resultados reportados por los autores muestran errores de Hausdorff medio en torno al 0,3-0,5 % y curvatura media absoluta del orden de 1e-4 radianes en los casos de prueba (Bunny, Dog, Kitten), lo que lo situa como una alternativa practica a los metodos numericos clasicos de optimizacion de mallas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet (red convolucional residual con conexiones de tipo U-Net), en dos etapas: coarse y fine |
| Parametros totales | no disponible (peso de cada checkpoint ~10,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/geometria, entrada fija de 64x64x3) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en float32 PyTorch y ONNX) |
| Idiomas soportados | no aplica (modelo geometrico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) y `.onnx` (ONNX Runtime) |

## Arquitectura y entrenamiento

La arquitectura es una ResUNet, es decir, una U-Net con bloques residuales, que procesa una imagen de geometria normalizada sobre la esfera unidad con mascara, de dimensiones (B, 3, 64, 64). El pipeline se divide en dos etapas: el modelo coarse combina una perdida de error absoluto medio (MAE) con una perdida basada en area-gauss y un paso de minimos locales seguido de calculo de deficit angular; el modelo fine aplica una refinacion residual secundaria (denominada `opt2` en la model card) sobre la salida del coarse para reducir el error de curvatura. La salida es una representacion de superficie desarrollable que puede reconstruirse como malla.

Los detalles completos sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada, ya que se trata de un modelo de vision geometrica y no de un modelo de lenguaje. La model card remite al articulo en ScienceDirect para la descripcion metodologica completa. La innovacion tecnica destacable es el enfoque basado en parches (patch-based) combinado con la prediccion de deficit angular para garantizar desarrollabilidad, junto con la separacion en dos etapas (gruesa y fina) que permite refinar localmente sin reentrenar el modelo completo.

## Capacidades

- Prediccion de superficies desarrollables a partir de una representacion geometrica de entrada (imagen normalizada de 64x64x3).
- Refinacion residual de la superficie mediante el modelo fine para reducir el error de curvatura gaussiana.
- Generacion de mallas desarrollables aptas para fabricacion (chapa metalica, cuero, textil tecnico).
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Ejecucion en navegador a traves de la demo en Hugging Face Spaces (sin necesidad de Blender).
- Integracion en pipelines de PyTorch para entrenamiento o ajuste fino adicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Diseno de patrones para chapa metalica: el modelo genera superficies desarrollables que pueden desplegarse sobre una plancha sin estiramiento, lo que permite calcular directamente el patron de corte para piezas de carroceria o envolventes industriales.
- Prototipado de productos de cuero y textil tecnico: a partir de una geometria 3D de referencia, el modelo coarse produce una primera aproximacion de la superficie y el fine la refina, reduciendo el error de curvatura a valores del orden de 1e-4 radianes, adecuados para corte automatizado.
- Diseno interactivo en navegador: la demo en Hugging Face Spaces permite a disenadores sin conocimientos de programacion probar el modelo directamente, sin instalar Blender ni herramientas de modelado.
- Integracion en herramientas CAD: los checkpoints ONNX pueden embeberse en plugins de CAD para sugerir superficies desarrollables al vuelo, gracias a su tamano reducido (~10,8 MB) y a la inferencia en CPU.
- Investigacion en geometria diferencial aplicada: el modelo sirve como banco de pruebas para metodos de aprendizaje basado en parches sobre superficies con curvatura gaussiana nula.
- Educacion en diseno geometrico: la ligereza del modelo y su demo web lo hacen adecuado para entornos docentes donde no se dispone de GPU.
- Automatizacion de pipelines de fabricacion digital: el modelo puede encadenarse con herramientas de nesting y corte para generar patrones de forma automatica a partir de mallas de entrada.

## Benchmarks y rendimiento

Los resultados cuantitativos reportados en la model card (Tabla 1 del articulo) son los siguientes. Las metricas son: numero de parches $N_P$, error de Hausdorff medio $d_{H-a}$ (%), error de Hausdorff percentil 99 $d_{H-99}$ (%) y curvatura gaussiana media absoluta $|K|_{mean}$ (rad).

| Modelo de prueba | Metodo | $N_P$ | $d_{H-a}$ (%) | $d_{H-99}$ (%) | $|K|_{mean}$ (rad) |
|---|---|---|---|---|---|
| Bunny | Ours (Final) | 6 | 0,382 | 1,087 | 0,000085 |
| Dog | Ours (Final) | 10 | 0,485 | 1,408 | 0,000093 |
| Kitten | Ours (Final) | 11 | 0,323 | 0,944 | 0,000119 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos (baselines) ni metricas adicionales como tiempo de inferencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU mediante ONNX Runtime (proveedor `CPUExecutionProvider`). Cualquier GPU consumer (GTX 1060 o superior) acelera la inferencia si se usa el backend CUDA de ONNX Runtime o PyTorch.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1 GB de memoria; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), PyTorch nativo, Hugging Face Spaces (demo web).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano del modelo (~10,8 MB) y la entrada fija de 64x64, se espera una latencia muy baja, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (aprendizaje de superficies desarrollables basado en parches) con los que establecer una comparativa cuantitativa. La model card no incluye baselines. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en geometria de superficies desarrollables; no es un modelo de lenguaje ni un modelo generativo general.
- Entrada fija de 64x64x3, lo que limita la resolucion espacial de la geometria de entrada y puede afectar a detalles finos.
- Los resultados reportados se limitan a tres casos de prueba (Bunny, Dog, Kitten); no se ha validado el rendimiento en una variedad amplia de geometrias.
- No se han publicado datos sobre sesgos, robustez frente a entradas ruidosas o fuera de distribucion.
- Riesgo de alucinacion en el sentido geometrico: el modelo puede generar superficies que no sean estrictamente desarrollables en casos limite, aunque los errores de curvatura reportados son muy bajos.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con la obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Para produccion, es recomendable validar la desarrollabilidad de la malla de salida con metodos numericos clasicos antes de enviarla a fabricacion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca adopcion todavia; conviene contrastar con el articulo original antes de usarlo en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chao-Yun/I-DevNet
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/Chao-Yun/I-DevNet
- Repositorio GitHub: https://github.com/chaoyunwang/I-DevNet
- Articulo (ScienceDirect): https://www.sciencedirect.com/science/article/pii/S0010448525001319
