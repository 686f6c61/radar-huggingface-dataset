# GyubeomPark/SubLens

## Resumen

SubLens es un paquete de modelos de traduccion automatica en formato ONNX, cuantizados a int8, derivados de los modelos OPUS-MT del grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. Lo publica el desarrollador GyubeomPark como parte de la aplicacion Android SubLens, orientada a la traduccion de subtitulos en el propio dispositivo. El repositorio incluye dos direcciones de traduccion: ingles a coreano (a partir de `Helsinki-NLP/opus-mt-tc-big-en-ko`) y coreano a ingles (a partir de `Helsinki-NLP/opus-mt-ko-en`).

El problema que resuelve es la traduccion de subtitulos sin conexion y con baja latencia en moviles, evitando enviar texto a servicios en la nube. Para ello se exportan los modelos Marian originales a ONNX, se cuantizan dinamicamente a int8 y se reempaquetan junto con los recursos del tokenizador y un `config.json`. El catalogo `models.json` es el que consume la app para localizar cada paquete.

Se trata de un artefacto de despliegue mas que de un modelo entrenado desde cero: no hay datos de entrenamiento propios ni innovaciones arquitectonicas, sino una conversion y optimizacion de modelos existentes. Su relevancia es practica: demuestra un flujo reproducible para llevar traduccion neuronal Marian a entornos Android con pesos ligeros (repo de 0,4 GB) y licencias permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (ONNX) |
| Idiomas soportados | en, ko |
| Licencia | cc-by-4.0 (paquete); modelo ko-en de origen Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) + tokenizer + `config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder clasico para traduccion automatica neuronal, en la variante OPUS-MT. El paquete en-ko parte de un modelo de mayor tamano (`opus-mt-tc-big-en-ko`), mientras que el ko-en se basa en la variante base (`opus-mt-ko-en`). No se ha realizado entrenamiento adicional: los cambios respecto a los modelos originales son la exportacion a ONNX, la cuantizacion dinamica a int8 y el reempaquetado con los recursos del tokenizador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos detalles corresponden a las model cards originales de OPUS-MT, no incluidas en la informacion proporcionada. La innovacion tecnica destacable es la propia cadena de conversion: separacion en encoder y decoder ONNX, cuantizacion int8 para reducir huella en memoria y empaquetado en zips consumibles por una app Android.

## Capacidades

- Traduccion de texto ingles a coreano y coreano a ingles.
- Ejecucion en el dispositivo mediante runtime ONNX, sin dependencia de servicios en la nube.
- Procesamiento por lotes de segmentos cortos, adecuado para lineas de subtitulo.
- Integracion con un catalogo (`models.json`) que permite a la app seleccionar el paquete segun la direccion de traduccion.
- No incluye soporte de tool calling ni de function calling.
- No incluye capacidades de agente ni razonamiento multi-paso.
- No incluye vision, audio ni modo de razonamiento explicito.
- Cobertura multilingue limitada exclusivamente al par en-ko.

## Casos de uso

- Traduccion de subtitulos en tiempo real en Android: el paquete int8 ONNX se carga en la app y traduce cada linea del subtitulo localmente, evitando latencia de red y costes de API.
- Visualizacion bilingue de contenido en coreano para usuarios angloparlantes: la direccion ko-en permite mostrar subtitulos en ingles sobre video coreano sin conexion.
- Aprendizaje de idiomas: la app puede ofrecer traduccion instantanea de frases y dialogos para practicar coreano o ingles con retroalimentacion inmediata.
- Procesamiento por lotes de archivos de subtitulos (SRT, VTT): un script de escritorio con ONNX Runtime puede traducir ficheros completos sin enviar datos a terceros.
- Entornos con conectividad limitada o requisitos de privacidad: al ejecutarse en local, el texto del usuario no sale del dispositivo, lo que resulta adecuado para contenido sensible.
- Prototipado de pipelines de traduccion embebida: sirve como referencia para exportar y cuantizar otros modelos OPUS-MT a ONNX y desplegarlos en movil.
- Integracion en reproductores de video de terceros: el catalogo `models.json` facilita que otras apps Android descubran y descarguen los paquetes bajo la licencia CC-BY-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al ser modelos Marian cuantizados a int8 y empaquetados en un repo de 0,4 GB, la huella es reducida y apta para memoria unificada de moviles.
- GPU recomendadas: no aplica para el caso de uso principal (Android); en escritorio puede ejecutarse en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con soporte ONNX Runtime, aunque no se especifican requisitos minimos.
- Opciones de despliegue: ONNX Runtime (Android, iOS, escritorio), con posibilidad de conversion adicional a otros runtimes ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SubLens (en-ko) | no disponible | no disponible | en, ko | CC-BY-4.0 | ONNX int8 |
| SubLens (ko-en) | no disponible | no disponible | ko, en | Apache-2.0 (origen) | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-ko | no disponible | no disponible | en, ko | CC-BY-4.0 | safetensors/PyTorch |
| Helsinki-NLP/opus-mt-ko-en | no disponible | no disponible | ko, en | Apache-2.0 | safetensors/PyTorch |

La diferencia principal frente a los modelos OPUS-MT originales es el formato: SubLens ofrece pesos ONNX int8 listos para inferencia en movil, mientras que los originales requieren conversion previa. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo cubre el par en-ko; no traduce a otros idiomas ni desde ellos.
- La cuantizacion int8 puede degradar ligeramente la calidad respecto a los modelos originales en frases ambiguas o terminologia especializada.
- Riesgo de alucinacion y de traducciones literales en jerga, nombres propios o referencias culturales.
- Sin datos publicados sobre sesgos; al derivar de OPUS-MT, hereda los sesgos de los corpus paralelos utilizados por el proyecto original.
- La licencia del paquete es CC-BY-4.0, pero el modelo ko-en de origen es Apache-2.0; conviene revisar las condiciones de cada direccion antes de un uso comercial.
- El repositorio no incluye informacion sobre longitud maxima de secuencia ni sobre el rendimiento en frases largas.
- No hay garantias de mantenimiento ni soporte del autor; el modelo tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/GyubeomPark/SubLens
- Modelo origen en-ko: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ko
- Modelo origen ko-en: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
