# marimap/CoralSCOP

## Resumen

CoralSCOP es un modelo fundacional de segmentación de imágenes especializado en arrecifes de coral, desarrollado por el equipo de CoralSCOP (HKUST Vision and Graphics Lab) y distribuido en Hugging Face por MariMap, una iniciativa centrada en conservación marina. Se construye sobre Segment Anything Model (SAM) con un backbone ViT-B y añade una rama semántica paralela que corrige la limitación agnóstica de SAM: en lugar de segmentar objetos sin conocer su clase, CoralSCOP distingue coral de no-coral, delimita colonias individuales y clasifica especies de coral.

El modelo aborda un problema concreto de la biología marina: la anotación manual de transectos de arrecife es lenta y costosa, y los modelos genéricos de segmentación fallan en escenas submarinas por la turbidez, la pérdida de color y la variabilidad de iluminación. CoralSCOP incorpora entrenamiento con negativos para reducir falsos positivos en imágenes submarinas a gran escala y admite prompts de punto, caja o texto.

Es relevante porque se presenta como el primer modelo fundacional específico para segmentación de arrecifes, con licencia Apache 2.0 y un checkpoint de 0,4 GB (ViT-B), lo que lo hace desplegable en hardware moderado. La información pública disponible es escasa en cuanto a métricas y detalles de entrenamiento; esta ficha lo refleja explícitamente donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-B (backbone de SAM) con rama semantica paralela |
| Parametros totales | no disponible (checkpoint ViT-B, ~91 M en el backbone SAM estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision); prompts de texto sin idiomas declarados |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint `vit_b_coralscop.pth`) |

## Arquitectura y entrenamiento

CoralSCOP parte de SAM (Segment Anything Model) con backbone ViT-B y le añade una rama semántica paralela que aporta conciencia de clase a la segmentación. Según la model card, esta rama mejora la capacidad de diferenciar coral de no-coral, separar fronteras entre colonias individuales y distinguir especies de coral. El modelo es promptable: acepta puntos, cajas o prompts de texto para refinar o especificar las clases objetivo.

El entrenamiento se realizó sobre el dataset CoralNet e incorpora una estrategia de entrenamiento con negativos orientada a reducir falsos positivos en imágenes submarinas a gran escala. No se especifican en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste fino con RLHF/DPO (no aplicable en un modelo de segmentación). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de imágenes submarinas de arrecifes de coral.
- Discriminación semántica coral vs. no-coral, superando el comportamiento agnóstico de SAM.
- Delimitación de colonias individuales de coral.
- Clasificación de especies de coral (según la model card).
- Segmentación promptable con puntos, cajas o texto.
- Reducción de falsos positivos gracias al entrenamiento con negativos.
- Integración prevista en la aplicación MariMap para análisis de arrecifes.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Monitorización de salud de arrecifes: procesar transectos fotográficos submarinos y obtener máscaras de cobertura de coral para calcular índices de cobertura viva frente a algas o sustrato desnudo, tarea para la que el modelo está entrenado específicamente.
- Cartografía de especies: usar prompts de texto o cajas para aislar especies concretas y generar mapas de distribución espacial dentro de una imagen o mosaico de arrecife.
- Seguimiento temporal de restauración: comparar segmentaciones de la misma zona antes y después de intervenciones de restauración, aprovechando la separación de colonias individuales para medir crecimiento.
- Aceleración de la anotación científica: pre-segmentar imágenes de CoralNet para que biólogos marinos revisen y corrijan, reduciendo el esfuerzo manual de etiquetado.
- Análisis a bordo de vehículos submarinos: el checkpoint ViT-B de 0,4 GB permite desplegar el modelo en hardware embarcado moderado para preprocesar imágenes durante misiones ROV/AUV.
- Integración en aplicaciones de conservación: la aplicación MariMap lo utiliza para ofrecer análisis de arrecifes a biólogos y conservacionistas sin infraestructura propia de ML.
- Investigación en visión subacuática: servir como baseline fundacional para experimentos de segmentación semántica en dominios marinos con condiciones de imagen adversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; un backbone ViT-B de SAM suele requerir del orden de 2-4 GB en FP32, pero es una estimación genérica no confirmada para este checkpoint.
- GPU recomendadas: no disponible; por tamaño del checkpoint, GPUs de gama media o alta con al menos 8 GB de VRAM son un punto de partida razonable.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más (RTX 3060/4060 y superiores), aunque no está confirmado en la documentación.
- Opciones de despliegue: el checkpoint se distribuye en formato `.pth`, por lo que requiere cargarlo con PyTorch y el código del repositorio de CoralSCOP; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoralSCOP | ViT-B (~91 M en backbone) | imagen (resolucion no disponible) | Segmentacion semantica de corales | Apache 2.0 | Hugging Face + GitHub |
| SAM (Meta) | ViT-B/L/H | imagen | Segmentacion generica agnostica | Apache 2.0 | GitHub, pesos publicos |
| SAM 2 (Meta) | ViT variants | imagen y video | Segmentacion promptable generica | Apache 2.0 (segun version) | GitHub, pesos publicos |
| Modelos de segmentacion marina especificos | no disponible | no disponible | Arrecifes | no disponible | no disponible |

La comparación cuantitativa de rendimiento frente a SAM u otras alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La información pública es muy limitada: no hay métricas, detalles de dataset ni evaluación independiente, lo que dificulta validar las afirmaciones de la model card.
- Riesgo de alucinación de máscaras: como todo modelo de segmentación, puede generar segmentaciones plausibles pero incorrectas en escenas con baja visibilidad, turbidez o iluminación atípica.
- Sesgo de dominio: entrenado sobre CoralNet, su rendimiento puede degradarse en arrecifes, especies o regiones geográficas poco representadas en ese dataset.
- No se declaran sesgos específicos ni evaluaciones de robustez; se recomienda validación local antes de uso científico.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento (CoralNet) que puedan afectar a la redistribución.
- El formato `.pth` requiere código propio para la inferencia; no hay pesos en safetensors ni GGUF, lo que complica el despliegue en entornos no PyTorch.
- No es un modelo de lenguaje: no admite conversación, tool calling ni tareas de texto; los prompts de texto dependen de la implementación del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/marimap/CoralSCOP
- GitHub: https://github.com/zhengziqiang/CoralSCOP
- Pagina del proyecto: https://coralscop.hkustvgd.com/
- Paper: https://coralscop.hkustvgd.com/CoralSCOP_files/CoralSCOP__Segment_any_COral_Image_on_this_Planet.pdf
- Aplicacion MariMap: https://marimap.reef.support
- Segment Anything (SAM): https://github.com/facebookresearch/segment-anything
- Dataset CoralNet: https://coralnet.ucsd.edu/
