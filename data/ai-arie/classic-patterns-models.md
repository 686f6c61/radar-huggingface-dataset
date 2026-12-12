# ai-arie/classic-patterns-models

## Resumen

`ai-arie/classic-patterns-models` es un modelo de series temporales publicado en Hugging Face por el usuario ai-arie, especializado en la deteccion de patrones graficos clasicos (chart patterns) en datos financieros. Se trata de un fine-tuning del modelo fundacional `autogluon/chronos-2-small`, adaptado para clasificar o detectar formaciones tecnicas como hombro-cabeza-hombro, dobles suelos, triangulos o banderas en series de precios. La relevancia practica esta en que reutiliza un modelo de pronostico temporal preentrenado y lo reorienta a una tarea de clasificacion de patrones, algo poco frecuente en el ecosistema open source.

El repositorio es muy pequeno (0,1 GB) y se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia ligeros sin dependencia de frameworks de entrenamiento. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia es Apache 2.0. No se especifican idiomas soportados ni pipeline declarado, y el numero de descargas es cero en el momento de la consulta.

Por su naturaleza, no es un modelo de lenguaje: no genera texto ni razona en lenguaje natural. Es un modelo de clasificacion/regresion sobre series temporales financieras, y debe evaluarse como tal. Esta ficha lo trata como modelo de series temporales y advierte explicitamente de que muchas de las categorias habituales (contexto, tool calling, benchmarks de LLM) no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Chronos-2-small (modelo fundacional de series temporales); capa de clasificacion de patrones anadida en el fine-tuning. Detalle exacto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de entrada de Chronos-2-small, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es ONNX (precision no declarada) |
| Idiomas soportados | no aplica (modelo sobre series numericas, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Modelo base | autogluon/chronos-2-small |
| Tamano del repositorio | 0,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline declarado | no disponible |
| Tags | onnx, time-series, finance, chart-patterns, lightgbm |

## Arquitectura y entrenamiento

El modelo parte de `autogluon/chronos-2-small`, un modelo fundacional de pronostico de series temporales desarrollado por AutoGluon (Amazon) que tokeniza valores numericos y los procesa con una arquitectura tipo transformer. Sobre esa base, `ai-arie/classic-patterns-models` aplica un fine-tuning orientado a la deteccion de patrones graficos clasicos en series financieras. El tag `lightgbm` sugiere que el pipeline de entrenamiento o la cabeza de clasificacion pudo apoyarse en LightGBM, aunque la informacion disponible no detalla si el artefacto final combina componentes o si LightGBM se uso solo en una fase previa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplicable a esta tarea) ni innovaciones tecnicas especificas. El resultado se exporta a ONNX, lo que indica una orientacion a inferencia portable. Cualquier afirmacion sobre la arquitectura interna exacta, el numero de parametros o la ventana de entrada seria especulativa y no se incluye.

## Capacidades

- Deteccion/clasificacion de patrones graficos clasicos en series temporales financieras (chart patterns).
- Procesamiento de series numericas de precios u OHLC, no de texto.
- Inferencia via ONNX Runtime, adecuada para entornos de produccion ligeros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Deteccion automatica de patrones tecnicos en plataformas de analisis bursatil: el modelo se alimentaria con ventanas de precios y devolveria la presencia o probabilidad de formaciones como dobles suelos o hombro-cabeza-hombro, sustituyendo la revision manual de graficos.
- Screener de activos: aplicar el modelo en lote sobre cientos de series para filtrar valores que presenten patrones de interes antes de un analisis mas profundo.
- Backtesting de estrategias basadas en patrones: integrar las predicciones del modelo en un motor de backtest para evaluar la rentabilidad historica de operar dichos patrones.
- Alertas en tiempo casi real: desplegar el ONNX en un servicio ligero que consuma velas en streaming y emita alertas cuando se detecte un patron con confianza suficiente.
- Investigacion academica sobre eficacia de patrones graficos: usar el modelo como etiquetador reproducible para estudiar la predictibilidad asociada a cada formacion.
- Componente en pipelines de feature engineering: emplear las salidas del modelo como caracteristicas adicionales en modelos de prevision de precios o de gestion de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; dado el tamano del repo (0,1 GB) y el formato ONNX, se espera un modelo pequeno que probablemente cabe en CPU y en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible; por tamano, cualquier GPU moderna (RTX 3060 o superior) seria suficiente si se usa aceleracion, aunque la inferencia en CPU es plausible.
- Cabe en GPU de consumo: probablemente si, sin datos confirmados.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente integrable en servicios Python, contenedores o edge.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ai-arie/classic-patterns-models | Series temporales / patrones | no disponible | no disponible | Apache 2.0 | Gated en HF |
| autogluon/chronos-2-small (base) | Series temporales / pronostico | no disponible | no disponible | Apache 2.0 | Publico en HF |
| Chronos (familia original) | Series temporales / pronostico | no disponible | no disponible | Apache 2.0 | Publico en HF |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas. La comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con benchmarks de LLM.
- Riesgo de sobreajuste a los patrones y activos presentes en el dataset de fine-tuning; el comportamiento fuera de esa distribucion es incierto.
- La deteccion de patrones graficos es subjetiva incluso entre analistas humanos; las etiquetas de entrenamiento pueden introducir sesgo.
- No hay informacion sobre el dataset, por lo que no puede evaluarse la representatividad ni posibles sesgos de mercado (periodo, activos, regimenes).
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en CI.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que las condiciones de acceso al modelo gated no impongan restricciones adicionales.
- No debe usarse como unica base para decisiones de inversion; requiere validacion independiente y gestion de riesgo.
- Sin benchmarks publicados, no hay evidencia cuantitativa de su calidad predictiva.

## Enlaces

- Hugging Face: https://huggingface.co/ai-arie/classic-patterns-models
- Modelo base: https://huggingface.co/autogluon/chronos-2-small
