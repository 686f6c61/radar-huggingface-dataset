# digiLab-ai/bantham-1.2M

## Resumen

Bantham-1.2M es un modelo fundacional de predicción de series temporales desarrollado por digiLab, diseñado específicamente para datos de ingeniería y sistemas físicos. Con 1.194.522 parámetros en su backbone (más 12.694 adicionales en su red guía), se posiciona como el miembro más pequeño del conjunto v0 de digiLab, ofreciendo predicción probabilística multivariante con cuantificación de incertidumbre en un grafo ONNX de solo 6,5 MB.

El modelo aborda un problema concreto: la predicción de múltiples canales de un mismo activo (objetivos, mediciones pasadas e inputs conocidos de antemano como consignas o planes de vuelo) devolviendo trayectorias muestrales conjuntas y cuantiles en las unidades propias de la serie, respetando límites físicos. Según el autor, con su guía preentrenada es aproximadamente un 7% más preciso en datos reales de ingeniería que Timestral-5M, un modelo cuatro veces mayor.

Su relevancia radica en la eficiencia: se ejecuta en CPU mediante ONNX Runtime sin necesidad de PyTorch, lo que lo hace desplegable en entornos de producción con recursos limitados. Soporta contexto de hasta 512 pasos, horizonte de 64 pasos en una pasada y hasta 32 canales por ventana, con licencia Apache-2.0 tanto para código como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compacto con decodificador recursivo |
| Parametros totales | 1.194.522 (backbone); la guia anade 12.694 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 pasos |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float) |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | ONNX (bantham-1.2M-guided.onnx, bantham-1.2M.onnx) y JSON de configuracion |

## Arquitectura y entrenamiento

El backbone es un transformer compacto con decodificador recursivo que sirve cuantiles y una "carrera de trayectorias" desde los mismos pesos. La carrera de trayectorias genera futuros conjuntos completos (todos los objetivos en todos los pasos) a partir de una única muestra de ruido. El modelo devuelve por defecto 128 trayectorias muestrales conjuntas y cuantiles en once niveles (0,05; 0,1; 0,2; ...; 0,9; 0,95). Cada ventana se normaliza por canal antes de entrar al modelo y se reescala después, con un mapa de escalado declarado en el grafo (`scaling = v0`).

La guía es una red de aproximadamente 6.000 parámetros por canal que opera fuera del backbone congelado. Examina cómo habrían funcionado el backbone y cuatro estrategias simples (ajuste sobre inputs planificados, copia estacional, deriva lineal y último valor observado) sobre el pasado reciente de la propia ventana, y desplaza el centro del pronóstico hacia lo que esa evidencia respalda, ajustando también su dispersión. Las ventanas con menos de 128 pasos de historia en los objetivos se devuelven sin guía.

El entrenamiento combina registros medidos de máquinas, baterías, agua, viento, sistemas eléctricos y edificios; simuladores físicos con parámetros y entradas aleatorizados; series sintéticas pasadas por un modelo de lo que los sensores hacen a la señal; y una señal de destilación de Chronos-2. Solo se usan fuentes cuyas licencias permiten entrenamiento y redistribución de pesos. Los conjuntos de benchmarks públicos no forman parte de los datos de entrenamiento.

## Capacidades

- Predicción probabilística multivariante de series temporales de ingeniería con cuantificación de incertidumbre explícita.
- Generación de trayectorias muestrales conjuntas (128 por defecto), no solo predicciones puntuales.
- Salida de cuantiles en once niveles (0,05 a 0,95) en las unidades propias de la serie.
- Soporte de hasta 32 canales por ventana: objetivos, inputs solo pasados e inputs conocidos en el futuro (consignas, horarios, planes de vuelo).
- Manejo de valores perdidos: los NaN en el historial se interpretan como huecos.
- Restricciones físicas: suelo y techo por objetivo aplicados dentro del grafo a cada trayectoria y cuantil.
- Cálculo de probabilidad de eventos: probabilidad de superar un umbral, de que ocurra durante N pasos consecutivos y de que haya ocurrido en cada paso del horizonte.
- Contexto de hasta 512 pasos y horizonte de 64 pasos en una pasada; horizontes mayores mediante roll-out de cada trayectoria.
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de PyTorch.
- Dos variantes: guiada (con guía preentrenada, cargada por defecto) y backbone solo (aproximadamente el doble de rápida).

## Casos de uso

- Mantenimiento predictivo de maquinaria rotativa: el modelo puede pronosticar varios canales de sensores de turbomaquinaria simultáneamente con bandas de incertidumbre, permitiendo programar intervenciones cuando la probabilidad de superar un umbral de vibración o temperatura sea alta.
- Gestión de baterías y sistemas de almacenamiento: predicción conjunta de estado de carga, temperatura y degradación con límites físicos impuestos, útil para planificar ciclos de carga y detectar riesgo de fallo.
- Operación de plantas de proceso: pronóstico de variables de proceso con inputs conocidos de antemano (consignas, horarios de producción) para anticipar desviaciones y calcular la probabilidad de eventos fuera de especificación.
- Predicción de generación eólica y solar: series de viento y potencia con cuantiles calibrados que permiten estimar la probabilidad de superar umbrales de generación o de incumplir compromisos de suministro.
- Gestión de redes eléctricas y edificios: pronóstico de demanda y variables ambientales con horizonte de 64 pasos y roll-out para horizontes mayores, adecuado para control predictivo y optimización energética.
- Planificación de vuelo y operaciones con inputs planificados: el soporte de inputs conocidos en el futuro (como un plan de vuelo) permite condicionar el pronóstico a la trayectoria prevista y calcular la probabilidad de eventos en momentos concretos.
- Integración en pipelines de datos ligeros: al ejecutarse en CPU vía ONNX Runtime con un grafo de 6,5 MB, puede desplegarse en dispositivos edge o contenedores sin GPU para pronóstico en tiempo casi real.

## Benchmarks y rendimiento

El autor reporta que, con su guía preentrenada, Bantham-1.2M es aproximadamente un 7% más preciso en datos reales de ingeniería que Timestral-5M (un modelo cuatro veces mayor), evaluado sobre 48 conjuntos de test de datos reales de ingeniería (turbomaquinaria y plantas de proceso, baterías, agua, viento, sistemas eléctricos y edificios) con ventanas idénticas para todos los modelos. La métrica empleada es CRPS relativo a Time... (el texto de la model card se trunca en ese punto). No se proporcionan tablas numéricas de benchmarks en la información disponible.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. No se documentan requisitos de GPU.
- Cabe en GPU consumer: no aplica (modelo de 6,5 MB orientado a CPU).
- Opciones de despliegue: ONNX Runtime en cualquier binding (Python mediante el paquete `bantham[hub]`, u otros lenguajes a través del contrato ONNX documentado en `docs/onnx-contract.md`). No requiere PyTorch, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: la variante backbone solo es aproximadamente el doble de rápida que la guiada; no se publican cifras absolutas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bantham-1.2M | 1,19 M (+12.694 guía) | 512 pasos | Referencia (guía: ~7% mejor que Timestral-5M) | Apache-2.0 | Hugging Face, ONNX |
| Bantham-4.7M | no disponible | no disponible | Más preciso; coste de CPU 2-3x mayor | Apache-2.0 | Hugging Face, ONNX |
| Timestral-5M | ~5 M (cuatro veces mayor) | no disponible | ~7% peor que Bantham-1.2M guiado en datos de ingeniería | no disponible | no disponible |

La información disponible no incluye datos detallados de Timestral-5M más allá de su tamaño relativo y su comparación de precisión con Bantham-1.2M.

## Limitaciones y advertencias

- Modelo especializado en series temporales de ingeniería y sistemas físicos; no es un modelo de lenguaje ni procesa texto.
- Las ventanas con menos de 128 pasos de historia en los objetivos se devuelven sin guía, lo que puede reducir la precisión en historiales cortos.
- El horizonte directo es de 64 pasos; horizontes mayores requieren roll-out iterativo, lo que puede acumular error.
- Máximo de 32 canales por ventana; series con más canales deben dividirse.
- Los benchmarks reportados por el autor se limitan a 48 conjuntos de test de ingeniería y a la comparación con Timestral-5M; no hay evaluación independiente publicada en la información disponible.
- El informe técnico está pendiente de publicación (arXiv link to follow), por lo que la metodología completa no es verificable aún.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de las fuentes de datos de entrenamiento si se redistribuyen pesos derivados.
- Riesgo de alucinación no aplica en el sentido habitual, pero el modelo puede producir pronósticos poco calibrados fuera de la distribución de datos de ingeniería con la que fue entrenado.
- No se documentan sesgos específicos ni limitaciones idiomáticas (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/digiLab-ai/bantham-1.2M
- Modelo hermano (Bantham-4.7M): https://huggingface.co/digiLab-ai/bantham-4.7M
- Repositorio GitHub (código y documentación): https://github.com/digiLab-ai/bantham
- Contrato ONNX: https://github.com/digiLab-ai/bantham/blob/main/docs/onnx-contract.md
- Sitio de digiLab: https://digilab.ai
- Informe técnico: pendiente de publicación (arXiv link to follow)
- Instalación: `pip install "bantham[hub]"`
