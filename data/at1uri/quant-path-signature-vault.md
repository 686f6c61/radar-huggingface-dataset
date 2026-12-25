# At1uri/quant-path-signature-vault

## Resumen

`At1uri/quant-path-signature-vault` no es un modelo de lenguaje, sino una librería de código Python y un vault de investigación publicado en Hugging Face bajo el repositorio del autor At1uri. Implementa teoría de caminos rugosos (Rough Path Theory) aplicada a finanzas cuantitativas: firmas de camino truncadas de nivel 1 y 2, composición algebraica exacta mediante la identidad de Chen, cálculo de matrices de área de Lévy con signo e invariantes a la reparametrización temporal, y un módulo de backtesting walk-forward para detectar relaciones de lead-lag entre activos.

El objetivo declarado es proporcionar señales de microestructura reproducibles y verificables algebraicamente. La pieza diferencial es la suite `benchmarks/eval_path_signatures.py`, que comprueba la consistencia algebraica de la identidad de Chen con error inferior a `1e-10`, la invariancia frente a reparametrizaciones del tiempo, la recuperación de líderes en una cascada de cuatro activos y el Sharpe walk-forward neto de costes. El vault incluye además un `MANIFEST.json` con hashes SHA-256 de todos los ficheros para garantizar integridad.

Es relevante ahora porque la firma de caminos con área de Lévy es un formalismo bien consolidado para medir antelación y dependencia direccional entre series financieras de alta frecuencia sin las asunciones de estacionariedad del análisis clásico de correlación. Al estar distribuido como código reproducible y con licencia MIT, puede auditársele y reutilizarse en investigación y en pipelines de trading sistemático.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (librería Python de software; no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: código fuente Python, `MANIFEST.json` y suite de verificación |

Otros datos del repositorio: ID `At1uri/quant-path-signature-vault`, autor At1uri, 0 descargas, 0 likes, `pipeline: no disponible`, creado el 2026-12-25T04:07:19Z y actualizado el 2026-12-25T04:07:20Z.

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento: el "modelo" es un conjunto de módulos Python que implementan cálculo determinista de firmas de caminos. `src/path_signatures.py` construye el tensor de firma de profundidad 2 para caminos lineales a trozos, implementa la concatenación exacta mediante `concatenate_signatures_chen` y ofrece un comprobador de consistencia algebraica. `src/lead_lag_detector.py` calcula matrices de área de Lévy antisimétricas para múltiples activos y produce un ranking direccional de líderes. `src/signature_backtest.py` ejecuta la detección rodante de líderes y un backtest de convergencia de seguidores neto de costes.

La innovación técnica está en la exactitud algebraica: la suite `benchmarks/eval_path_signatures.py` valida la identidad de Chen con tolerancia inferior a `1e-10`, la invariancia a la reparametrización temporal, la recuperación de líderes en una cascada de cuatro activos y el Sharpe walk-forward. El `MANIFEST.json` aporta hashes SHA-256 de todos los archivos del vault. No se indica volumen de entrenamiento, composición de dataset ni técnicas de ajuste porque el proyecto no se entrena: los parámetros son matemáticos, no aprendidos.

## Capacidades

- Cálculo exacto de firmas de camino truncadas de nivel 1 y 2 para caminos lineales a trozos.
- Composición algebraica de firmas mediante la identidad de Chen (`concatenate_signatures_chen`).
- Comprobación automática de consistencia algebraica de las firmas.
- Cálculo de matrices de área de Lévy antisimétricas, invariantes ante reparametrización del tiempo.
- Detección de lead-lag entre múltiples activos y ranking direccional de líderes.
- Detección rodante de líderes y backtest de convergencia de seguidores neto de costes.
- Validación batch mediante la suite de benchmarks con cuatro comprobaciones explicitas.
- Integridad verificable de archivos mediante `MANIFEST.json` con SHA-256.
- Sin soporte declarado de tool calling, agentes, visión, audio ni capacidades multilingües (no aplica).

## Casos de uso

- Investigación de microestructura de mercados: usar el detector de área de Lévy para cuantificar qué activo se mueve primero en un clúster de instrumentos y con qué intensidad direccional, aprovechando la invariancia a la reparametrización temporal del tiempo.
- Backtesting de señales de lead-lag: ejecutar `signature_backtest` para evaluar si los seguidores convergen de forma estadísticamente consistente hacia el líder y con Sharpe neto de costes positivo, como validación previa a desplegar una estrategia.
- Construcción de features para modelos cuantitativos: extraer componentes de la firma de nivel 2 y del área de Lévy como características invariantes frente a cambios de escala temporal para alimentar modelos de regresión o clasificación de retornos.
- Auditoría reproducible de investigación: verificar con `MANIFEST.json` (SHA-256) que los ficheros usados en estudios externos no han sido modificados, útil para entornos regulados o revisiones por pares.
- Docencia y formación en teoría de caminos rugosos: mostrar de forma práctica cómo la identidad de Chen compone firmas concadenadas y por qué la firma es invariante a la reparametrización, con un benchmark que da tolerancia numérica concreta (`1e-10`).
- Prototipado de estrategias en un entorno de I+D cuantitativa: montar un pipeline de detección de líderes en cascada de cuatro activos, escalable a carteras multimercado, antes de portar lógica a infraestructura de ejecución de baja latencia.
- Revisión metodológica de modelos de trading sistemático: usar el comprobador algebraic para descartar implementaciones defectuosas de firmas o áreas de Lévy antes de aceptarlas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí cita verificaciones internas de la suite `benchmarks/eval_path_signatures.py`, sin métricas numéricas concretas salvo los umbrales declarados:

| Comprobacion | Resultado declarado |
|---|---|
| Identidad de Chen exacta | Error inferior a `1e-10` |
| Invarianza a reparametrizacion temporal | Verificada |
| Recuperacion de lideres en cascada de 4 activos | Verificada |
| Sharpe walk-forward | Reportado como comprobacion, sin cifra publicada |

No se dispone de cifras de Sharpe, drawdown u otras métricas cuantitativas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; el proyecto es código Python sin pesos ni inferencia neuronal.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier hardware: el backtest y el cálculo de firmas dependen de CPU y memoria RAM según el número de activos y la frecuencia de los datos, no se especifica.
- Despliegue: se ejecuta como módulo Python (`python benchmarks/eval_path_signatures.py`). No se listan opciones de servidores de inferencia como vLLM, llama.cpp, Ollama o TGI porque no aplica a este tipo de artefacto; se requiere, como mínimo, un entorno Python con las dependencias numéricas del proyecto, que no se detallan en la información disponible.
- Latencia y throughput: no disponibles; dependen del tamaño de las series y del número de activos procesados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de librerías de firmas de caminos ni de detección de lead-lag con la misma combinación de identidad de Chen, área de Lévy y backtest walk-forward. Los únicos artefactos relacionados citados en el ecosistema del autor son un studio interactivo, un motor de alfa de firmas y un dataset de benchmarks, no alternativas producidas por terceros.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no responde a instrucciones y no tiene entrenamiento; cualquier expectativa de funcionamiento como LLM es incorrecta.
- Los datos de rendimiento financiero del backtest no están publicados en la ficha, por lo que no es posible valorar rentabilidad, drawdown ni robustez fuera de muestra.
- Riesgo de sobreajuste en parámetros de detección y ventanas rodantes: la metodología walk-forward reduce, pero no elimina, el sesgo de selección de umbrales.
- Sensibilidad a la calidad y frecuencia de los datos de entrada: la firma de nivel 2 y el área de Lévy dependen de caminos continuos reconstruidos, y la interpolación elegida (lineal a trozos) condiciona los resultados.
- Los costes de transacción en el backtest se describe como "net-of-cost", pero no se detalla el modelo de costes, por lo que la cifra neta puede no ser representativa en regímenes de alta volatilidad o baja liquidez.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no hay restricciones copyleft, pero la ausencia de garantías es expresa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo día de la consulta: es un artefacto sin validación comunitaria externa.
- No hay idiomas soportados ni documentación en castellano; la documentación del repositorio está en inglés.
- No se indica el conjunto de dependencias exactas ni la versión de Python requerida, lo que puede complicar la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-path-signature-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/path-signature-lead-lag-studio
- Motor de alfa de firmas: https://huggingface.co/At1uri/path-signature-lead-lag-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/path-signature-lead-lag-benchmarks
