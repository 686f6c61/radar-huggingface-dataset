# HPAI-CS-BSC/FlowFloor

## Resumen

FlowFloor es un modelo generativo de 97,6 M de parametros basado en transformer que genera floorplans VLSI (disposicion fisica de bloques en un chip) a partir de un netlist, presupuestos de area por bloque y restricciones de colocacion. Lo desarrolla el grupo High Performance Artificial Intelligence (HPAI) del Barcelona Supercomputing Center (BSC), dentro del Departamento de Ciencias de la Computacion, y se publica bajo licencia Apache-2.0.

El modelo se entrena con flow matching sobre el conjunto de 1 M de layouts de FloorSet-Lite, el benchmark de Intel Labs, y maneja todos los tipos de restriccion de FloorSet-Lite: forma fija, precolocacion, frontera, cluster y multi-instanciacion (MIB). La relevancia practica es directa: el floorplanning es una de las primeras etapas del diseno fisico de chips, y FlowFloor lo plantea como un problema de transporte, donde cada bloque es un token y un ODE mueve un layout ruidoso dependiente de la instancia hacia uno de alta calidad en un numero fijo de pasos. El repositorio ocupa 3,5 GB y contiene tres checkpoints correspondientes a las tres fases del curriculum de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo con flow matching (cada bloque es un token; muestreo por ODE) |
| Parametros totales | 97,6 M (fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en fp32) |
| Idiomas soportados | No disponible (modelo orientado a datos tabulares de floorplanning, no a texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`, unos 1,17 GB cada uno; los pesos solos ocupan unos 390 MB) |

## Arquitectura y entrenamiento

FlowFloor es un transformer de 97,6 M de parametros que modela el floorplanning como un transporte generativo: cada bloque hardware se trata como un token y una ODE integra trayectorias desde una distribucion base informativa y consciente de las restricciones hasta el layout final, con un numero fijo de pasos (el ejemplo de la model card usa 50 pasos midpoint). La arquitectura es compartida por los tres checkpoints, que difieren solo en la fase del curriculum y los terminos de perdida.

El entrenamiento se divide en tres fases secuenciales sobre el conjunto de entrenamiento de 1 M de layouts de FloorSet-Lite. La fase 1 (`flow1.pt`) entrena desde cero con perdida de velocidad durante 120 epocas; la fase 2 (`flow2_hpwl.pt`) parte de los mejores pesos de la fase 1 y anade la perdida de HPWL (wirelength) durante 120 epocas; y la fase 3 (`flow3_const.pt`), la recomendada para inferencia, parte de la fase 2 y suma terminos de area de bloque, area del bounding box y solapamiento durante 160 epocas. Los checkpoints son completos e incluyen los pesos EMA (decay 0,999), estado de AdamW y del scheduler, epoca, `best_val_loss` y curvas de perdida; se cargan con `torch.load(..., weights_only=True)`. El articulo menciona ademas decodificacion con un score sin referencia para seleccionar la mejor de multiples candidatas, y legalizacion opcional en el codigo.

## Capacidades

- Generacion de floorplans VLSI: dado un netlist (conectividad bloque-bloque y pin-bloque), areas por bloque y restricciones, produce posicion y forma de cada bloque.
- Manejo de todos los tipos de restriccion de FloorSet-Lite: forma fija, precolocacion, frontera, cluster y multi-instanciacion (MIB).
- Muestreo estocastico: genera multiples candidatas por circuito (la configuracion del articulo usa 200 candidatas por circuito) y las puntua con la funcion de coste oficial de FloorSet.
- Integracion con el ecosistema FloorSet: construye las caracteristicas de condicionamiento a partir de tensores de FloorSet-Lite y evalua metricas por circuito (coste, wirelength, area, violaciones).
- Ensamblado de fases: permite listar varios checkpoints en la configuracion y agrupar las candidatas de todos por circuito, con modo greedy por paso.
- Sin capacidades de texto natural, vision, audio ni tool calling: no hay informacion disponible sobre ninguna de ellas.
- Generacion de figuras y analisis de flujo incluidos en el codigo de inferencia.

## Casos de uso

- Exploracion inicial de floorplans en diseno fisico de chips: generar cientos de candidatas por circuito y seleccionar la mejor por coste y violaciones antes de pasar a etapas de placement y routing; es adecuado porque el muestreo es barato y estocastico.
- Optimizacion orientada a wirelength: usar `flow2_hpwl.pt` para muestrear layouts con menor longitud de cable (HPWL), util en circuitos donde el retardo de interconexion es critico.
- Diseno con restricciones duras: emplear `flow3_const.pt` con circuitos que incluyan bloques precolocados, de forma fija, frontera o clusters, ya que la perdida de la fase 3 penaliza area de bloque, bounding box y solapamiento.
- Ensamblado de modelos para produccion: combinar fases 2 y 3 en modo greedy por paso y agrupar candidatas por circuito para reducir la varianza de los resultados frente a un unico checkpoint.
- Prototipado de automatizacion EDA en entornos de CPU: el comando de ejemplo ejecuta 4 circuitos x 5 candidatas en CPU, lo que permite validar el pipeline antes de escalar a GPU.
- Investigacion en generacion combinatoria: usar el modelo y el codigo de analisis de flujo para estudiar trayectorias de flow matching en problemas de optimizacion combinatoria con restricciones.
- Legalizacion opcional de layouts: el repositorio incluye un paso de legalizacion para convertir los layouts generados en soluciones sin solapamiento utilizables en flujos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo tiene 97,6 M de parametros en fp32 y los pesos solos ocupan unos 390 MB, lo que sugiere requisitos bajos, pero la cifra de VRAM no esta documentada.
- La ejecucion de ejemplo (4 circuitos x 5 candidatas) funciona en CPU; la configuracion del articulo (100 circuitos x 200 candidatas) indica GPU.
- GPU recomendadas: no disponible.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; se usa mediante el codigo propio de FlowFloor con Python 3.11 o superior y PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los layouts generados pueden presentar solapamientos o violaciones de restricciones; la seleccion se hace con la funcion de coste de FloorSet y el codigo incluye legalizacion opcional.
- El modelo esta especializado en floorplanning VLSI sobre FloorSet-Lite; no hay soporte documentado de idiomas, texto natural ni otras tareas.
- La longitud de contexto y los tipos de cuantizacion no estan disponibles; los checkpoints se distribuyen en fp32.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribucion y aviso de cambios; no se han documentado restricciones adicionales.
- En produccion, la configuracion recomendada usa 200 candidatas por circuito, lo que implica un coste de muestreo considerable frente a una sola pasada.
- Los checkpoints contienen estado de optimizador y scheduler; deben cargarse con `torch.load(..., weights_only=True)` y usar los pesos EMA para inferencia.
- Requiere clonar el modulo FloorSet como submódulo recursivo y descargar el conjunto de prueba de FloorSet-Lite desde GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/HPAI-CS-BSC/FlowFloor
- Codigo: https://github.com/HPAI-CS-BSC/FlowFloor
- Paper: https://arxiv.org/abs/2612.33737
- Benchmark FloorSet: https://github.com/IntelLabs/FloorSet
- Dataset FloorSet-Lite (tensores de prueba): https://github.com/IntelLabs/FloorSet/archive/62734a5c14fc50c963dfb994a02e6d4a67695aa1.tar.gz
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
