# husnainbinmunawar/temporalfm-conditional-conformal-residual-experimental

## Resumen

TemporalFM conditional conformal residual es un artefacto de investigación experimental publicado por el usuario husnainbinmunawar. No se trata de un modelo de lenguaje ni de una red neuronal entrenada desde cero, sino de una política de residuos conformales condicionales por serie y horizonte, aplicada sobre un modelo base congelado denominado TemporalFM, que actúa como pronosticador cuantílico de series temporales. El repositorio contiene los parámetros de esa política de corrección, no los pesos del modelo subyacente.

El problema que aborda es el ajuste de la calibración de intervalos de predicción probabilística en series temporales: en lugar de recalibrar el modelo completo, se aprende un residuo conformal condicionado a cada serie y a cada horizonte temporal, de modo que los cuantiles emitidos por el modelo congelado se corrigen de forma selectiva. La selección de candidatos se realizó sobre una partición de validación cronológica y la cola de test de ETTh1 se mantuvo intacta hasta la evaluación final, lo que constituye una práctica metodológica correcta para evitar fuga de información.

La relevancia es acotada y de carácter metodológico: el autor reporta una mejora de MAE mediano de 0,461803 frente a 0,479590 del modelo congelado (ganancia de 0,017787) y una mejora de pinball loss de 0,157176 frente a 0,174680 (ganancia de 0,017504) sobre 17.420 filas del conjunto ETTh1. El propio autor advierte que se trata de evidencia cronológica acotada a ETTh1 y no de una garantía universal de cobertura o seguridad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, lo que sugiere que los artefactos son ficheros de parámetros de pequeno tamano en formato NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de residuos conformales condicionales por serie y horizonte sobre un pronosticador cuantílico congelado (TemporalFM); no es un transformer ni un modelo generativo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la ventana de entrada la define el modelo base TemporalFM, no este repositorio |
| Tipos de cuantizacion | no disponible; los artefactos son parámetros NumPy, no pesos de red neuronal |
| Idiomas soportados | no disponible (tarea de series temporales, sin componente lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | NumPy (library_name: numpy); tamano de repo 0,0 GB |

## Arquitectura y entrenamiento

El componente publicado no es una red neuronal sino una capa de post-procesado estadístico. La política aplica correcciones de residuo conformal de forma condicional: se calcula un residuo por cada combinación de serie y horizonte de predicción, y se aplica sobre los cuantiles ya emitidos por el modelo TemporalFM congelado. El modelo base no se reentrena ni se modifica; el repositorio solo contiene la política de corrección. El checkpoint tiene SHA-256 `6504735a992c7f61777d51a99c6d1eaa66b4a9c537ade3cc5d29bbb4a10d5bbe`, lo que permite verificar la integridad del artefacto.

El entrenamiento se describe como "train-only", es decir, la política se ajusta únicamente sobre la partición de entrenamiento, y la selección de candidatos se realiza sobre una partición de validación cronológica. La cola de test de ETTh1 no se toca hasta la puntuación final, lo que evita el sesgo de selección sobre test. Los datos de origen son 17.420 filas del conjunto ETTh1 real, publicado bajo CC-BY-4.0. No se especifica el número de tokens ni de épocas, ni si hubo optimización por gradiente; por la naturaleza del método, cabe esperar un cálculo analítico de cuantiles de residuo, aunque esto no se detalla en la información disponible. El autor reporta que todas las puertas serie/horizonte pasaron (`True`), que la retención de OT pasó (`True`) y que la verificación fresca pasó (`PASS`).

## Capacidades

- Pronóstico probabilístico de series temporales: emite intervalos de predicción calibrados por serie y horizonte, corrigiendo los cuantiles del modelo base congelado.
- Corrección condicional por serie y horizonte: la política no aplica un factor global, sino un residuo específico para cada combinación serie-horizonte.
- Evaluación con métricas de pronóstico: MAE mediano y pinball loss, con comparación directa frente al modelo congelado.
- Verificación de integridad del artefacto mediante SHA-256 del checkpoint.
- Protocolo de evaluación cronológica con separación estricta entre validación y test.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un artefacto de pronóstico numérico, no un modelo de lenguaje.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Calibración de intervalos de predicción en demanda energética: sobre un modelo base de pronóstico de carga, la política corrige los cuantiles por cada serie (por ejemplo, subestaciones) y horizonte, reduciendo el pinball loss en los horizontes donde el modelo congelado está mal calibrado.
- Post-procesado de pronósticos meteorológicos por estación: cada estación y cada horizonte recibe su propio residuo conformal, lo que permite ajustar la incertidumbre sin reentrenar el modelo meteorológico subyacente.
- Ajuste de pronósticos de ventas por producto y horizonte semanal: la corrección condicional por serie evita que un factor global sobrerrecalibre productos con alta y baja volatilidad por igual.
- Evaluación metodológica de técnicas de calibración conformal: el repositorio sirve como referencia reproducible para comparar políticas de residuo condicional frente a calibración global sobre ETTh1.
- Integración en pipelines de MLOps de pronóstico: al ser parámetros NumPy de pequeno tamano, la política se carga y aplica en inferencia sin necesidad de GPU ni de framework de deep learning.
- Auditoría de cobertura de intervalos en producción: la política puede aplicarse como capa de verificación para detectar series donde la cobertura empírica se desvía de la nominal antes de desplegar pronósticos.
- Reproducción de experimentos académicos: el SHA-256 del checkpoint y el identificador de experimento (`temporalfm-conditional-conformal-residual-1796299256`) permiten replicar la puntuación reportada sobre ETTh1.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor sobre la cola de test de ETTh1, comparando la política candidata con el modelo TemporalFM congelado.

| Metrica | Modelo congelado | Candidato | Ganancia |
|---|---|---|---|
| MAE mediano | 0,479590 | 0,461803 | 0,017787 |
| Pinball loss | 0,174680 | 0,157176 | 0,017504 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros métodos de calibración conformal.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los artefactos son parámetros NumPy de un repositorio de 0,0 GB y se ejecutan en CPU.
- GPU recomendadas: ninguna; la política de residuos no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el cálculo se reduce a operaciones vectoriales NumPy sobre los cuantiles emitidos por el modelo base.
- Opciones de despliegue: carga directa con NumPy en Python; no requiere vLLM, llama.cpp, Ollama ni TGI. El modelo base TemporalFM, si se usa, sí requeriría su propio stack de inferencia, no descrito en la información disponible.
- Latencia y throughput: no disponibles; dependen del coste de aplicar la corrección sobre los cuantiles, que por la naturaleza del método es despreciable frente a la inferencia del modelo base.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros métodos de calibración conformal para series temporales ni modelos de pronóstico comparables con los que contrastar parámetros, contexto, rendimiento o licencia. El único punto de comparación interno es el modelo TemporalFM congelado, ya recogido en la tabla de benchmarks.

## Limitaciones y advertencias

- Evidencia acotada: los resultados se limitan a ETTh1 y a 17.420 filas; el propio autor advierte que no constituyen una garantía universal de pronóstico, cobertura o seguridad.
- Naturaleza experimental: el repositorio se etiqueta como `experimental` y la aplicación insignia congelada permanece sin cambios; no debe tratarse como un reemplazo de producción.
- Sin datos de sesgo: no se reportan análisis de sesgo, aunque al operar sobre series numéricas el riesgo de sesgo lingüístico o social no aplica del mismo modo.
- Riesgo de sobreajuste a la partición de validación: la selección de candidatos se hizo sobre validación cronológica; la ganancia en test es modesta (0,017787 de MAE) y podría no transferirse a otros conjuntos o dominios.
- Dependencia del modelo base: la política solo corrige los cuantiles del TemporalFM congelado; no mejora la capacidad predictiva del modelo subyacente ni sustituye su entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse las condiciones de atribución al autor y al conjunto ETTh1 original.
- Sin soporte multilingüe ni de texto: no es adecuado para tareas de generación, razonamiento o agentes.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/temporalfm-conditional-conformal-residual-experimental
- Historial de investigación (Space): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab
