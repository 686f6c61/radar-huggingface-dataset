# minhmoi2103/sanitized-but-linkable

## Resumen

El repositorio `minhmoi2103/sanitized-but-linkable` no es un modelo de lenguaje, sino un paquete de checkpoints (pesos de redes neuronales) asociado a un estudio academico de privacidad en radiografias de torax: "Sanitized but still linkable: patient re-identification in chest radiographs under adaptive attackers" (Tran, Tran, Nguyen y Vu, 2026). El autor es minhmoi2103 y el material se distribuye bajo licencia GPL-3.0 con un tamano de repositorio de 6,3 GB.

El contenido resuelve un problema especifico de privacidad medica: evaluar hasta que punto un "sanitizador" de imagenes (un generador que elimina informacion identificativa de una radiografia) sigue permitiendo re-identificar al paciente cuando un atacante adaptativo aplica inversores y verificadores. El repositorio incluye en concreto sanitizadores (`prichexy_net.pth` con mu = 0.01 y `privacy_net.pth` reentrenado para el estudio), inversores U-Net de 32 y 64 canales base, y verificadores de referencia e independientes entrenados sobre distintos tipos de pares de imagenes.

Es relevante ahora porque, aunque el modelo se presenta como anonimizador, los resultados del estudio advierten de que el material sanitizado puede seguir siendo enlazable con el paciente. Esto afecta directamente a quienes despliegan pipelines de anonimizacion de imagenes medicas y necesitan metricas de riesgo de re-identificacion frente a adversarios activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales: sanitizadores (PriCheXy-Net, Privacy-Net) e inversores U-Net de 32 y 64 canales base; verificadores de referencia e independientes |
| Parametros totales | No disponible (solo se indica tamano de repo de 6,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos `.pth`, sin cuantizacion documentada) |
| Idiomas soportados | No disponible (entrada: imagenes de radiografia de torax) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `.pth` (con archivo `SHA256SUMS`) |

## Arquitectura y entrenamiento

El repositorio agrupa varios componentes de una prueba de re-identificacion de pacientes. Los sanitizadores incluyen `prichexy_net.pth`, generador publicado originalmente con PriCheXy-Net (mu = 0.01), y `privacy_net.pth`, reentrenado para este estudio. Los inversores son redes U-Net con 32 canales base (carpeta `standard`) y 64 canales base (carpeta `wide`). Los verificadores se organizan en referencia (`reference`, que parten de los pesos publicados con PriCheXy-Net) e independientes (`independent`, desde una red preentrenada por separado), y se entrenan sobre cuatro tipos de pares: crudos (`raw`), consultas sanitizadas frente a referencias crudas (`direct`), consultas tras el inversor estandar (`inverted`) y consultas tras el inversor ancho (`inverted_wide`).

Todos los modelos se entrenaron en el conjunto NIH ChestX-ray14. Tambien se emplean `blur_2`, `blur_1.5` y `blur_1` como desenfoque gaussiano con esa desviacion estandar en pixeles. Los hashes se fijaron antes de registrar el test en OSF (https://osf.io/pk3yu) y solo cambiaron los nombres de archivo desde entonces. No se documenta en la informacion disponible el numero de parametros, la composicion exacta del dataset de entrenamiento ni detalles de optimizacion.

## Capacidades

- Generacion de imagenes sanitizadas a partir de radiografias de torax para reducir informacion identificativa.
- Inversion de imagenes sanitizadas mediante U-Net (32 y 64 canales base) para estudiar el riesgo de re-identificacion.
- Verificacion de identidad de paciente entre pares de imagenes crudas, sanitizadas o invertidas.
- Evaluacion bajo atacantes adaptativos: comprobar si el sanitizador resiste frente a inversores y verificadores entrenados sobre sus salidas.
- Aplicacion de desenfoque gaussiano con desviaciones estandar de 1, 1,5 y 2 pixeles como linea base de sanitizacion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Evaluacion de privacidad de pipelines de anonimizacion: usar los verificadores y los inversores para medir cuanto riesgo de re-identificacion residual deja un sanitizador antes de desplegarlo.
- Auditoria de un sanitizador propio frente a un atacante adaptativo: entrenar inversores U-Net sobre las salidas del sanitizador y comprobar con los verificadores si la identidad del paciente sigue siendo recuperable.
- Comparacion de lineas base de desenfoque frente a sanitizadores aprendidos: ejecutar `blur_1`, `blur_1.5` y `blur_2` y contrastar el rendimiento de los verificadores en cada caso.
- Investigacion academica en privacidad de imagenes medicas: reproducir la prueba registrada en OSF con los hashes `SHA256SUMS` para validar resultados.
- Desarrollo de protocolos de publicacion de datasets medicos: usar los checkpoints como referencia para estimar el riesgo antes de liberar radiografias.
- Benchmark de metodos de sanitizacion: integrar los verificadores de referencia e independientes para comparar sanitizadores bajo condiciones controladas.
- Formacion y docencia: ilustrar con datos NIH ChestX-ray14 el concepto de re-identificacion vinculable ("linkable") en imagenes sanitizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (por ejemplo, AUC de verificacion ni tasas de re-identificacion) asociadas a estos checkpoints.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Se puede estimar que los inversores U-Net de 32 y 64 canales base y los verificadores son redes de vision de tamano moderado y caben en GPU consumer con 8-16 GB, pero no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada; para entrenamiento e inferencia de U-Net sobre ChestX-ray14 se emplean habitualmente GPU como RTX 3090/4090 o A100.
- Capacidad en GPU consumer: probablemente si para inferencia, segun el tamano reducido de las U-Net; sin cifras confirmadas.
- Opciones de despliegue: inferencia con PyTorch cargando los archivos `.pth`; el codigo de carga esta en https://github.com/minhmoidz/sanitized-but-linkable. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan alternativas comparables en la informacion recibida. Como referencia, el sanitizador PriCheXy-Net original esta en https://github.com/kaipackhaeuser/PriCheXy-Net, pero no hay datos comparativos de rendimiento.

## Limitaciones y advertencias

- Los verificadores estan pensados para medir la proteccion de privacidad de un sanitizador, no para identificar personas; su uso para re-identificacion real puede tener implicaciones legales y eticas.
- La model card advierte de que la sanitizacion puede no impedir la re-identificacion: las imagenes sanitizadas siguen siendo vinculables bajo atacantes adaptativos.
- Licencia GPL-3.0: implica obligaciones de copyleft para obras derivadas; revisar compatibilidad para uso comercial o de producto.
- El repositorio no es un modelo de lenguaje ni tiene pipeline de inferencia estandar; no esperar generacion de texto ni tool calling.
- Datos limitados a NIH ChestX-ray14, lo que restringe la generalizacion a otras modalidades o datasets.
- No se documentan sesgos, riesgos de alucinacion (no aplica a este tipo de modelo) ni restricciones adicionales de uso.
- Tamano de repo de 6,3 GB, a tener en cuenta para descarga y almacenamiento.
- No se documentan parametros, cuantizacion ni requisitos de hardware; cualquier despliegue requiere validacion empírica.

## Enlaces

- Hugging Face: https://huggingface.co/minhmoi2103/sanitized-but-linkable
- Codigo: https://github.com/minhmoidz/sanitized-but-linkable
- PriCheXy-Net original: https://github.com/kaipackhaeuser/PriCheXy-Net
- Registro OSF del test: https://osf.io/pk3yu
