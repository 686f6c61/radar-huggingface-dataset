# LawrenceBai/cxrxvlm-gate

## Resumen

CXR Grounded Report · Stage-1 normal/abnormal gate es un artefacto de investigación publicado por LawrenceBai que implementa la primera etapa de una canalización de generación de informes radiológicos fundamentados sobre radiografías de tórax. No se trata de una red neuronal profunda, sino de un clasificador lineal (`sklearn.linear_model.LogisticRegression`) de 769 parámetros ajustado sobre características congeladas extraídas por el modelo de visión `microsoft/rad-dino`. Su única función es decidir si una imagen requiere la segunda etapa, mucho más costosa en cómputo, o si puede cortocircuitarse como normal.

El interés del artefacto es metodológico: documenta con inusual honestidad las métricas de enrutamiento, el techo estructural del diseño y la deriva de documentación entre versiones. Aporta un AUROC de validación de 0,9826 sobre VinDr-CXR y una puntuación estructural completa del 78,0 % en 500 imágenes reservadas, con la advertencia explícita de que esas cifras no son estrictamente fuera de muestra.

Es relevante ahora porque ejemplifica un patrón de diseño eficiente (gate barato + generador caro) para sistemas de IA médica, y porque publica únicamente la pieza redistribuible: la etapa de generación depende de `google/medgemma-4b-it`, con acceso restringido por usuario, y no puede alojarse en un Space gratuito de CPU. El resultado es un modelo de 5.181 bytes que se ejecuta íntegramente en CPU y sirve como referencia reproducible de la arquitectura de dos capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística lineal (linear probe) sobre características congeladas de `microsoft/rad-dino`; no es una red neuronal |
| Parametros totales | 769 (vector de 768 dimensiones + sesgo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre un vector de 768 dimensiones por imagen; no procesa secuencias de texto) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en precisión original (tensor bundle pickled de torch) |
| Idiomas soportados | en, zh (según la model card; el modelo en sí no procesa lenguaje, los idiomas se refieren a la documentación) |
| Licencia | Microsoft Research Licensing Agreement (solo investigación); el código del repositorio es MIT |
| Formato de pesos | `gate_model.pt` (torch zip, 8 miembros, 5.181 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una regresión logística de scikit-learn con `C=1.0`, `max_iter=2000` y `class_weight={0: 1.0, 1: 6.0}`. Las características de entrada son el resultado de aplicar un pooling de media enmascarada (masked mean) sobre los tokens de parche de `microsoft/rad-dino`, produciendo un vector de 768 dimensiones. La model card señala explícitamente que el pooling por CLS rompe el sistema, por lo que la media enmascarada es una decisión de diseño validada por ablación. El umbral de decisión desplegado es 0,0557.

El ajuste se realizó sobre VinDr-CXR con 12.000 imágenes y etiquetas oficiales, con una partición estratificada 80/20 y semilla 42. No hay entrenamiento de la red troncal: `rad-dino` permanece congelado y el probe se entrena sobre características cacheadas, lo que permite que `train_gate.py` se ejecute íntegramente en CPU. No se documenta uso de RLHF, DPO ni ajuste por preferencias, dado que el artefacto es un clasificador binario supervisado.

La innovación técnica destacable no está en el modelo sino en el patrón de sistema: una etapa 1 de coste despreciable que filtra imágenes normales antes de invocar una etapa 2 de generación con un VLM de aproximadamente 9 GB de VRAM y unos 10 segundos por imagen. La model card documenta además una deriva de documentación entre versiones (umbral 0,0425, `pos_weight` 4.0 y optimizador AdamW en documentación temprana) que se corrige tomando como referencia el archivo de calibración final (0,0557 / 6,0 / scikit-learn).

## Capacidades

- Clasificación binaria de radiografías de tórax en normal frente a anormal, expresada como probabilidad `p_abnormal` tras una sigmoide sobre la combinación lineal de características.
- Enrutamiento condicional: decide entre cortocircuito normal y paso a la etapa de generación de informe con cajas delimitadoras.
- Extracción de características de imagen mediante el backbone congelado `microsoft/rad-dino` (768 dimensiones por imagen).
- Ejecución íntegra en CPU, tanto del entrenamiento del probe sobre características cacheadas como de la inferencia del gate.
- Integración en canalizaciones de dos capas documentadas en el repositorio asociado, con 132 pruebas pasando y CI sobre Python 3.12.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo de pensamiento. No genera texto.

## Casos de uso

- Filtrado previo en canalizaciones de informe radiológico: el gate clasifica cada radiografía y evita invocar la etapa de generación (unos 10 segundos y 9 GB de VRAM por imagen) cuando la probabilidad de anormalidad queda por debajo de 0,0557, lo que en la medición sobre 500 imágenes cortocircuitó correctamente el 92,4 % de las normales.
- Reproducción de investigación en entornos sin GPU: al ejecutarse sobre características cacheadas y aceptar `device="cpu"`, permite replicar el ajuste y la calibración del probe en un portátil o en un Space gratuito de CPU.
- Estudio de ablaciones de pooling: sirve como referencia publicada de que el pooling por media enmascarada supera al pooling por CLS en este dominio y backbone concretos, útil para quien diseñe probes similares sobre `rad-dino`.
- Docencia y auditoría de sistemas médicos de dos capas: el artefacto documenta métricas de calibración, métricas de enrutamiento y techo estructural por separado, lo que lo convierte en un caso de estudio sobre cómo reportar rendimiento sin inflar cifras.
- Línea base para comparación de clasificadores binarios en VinDr-CXR: con AUROC de validación 0,9826 y umbral publicado, cualquier propuesta alternativa puede contrastarse contra estas cifras en la misma partición estratificada con semilla 42.
- Análisis de saturación de scores: la distribución bimodal documentada (40 de 67 falsos negativos con `p_abnormal` que redondea a 0,0 a cuatro decimales) permite estudiar estrategias de calibración y detección de casos irrecuperables por umbral.

## Benchmarks y rendimiento

| Metrica | Valor | Intervalo de confianza 95 % (Wilson) |
|---|---|---|
| AUROC de validación | 0,9826 | No disponible |
| Recall anormal en conjunto de calibración | 99,57 % | No disponible |
| Recall normal en conjunto de calibración | 60,31 % | No disponible |
| Puntuación estructural solo del gate (500 imágenes reservadas) | 76,2 % | [70,55; 81,06] |
| Normales correctamente cortocircuitadas (500 imágenes) | 92,4 % (231/250) | [88,4; 95,1] |
| Anormales con al menos una caja predicha (sistema completo) | 63,6 % (159/250) | [57,5; 69,3] |
| Puntuación estructural del sistema de dos capas | 78,0 % | [74,2; 81,4] |
| Coste incremental de la segunda capa | +1,8 pp estructural, ~10 s/imagen, ~9 GB VRAM | No aplica |

La model card advierte explícitamente de que las cifras de recall de calibración (99,57 % / 60,31 %) y las de enrutamiento sobre 500 imágenes (92,4 % / 73,2 %) son mediciones distintas y no deben citarse juntas como rendimiento de despliegue. Asimismo, el probe y el umbral se ajustaron y calibraron sobre el mismo conjunto de 12.000 imágenes, por lo que las métricas de enrutamiento no son estrictamente fuera de muestra.

## Requisitos de hardware

- VRAM para inferencia del gate: prácticamente nula; el checkpoint son 5.181 bytes y la operación es un producto escalar de 768 dimensiones más una sigmoide.
- VRAM para el backbone `rad-dino` congelado: no especificada en la información disponible, pero la model card confirma que el pipeline completo del gate más el backbone congelado es ejecutable en CPU.
- VRAM para la etapa de generación: aproximadamente 9 GB, correspondientes a `google/medgemma-4b-it`, que no se distribuye con este repositorio.
- GPU recomendadas: no disponibles para el gate, que no las requiere. Para la etapa 2, cualquier GPU con al menos 9 GB de VRAM; la model card no detalla modelos concretos como A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo y también en CPU; no hay requisito de acelerador para el artefacto publicado.
- Opciones de despliegue: carga directa con `torch.load(..., map_location="cpu", weights_only=False)` e inferencia con NumPy; `pipeline.py` acepta `device="cpu"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles para el gate de forma aislada; la model card solo cuantifica la etapa 2 en aproximadamente 10 segundos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CXR Grounded Report gate (este artefacto) | Regresión logística sobre características congeladas | 769 | No aplica | MSRLA (solo investigación) | Pesos publicados en Hugging Face |
| `microsoft/rad-dino` | Vision transformer auto-supervisado para radiología | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Pesos públicos en Hugging Face |
| `google/medgemma-4b-it` | VLM médico generativo | 4B (según el nombre del modelo) | No disponible | Acceso restringido por usuario | Gated en Hugging Face, no redistribuible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación se limita a naturaleza, tamaño, licencia y disponibilidad, que son los únicos atributos documentados.

## Limitaciones y advertencias

- No es un dispositivo médico y no debe usarse para diagnóstico, triaje ni decisiones clínicas, según declara explícitamente la model card.
- Las métricas de enrutamiento no son estrictamente fuera de muestra: el probe y el umbral se ajustaron y calibraron sobre el mismo conjunto de 12.000 imágenes.
- Techo estructural del diseño: 78,0 % de puntuación estructural completa. De los 67 anormales mal enrutados como normales, 40 tenían `p_abnormal` que redondeaba a 0,0 a cuatro decimales, con distribución bimodal saturada; bajar el umbral no los recupera sin colapsar el lado normal.
- Las cifras de calibración (99,57 % / 60,31 %) y las de las 500 imágenes (92,4 % / 73,2 %) no son comparables y no deben citarse juntas como rendimiento de despliegue.
- Licencia MSRLA, solo para investigación; los pesos derivan de características de `microsoft/rad-dino`. El uso comercial no está permitido por la licencia del artefacto.
- El archivo se carga con `weights_only=False` porque almacena un bundle de tensores pickled; solo debe cargarse desde una fuente de confianza.
- El conjunto VinDr-CXR requiere firmar un acuerdo de uso de datos y no se redistribuye; el repositorio no contiene imágenes ni identificadores de pacientes.
- Sesgos conocidos del dataset subyacente: no documentados en la información proporcionada.
- Riesgo de alucinación: no aplica al gate, que no genera texto; sí aplica a la etapa 2, que no se distribuye con este artefacto.
- Limitaciones idiomáticas: el modelo no procesa lenguaje; los idiomas declarados (en, zh) corresponden a la documentación.
- Deriva de documentación registrada: versiones tempranas indicaban umbral 0,0425, `pos_weight` 4.0 y optimizador AdamW, incompatibles con el artefacto desplegado; la referencia válida es el archivo de calibración (0,0557 / 6,0 / scikit-learn).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/cxrxvlm-gate
- Repositorio de código, pruebas, ADR y tablas de ablación: https://github.com/NextBai/cxr-grounded-report
- Modelo base `microsoft/rad-dino`: https://huggingface.co/microsoft/rad-dino
- Modelo de la etapa 2, `google/medgemma-4b-it` (acceso restringido): no se proporciona URL directa en la información disponible
- Conjunto de datos VinDr-CXR (requiere acuerdo de uso): no se proporciona URL directa en la información disponible
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
