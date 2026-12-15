# mobilint/botnet26t_256_c1_in1k

## Resumen

`botnet26t_256_c1_in1k` es una publicacion de Mobilint de un checkpoint de clasificacion de imagenes derivado del modelo `botnet26t_256.c1_in1k` de la libreria `timm` (PyTorch Image Models), empaquetado en formato MXQv7 para su despliegue en el runtime `aries-rb` de Mobilint. No es un modelo de lenguaje: es una red convolucional de vision entrenada sobre ImageNet-1k con resolucion de entrada de 256x256, orientada a tareas de clasificacion de imagenes en 1.000 clases.

El checkpoint original proviene del repositorio oficial de `timm`, con licencia Apache-2.0, y esta publicacion conserva esa licencia. El valor practico de esta ficha radica en que Mobilint proporciona un artefacto ya compilado y verificado para su toolchain, con metricas de retencion de precision tras la conversion, lo que permite integrar el modelo en pipelines de inferencia sobre hardware o runtime especificos de Mobilint sin recompilar desde PyTorch.

La relevancia actual es limitada pero concreta: se trata de una variante de despliegue de un modelo de vision consolidado, con una precision top-1 verificada de 0,79204 sobre las 50.000 muestras de validacion de ImageNet y una retencion del 99,93 % respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BotNet (red convolucional con atencion por bloques, familia ResNet-like de `timm`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 256x256) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (tamano 14.214.663 bytes; SHA-256 `c87e4c7680e3e7a3d7b9c69b9e1a51e9a337502c8ff7ae3050029808cd28ce7a`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a BotNet, una familia de redes convolucionales introducida en `timm` que incorpora mecanismos de atencion por bloques sobre un backbone de tipo ResNet. El checkpoint original es `botnet26t_256.c1_in1k`, entrenado sobre ImageNet-1k a resolucion 256x256. No se dispone en la informacion proporcionada de datos sobre el numero de tokens, composicion del dataset mas alla de ImageNet-1k, ni sobre tecnicas de regularizacion o aumento de datos empleadas en el entrenamiento original.

La publicacion de Mobilint no reentrena el modelo: convierte el checkpoint de `timm` a su formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1) y verifica la precision resultante. El artefacto se almacena en la carpeta `aries-rb/` y admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que corresponden a esquemas de compilacion y paralelismo del runtime de Mobilint. La retencion de precision top-1 tras la conversion es del 99,9268 %, lo que indica una perdida minima respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes de entrada de 256x256 pixeles.
- Ejecucion en cuatro modos de compilacion del runtime `aries-rb` (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de pensamiento ni de etiquetas think.
- No incluye capacidades de deteccion, segmentacion ni descripcion de imagenes: unicamente etiquetado de clase unica.

## Casos de uso

- Clasificacion de imagenes en produccion sobre runtime Mobilint: el artefacto MXQv7 ya compilado permite desplegar el modelo en el runtime `aries-rb` sin pasar por PyTorch, reduciendo la huella de dependencias y el tiempo de arranque en entornos de inferencia embebidos o acelerados.
- Filtrado y moderacion de contenido visual: con una precision top-1 de 0,79204 sobre ImageNet, el modelo puede actuar como primer nivel de cribado para descartar o etiquetar categorias genericas antes de pasar a un modelo mas costoso.
- Etiquetado automatico de datasets: util para preanotar grandes volumenes de imagenes con clases de ImageNet y acelerar la curation de conjuntos de datos, revisando despues las predicciones de baja confianza.
- Clasificacion en el borde (edge) con hardware Movilint: los modos `global4` y `global8` permiten ajustar el esquema de ejecucion al presupuesto de recursos del dispositivo, algo relevante en camaras, kioscos o equipos industriales.
- Verificacion de pipelines de conversion: el JSON de release check con hashes de datos y de anotaciones sirve como referencia reproducible para validar que una nueva compilacion o cuantizacion mantiene la precision esperada.
- Benchmark interno de runtime: al ser un modelo pequeno y bien conocido, es adecuado como caso de prueba para medir latencia y throughput del runtime `aries-rb` frente a implementaciones de referencia en ONNX o PyTorch.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,79204 | ImageNet (validacion) | 50.000 |
| Retencion top-1 tras conversion | 99,9268 % | ImageNet (validacion) | 50.000 |

Datos procedentes del release check 1.5.1, run `20261205T111608Z-eac3db18`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de top-5, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 14.214.663 bytes (aproximadamente 13,6 MiB), por lo que la huella de pesos es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta orientado al runtime `aries-rb` de Mobilint, por lo que el hardware objetivo son las plataformas soportadas por dicho runtime.
- Cabe en GPU consumer: si, dado el tamano del artefacto (unos 14 MB), es compatible con cualquier GPU con al menos unos cientos de MB de VRAM libre, aunque la ejecucion concreta depende del soporte de MXQv7 en el runtime.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de imagenes de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| botnet26t_256_c1_in1k (esta publicacion) | no disponible | 256x256 | 0,79204 (verificado en MXQv7) | Apache-2.0 | MXQv7 |
| botnet26t_256.c1_in1k (timm, upstream) | no disponible | 256x256 | no disponible en la informacion | Apache-2.0 | PyTorch/safetensors (no confirmado) |
| Otras variantes BotNet de timm | no disponible | variable | no disponible en la informacion | Apache-2.0 | PyTorch |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas concretas como ResNet-50, EfficientNet o ConvNeXt; se indica "no disponible" para esos valores.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en 1.000 clases de ImageNet; no genera texto ni descripciones y no debe usarse para tareas fuera de ese dominio.
- Riesgo de alucinacion en el sentido de etiquetas incorrectas: como cualquier clasificador, puede asignar una clase de ImageNet a imagenes que no pertenecen a ninguna de las 1.000 categorias, con confianza alta.
- Sesgos heredados de ImageNet-1k: el conjunto de entrenamiento tiene una distribucion de clases y dominios concreta, lo que puede degradar el rendimiento en imagenes fuera de esa distribucion (iluminacion, dominios medicos, satelite, etc.).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del codigo de `timm` y la del checkpoint son ambas Apache-2.0 y que la publicacion no concede derechos adicionales; no se registraron terminos especificos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Dependencia del runtime `aries-rb` y del formato MXQv7: el artefacto no es directamente consumible por frameworks estandar como PyTorch u ONNX Runtime sin el toolchain de Mobilint.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; se trata de una publicacion muy reciente y sin validacion comunitaria.
- No se proporcionan datos de top-5, calibracion ni comportamiento en dominios desplazados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/botnet26t_256_c1_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/botnet26t_256.c1_in1k/blob/bd077e270b36effa0c669d03cd0e08bd534b14da/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/botnet26t_256_c1_in1k
