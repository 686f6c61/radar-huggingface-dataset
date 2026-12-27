# ChangluGuo/GeneFlowV2

## Resumen

GeneFlowV2 es un modelo generativo de tipo flow matching para imagenes histologicas, desarrollado por Changlu Guo y colaboradores (Anders Nymark Christensen, Anders Dahl, Lequan Yu y Morten Rieger Hannemose) para el articulo aceptado en ICLR 2027 "GeneFlowV2: RNA-Controllable Histology Generation and Counterfactual Editing". Resuelve un problema concreto de patologia computacional: generar y editar imagenes de tejido H&E condicionadas por perfiles de expresion genica (RNA) procedentes de transcriptomica espacial, es decir, controlar la morfologia histologica mediante la transcripcion.

El modelo se distribuye como cuatro checkpoints independientes entrenados sobre datasets distintos (C1, C2 y P1 sobre datos Xenium de 10x Genomics, y HEST1K sobre HEST-1k), con paneles de 282, 382, 5.006 y 377 genes respectivamente. La arquitectura combina flow matching con atencion cruzada enrutada por expresion (K = 128 genes enrutados) y un objetivo de ranking RNA emparejado frente a aleatorizado. El repositorio ocupa 6,0 GB e incluye pesos EMA, configuraciones de entrenamiento completas y evaluadores H&E-a-RNA auxiliares.

Su relevancia radica en la edicion contrafactual: permite interrogar como cambiaria la imagen de un tejido al modificar su firma transcriptomica, una capacidad con aplicaciones directas en investigacion de biomarcadores y validacion de hipotesis en patologia. La licencia del codigo y de los checkpoints C1, C2 y P1 es MIT, mientras que el checkpoint HEST1K hereda las restricciones de HEST-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con atencion cruzada enrutada por expresion (K = 128 genes enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en bfloat16 AMP durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y checkpoints C1, C2, P1); HEST1K sujeto a CC BY-NC-SA 4.0 de HEST-1k; evaluadores sujetos a CC BY-NC-ND 4.0 de UNI2-h |
| Formato de pesos | `.pt` (PyTorch), con pesos EMA en `ema_model_state_dict` |

Especificaciones adicionales de los checkpoints:

| Carpeta | Checkpoint | Epoca almacenada (base 0) | Genes | Split (train / val / guard) |
|---|---|---|---|---|
| `C1/` | `best_checkpoint.pt` | 25 | 282 | 80.197 / 20.049 / 351 |
| `C2/` | `best_checkpoint.pt` | 50 | 382 | 50.427 / 12.607 / 55 |
| `P1/` | `best_checkpoint.pt` | 15 | 5.006 | 68.833 / 18.548 / 3.718 |
| `HEST1K/` | `checkpoint_epoch_12.pt` | 11 | 377 | 828.287 / 207.072 / 13.614 |

## Arquitectura y entrenamiento

GeneFlowV2 emplea un modelo generativo basado en flow matching con una innovacion central: atencion cruzada enrutada por expresion. En lugar de condicionar la generacion con el vector completo de expresion genica, el modelo enruta K = 128 genes hacia la atencion cruzada, lo que reduce el coste computacional del condicionamiento sobre paneles de miles de genes (el checkpoint P1 maneja 5.006 genes). El objetivo de entrenamiento suma el flow loss con un termino de ranking emparejado frente a aleatorizado con peso 0,5 (matched-versus-shuffled RNA ranking), y la seleccion de checkpoint se realiza por flow loss + 5 x ranking loss.

Los cuatro runs comparten arquitectura y objetivo, con AdamW a 3e-5, EMA 0,999, AMP en bfloat16 y semilla 42. Varían en tamanos de batch y epocas maximas: C1 (batch 8, 50 epocas, paciencia 15), C2 (batch 8, 80 epocas, paciencia 5), P1 (batch 4, 50 epocas, paciencia 5) y HEST-1K (batch 8, 50 epocas, paciencia 5). El checkpoint HEST1K se evalua zero-shot sobre la diapositiva TENX125 (amigdala, paciente no visto), nunca usada en entrenamiento ni en seleccion, con un panel fijo de 8.192 celulas definido en `HEST1K/tenx125_zeroshot_panel_manifest.json`. El modelo se construye a partir de `model_config` con el codigo del repositorio de GitHub; el campo `method` conserva el nombre de desarrollo `GeneFlowV4`, que el codigo interpreta como GeneFlowV2.

## Capacidades

- Generacion de imagenes histologicas H&E condicionadas por perfiles de expresion genica (RNA-controllable generation).
- Edicion contrafactual: modificar la firma transcriptomica de un tejido y generar la imagen resultante para interrogar hipotesis biologicas.
- Generacion image-to-image con identidad espacial de panicel de celulas.
- Condicionamiento sobre paneles de expresion de hasta 5.006 genes (checkpoint P1).
- Generalizacion zero-shot a pacientes no vistos en entrenamiento (verificado en TENX125 con el checkpoint HEST1K).
- Evaluacion auxiliar H&E-a-RNA: los evaluadores incluidos predicen expresion genica estandarizada a partir de parches RGB de 256x256, con dos variantes (evaluador finetuneado sobre las dos ultimas capas de UNI2-h y readout ridge sobre caracteristicas congeladas).
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni vision general: es un modelo de imagen especializado en dominio histologico.

## Casos de uso

- Investigacion de biomarcadores en patologia computacional: dada una firma de expresion diferencial, el modelo genera el tejido H&E correspondiente para visualizar que cambios morfologicos se asocian a esa transcripcion, gracias a la atencion enrutada sobre genes concretos.
- Edicion contrafactual de tejido: partiendo de una imagen real y su perfil RNA, se sustituye el perfil por uno de un estado alternativo (por ejemplo, un gen silenciado) y se regenera la imagen para comprobar la coherencia morfologica, util en validacion de mecanismos.
- Aumento de datos para entrenar clasificadores histologicos: generar parches sinteticos con control explicito sobre la firma RNA permite ampliar datasets historicos escasos y balancear clases fenotipicas poco frecuentes.
- Validacion zero-shot inter-dataset: el checkpoint HEST1K evaluado sobre TENX125 permite estimar la transferencia a pacientes y tejidos no vistos, como paso previo a validar un modelo en cohortes externas.
- Analisis de sensibilidad gen a gen: con el panel de 5.006 genes del checkpoint P1 se pueden barrer perturbaciones de genes individuales y observar el efecto en la imagen generada, útil para priorizar candidatos.
- Auditoría de evaluadores H&E-a-RNA: el readout ridge y el evaluador finetuneado incluidos permiten medir consistencia RNA de imagenes generadas o reales, y comparar ambos enfoques (lineal frente a finetuneado) en nuevas cohortes.
- Prototipado de pipelines de imagen histologica antes de validar con muestras reales: generar parches sinteticos reproducibles (semilla 42 en entrenamiento) para depurar software de analisis de imagen sin consumir biobancos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (metricas de consistencia RNA con evaluadores H&E-a-RNA específicos de cada dataset, basados en UNI2-h, y evaluacion zero-shot sobre TENX125) y remite al paper de OpenReview para las cifras, pero no incluye tablas de resultados en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 6,0 GB e incluye cuatro checkpoints y evaluadores por lo que el peso de un checkpoint individual es menor; el entrenamiento uso bfloat16 AMP.
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no confirmada; dado el uso de bfloat16 AMP y la naturaleza de flow matching sobre imagenes, se requiere al menos una GPU con soporte razonable de memoria, pero el modelo no documenta pruebas en consumer GPU.
- Opciones de despliegue: PyTorch con los scripts de inferencia del repositorio de GitHub (`https://github.com/clguo/GeneFlowV2`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible. Como referencias del ecosistema, los evaluadores dependen de UNI2-h (MahmoodLab/UNI2-h) y los datos HEST-1k (MahmoodLab/hest), pero no se ofrecen cifras comparativas de otros generadores histologicos condicionados por RNA.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeneFlowV2 (C1/C2/P1) | no disponible | no disponible | no disponible | MIT | Hugging Face `ChangluGuo/GeneFlowV2` |
| GeneFlowV2 HEST1K | no disponible | no disponible | no disponible | CC BY-NC-SA 4.0 (heredada de HEST-1k) | Hugging Face `ChangluGuo/GeneFlowV2` |
| Alternativas directas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Los checkpoints estan ligados a las distribuciones de sus datasets (Xenium Melanoma C1/C2/P1 y HEST-1k), por lo que su comportamiento fuera de esos dominios no esta garantizado.
- Riesgo de alucinacion: al ser un modelo generativo de imagenes, puede producir morfologias plausibles pero no reales; toda salida debe tratarse como hipotesis y validarse con datos reales.
- Limitaciones de contexto e idioma: el modelo no procesa texto, por lo que no aplica la nocion de contexto linguistico; el condicionamiento esta limitado a los paneles de genes de cada checkpoint (282, 382, 377 o 5.006 genes) y al orden fijado en `gene_names.json`.
- Restricciones de licencia: el codigo y los checkpoints C1, C2 y P1 son MIT; el checkpoint HEST1K esta sujeto a las condiciones de HEST-1k (CC BY-NC-SA 4.0, no comercial); los evaluadores contienen pesos derivados de UNI2-h y solo pueden usarse junto a UNI2-h bajo su licencia CC BY-NC-ND 4.0 (uso no comercial, sin obras derivadas), y UNI2-h no puede redistribuirse.
- Caveats de produccion: el modelo no incluye los pesos de UNI2-h; para reconstruir el evaluador finetuneado hay que solicitar acceso a `MahmoodLab/UNI2-h` y autenticarse con `hf auth login`. El campo `method` almacena `GeneFlowV4`, que el codigo interpreta como GeneFlowV2; ignorar este detalle puede romper la carga. La generacion debe usar los pesos EMA (`ema_model_state_dict`), no los pesos regulares.
- Ausencia de metricas publicadas en el repositorio y de 0 descargas y 0 likes: se trata de un release muy reciente (creado el 18 de diciembre de 2026, actualizado el 24 de diciembre de 2026) orientado a reproducir el paper de ICLR 2027.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangluGuo/GeneFlowV2
- Paper (OpenReview): https://openreview.net/forum?id=UjbhM3TSyJ
- Codigo: https://github.com/clguo/GeneFlowV2
- Pagina del proyecto: https://clguo.github.io/GeneFlowV2/
- Dataset GeneFlowV2-Xenium-Melanoma: https://huggingface.co/datasets/ChangluGuo/GeneFlowV2-Xenium-Melanoma
- Dataset GeneFlowV2-HEST1K: https://huggingface.co/datasets/ChangluGuo/GeneFlowV2-HEST1K
- UNI2-h (evaluadores): https://huggingface.co/MahmoodLab/UNI2-h
- HEST-1k: https://huggingface.co/datasets/MahmoodLab/hest
