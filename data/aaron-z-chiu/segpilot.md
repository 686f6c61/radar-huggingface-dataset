# aaron-z-chiu/SegPilot

## Resumen

SegPilot es una coleccion de checkpoints de un modelo de segmentacion semantica de imagenes desarrollado por aaron-z-chiu como proyecto de investigacion sobre aprendizaje semisupervisado sensible a la confianza. El modelo opera sobre el dataset Oxford-IIIT Pet y predice tres clases: primer plano, fondo y frontera/no clasificado. La arquitectura es una U-Net compacta con 1.964.131 parametros entrenables, base de 16 canales y profundidad 4, inicializada aleatoriamente y entrenada desde cero en PyTorch.

La coleccion publica 15 checkpoints formales de 60 epocas y una linea base historica supervisada de 20 epocas. Los experimentos comparan entrenamiento supervisado puro frente a estrategias semisupervisadas con profesor EMA (decay 0,99), pseudoetiquetado y ponderacion por confianza, con subconjuntos etiquetados del 5%, 10% y 20% (147, 294 y 588 imagenes). La relevancia es metodologica: el trabajo documenta de forma transparente que las ganancias del semisupervisado no son estables entre semillas, con una diferencia media de aproximadamente 0,156 puntos porcentuales de mIoU concentrada en una sola semilla.

El repositorio ocupa 0,4 GB, no es un checkpoint compatible con Transformers AutoModel y requiere el codigo del autor para cargarse. El mejor resultado publicado en el conjunto de test oficial es 0,687664 de mIoU en el regimen del 20% de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net compacta (codificador-decodificador convolucional), anchura base 16, profundidad 4, anchuras 16/32/64/128/256 |
| Parametros totales | 1.964.131 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada RGB de 256x256 |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision nativa de entrenamiento) |
| Idiomas soportados | No aplica (modelo de segmentacion de imagenes) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (.pt) con configuracion y estado de optimizacion; los ficheros SSL incluyen ademas el profesor EMA |
| Numero de clases | 3 (primer plano, fondo, frontera/no clasificado) |
| Dataset | Oxford-IIIT Pet (2.944 train, 736 val, 3.669 test) |
| Epocas de entrenamiento | 60 (formales); 20 (linea base historica) |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional compacta con bloques de convolucion 3x3, GroupNorm y ReLU, y decodificacion bilineal que combina caracteristicas de salto. La entrada son imagenes RGB redimensionadas a 256x256 y normalizadas con las transformaciones del proyecto. El objetivo supervisado combina entropia cruzada y 0,5 veces Dice macriz de tipo soft. Los modelos semisupervisados anaden un profesor EMA con decaimiento 0,99 sobre vistas fotometricas debiles y un estudiante sobre vistas fuertes alineadas espacialmente. El pseudoetiquetado tiene tres variantes: ingenuo (usa todas las predicciones), por umbral (confianza mayor o igual que 0,8) y por ponderacion de confianza (pondera los pixeles seleccionados por el cuadrado de la confianza). La perdida no etiquetada se normaliza sobre todos los pixeles, con una epoca de calentamiento solo con datos etiquetados y una rampa de cinco epocas. Existen ademas dos variantes de receta: `tau06`, que baja el umbral a 0,6, y `band2`, que duplica el peso de la entropia cruzada de la clase incierta en el objetivo supervisado.

Los datos son el conjunto trainval oficial de Oxford-IIIT Pet, particionado en 2944 imagenes de entrenamiento y 736 de validacion, con 3669 imagenes de test. La semilla de particion es 2026 y la de seleccion de etiquetas es 42, definiendo subconjuntos anidados del 5%, 10% y 20%. Las semillas de entrenamiento (42, 43 y 44) varian la inicializacion y el aumento de datos manteniendo fijos los subconjuntos. La epoca seleccionada se elige por mIoU de validacion y todas las selecciones formales se congelaron antes de la evaluacion final en test. Los valores reportados usan siempre el estudiante, nunca una eleccion posterior entre estudiante y profesor.

## Capacidades

- Segmentacion semantica densa de imagenes con tres clases (primer plano, fondo y frontera/no clasificado).
- Prediccion pixel a pixel sobre entradas RGB de 256x256.
- Aprendizaje semisupervisado con profesor EMA y pseudoetiquetado por confianza, integrado en los checkpoints SSL.
- No dispone de generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No dispone de capacidades de vision-lenguaje, tool calling ni agentes.
- No dispone de capacidades multilingues ni de audio.
- El modelo es de investigacion y no incluye modo de pensamiento ni funcionalidades conversacionales.

## Casos de uso

- Experimentacion academica en aprendizaje semisupervisado: los checkpoints permiten reproducir la comparativa entre supervisado, pseudoetiquetado ingenuo, por umbral y por confianza en un dataset publico pequeno y bien definido.
- Estudio de estabilidad entre semillas: la coleccion incluye seeds 42, 43 y 44 para el regimen del 10%, lo que permite analizar la varianza de la ganancia del semisupervisado frente al supervisado.
- Prototipado rapido de segmentacion de mascotas y animales: el modelo produce mascaras de tres clases sobre imagenes de Oxford-IIIT Pet y sirve como linea base para tareas de separacion fondo-objeto en ese dominio.
- Validacion de recetas de reescalado de pesos: las variantes `tau06` y `band2` permiten comprobar el efecto de bajar el umbral de confianza o duplicar el peso de la clase incierta sin reentrenar desde cero.
- Referencia para diseno de abliteraciones controladas: la comparativa entre confianza ponderada y supervisado con el mismo presupuesto de etiquetas sirve para auditar si la mejora proviene del objetivo etiquetado o del semisupervisado.
- Base para despliegue experimental en CPU o GPU de gama baja: con 1,96 millones de parametros y entradas de 256x256, el modelo es lo bastante ligero para inferencia en entornos con recursos muy limitados, siempre que el proyecto lo considere solo con fines de investigacion.

## Benchmarks y rendimiento

Los resultados publicados corresponden a mIoU en el conjunto de test oficial de Oxford-IIIT Pet. Se identifica cada experimento por su identidad de configuracion.

| Experimento | Epocas | Etiquetas | Semilla | Epoca seleccionada | mIoU en test oficial |
|---|---:|---:|---:|---:|---:|
| `supervised_10_seed42_60ep` | 60 | 10% | 42 | 56 | 0,612342 |
| `naive_10_seed42_60ep` | 60 | 10% | 42 | 59 | 0,585292 |
| `threshold_10_seed42_60ep` | 60 | 10% | 42 | 55 | 0,612573 |
| `confidence_10_seed42_60ep` | 60 | 10% | 42 | 58 | 0,610319 |
| `supervised_5_seed42_60ep` | 60 | 5% | 42 | 54 | 0,548460 |
| `threshold_5_seed42_60ep` | 60 | 5% | 42 | 58 | 0,536789 |
| `supervised_20_seed42_60ep` | 60 | 20% | 42 | 55 | 0,687664 |
| `threshold_20_seed42_60ep` | 60 | 20% | 42 | 56 | 0,687065 |
| `confidence_tau06_10_seed42_60ep` | 60 | 10% | 42 | 56 | 0,608623 |
| `confidence_band2_10_seed42_60ep` | 60 | 10% | 42 | 58 | 0,633535 |
| `supervised_band2_10_seed42_60ep` | 60 | 10% | 42 | 58 | 0,630983 |
| `supervised_10_seed43_60ep` | 60 | 10% | 43 | 53 | 0,613685 |
| `confidence_10_seed43_60ep` | 60 | 10% | 43 | 58 | 0,622608 |
| `supervised_10_seed44_60ep` | 60 | 10% | 44 | 52 | 0,624998 |
| `confidence_10_seed44_60ep` | 60 | 10% | 44 | 59 | 0,622783 |
| `supervised_10_seed42` | 20 (historico) | 10% | 42 | 20 | 0,501720 |

Comparativa principal con el 10% de etiquetas, agregada sobre las semillas 42, 43 y 44:

| Configuracion | Semillas | mIoU media +- desviacion tipica muestral |
|---|---:|---:|
| Supervisado | 42, 43, 44 | 0,617008 +- 0,006952 |
| Ponderacion por confianza | 42, 43, 44 | 0,618570 +- 0,007146 |

Las diferencias pareadas confianza menos supervisado son -0,002024, +0,008923 y -0,002215 segun la semilla. La ganancia media es de aproximadamente 0,156 puntos porcentuales y se concentra en la semilla 43; el autor indica que no se establece superioridad ni equivalencia estables. El IoU de la clase incierta es menor con ponderacion por confianza en los tres pares de test. El umbral fijo no muestra beneficio consistente en test: el supervisado obtiene 0,548460/0,612342/0,687664 frente a 0,536789/0,612573/0,687065 del umbral en 5%/10%/20% de etiquetas respectivamente. La reponderacion de entropia cruzada de la clase incierta alcanza 0,633535 con semisupervisado, mientras el control supervisado emparejado ya llega a 0,630983, con una sola semilla.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; por el tamano del modelo (1.964.131 parametros) y la entrada de 256x256, la huella es muy reducida y cabe en cualquier GPU consumer, en CPU y en portatiles.
- GPU recomendadas: no hay requisitos publicados; cualquier GPU con al menos 1 GB de VRAM o una CPU moderna es suficiente para inferencia.
- GPU consumer: cabe en todas las GPU consumer actuales, incluidas integradas, dado el tamano de 0,4 GB de repositorio que incluye configuracion y estado de optimizacion.
- Despliegue: no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. El autor indica que es necesaria la biblioteca de PyTorch y el codigo del repositorio de GitHub; el evaluador cargado por el autor obtiene `model` como estudiante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de resultados publicados del propio modelo contra alternativas de la misma categoria en la informacion suministrada. La tabla siguiente recoge solo los datos disponibles del modelo y marca como no disponibles los huecos.

| Modelo | Parametros | Contexto / entrada | mIoU en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegPilot (este modelo) | 1.964.131 | Entrada RGB 256x256 | 0,687664 (mejor, 20% etiquetas) | No disponible | Hugging Face + GitHub del autor |
| Alternativas de segmentacion semantica comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor no incluye comparativas frente a otros modelos; toda la informacion publicada es interna al proyecto (ablation entre supervisado y variantes SSL con la misma arquitectura y dataset).

## Limitaciones y advertencias

- Resultados condicionados a una arquitectura compacta concreta, un unico benchmark (Oxford-IIIT Pet), una unica particion de subconjuntos de etiquetas y una replicacion limitada de semillas de entrenamiento. El autor subraya que son comparativas de investigacion y no despliegue validado.
- El semisupervisado con ponderacion por confianza no muestra superioridad estable: la ganancia media es de 0,156 puntos porcentuales y se concentra en una semilla, con diferencias pareadas negativas en dos de las tres.
- El IoU de la clase incierta se degrada con ponderacion por confianza en los tres pares de test.
- La comparativa con presupuestos de etiquetas iguales no iguala coste computacional: el semisupervisado anade inferencia del profesor y computo de vistas fuertes. Ademas, con epocas fijas, el presupuesto de etiquetas cambia la exposicion de optimizacion.
- La licencia no esta disponible publicamente, lo que impide comprobar condiciones de uso comercial sin consultar al autor.
- El modelo no es compatible con Transformers AutoModel; requiere el codigo del repositorio de GitHub para cargarse.
- La linea base historica de 20 epocas uso un horizonte coseno distinto y ya tuvo acceso previo a test como historial de desarrollo, por lo que no es una continuacion equivalente de la referencia de 60 epocas.
- El dataset es especifico de mascotas (Oxford-IIIT Pet); no se documenta su comportamiento en otros dominios.
- No se documentan sesgos ni comportamientos fuera del dominio del dataset, y el riesgo de alucinacion, entendido como errores de clasificacion pixel a pixel, no se cuantifica mas alla del mIoU reportado.
- Las ablaciones `tau06` y `band2` tienen una sola semilla, lo que reduce la solidez de las conclusiones.

## Enlaces

- Hugging Face: https://huggingface.co/aaron-z-chiu/SegPilot
- Repositorio GitHub: https://github.com/aaron-z-chiu/SegPilot
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
