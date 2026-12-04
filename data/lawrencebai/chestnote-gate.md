# LawrenceBai/chestnote-gate

## Resumen

ChestNote Gate es la primera etapa de una tuberia de dos capas para generacion de informes de radiografia de torax con fundamento visual (grounded report). No es una red neuronal en el sentido habitual: es una sonda lineal (`sklearn.linear_model.LogisticRegression`) de 769 parametros ajustada sobre caracteristicas congeladas de `microsoft/rad-dino`, un codificador visual especializado en radiologia. Su unica funcion es decidir si una imagen requiere la etapa de generacion, mucho mas costosa en computo, o si puede cortocircuitarse como normal.

El modelo lo publica el usuario LawrenceBai como artefacto de investigacion. La relevancia practica esta en el enrutamiento: en lugar de ejecutar un VLM de ~9 GB de VRAM por cada imagen, una sonda trivial en CPU filtra los estudios normales y reserva el modelo generativo para los casos que lo necesitan. En 500 imagenes retenidas, el 92,4% de las normales se cortocircuitaron correctamente, con una puntuacion estructural del conjunto de dos capas del 78,0%.

Es importante subrayar que no es un dispositivo medico ni esta destinado a diagnostico, triaje ni decision clinica. Se distribuye bajo la Microsoft Research Licensing Agreement (solo investigacion) y depende de `google/medgemma-4b-it` en su etapa generativa, que no se redistribuye aqui. El repositorio solo aloja la compuerta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresion logistica) sobre caracteristicas congeladas de `microsoft/rad-dino` |
| Parametros totales | 769 (vector de 768 dimensiones + sesgo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de caracteristicas de 768 dimensiones) |
| Tipos de cuantizacion | no aplica (pesos en punto flotante de 32 bits, fichero de 5.181 bytes) |
| Idiomas soportados | en, zh |
| Licencia | Microsoft Research Licensing Agreement (solo investigacion); el codigo del repositorio es MIT |
| Formato de pesos | `gate_model.pt` (bundle de tensores serializado con pickle de PyTorch) |
| Modelo base | `microsoft/rad-dino` |
| Pooling | media enmascarada sobre tokens de parche (el pooling por CLS rompe el sistema) |
| Entrenamiento | VinDr-CXR, 12.000 imagenes, etiquetas oficiales, split estratificado 80/20 (semilla 42) |
| Hiperparametros | `LogisticRegression(C=1.0, max_iter=2000, class_weight={0: 1.0, 1: 6.0})` |
| Umbral desplegado | 0,0557 |
| AUROC de validacion | 0,9826 |
| SHA256 | `67de48f6…` (valor completo en `SHA256SUMS.txt`) |

## Arquitectura y entrenamiento

La "arquitectura" es un clasificador lineal binario. Las imagenes se procesan con el codificador `microsoft/rad-dino` congelado; de la salida se toma la media enmascarada sobre los tokens de parche, produciendo un vector de 768 dimensiones que alimenta la regresion logistica. El autor documenta que el pooling por token CLS degrada el sistema, de ahi la eleccion de la media. El ajuste se realizo sobre 12.000 imagenes de VinDr-CXR con etiquetas oficiales y un split estratificado 80/20 con semilla 42, con un peso de clase de 6,0 para la clase anormal que prioriza la sensibilidad.

No hay RLHF, DPO ni ajuste fino del backbone: el codificador permanece congelado y solo se optimiza un hiperplano. El autor documenta ademas una deriva de documentacion: versiones tempranas citaban umbral 0,0425, `pos_weight` 4,0 y optimizador AdamW, valores que no corresponden al artefacto desplegado; la model card establece como referencia el fichero de calibracion (0,0557 / 6,0 / sklearn). El checkpoint se guarda como bundle pickled, por lo que requiere `weights_only=False` al cargarse y solo debe proceder de una fuente de confianza.

## Capacidades

- Clasificacion binaria normal/anormal de radiografias de torax a partir de caracteristicas de rad-dino.
- Enrutamiento condicional: decide si una imagen pasa a la etapa de generacion de informe y cajas delimitadoras o se cortocircuita.
- Inferencia en CPU: `pipeline.py` acepta `device="cpu"` y `train_gate.py` opera sobre caracteristicas en cache.
- Entrenamiento reproducible en CPU sin GPU, al trabajar sobre caracteristicas preextraidas.
- Soporte de tool calling, agentes, vision nativa, audio o modo de razonamiento: no disponible (fuera del alcance del artefacto).
- Capacidades multilingues limitadas a la documentacion en en y zh; el modelo en si no genera texto.

## Casos de uso

- Filtrado previo en una tuberia de informes de torax: la compuerta descarta estudios normales antes de invocar el VLM generativo, reduciendo el coste por imagen de ~10 s y ~9 GB de VRAM a una pasada de sonda lineal en CPU.
- Prototipado de sistemas de enrutamiento clinico en investigacion: permite medir el ahorro computacional de una arquitectura de dos capas antes de invertir en la etapa generativa.
- Reproduccion de experimentos de ablacion: el repositorio incluye tablas de ablacion y 132 tests en CI con Python 3.12, util para validar variantes de pooling, umbral y peso de clase.
- Evaluacion comparativa de codificadores visuales radiologicos: al ser una sonda sobre caracteristicas congeladas, sirve para medir la calidad de las representaciones de rad-dino frente a otros backbones con el mismo protocolo lineal.
- Docencia y formacion en ML aplicado a imagen medica: el artefacto completo (5 KB) y su codigo permiten estudiar el ciclo completo de ajuste, calibracion y analisis de umbral sin infraestructura pesada.
- Auditoria de calibracion y analisis de distribuciones de score: la model card documenta el comportamiento bimodal y saturado de `p_abnormal`, util para estudiar limites de disenos de enrutamiento con umbral unico.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 500 imagenes retenidas:

| Metrica | Valor | IC 95% Wilson |
|---|---|---|
| Puntuacion estructural solo compuerta | 76,2% | [70,55; 81,06] |
| Normales cortocircuitadas correctamente | 92,4% (231/250) | [88,4; 95,1] |
| Anormales con al menos una caja predicha (sistema completo) | 63,6% (159/250) | [57,5; 69,3] |
| Puntuacion estructural del sistema de dos capas | 78,0% | [74,2; 81,4] |
| Coste de la segunda capa | +1,8 pp estructural, ~10 s/imagen, ~9 GB VRAM | — |

Metricas de calibracion en el split propio del modelo: AUROC de validacion 0,9826; recall anormal 99,57%; recall normal 60,31%. El autor advierte explicitamente que estas cifras y las de las 500 imagenes (92,4%/73,2%) son mediciones distintas y no deben citarse juntas como rendimiento de despliegue. Tampoco son estrictamente out-of-sample, ya que sonda y umbral se ajustaron y calibraron sobre el mismo pool de 12.000 imagenes.

## Requisitos de hardware

- VRAM para la compuerta: practicamente nula; el checkpoint ocupa 5.181 bytes y la inferencia es una operacion vectorial de 768 dimensiones.
- VRAM para el codificador `microsoft/rad-dino`: no disponible en la informacion proporcionada.
- VRAM para la etapa generativa completa: ~9 GB, segun la model card.
- GPU recomendadas: no disponible; el autor indica que la compuerta y el backbone congelado son ejecutables en CPU.
- Cabe en GPU de consumo: la compuerta si; la tuberia completa con `google/medgemma-4b-it` requiere ~9 GB de VRAM, por lo que encaja en tarjetas de 12 GB o superiores.
- Opciones de despliegue: carga directa con `torch.load` y calculo de la sigmoide en NumPy; `pipeline.py` del repositorio acepta `device="cpu"`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card solo cuantifica la etapa generativa (~10 s/imagen); no se publican cifras de latencia para la compuerta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChestNote Gate | 769 | no aplica | Sonda lineal sobre rad-dino congelado | MSRLA (investigacion) | Hugging Face, repo de 0,0 GB |
| `microsoft/rad-dino` | no disponible | no disponible | Codificador visual radiologico | no disponible | Hugging Face |
| `google/medgemma-4b-it` | 4B (aproximado por el nombre) | no disponible | VLM medico generativo | acceso restringido por usuario | Hugging Face (gated) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de benchmarks.

## Limitaciones y advertencias

- No es un dispositivo medico: prohibido su uso para diagnostico, triaje o cualquier decision clinica.
- Licencia de solo investigacion (MSRLA); los pesos derivan de caracteristicas de rad-dino y no admiten uso comercial.
- Las metricas de enrutamiento no son estrictamente out-of-sample: sonda y umbral se ajustaron sobre el mismo pool de 12.000 imagenes.
- Techo estructural del 78,0%: de las 67 imagenes anormales mal enrutadas, 40 presentaban `p_abnormal` redondeado a 0,0 con cuatro decimales; la distribucion es bimodal y saturada, y bajar el umbral no las recupera sin degradar el lado normal.
- Las cifras de recall de calibracion (99,57%/60,31%) y las de las 500 imagenes (92,4%/73,2%) no son comparables entre si.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no aplica a la compuerta (clasificador binario); el riesgo recae en la etapa generativa, que no se distribuye aqui.
- Dependencia de un modelo de terceros con acceso restringido (`google/medgemma-4b-it`), lo que impide reproducir la tuberia completa desde este repositorio.
- El checkpoint es un bundle pickled: requiere `weights_only=False` y solo debe cargarse desde fuentes de confianza.
- Deriva de documentacion historica (umbral 0,0425, `pos_weight` 4,0, AdamW) que no corresponde al artefacto desplegado.
- El repositorio pesa 0,0 GB y no incluye imagenes, pesos del backbone ni identificadores de pacientes; VinDr-CXR debe obtenerse firmando el acuerdo de uso de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/chestnote-gate
- Modelo base: https://huggingface.co/microsoft/rad-dino
- Repositorio de codigo, tests y ADRs: https://github.com/NextBai/chestnote
- Modelo generativo de la etapa 2: `google/medgemma-4b-it` (acceso restringido por usuario)
