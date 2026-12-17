# LawrenceBai/cxrxvlm-gate

## Resumen

ChestNote Gate es la primera etapa de una pipeline de generacion de informes de radiografia de torax con fundamento visual (grounded report). No es una red neuronal entrenada de extremo a extremo, sino un clasificador lineal (regresion logistica de scikit-learn) de 769 parametros ajustado sobre caracteristicas congeladas del modelo de vision `microsoft/rad-dino`, con pooling de media enmascarada sobre los tokens de parche. Su unica funcion es decidir si una imagen requiere la etapa de generacion, mucho mas costosa, o si puede cortocircuitarse como normal.

El modelo lo publica LawrenceBai como artefacto de investigacion dentro del proyecto ChestNote. Se entreno con 12.000 imagenes de VinDr-CXR con etiquetas oficiales y una particion estratificada 80/20 (semilla 42), y se distribuye con un umbral calibrado de 0,0557 y un AUROC de validacion de 0,9826. Es relevante porque documenta de forma transparente el techo estructural de un diseno de enrutamiento en dos capas: el gate por si solo alcanza una puntuacion estructural del 76,2 % en 500 imagenes reservadas y el sistema completo sube solo 1,8 puntos porcentuales a cambio de unos 10 segundos y 9 GB de VRAM por imagen.

El repositorio aloja unicamente el gate, porque la etapa generativa depende de `google/medgemma-4b-it`, un modelo con acceso restringido que no se puede redistribuir. El modelo es exclusivamente de investigacion y no es un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (regresion logistica de scikit-learn) sobre caracteristicas congeladas de `microsoft/rad-dino` |
| Parametros totales | 769 (vector de 768 dimensiones + sesgo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base rad-dino procesa imagenes; no hay ventana de texto definida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (etiquetas de la model card; la tarea es de clasificacion de imagen) |
| Licencia | Microsoft Research Licensing Agreement (solo investigacion) para los pesos del probe; codigo del repositorio bajo MIT |
| Formato de pesos | `gate_model.pt` (bundle torch serializado con pickle, 5.181 bytes, 8 miembros) |

## Arquitectura y entrenamiento

El gate no es una red neuronal profunda: es una regresion logistica (`LogisticRegression(C=1.0, max_iter=2000, class_weight={0: 1.0, 1: 6.0})`) ajustada sobre caracteristicas de 768 dimensiones obtenidas de `microsoft/rad-dino` mediante pooling de media enmascarada sobre los tokens de parche. El autor documenta que el pooling por CLS rompe el sistema, por lo que la media enmascarada es una decision de diseno critica. El entrenamiento se realizo sobre 12.000 imagenes de VinDr-CXR con etiquetas oficiales y una particion estratificada 80/20 con semilla 42, usando ponderacion de clase 6,0 para la clase anormal.

El umbral de despliegue es 0,0557 y el AUROC de validacion es 0,9826. En el conjunto de calibracion, el recall de anormales es del 99,57 % y el de normales del 60,31 %. El autor advierte explicitamente de que el probe y el umbral se ajustaron y calibraron sobre el mismo pool de 12.000 imagenes, por lo que las metricas de enrutamiento no son estrictamente fuera de muestra. Tambien documenta una deriva de documentacion: versiones anteriores citaban un umbral de 0,0425, un peso positivo de 4,0 y el optimizador AdamW, valores que no corresponden al artefacto desplegado.

## Capacidades

- Clasificacion binaria normal/anormal de radiografias de torax como compuerta de enrutamiento.
- Salida de probabilidad (`p_abnormal`) mediante sigmoide sobre el producto escalar de caracteristicas y pesos, con umbral configurable.
- Decision de cortocircuito: si `p_abnormal < 0,0557`, la imagen se marca como normal y no pasa a la etapa de generacion.
- Integracion con el backbone congelado `microsoft/rad-dino` para extraccion de caracteristicas.
- Ejecucion en CPU: el entrenamiento corre sobre caracteristicas cacheadas y la pipeline acepta `device="cpu"`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Enrutamiento previo en pipelines de informes radiologicos: el gate decide que imagenes necesitan la etapa generativa de ~9 GB de VRAM y ~10 s por imagen, evitando ese coste en las imagenes que cortocircuita como normales (92,4 % de las normales en la medicion de 500 imagenes).
- Investigacion sobre arquitecturas de enrutamiento en dos capas: el modelo sirve como referencia reproducible para medir el techo estructural de un diseno gate-mas-generador, con tablas de ablacion y pruebas en el repositorio.
- Prototipado en CPU sin GPU: al ser un clasificador lineal de 769 parametros, se puede ejecutar en entornos sin acelerador para validar la logica de enrutamiento antes de desplegar la etapa completa.
- Analisis de calibracion y saturacion de scores: el autor documenta que 40 de los 67 anormales mal enrutados tenian `p_abnormal` que redondeaba a 0,0 a cuatro decimales, lo que convierte al modelo en un caso de estudio de distribuciones bimodales en clasificadores lineales.
- Evaluacion de extraccion de caracteristicas de rad-dino: permite comparar pooling por CLS frente a media enmascarada y medir su impacto en la separacion normal/anormal.
- Docencia y auditoria de modelos medicos: el artefacto ilustra buenas practicas de documentacion de limites (metricas de calibracion frente a metricas de despliegue, avisos de no ser dispositivo medico, hashes SHA256).

## Benchmarks y rendimiento

| Metrica | Valor | Intervalo de confianza 95 % (Wilson) |
|---|---|---|
| AUROC de validacion | 0,9826 | No disponible |
| Recall de anormales (conjunto de calibracion) | 99,57 % | No disponible |
| Recall de normales (conjunto de calibracion) | 60,31 % | No disponible |
| Puntuacion estructural solo del gate (500 imagenes reservadas) | 76,2 % | [70,55; 81,06] |
| Normales correctamente cortocircuitadas (500 imagenes) | 92,4 % (231/250) | [88,4; 95,1] |
| Anormales con al menos una caja predicha (sistema completo) | 63,6 % (159/250) | [57,5; 69,3] |
| Puntuacion estructural del sistema completo de dos capas | 78,0 % | [74,2; 81,4] |
| Coste de la segunda capa | +1,8 puntos porcentuales, ~10 s/imagen, ~9 GB VRAM | No disponible |

El autor advierte de que las cifras de recall de calibracion (99,57 % / 60,31 %) y las de enrutamiento sobre 500 imagenes (92,4 % / 73,2 %) son mediciones distintas y no deben citarse juntas como rendimiento de despliegue. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea no es de texto.

## Requisitos de hardware

- VRAM para el gate: practicamente nula; el clasificador lineal de 769 parametros corre en CPU.
- VRAM para la pipeline completa: aproximadamente 9 GB para la etapa generativa con `google/medgemma-4b-it`, segun el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. La etapa generativa requiere una GPU con al menos ~9 GB de VRAM; el gate funciona en cualquier CPU.
- Cabe en GPU de consumo: el gate si; la pipeline completa depende de la etapa generativa y de su requisito de ~9 GB.
- Opciones de despliegue: carga directa con `torch.load` y calculo de la sigmoide en NumPy; el repositorio incluye `train_gate.py` y `pipeline.py` con soporte para `device="cpu"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~10 segundos por imagen para la pipeline completa de dos capas; no se reporta latencia separada del gate.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChestNote Gate (este modelo) | 769 (clasificador lineal) | No aplica | AUROC 0,9826; 76,2 % estructural solo gate | MSRLA (solo investigacion) | Publico en Hugging Face |
| `microsoft/rad-dino` (backbone) | No disponible | No aplica (vision) | No disponible | No disponible | Publico en Hugging Face |
| `google/medgemma-4b-it` (etapa generativa) | ~4.000 millones | No disponible | No disponible | Acceso restringido por usuario | Gated en Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros clasificadores de radiografia de torax o gates de enrutamiento equivalentes.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor prohibe explicitamente su uso para diagnostico, triage o decision clinica.
- Licencia restrictiva: los pesos derivan de caracteristicas de `microsoft/rad-dino` bajo Microsoft Research Licensing Agreement, solo para investigacion; el codigo del repositorio es MIT.
- Metricas no estrictamente fuera de muestra: el probe y el umbral se ajustaron y calibraron sobre el mismo pool de 12.000 imagenes.
- Techo estructural: 40 de los 67 anormales mal enrutados tenian `p_abnormal` que redondeaba a 0,0 a cuatro decimales; la distribucion es bimodal y saturada, por lo que bajar el umbral no los recupera sin degradar la clase normal. El 78,0 % se trata como limite de diseno, no como problema de ajuste.
- Metricas no comparables: las cifras de calibracion (99,57 % / 60,31 %) y las de enrutamiento sobre 500 imagenes (92,4 % / 73,2 %) no deben citarse juntas.
- Riesgo de carga insegura: `gate_model.pt` almacena un bundle de tensores serializado con pickle y requiere `weights_only=False`; solo debe cargarse desde una fuente de confianza.
- Deriva de documentacion: versiones previas citaban umbral 0,0425, peso positivo 4,0 y AdamW, valores inconsistentes con el artefacto desplegado (0,0557, 6,0 y scikit-learn).
- Dependencia de un modelo con acceso restringido: la pipeline completa no se puede reproducir sin acceso a `google/medgemma-4b-it`.
- Dependencia de datos con acuerdo de uso: VinDr-CXR requiere firmar un acuerdo de uso de datos y no se redistribuye en el repositorio.
- El modelo no genera texto ni informes; cualquier expectativa de generacion requiere la segunda capa no alojada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/cxrxvlm-gate
- Modelo base: https://huggingface.co/microsoft/rad-dino
- Repositorio de codigo, pruebas y tablas de ablacion: https://github.com/NextBai/chestnote
- Modelo de la etapa generativa (acceso restringido): `google/medgemma-4b-it` en Hugging Face
