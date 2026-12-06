# HarrisonPENG/TCP4D-stage1-DROID

## Resumen

TCP4D stage1 DROID es un checkpoint de pesos entrenado de un solo brazo procedente del paso 500.000 del entrenamiento DROID, publicado por el usuario HarrisonPENG en Hugging Face. El modelo se distribuye como pesos safetensors para inferencia o inicializacion, no como un checkpoint completo de entrenamiento (no incluye optimizador, scheduler ni estado de RNG). El repositorio contiene 1.093 claves planas de tensores que coinciden exactamente con la clase `TCP4D(num_arms=1)` del codigo asociado.

El modelo tiene 1.521.672.321 parametros (aproximadamente 1,52 mil millones) y un tamano de repositorio de 6,1 GB, lo que es coherente con pesos en precision de 32 bits o con una mezcla de precisiones. La nomenclatura "TCP4D" sugiere un modelo orientado a control o politica para robotica, y la referencia a "DROID" apunta al conocido dataset de manipulacion robotica DROID, aunque la model card no lo confirma explicitamente. La etiqueta `tcp4d` y la referencia al paper arXiv 2611.23143 son los unicos indicios sobre la arquitectura.

La relevancia de esta publicacion es limitada pero concreta: se trata de un artefacto de investigacion que facilita reproducir la inferencia de la etapa 1 de un pipeline de politica robotica, con verificacion de carga estricta y una muestra de inferencia de 10 fotogramas validada. No hay informacion publica sobre licencia, idiomas ni pipeline, lo que restringe su uso en produccion sin una revision adicional del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `tcp4d`; presumiblemente politica para robotica, sin confirmar) |
| Parametros totales | 1.521.672.321 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,1 GB |
| Numero de tensores | 1.093 claves planas |
| Checkpoint de entrenamiento completo | no (solo pesos de inferencia/inicializacion) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. La model card indica unicamente que las 1.093 claves de tensores coinciden con la clase `TCP4D(num_arms=1)`, lo que implica una politica o modulo con un unico brazo (single-arm) y una organizacion de tensores plana sin prefijos de modulo. El nombre "TCP4D" y la referencia al paper arXiv 2611.23143 son las unicas pistas; no se detalla si se trata de un transformer, una red convolucional, un modelo de difusion de politicas o una arquitectura hibrida.

Respecto al entrenamiento, el checkpoint corresponde al paso 500.000 del entrenamiento DROID. No se especifica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por imitacion. La model card aclara que el directorio contiene pesos para inferencia o inicializacion, no un checkpoint completo para reanudar el entrenamiento original, por lo que no hay informacion sobre el estado del optimizador, el scheduler ni el generador de numeros aleatorios. Se menciona un `conversion_report.json` con la procedencia y el SHA-256 verificado del archivo, lo que aporta trazabilidad sobre la integridad de los pesos.

## Capacidades

- Inferencia de politica de control para un brazo robotico, segun la nomenclatura `TCP4D(num_arms=1)` y el origen DROID.
- Carga estricta verificada: la model card confirma que la carga con `strict=True` y una muestra de inferencia de 10 fotogramas pasaron correctamente.
- Uso como inicializacion para etapas posteriores del pipeline TCP4D.
- Generacion de texto: no disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Reproduccion de experimentos de robotica: el checkpoint permite reproducir la inferencia de la etapa 1 del pipeline TCP4D sobre el dataset DROID, usando `infer_stage1.py` con `--checkpoint checkpoints/TCP4D-stage1-DROID`, lo que facilita la verificacion de resultados publicados.
- Inicializacion de etapas posteriores: al ser pesos de inicializacion, se puede partir de este checkpoint para entrenar variantes con mas brazos o dominios distintos, ahorrando el coste de entrenar desde cero hasta el paso 500.000.
- Evaluacion comparativa de politicas roboticas: sirve como linea base frente a otras politicas entrenadas sobre DROID, siempre que se disponga del codigo de evaluacion del paper.
- Auditoria de integridad de pesos: el `conversion_report.json` con SHA-256 verificado permite validar que los tensores no se han modificado, util en entornos de investigacion con requisitos de reproducibilidad.
- Desarrollo de herramientas de conversion: las 1.093 claves planas sin prefijo facilitan probar utilidades de conversion entre clases y paquetes sin renombrar tensores.
- Docencia e investigacion en aprendizaje por imitacion: el checkpoint es un ejemplo concreto de artefacto intermedio de entrenamiento que se puede inspeccionar para estudiar la evolucion de los pesos a lo largo de 500.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.521.672.321 parametros, en FP32 se requieren aproximadamente 6,1 GB solo para pesos; en FP16/BF16 unos 3,0 GB; en cuantizacion de 8 bits unos 1,5 GB y en 4 bits unos 0,8 GB. No se confirman cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, una GPU con 8-16 GB de VRAM seria suficiente para FP16, pero la model card no especifica requisitos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque no esta confirmado por el autor.
- Opciones de despliegue: la model card solo menciona `infer_stage1.py` con el flag `--checkpoint`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un checkpoint completo de entrenamiento: no contiene optimizador, scheduler ni estado de RNG, por lo que no permite reanudar el entrenamiento original.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribucion; es necesario consultar el paper o contactar con el autor antes de usarlo en produccion.
- Idiomas no disponibles: al tratarse presumiblemente de una politica robotica, las capacidades linguisticas no aplican, pero no hay confirmacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de manipulacion.
- Dependencia de codigo externo: la inferencia requiere `infer_stage1.py` y la clase `TCP4D`, que no se incluyen en el repositorio de pesos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero no hay informacion sobre el comportamiento del modelo en estados fuera de distribucion.
- Sesgos conocidos: no disponible; en robotica, los sesgos del dataset DROID (entornos, objetos y tareas concretas) pueden limitar la generalizacion.
- Trazabilidad parcial: se referencia un `conversion_report.json` con SHA-256, pero no se detalla su contenido en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarrisonPENG/TCP4D-stage1-DROID
- Paper: https://huggingface.co/papers/2611.23143
- Referencia arXiv: arxiv:2611.23143
