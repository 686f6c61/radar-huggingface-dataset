# junidude14/PBISC

## Resumen

PBISC es un modelo de difusión publicado por el usuario junidude14 en Hugging Face, orientado a datos de biología computacional: concretamente a secuencias de ARN de célula única (single-cell RNA-seq) y de ARN masivo (bulk RNA-seq). Se distribuye en formato safetensors con pesos de PyTorch y su repositorio ocupa 365,1 GB, lo que indica un modelo de gran tamaño o un conjunto de múltiples checkpoints.

El modelo se acompaña de un dataset propio, `junidude14/PBISC-data`, y se publica bajo licencia Polyform Noncommercial 1.0.0, que restringe el uso comercial. El acceso está restringido (gated): es necesario aceptar las condiciones en la página de Hugging Face antes de descargar los pesos. El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere un proyecto reciente o de nicho.

La relevancia de este tipo de modelos radica en el uso de difusión generativa aplicada a perfiles de expresión génica, una línea de trabajo que busca modelar distribuciones de datos transcriptómicos de alta dimensión para tareas como imputación, generación sintética o análisis de perturbaciones. No obstante, la información pública disponible sobre arquitectura, entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (diffusion), segun los tags del repositorio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio biologico, no linguistico) |
| Licencia | Polyform Noncommercial 1.0.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tamano del repositorio | 365,1 GB |
| Dominio de aplicacion | bulk RNA-seq, single-cell RNA-seq |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

Los tags del repositorio indican que se trata de un modelo de difusión (`diffusion`) implementado en PyTorch y almacenado en safetensors. No se dispone de informacion publica sobre el tipo concreto de red (por ejemplo, si emplea un U-Net, un transformer de difusion o un modelo de flujo), el numero de parametros, el esquema de ruido, el numero de pasos de muestreo ni la funcion objetivo utilizada.

El modelo esta vinculado al dataset `junidude14/PBISC-data`, que presumiblemente constituye los datos de entrenamiento, pero no se han publicado detalles sobre el numero de muestras, la composicion del dataset, el preprocesamiento aplicado a los datos de RNA-seq ni si se emplearon tecnicas de condicionamiento (por ejemplo, condicionamiento por tipo celular, por gen o por lote experimental). Tampoco hay informacion sobre validacion, metricas de evaluacion ni comparaciones con lineas base.

## Capacidades

- Generacion de datos sinteticos en el dominio de expresion genica, segun la naturaleza de difusion del modelo.
- Aplicacion declarada a datos de single-cell RNA-seq y bulk RNA-seq.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso; estas capacidades no aplican a un modelo de difusion biologico.
- No se dispone de informacion sobre capacidades multilingues, vision, audio ni modos de pensamiento.
- No se dispone de informacion sobre API de inferencia, pipeline de Hugging Face ni demos interactivas.

## Casos de uso

- Generacion de perfiles de expresion sinteticos para single-cell RNA-seq: el modelo podria muestrear perfiles de expresion plausibles para aumentar datasets escasos en estudios con pocas celulas, siempre que la calidad de las muestras generadas se valide biologicamente.
- Imputacion de valores ausentes en matrices de expresion: en datos de single-cell con alta tasa de ceros (dropout tecnico), un modelo de difusion entrenado sobre la distribucion de expresion podria estimar valores faltantes condicionados al resto del perfil.
- Aumento de datos para entrenamiento de clasificadores celulares: generar celulas sinteticas de tipos poco representados para equilibrar conjuntos de datos de anotacion de tipos celulares.
- Simulacion de perturbaciones in silico: si el modelo admite condicionamiento, podria explorar respuestas transcriptionales a perturbaciones geneticas o farmacologicas antes de validacion experimental.
- Analisis exploratorio de distribuciones de expresion: usar el modelo como referencia generativa para detectar muestras atipicas o lotes anomalos comparando datos reales con la distribucion aprendida.
- Investigacion metodologica en modelos generativos para biologia: servir como base para estudiar tecnicas de difusion aplicadas a datos de alta dimension y evaluar metricas de fidelidad biologica.

En todos los casos, el uso comercial esta prohibido por la licencia Polyform Noncommercial 1.0.0, por lo que estos escenarios quedan restringidos a investigacion y uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 365,1 GB, lo que sugiere que los pesos completos requieren hardware de gran capacidad (multiples GPU de 80 GB o almacenamiento en disco con carga por capas), pero no se especifica el tamano de un unico checkpoint.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que se necesiten GPU de datacenter (A100, H100) o configuraciones multi-GPU, aunque no hay confirmacion.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio hace poco probable que quepa en una GPU consumer sin cuantizacion o carga parcial.
- Opciones de despliegue: no se documentan. Al ser un modelo de difusion en PyTorch/safetensors, el despliegue requeriria un script de inferencia propio; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de difusion para datos de RNA-seq. Como referencia de categoria, existen trabajos academicos de modelos generativos para single-cell (por ejemplo, enfoques basados en VAE o difusion publicados en literatura), pero no se dispone de datos verificables en la informacion proporcionada para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PBISC (junidude14) | no disponible | no aplica | no disponible | Polyform Noncommercial 1.0.0 | Gated en Hugging Face |
| Alternativas de difusion para single-cell | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay model card detallada, paper, ni documentacion de arquitectura o entrenamiento, lo que impide evaluar la calidad del modelo.
- Licencia Polyform Noncommercial 1.0.0: prohibido el uso comercial sin licencia adicional del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso en pipelines automatizados.
- Riesgo de sesgo en los datos: al entrenarse presumiblemente sobre un dataset biologico concreto (`PBISC-data`), el modelo puede reflejar sesgos de composicion celular, tejido, plataforma de secuenciacion o lote del dataset original.
- Riesgo de generar perfiles de expresion biologicamente no validos: cualquier uso en investigacion requiere validacion experimental o estadistica independiente.
- Sin garantias de soporte ni mantenimiento: 0 descargas y 2 likes indican un proyecto sin comunidad establecida.
- Tamano del repositorio (365,1 GB) muy elevado: implica costes significativos de almacenamiento y descarga.
- No se dispone de informacion sobre limitaciones de contexto o idioma porque el modelo no es linguistico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/junidude14/PBISC
- Dataset asociado: https://huggingface.co/datasets/junidude14/PBISC-data
- Licencia Polyform Noncommercial 1.0.0: https://polyformproject.org/licenses/noncommercial/1.0.0/
