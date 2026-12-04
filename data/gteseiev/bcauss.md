# gteseiev/BCAUSS

## Resumen

BCAUSS (Balanced Covariate-Aware Unsupervised Self-Supervised, según la nomenclatura del artículo) es una red neuronal profunda multi-tarea disenada especificamente para la estimacion de efectos de tratamiento causal (causal treatment effect estimation). No es un modelo de lenguaje: es un modelo de investigacion publicado por Gino Tesei, Stefanos Giampanis, Jingpu Shi y Beau Norgeut en el *Journal of Biomedical Informatics* (2023), y su repositorio de Hugging Face contiene el codigo de reproduccion de los experimentos, no pesos preentrenados.

El modelo aborda el problema de la inferencia causal observacional: estimar el efecto de un tratamiento sobre un resultado (por ejemplo, el efecto de visitas domiciliarias de especialistas sobre las puntuaciones cognitivas de infantes prematuros) a partir de datos observacionales donde los grupos tratado y control no son comparables. BCAUSS logra una disimilitud minima entre las distribuciones tratada y no tratada mediante un objetivo auto-supervisado de auto-balanceo de covariables (auto-balancing), combinado con un objetivo de regresion multi-tarea.

La relevancia actual reside en su aplicacion a la investigacion biomedica y epidemiologia computacional, donde la estimacion causal a partir de datos observacionales es un problema abierto. Su implementacion esta basada en TensorFlow y Keras, con licencia MIT, y se distribuye como codigo reproducible sobre el dataset IHDP (Infant Health and Development Program).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda multi-tarea (TensorFlow/Keras) con objetivo auto-supervisado de balanceo de covariables |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de codigo, no de pesos) |

## Arquitectura y entrenamiento

BCAUSS es una red neuronal profunda multi-tarea que aprende representaciones de pacientes de extremo a extremo. Su innovacion tecnica principal es un objetivo auto-supervisado de auto-balanceo (auto-balancing objective) que fuerza a las representaciones aprendidas de los grupos tratado y no tratado a tener una disimilitud minima, mitigando el sesgo de seleccion inherente a los datos observacionales. Este objetivo se combina con un objetivo de regresion (prediccion del resultado) con la misma importancia relativa (ratio 1.0 en la configuracion por defecto).

El entrenamiento utiliza una configuracion comun para todos los experimentos: tasa de aprendizaje 1e-5, activacion ReLU, batch size igual a la longitud del conjunto de entrenamiento, descenso de gradiente estocastico con momentum 0.9, y split de validacion del 22%. El codigo permite reproducir estudios de ablacion variando la funcion de perdida (entropia cruzada binaria con `--use_bce`), el termino de normalizacion dirigido (`--use_targ_term`), el optimizador, la funcion de activacion, el ratio de batch, la importancia del objetivo de balanceo, la tasa de aprendizaje, el momentum y el split de validacion.

Los datos de entrenamiento son el dataset IHDP, generado con el paquete npci (setting A) y descargado de fredjo.com, compuesto por 1000 repeticiones del experimento, cada una con 747 observaciones. Se promedian los resultados sobre 1000 splits train/validacion/test con ratios 70/20/10.

## Capacidades

- Estimacion de efectos de tratamiento causal a partir de datos observacionales.
- Aprendizaje de representaciones de pacientes de extremo a extremo (end-to-end patient representations).
- Balanceo automatico de covariables entre grupos tratado y no tratado mediante objetivo auto-supervisado.
- Prediccion de resultados potenciales (potential outcomes) en el marco de inferencia causal.
- Analisis de ablacion configurable mediante argumentos de linea de comandos.
- Evaluacion de rendimiento sobre el dataset IHDP con `evaluate.py`.
- Visualizacion de las distribuciones tratada y no tratada inducidas por la representacion aprendida (notebook `Learned_Representations.ipynb`).
- No soporta tool calling, agentes, capacidades multilingues ni generacion de texto (no es un modelo linguistico).

## Casos de uso

- **Epidemiologia observacional**: estimar el efecto de una intervencion sanitaria (por ejemplo, visitas domiciliarias) sobre resultados clinicos a partir de registros observacionales, usando el balanceo de covariables para reducir el sesgo de seleccion.
- **Investigacion biomedica reproducible**: reproducir los experimentos del articulo sobre IHDP con el codigo y los scripts proporcionados, sirviendo como linea base para nuevos metodos de inferencia causal.
- **Evaluacion de metodos causales**: utilizar BCAUSS como comparador en estudios de nuevos estimadores de efectos de tratamiento, gracias a su implementacion abierta y configuracion documentada.
- **Analisis de estudios de cohortes**: aplicar el modelo a datos de cohortes donde la asignacion al tratamiento no es aleatoria, aprovechando el objetivo de auto-balanceo para obtener representaciones comparables entre grupos.
- **Docencia en inferencia causal**: emplear el repositorio como material practico en cursos de causalidad y aprendizaje automatico, con scripts de entrenamiento y evaluacion claramente parametrizados.
- **Estudios de ablacion metodologica**: variar optimizador, activacion, tasa de aprendizaje o importancia del objetivo de balanceo para analizar la sensibilidad del modelo, usando los flags documentados en la model card.
- **Investigacion en representaciones de pacientes**: extender el enfoque de representaciones auto-supervisadas balanceadas a otros dominios clinicos con datos tabulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe la metodologia de evaluacion (promedio sobre 1000 splits del dataset IHDP con ratios 70/20/10) y remite al articulo para los resultados, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo opera sobre datos tabulares de 747 observaciones por repeticion; el consumo depende de la implementacion concreta en TensorFlow).
- GPU recomendadas: no disponible. La model card menciona un entorno `env_gpu.yml` para GPUs, lo que indica soporte de aceleracion por GPU, pero no especifica modelos.
- Cabe en GPU consumer: no disponible con los datos proporcionados; dado el caracter tabular del dataset IHDP, es plausible, pero no se confirma.
- Opciones de despliegue: ejecucion directa con TensorFlow/Keras mediante `train.py` y `evaluate.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. BCAUSS pertenece a la categoria de metodos de inferencia causal con redes neuronales (junto a enfoques como TARNet, CFR o Dragonnet), pero no se han incluido datos comparativos en la model card. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso en esos ambitos es inadecuado.
- El repositorio contiene codigo de reproduccion, no pesos preentrenados; no puede usarse como modelo listo para inferencia sin entrenamiento previo.
- Los resultados estan validados unicamente sobre el dataset IHDP (setting A); la generalizacion a otros dominios requiere validacion adicional.
- La estimacion causal a partir de datos observacionales asume supuestos de identificabilidad (no confusos no medidos, positividad, consistencia) que el modelo no puede garantizar.
- Riesgo de sobreajuste a la configuracion de hiperparametros descrita; los autores indican que usan una configuracion comun en lugar de ajuste por experimento.
- No se documentan sesgos conocidos, limitaciones de idioma ni restricciones de licencia mas alla de la licencia MIT, que permite uso comercial con atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso comunitario y mantenimiento.
- La fecha de creacion indicada (2026-12-03) es posterior a la publicacion del articulo (2023); conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gteseiev/BCAUSS
- Articulo (DOI): https://doi.org/10.1016/j.jbi.2023.104339
- Dataset IHDP (fredjo.com): https://www.fredjo.com/
- Paquete npci: https://github.com/vdorie/npci
