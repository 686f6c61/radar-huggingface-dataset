# digiLab-ai/bantham-4.7M

## Resumen

Bantham-4.7M es un modelo fundacional de predicción de series temporales probabilísticas desarrollado por digiLab, diseñado específicamente para datos de ingeniería y sistemas físicos. Con 4.696.650 parámetros en su backbone y un módulo adicional de guía (guide) de 12.694 parámetros, el modelo genera trayectorias muestrales conjuntas y cuantiles en las unidades propias de la serie, respetando límites físicos definidos por el usuario.

El modelo resuelve el problema de la predicción multivariante con incertidumbre cuantificada en entornos donde las restricciones físicas son relevantes: turbomaquinaria, baterías, agua, viento, sistemas eléctricos y edificios. A diferencia de los modelos de lenguaje, Bantham opera sobre canales numéricos (hasta 32 por ventana) y devuelve distribuciones predictivas en lugar de tokens, lo que permite calcular directamente probabilidades de eventos como "superar 80 grados durante seis pasos consecutivos".

Su relevancia actual radica en que ofrece predicción probabilística de calidad en un grafo ONNX de 20,2 MB que se ejecuta en CPU sin PyTorch, compitiendo según el autor con modelos fundacionales de series temporales seis veces mayores. La licencia Apache-2.0 tanto en código como en pesos facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compacto con decodificador recursivo; backbone con guía externa (guide) |
| Parametros totales | 4.696.650 (backbone) + 12.694 (guía) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 pasos |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | ONNX (dos grafos: guided 20,2 MB y backbone 19,4 MB), más JSON de configuración |

## Arquitectura y entrenamiento

El backbone es un transformer compacto con decodificador recursivo que sirve cuantiles y una "path lane" desde los mismos pesos. La path lane genera futuros conjuntos completos (todos los targets en todos los pasos) a partir de una única muestra de ruido, lo que garantiza coherencia entre canales. El módulo de guía, con unos 6.000 parámetros por lane, se sitúa fuera del backbone congelado y examina el comportamiento reciente del propio backbone frente a cuatro estrategias simples (ajuste sobre inputs planificados, copia estacional, deriva lineal y último valor observado) para recentrar y ajustar la dispersión del pronóstico. Cada ventana se normaliza por canal antes de entrar al modelo y se desnormaliza a la salida (escalado `v0`).

El entrenamiento combina registros medidos de máquinas, baterías, agua, viento, sistemas eléctricos y edificios; simuladores físicos con parámetros aleatorizados; series sintéticas pasadas por un modelo de respuesta de sensores; y una señal de destilación de Chronos-2. Solo se emplean fuentes cuyas licencias permiten el entrenamiento y la redistribución de pesos, y no se incluyen colecciones de benchmarks públicos en los datos de entrenamiento. La evaluación se realizó sobre 48 conjuntos de test de datos reales de ingeniería, con ventanas idénticas para todos los modelos y ventanas de test provenientes de periodos posteriores o de unidades no vistas.

## Capacidades

- Predicción probabilística multivariante de hasta 32 canales por ventana, incluyendo targets, entradas solo pasadas y covariables conocidas en el futuro (setpoints, horarios, planes de vuelo).
- Generación de trayectorias muestrales conjuntas (128 por defecto) y cuantiles en once niveles (0,05, 0,1, 0,2, …, 0,9, 0,95).
- Cálculo directo de probabilidades de eventos mediante la API de eventos (`above`, `for_at_least`, `prob_by`).
- Aplicación de límites físicos (floor y ceiling) por target dentro del grafo, sobre cada trayectoria y cuantil.
- Manejo de valores faltantes: los `NaN` en el histórico se interpretan como huecos.
- Pronóstico autorregresivo más allá de 64 pasos mediante el rollout de cada trayectoria.
- Ejecución en CPU vía ONNX Runtime sin dependencia de PyTorch.
- Modo guiado (por defecto) y modo backbone solo (aproximadamente el doble de rápido).
- Exposición de las decisiones internas de la guía (`guide_weights`, `guide_spread`).

## Casos de uso

- Mantenimiento predictivo de turbomaquinaria: el modelo pronostica varios canales de un activo simultáneamente (temperatura, vibración, presión) y permite calcular la probabilidad de superar umbrales durante N pasos consecutivos, lo que facilita programar paradas antes de una avería.
- Gestión de baterías y sistemas de almacenamiento: predicción conjunta de estado de carga, temperatura y tensión con bandas de incertidumbre, útil para planificar ciclos de carga y detectar degradación.
- Operación de parques eólicos: pronóstico de potencia y variables meteorológicas con covariables conocidas (previsión meteorológica) y límites físicos (potencia no negativa), para programar el despacho energético.
- Gestión de redes eléctricas y edificios: predicción de demanda con horarios y setpoints como covariables futuras, con cuantiles que informan la reserva necesaria en cada franja horaria.
- Monitorización de plantas de proceso: detección temprana de desviaciones mediante la probabilidad de que una variable abandone su rango operativo, calculada directamente sobre las trayectorias muestrales.
- Integración en pipelines de datos industriales: al ejecutarse en ONNX Runtime sobre CPU y con un contrato de entradas/salidas documentado, puede desplegarse en servidores sin GPU o en el edge junto a los sensores.
- Análisis de escenarios con restricciones: el tilt de máxima entropía y los límites físicos permiten condicionar pronósticos a conocimiento experto (por ejemplo, un techo de producción) sin reentrenar.

## Benchmarks y rendimiento

El autor reporta que, con su guía preentrenada, Bantham-4.7M supera a Timestral-28M (un modelo fundacional seis veces mayor) en datos reales de ingeniería, y que la evaluación se realizó sobre 48 conjuntos de test con ventanas idénticas, midiendo CRPS relativo a Timestral-5M. Sin embargo, la información proporcionada no incluye la tabla numérica completa de resultados.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el grafo ONNX de 20,2 MB (guiado) o 19,4 MB (backbone) se ejecuta con ONNX Runtime sin GPU ni PyTorch.
- VRAM estimada: no aplica para ejecución en CPU; para ejecución en GPU vía ONNX Runtime, el modelo cabe holgadamente en cualquier GPU con más de 1 GB de memoria, aunque no se documentan requisitos específicos.
- GPU recomendadas: no disponible (el diseño está orientado a CPU; cualquier GPU moderna podría servir vía ONNX Runtime con el provider CUDA).
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos, dado el tamaño del grafo.
- Opciones de despliegue: ONNX Runtime (cualquier binding), paquete `bantham` con `pip install "bantham[hub]"`, y servicio del contrato ONNX documentado en `docs/onnx-contract.md`.
- Latencia y throughput: el autor indica que Bantham-1.2M es dos a tres veces más rápido en CPU y un tercio del tamaño; el modo backbone de Bantham-4.7M es aproximadamente el doble de rápido que el guiado. No se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Horizonte | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bantham-4.7M | 4,7 M (+12.694 guía) | 512 pasos | 64 pasos por pasada, rollout para más | Apache-2.0 | ONNX | Guía integrada, CPU, límites físicos |
| Bantham-1.2M | 1,2 M (aprox.) | No disponible | No disponible | Apache-2.0 | ONNX | 2-3 veces más rápido en CPU, un tercio del tamaño |
| Timestral-28M | 28 M | No disponible | No disponible | No disponible | No disponible | Modelo fundacional de series temporales; el autor afirma que Bantham-4.7M lo supera en datos de ingeniería |
| Timestral-5M | 5 M | No disponible | No disponible | No disponible | No disponible | Referencia base para el CRPS relativo en la evaluación |
| Chronos-2 | No disponible | No disponible | No disponible | Abierta (permite destilación) | No disponible | Usado como señal de destilación en el entrenamiento |

## Limitaciones y advertencias

- El modelo está especializado en series temporales de ingeniería y sistemas físicos; no es un modelo de lenguaje y no procesa texto ni imágenes.
- La evaluación se limita a 48 conjuntos de test de dominios concretos (turbomaquinaria, baterías, agua, viento, energía y edificios); el rendimiento en otros dominios no está documentado.
- Las ventanas con menos de 128 pasos de histórico de los targets se devuelven sin guía, lo que puede reducir la calidad del pronóstico en series cortas.
- El horizonte directo es de 64 pasos; horizontes mayores requieren rollout autorregresivo, con la consiguiente acumulación de error.
- Los límites físicos (floor y ceiling) deben especificarse correctamente; límites mal definidos pueden sesgar las trayectorias y los cuantiles.
- No se documentan análisis de sesgo ni de calibración fuera de los conjuntos de evaluación del autor.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de las fuentes de entrenamiento si se redistribuyen derivados.
- El informe técnico está anunciado en arXiv pero el enlace aún no está disponible, lo que limita la verificación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digiLab-ai/bantham-4.7M
- Modelo hermano Bantham-1.2M: https://huggingface.co/digiLab-ai/bantham-1.2M
- Repositorio de código y documentación: https://github.com/digiLab-ai/bantham
- Contrato ONNX: https://github.com/digiLab-ai/bantham/blob/main/docs/onnx-contract.md
- Sitio del autor: https://digilab.ai
- Informe técnico: pendiente de enlace arXiv (no disponible)
