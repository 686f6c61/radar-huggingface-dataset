# fernan898/ip102_checkpoints

## Resumen

Repositorio de checkpoints y resultados de un proyecto de clasificación jerárquica de plagas agrícolas sobre el dataset IP102, compuesto por 102 clases agrupadas en 8 cultivos (arroz, maíz, trigo, remolacha, alfalfa, vid, cítricos y mango). Lo desarrolla Fernando López Hernández (usuario `fernan898`) y compara un clasificador plano basado en ConvNeXt contra una cascada jerárquica con router implícito y especialistas por cultivo.

El modelo principal, `PLANO_FINAL`, es un ensamble de dos ConvNeXt-Base (`fb_in22k_ft_in1k`) a 384 px con 175,3 M de parámetros. El repositorio también incluye un clasificador de cultivo `H_super_reg` (ConvNeXt-Tiny, 27,9 M), ocho especialistas ConvNeXt-Base de 87,6 M cada uno y un HeadMoE de 112 750 parámetros. El objetivo declarado es medir si una cascada jerárquica supera a un clasificador plano, y la conclusión es que no: el plano empata o supera ligeramente a la cascada.

Es relevante por su rigor metodológico: documenta fuga de datos (6 967 imágenes de test con casi-copia en train, un 30,8 %), reporta métricas sobre un test sin fuga de 15 652 imágenes, incluye intervalos de confianza por bootstrap y analiza calibración (ECE = 0,078). El repositorio ocupa 273,6 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN moderna basada en transformer) con ensamble y cascada jerárquica |
| Parametros totales | 175,3 M (PLANO_FINAL); 27,9 M (H_super_reg); 87,6 M por especialista; 112 750 (HeadMoE); 700,6 M la cascada completa |
| Parametros activos | no disponible (no es un MoE en el sentido de activación dispersa; el HeadMoE es un router con 8 heads lineales sobre embeddings de 1024-d) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224/384/448 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de timm (formato no especificado en la información disponible) |

## Arquitectura y entrenamiento

El proyecto parte de ConvNeXt preentrenado en ImageNet-12k/22k y lo ajusta fino sobre IP102. El clasificador plano es un ensamble de dos ConvNeXt-Base a 384 px; el clasificador de cultivo `H_super_reg` es un ConvNeXt-Tiny a 224 px; los ocho especialistas son ConvNeXt-Base entrenados sobre embeddings precomputados del backbone con destilación del modelo plano (`kd_lambda=0.3`). El HeadMoE combina un router y ocho heads lineales sobre embeddings de 1024 dimensiones.

Los hiperparámetros comunes son AdamW con weight decay 0,05, EMA 0,999, mixup/cutmix, label smoothing, pérdida ponderada por clase para compensar el desbalance, parada temprana con paciencia 6 y semilla 42. El entrenamiento usa AMP y `torch.compile` sobre una NVIDIA RTX PRO 6000 Blackwell, con un tiempo estimado de 0,3 h en total. El dataset consta de 45 095 imágenes de train (45 090 tras limpieza), 7 508 de validación, 22 619 de test y 15 652 de test sin fuga; los modelos finales se entrenan con un train auditado de 32 600 imágenes.

## Capacidades

- Clasificación de imágenes de plagas agrícolas en 102 especies.
- Clasificación jerárquica en dos niveles: cultivo (8 clases) y especie dentro del cultivo.
- Clasificación plana directa sobre las 102 clases (modelo `PLANO_FINAL`).
- Enrutamiento implícito por suma de probabilidades del plano agrupadas por cultivo.
- Especialistas por cultivo con destilación de conocimiento desde el modelo plano.
- Inferencia con TTA (test-time augmentation).
- Estimación de confianza utilizable para filtrar predicciones erróneas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización de cultivos con trampas de insectos: el modelo clasifica la especie capturada en imagen y permite activar alertas por plaga; el ensamble plano a 384 px ofrece 0,764 de accuracy y 0,684 de F1 macro sobre el test completo.
- Sistemas de diagnóstico en aplicación móvil para agricultores: `H_super_reg` (27,9 M de parámetros, 224 px) es lo bastante ligero para inferencia en dispositivo y clasifica el cultivo con 0,968 de precisión en validación.
- Filtrado de falsos positivos en pipelines de visión: la calibración documentada (ECE = 0,078; los errores llegan con confianza media 0,587 frente a 0,757 en aciertos) permite descartar predicciones de baja confianza antes de escalar a revisión humana.
- Investigación en clasificación con desbalance de clases: el repositorio documenta F1 macro sobre clases pequeñas (0,614 en el plano con TTA) y la correlación entre tamaño de clase y F1 (Spearman ρ = +0,34), útil como referencia metodológica.
- Auditoría de fuga de datos en datasets de visión: el análisis de casi-copias (umbral de similitud 0,97) y la separación de un test sin fuga de 15 652 imágenes sirven como plantilla para evaluar otros datasets.
- Clasificación con cultivo conocido: cuando el cultivo se determina por otros medios, los especialistas alcanzan 0,843 de accuracy y 0,758 de F1, frente a 0,839 y 0,748 del plano restringido, lo que resulta adecuado para escenarios con contexto agronómico previo.
- Despliegue en producción con requisitos de latencia: el plano con TTA procesa 6,6 ms por imagen (149 s para 22 619 imágenes), adecuado para lotes grandes en GPU.

## Benchmarks y rendimiento

Resultados sobre el test completo (22 619 imágenes):

| Modelo | Accuracy | F1 macro | F1 clases pequeñas | F1 sin fuga |
|---|---|---|---|---|
| Plano (sin TTA) | 0,763 | 0,683 | 0,615 | no disponible |
| Plano (con TTA) | 0,764 | 0,684 | 0,614 | 0,663 |
| Cascada dura (router implícito) | 0,763 | 0,680 | 0,605 | 0,657 |
| Cascada suave (router implícito) | 0,763 | 0,677 | 0,591 | no disponible |
| Plano + Suave combinada | 0,764 | 0,684 | 0,614 | 0,662 |

Comparación frente al plano con IC95 por bootstrap:

| Variante | ΔF1 | IC95 | Veredicto |
|---|---|---|---|
| Dura (router implícito) | −0,0039 | [−0,0071, −0,0006] | empeora |
| Suave (router implícito) | −0,0075 | [−0,0107, −0,0030] | empeora |
| Plano + Suave | −0,0001 | [−0,0007, +0,0007] | sin diferencia |

Validación F1 de los experimentos de ajuste:

| Experimento | Configuración | Val F1 |
|---|---|---|
| `H_super_reg` | Tiny, 224 px, lr 1e-4, drop-path 0,3, batch efectivo 256, 25 épocas | 0,699 |
| `B1_384` | Base, 384 px, lr 1e-4, drop-path 0,4, batch efectivo 64 | 0,684 |
| `B2_448` | Base, 448 px | 0,670 |
| `B3_384_var` | lr 2e-4, drop-path 0,5, label smoothing 0,2 | 0,678 |

Precisión del router de cultivo: 0,968 en validación y 0,858 en test. Con el cultivo conocido, los especialistas alcanzan 0,843 de accuracy y 0,758 de F1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo plano tiene 175,3 M de parámetros, lo que en FP32 supone aproximadamente 0,7 GB de pesos, más activaciones.
- GPU recomendadas: el entrenamiento e inferencia se realizaron en NVIDIA RTX PRO 6000 Blackwell; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (175,3 M) es viable en GPU consumer, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: timm (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: 6,6 ms por imagen con el ensamble plano y TTA (149 s para 22 619 imágenes); plano + router 225 s; plano + router + 1 especialista 300 s; cascada completa 831 s.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio repositorio compara internamente variantes del mismo proyecto (plano frente a cascada dura, cascada suave y ensamble), pero no con modelos externos de clasificación de plagas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plano (ensamble 2×ConvNeXt-Base) | 175,3 M | no disponible | Acc 0,764, F1 0,684 | no disponible | Hugging Face |
| Cascada dura | 700,6 M | no disponible | Acc 0,763, F1 0,680 | no disponible | Hugging Face |
| Cascada suave | 700,6 M | no disponible | Acc 0,763, F1 0,677 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cascada jerárquica no mejora al clasificador plano: empata o empeora ligeramente, con un coste de cómputo muy superior (700,6 M frente a 175,3 M de parámetros).
- El cuello de botella es el router: su precisión de cultivo cae de 0,968 en validación a 0,858 en test, y el 60,6 % de los errores del plano caen en otro cultivo.
- Fuga de datos en el dataset original: 6 967 imágenes de test (30,8 %) tienen casi-copia en train con umbral de similitud 0,97; las métricas sobre el test completo están infladas respecto al test sin fuga.
- Clases pequeñas con rendimiento bajo: F1 de 0,24 en *therioaphis maculata*, 0,34 en *large cutworm* y 0,35 en *green bug*, confundidas con especies casi idénticas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El repositorio ocupa 273,6 GB, lo que dificulta su descarga completa; los checkpoints están pensados para inferencia con timm.
- El dataset no se incluye en el repositorio y debe descargarse aparte desde Kaggle con `kagglehub`.
- No se documentan sesgos demográficos ni de otro tipo, pero el modelo está restringido a 102 especies de plagas de 8 cultivos y no generaliza fuera de ese dominio.
- Riesgo de alucinación no aplicable (clasificador), pero sí riesgo de clasificación errónea con confianza alta en clases visualmente similares.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fernan898/ip102_checkpoints
- Dataset IP102 en Kaggle: https://www.kaggle.com/datasets/rtlmhjbn/ip02-dataset
