# kevinivanov/retifica-1

## Resumen

RETIFICA-1 es un modelo de clasificación tabular y temporal desarrollado por el usuario kevinivanov que estima la cobertura del suelo dentro de polígonos declarados en el Cadastro Ambiental Rural (CAR) de Brasil y clasifica la necesidad de rectificación de dicha declaración. Recibe como entrada un polígono declarado (APP, Reserva Legal, vegetación nativa, área consolidada o silvicultura) junto con su serie temporal bimestral de imágenes Sentinel-2 L2A, y produce una estimación de cobertura (`nativa`, `silvicultura` o `consolidada`) más una clasificación de pendencia (`conforme`, `app_divergente`, `rl_insuficiente`, `sobreposicao_uc_ti`, `geometria_suspeita` o `evidencia_insuficiente`) con nivel de confianza y próxima acción sugerida.

El modelo combina dos aproximaciones: un clasificador de bosque aleatorio / HistGradientBoosting sobre 86 características temporales por polígono, y una TCN temporal ligera en PyTorch (dilataciones 1/2/4, aproximadamente 10.000 parámetros) sobre series de 12×11. El ensemble 50/50 de ambos obtiene un Macro F1 de 0,814 en validación leave-one-municipality-out sobre 13 municipios del estado de Paraná.

Su relevancia radica en que automatiza una tarea de triaje sobre datos públicos del SICAR que normalmente requiere revisión manual, pero el propio autor advierte explícitamente de que no determina ilegalidad, infracción ni conformidad legal, y que toda salida requiere revisión humana. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que los artefactos de pesos pueden no estar publicados o el repositorio está vacío.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de Random Forest / HistGradientBoosting sobre 86 características temporales + TCN temporal ligera (PyTorch, dilataciones 1/2/4, ~10.000 parámetros) |
| Parametros totales | ~10.000 en la TCN; número de árboles y profundidad del RF/HistGradientBoosting no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

RETIFICA-1 no es un modelo de lenguaje sino un sistema de clasificación tabular-temporal. La rama tabular emplea Random Forest y HistGradientBoosting sobre 86 características extraídas por polígono: índices y bandas Sentinel-2 y dinámica temporal de caída y recuperación de vegetación. La rama temporal emplea una TCN (red convolucional temporal) ligera implementada en PyTorch, con dilataciones 1, 2 y 4, que procesa series bimestrales de dimensión 12×11 por polígono. El ensemble combina ambas ramas mediante media aritmética de probabilidades con peso 50/50.

El entrenamiento utiliza datos públicos y gratuitos: SICAR republicado por GeoPR/IAT-PR, datos de reforestación SEAB 2015 y Sentinel-2 L2A accedido vía Earth Search sin cuenta. La validación se realizó con esquema leave-one-municipality-out sobre 13 municipios de Paraná, con n = 3.422 muestras para RF/HistGradientBoosting y n = 3.277 para TCN y RF pareado. La etiqueta de entrenamiento es débil, derivada del declarado SICAR y de SEAB 2015, por lo que las métricas miden concordancia imagen-declarado y no precisión ambiental de campo.

## Capacidades

- Clasificación de cobertura del suelo en polígonos declarados en tres clases: `nativa`, `silvicultura` y `consolidada`.
- Clasificación de pendencia de rectificación en seis categorías: `conforme`, `app_divergente`, `rl_insuficiente`, `sobreposicao_uc_ti`, `geometria_suspeita` y `evidencia_insuficiente`.
- Estimación de nivel de confianza (escore de triaje, no probabilidad calibrada).
- Sugerencia de próxima acción asociada a cada clasificación de pendencia.
- Procesamiento de series temporales bimestrales de Sentinel-2 L2A (12×11 por polígono).
- Extracción de 86 características temporales por polígono (índices y bandas espectrales, dinámica de caída y recuperación).
- Conferencia en vivo por código CAR ejecutable localmente vía GeoPR (solo Paraná mientras el SICAR nacional esté fuera de servicio), con un tiempo aproximado de 70 s por inmueble dominado por la descarga de imagen.
- Soporte multilingüe: no disponible (idioma declarado: portugués).

## Casos de uso

- Triaje previo de declaraciones CAR en propiedades rurales de Paraná: el sistema compara la cobertura declarada del polígono con la cobertura estimada a partir de la serie Sentinel-2 y clasifica la pendencia, permitiendo al productor identificar qué polígonos requieren revisión del analista antes de la rectificación formal.
- Automatización de la detección de APPs y Reservas Legales insuficientes: la estimación de cobertura nativa frente a silvicultura o área consolidada permite marcar polígonos con `app_divergente` o `rl_insuficiente` en lotes de propiedades sin revisión manual previa.
- Monitorización de dinámica de caída y recuperación de vegetación: la rama TCN opera sobre 12 observaciones bimestrales, permitiendo detectar cambios interanuales de cobertura que un clasificador estático no captura.
- Filtrado previo de acoplamiento a catálogos públicos de Unidades de Conservación y Tierras Indígenas: la clase `sobreposicao_uc_ti` actúa como señal de alerta para revisión de solapamiento por analista.
- Priorización de expedientes en sistemas de análisis de organismos ambientales estatales: el score de confianza y la próxima acción permiten ordenar colas de revisión por el tipo de pendencia detectado.
- Generación de conjuntos de entrenamiento débil para modelos futuros: el pipeline de extracción de 86 características y etiquetado por concordancia imagen-declarado puede reutilizarse para ampliar el dominio a otros biomas.
- Procedimiento local de conferencia por código CAR: el script de ejemplo descarga Sentinel-2 L2A vía Earth Search y ejecuta la inferencia en aproximadamente 70 s por inmueble, apto para trabajo de campo o dispositivo local sin infraestructura de GPU.

## Benchmarks y rendimiento

Métricas públicas en validación leave-one-municipality-out con 13 municipios de Paraná:

| Modelo | n | Macro F1 |
|---|---|---|
| RF (características temporales) | 3.422 | 0,802 |
| HistGradientBoosting | 3.422 | 0,808 |
| TCN temporal | 3.277 | 0,809 |
| RF pareado (misma muestra que TCN) | 3.277 | 0,804 |
| Ensemble RF+TCN 50/50 | 3.277 | 0,814 |

F1 por clase del ensemble: `consolidada` 0,795; `nativa` 0,820; `silvicultura` 0,825. F1 por clase de la TCN: `consolidada` 0,785; `nativa` 0,816; `silvicultura` 0,826.

Advertencia del autor: las muestras de RF y TCN no son idénticas y la comparación es aproximada; el peso 50/50 del ensemble se eligió con las propias probabilidades out-of-fold, por lo que el 0,814 es ligeramente optimista. Además, la etiqueta es débil (declarado SICAR vía GeoPR/IAT-PR más SEAB 2015) y las métricas miden concordancia imagen-declarado, no precisión de campo validada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La TCN tiene ~10.000 parámetros y el componente RF/HistGradientBoosting es prácticamente ejecutable en CPU; el coste dominante de la conferencia en vivo (~70 s por inmueble) se atribuye a la descarga de imágenes Sentinel-2, no al cómputo.
- GPU recomendadas: no disponibles. La arquitectura no justifica GPU premium; CPU con suficiente RAM y espacio en disco para las series Sentinel-2 es el modo plausible.
- Compatibilidad con GPU de consumo: el componente TCN de 10.000 parámetros cabe en cualquier GPU de consumo; el RF/HistGradientBoosting se ejecuta native en CPU.
- Opciones de despliegue: script Python local (`exemplo.py`) con inferencia vía PyTorch y scikit-learn; integración con Earth Search para descarga de Sentinel-2 L2A sin cuenta. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 70 s por inmueble en el flujo de conferencia en vivo, dominado por descarga de imagen. No se reportan cifras de throughput desagregadas.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se citan modelos comparables de clasificación temporal de cobertura sobre polígonos CAR o Sentinel-2.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con muestras de Paraná; la transferencia a otros biomas brasileños no está validada.
- Las clases actuales excluyen agua y barbecho (`pousio`), por lo que polígonos con estos usos pueden clasificarse erróneamente.
- Polígonos estrechos o pequeños pueden quedar sin estimación en la rejilla de ~20 m.
- La etiqueta de entrenamiento es débil (declarado SICAR más SEAB 2015); la métrica pública es concordancia imagen-declarado y no existe validación por analista ni de campo.
- Las muestras de RF y TCN no son idénticas; el peso 50/50 del ensemble se seleccionó con probabilidades out-of-fold, lo que introduce optimismo en el 0,814 reportado.
- Clase rara en un municipio donde la clase es rara sigue siendo un punto débil.
- La confianza bruta es un escore de triaje, no una probabilidad calibrada.
- Nunca debe usarse como juicio de legalidad: el modelo no determina ilegalidad, infracción ni conformidad legal, y requiere revisión humana obligatoria.
- La conferencia en vivo por código CAR opera solo sobre Paraná vía GeoPR mientras el SICAR nacional esté fuera de servicio.
- No se distribuyen códigos de inmuebles reales.
- El repositorio reporta 0 descargas y tamaño 0,0 GB: los artefactos de pesos pueden no estar publicados, lo que impide verificar la disponibilidad real de los archivos.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos, pero el modelo no debe presentarse como instrumento de cumplimiento legal.

## Enlaces

- Hugging Face: https://huggingface.co/kevinivanov/retifica-1
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de código: no disponible (la model card referencia `exemplo.py`, sin URL pública)
- Demos: no disponible
- Fuentes de datos citadas en la model card: SICAR republicado por GeoPR/IAT-PR, SEAB reforestación 2015 y Sentinel-2 L2A vía Earth Search (sin URL directa en la información proporcionada)
