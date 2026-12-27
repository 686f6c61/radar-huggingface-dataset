# Jetzu77/BSCCM

## Resumen

BSCCM (siglas no desarrolladas en la informacion disponible) es un modelo de aprendizaje profundo auto-supervisado orientado a microscopia de celulas individuales y hematologia *label-free*, publicado por el usuario Jetzu77 en Hugging Face el 24 de noviembre de 2026. El modelo se distribuye en formato PyTorch con pesos safetensors y un repositorio de 44,3 GB, lo que sugiere una arquitectura de gran tamano, aunque no se especifica el numero exacto de parametros. Su proposito es representar celulas individuales captadas mediante microscopia sin marcado para tareas de biologia celular y hematologia, con enfasis declarado en la generalizacion entre instrumentos de captura (*cross-instrument*).

La relevancia del modelo radica en la combinacion de auto-supervision (no requiere etiquetas manuales, costosas en microscopia clinica) y transferencia entre distintos equipos de imagen, un problema habitual cuando un modelo entrenado en un microscopio concreto se degrada al aplicarse sobre datos de otro laboratorio. Sin embargo, la ficha tecnica disponible es minima: el modelo esta en acceso restringido (gated), no declara idiomas ni licencia estandar (figura como "other"), no tiene descargas ni interacciones registradas y no se han publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se infiere red neuronal profunda auto-supervisada; familia concreta no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | other (licencia personalizada; terminos no detallados en la informacion) |
| Formato de pesos | safetensors (repositorio PyTorch) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los tags indican que se trata de un modelo PyTorch con pesos safetensors entrenado mediante aprendizaje auto-supervisado (*self-supervised*) sobre datos de microscopia de celulas individuales. El etiquetado incluye *biology*, *microscopy*, *hematology*, *single-cell*, *label-free* y *cross-instrument*, lo que indica que el entrenamiento usa imagenes de celulas sin marcaje fluorescente o quimico y que el modelo esta disenado para mantener rendimiento cuando cambia el instrumento de adquisicion.

No se proporcionan datos sobre el numero de imagenes o tokens de entrenamiento, la composicion del dataset, si hubo ajuste fino supervisado posterior, ni innovaciones tecnicas como atencion lineal, decodificacion especulativa u objetivo de entrenamiento concreto (por ejemplo, enmascaramiento contrastivo o prediccion de particulas). Toda esta informacion debe consultarse en la model card una vez aceptado el acceso restringido.

## Capacidades

- Extraccion de representaciones de celulas individuales a partir de imagenes de microscopia *label-free*.
- Aprendizaje auto-supervisado: capacidad declarada de entrenar sin etiquetas manuales.
- Generalizacion entre instrumentos de microscopia (*cross-instrument*).
- Aplicabilidad a hematologia, segun los tags declarados.
- Generacion de texto: no disponible.
- Razonamiento matematico o de codigo: no disponible.
- Soporte de tool calling y function calling: no disponible.
- Capacidades agenticas y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision general (VQA, descripcion de imagenes): no disponibles; el dominio es microscopia celular.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Analisis de frotis sanguineos sin tincion: BSCCM podria extraer representaciones de celulas sanguineas a partir de imagenes de microscopia *label-free*, evitando el coste y el tiempo de la tincion clasica. Es adecuado por sus tags de hematologia y *label-free*, aunque el rendimiento real no esta documentado.
- Clasificacion y agrupamiento no supervisado de poblaciones celulares: las representaciones auto-supervisadas pueden usarse para agrupar tipos celulares en estudios exploratorios sin etiquetas, algo coherente con su enfasis en auto-supervision.
- Transferencia entre equipos de laboratorio: en un entorno donde un microscopio nuevo produce imagenes con distribucion distinta, el modelo *cross-instrument* evitria reentrenar desde cero. Es su caracteristica diferencial declarada, si bien no hay benchmarks que la cuantifiquen.
- Control de calidad de imagenes de microscopia: deteccion de lotes o imagenes atipicos mediante la comparacion de representaciones embedidas, util en pipelines de adquisicion de alto rendimiento.
- Investigacion en biologia computacional: generacion de *embeddings* de celulas individuales para analisis posteriores (clustering, reduccion de dimensionalidad) en estudios de biologia celular.
- Desarrollo de modelos derivados: uso como inicializacion (*pretraining checkpoint*) para ajuste fino en tareas especificas de microscopia, aprovechando la naturaleza auto-supervisada del entrenamiento base.
- Procesamiento en pipelines de cribado de farmacos: analisis automatico de imagenes de celulas tratadas, aunque la falta de informacion sobre latencia y precisión impide estimar su viabilidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 44,3 GB, pero se desconoce si incluye un unico checkpoint, varios pesos o datos auxiliares; sin numero de parametros no puede estimarse la VRAM necesaria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no puede confirmarse si cabe en RTX 4090 (24 GB) o inferiores.
- Opciones de despliegue: no se indican herramientas compatibles. El uso de PyTorch y safetensors permite en principio cargar los pesos con frameworks estandar, pero no hay documentacion sobre vLLM, llama.cpp, Ollama o TGI (ademas, estos ultimos orientados a modelos de lenguaje y probablemente no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye benchmarks ni referencias a modelos comparables de microscopia auto-supervisada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jetzu77/BSCCM | No disponible | No disponible | No disponible | other | Acceso restringido (gated) |
| Alternativas de microscopia auto-supervisada | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es *gated* y exige aceptar condiciones antes de descargarlo; esto limita la evaluacion y reproducibilidad inmediata.
- Licencia "other": la licencia personalizada puede incluir restricciones de uso comercial, redistribucion o atribucion no detalladas en la informacion disponible; debe revisarse antes de cualquier despliegue.
- Ausencia de benchmarks y de model card publica: no hay evidencia cuantitativa del rendimiento en clasificacion celular, generalizacion entre instrumentos ni robustez.
- Sin descargas ni interacciones registradas, el modelo no cuenta con validacion por parte de la comunidad.
- Riesgo de sesgo: no se han documentado las condiciones de adquisicion (tipos de microscopio, magnitudes de aumento, quimicas de preparacion), lo que puede provocar sesgos hacia los instrumentos y poblaciones celulares representados en los datos de entrenamiento.
- Sin informacion sobre idiomas, por lo que no aplica a tareas textuales.
- En produccion: no existen datos de latencia, estabilidad ni comportamiento ante imagenes fuera de dominio; no debe usarse en entornos clinicos sin validacion externa.
- Riesgo de alucinacion en tareas de clasificacion: al tratarse de un modelo de vision auto-supervisado, cualquier afirmacion sobre rendimiento diagnostico exige evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jetzu77/BSCCM
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
