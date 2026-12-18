# Delower/cheaha-wheels

## Resumen

`Delower/cheaha-wheels` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face utilizado como area de almacenamiento temporal (staging) para ruedas de Python (wheels) que faltan en el indice de paquetes del cluster de computacion UAB Cheaha (RC). El proposito declarado por el autor es permitir que los trabajos de SPARCq en Cheaha instalen esas dependencias en tiempo de ejecucion, evitando fallos en la fase de `pip` durante la instalacion de Boltz-2.

El contenido actual es un unico wheel, `fairscale-0.4.13-py3-none-any.whl`, construido localmente a partir del sdist oficial de PyPI (`fairscale-0.4.13.tar.gz`, sha256 `1b797825c427f5dba92253fd0d8daa574e8bd651a2423497775fab1b30cfb768`) sin cambios en el codigo fuente. El wheel resultante tiene sha256 `a90aa52bf1414caa6865ab92e367640090c6e18170ddf1c60665e52d32b5c541`. FairScale es Python puro (su extension CUDA es opcional y no se compila aqui), de ahi el tag `py3-none-any`.

El repositorio no contiene pesos, configuracion de modelo, tokenizer ni codigo de inferencia. No es relevante como modelo evaluable y no debe tratarse como tal; su interes es puramente operativo para reproducibilidad de entornos en el cluster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de paquetes Python, no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha del repo; el wheel redistribuido (FairScale) es BSD (Meta AI) |
| Formato de pesos | No disponible; contiene un wheel Python (`fairscale-0.4.13-py3-none-any.whl`) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene ningun modelo entrenado ni artefactos de aprendizaje automatico. El unico contenido es un wheel de Python generado a partir del sdist oficial de FairScale 0.4.13 publicado en PyPI, sin modificaciones en el codigo fuente. No hay datos de entrenamiento, dataset, proceso de RLHF/DPO ni innovaciones tecnicas que describir.

El wheel esta marcado como `py3-none-any`, lo que indica que es Python puro y no depende de una plataforma concreta; la extension CUDA de FairScale es opcional y no se ha compilado en esta build.

## Capacidades

- No es un modelo de IA: no genera texto, no razona, no ejecuta codigo de inferencia.
- Funciona como dependencia de Python: permite instalar FairScale 0.4.13 en entornos donde el indice de Cheaha no lo ofrece.
- Resuelve un fallo concreto de instalacion: `boltz==2.2.1` depende de FairScale 0.4.13, que en PyPI solo se publica como sdist y no esta en el indice de Cheaha ("from versions: none"), lo que hacia fallar los trabajos de Boltz-2 en la etapa de `pip`.
- Uso previsto: instalacion dentro de un job mediante `pip install https://huggingface.co/Delower/cheaha-wheels/resolve/main/fairscale-0.4.13-py3-none-any.whl`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por no ser un modelo.

## Casos de uso

- Instalacion de Boltz-2 en Cheaha: dentro de un job de SPARCq, ejecutar `pip install` del wheel para satisfacer la dependencia `fairscale==0.4.13` que el indice del cluster no proporciona, evitando el fallo en la fase de resolucion de dependencias.
- Reproducibilidad de entornos cientificos: fijar la version exacta de FairScale mediante el wheel con sha256 conocido, de modo que los jobs puedan reconstruirse de forma determinista.
- Despliegue en clusters sin acceso a PyPI: servir el wheel desde el propio repositorio de Hugging Face como mirror interno cuando el nodo de computo no tiene salida a internet o el indice local esta incompleto.
- Cache de dependencias en pipelines de CI: descargar el wheel una vez y reutilizarlo en sucesivas ejecuciones de integracion continua para reducir tiempos de instalacion.
- Auditoria de cadena de suministro: verificar que el wheel coincide con el sdist oficial de PyPI comparando los sha256 documentados, como control previo a su uso en produccion.
- Plantilla para otros wheels faltantes: reutilizar la estructura del repositorio para alojar otras dependencias ausentes del indice de Cheaha siguiendo el mismo procedimiento de build local desde sdist.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de modelo.
- GPU: no requiere GPU para instalar el wheel (FairScale es Python puro en esta build; la extension CUDA es opcional y no se ha compilado).
- GPU consumer: no aplica.
- Despliegue: instalacion via `pip` en el entorno del job; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no aplica.
- Tamano del repositorio: 0.1 GB segun la ficha de Hugging Face.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo de IA. Como referencia del artefacto redistribuido, FairScale 0.4.13 es una libreria de Meta AI bajo licencia BSD, disponible en PyPI como sdist; este repositorio solo anade un wheel `py3-none-any` construido a partir de ese sdist.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni desplegarse como tal; cualquier uso esperando capacidades de IA es un error de interpretacion.
- Licencia del repositorio no disponible en la ficha; el wheel redistribuido hereda la licencia BSD de FairScale (Meta AI) y se redistribuye sin cambios.
- El wheel solo cubre FairScale 0.4.13 en Python puro; no incluye la extension CUDA opcional, por lo que funciones que dependan de ella no estaran disponibles.
- Dependencia de un unico artefacto: si el repositorio se elimina o cambia, los jobs que apunten a la URL fallaran.
- Riesgo de cadena de suministro: conviene verificar los sha256 documentados (sdist `1b797825c427f5dba92253fd0d8daa574e8bd651a2423497775fab1b30cfb768`, wheel `a90aa52bf1414caa6865ab92e367640090c6e18170ddf1c60665e52d32b5c541`) antes de usarlo en produccion.
- Sin mantenimiento declarado ni versionado formal; el autor lo describe como area de staging.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto o idioma porque no aplica a un paquete Python.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Delower/cheaha-wheels
- Wheel directo: https://huggingface.co/Delower/cheaha-wheels/resolve/main/fairscale-0.4.13-py3-none-any.whl
- FairScale en PyPI: https://pypi.org/project/fairscale/0.4.13/
- Repositorio de FairScale (Meta AI): https://github.com/facebookresearch/fairscale
- Documentacion de Boltz: https://github.com/jwohlwend/boltz
