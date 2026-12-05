# Mitroshenkov87/voxprint-mirror-z-image-turbo

## Resumen

voxprint-mirror-z-image-turbo es un espejo (mirror) sin modificaciones del modelo de difusion texto-a-imagen Tongyi-MAI/Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba). El repositorio lo publica el usuario Mitroshenkov87 como copia de seguridad y fuente de descarga alternativa para su aplicacion VOXPrint AI Canvas. No introduce ningun cambio en los pesos: todos los ficheros son identicos byte a byte al commit `f332072aa78be7aecdf3ee76d5c247082da564a6` del repositorio original, y cada uno incluye un sidecar `.sha256` para verificacion de integridad.

El modelo es un pipeline de difusion texto-a-imagen cargable con la libreria diffusers mediante la clase `ZImagePipeline`. El repositorio pesa 67,7 GB e incluye cuatro componentes: un transformer de difusion (unos 24,6 GB en tres shards safetensors), un text encoder (unos 8 GB en tres shards), un VAE (167 MB) y el tokenizer. El recuento total de parametros reportado en safetensors es de 6.154.908.736 (aproximadamente 6,15 mil millones), que agrega los pesos de todos los componentes del pipeline.

Su relevancia es practica: al ser un espejo verificado de un modelo Apache-2.0, permite a proyectos que dependen de Z-Image-Turbo disponer de una fuente de descarga redundante sin depender de un unico repositorio. Para quien evalue el modelo en si, conviene remitirse siempre al repositorio original de Tongyi-MAI, ya que este espejo no anade documentacion tecnica propia ni assets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion texto-a-imagen (diffusers `ZImagePipeline`): transformer de difusion + text encoder + VAE |
| Parametros totales | 6.154.908.736 (agregado de todos los componentes, dato safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye pesos en safetensors; existe una conversion BF16 del transformer en repositorio aparte) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards con index.json), configuraciones JSON de diffusers |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion condicionado por texto, empaquetado en formato diffusers. Se compone de un transformer de difusion de aproximadamente 24,6 GB repartido en tres shards safetensors, un text encoder de unos 8 GB en tres shards, un VAE de 167 MB y un tokenizer basado en ficheros `vocab.json` y `merges.txt`. La clase de pipeline declarada es `ZImagePipeline`, y la etiqueta de pipeline es text-to-image. El scheduler se define en `scheduler/scheduler_config.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento en la documentacion proporcionada; esa informacion corresponderia a la model card del repositorio original Tongyi-MAI/Z-Image-Turbo, que este espejo no replica. El espejo no incluye el README original ni las imagenes de ejemplo (`assets/`). La unica modificacion asociada al autor es una conversion de dtype BF16 del transformer, publicada en un repositorio separado (voxprint-z-image-turbo-bf16), no incluida aqui.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) mediante el pipeline `ZImagePipeline` de diffusers.
- Carga directa con la libreria diffusers y verificacion de integridad por hash SHA-256 de cada fichero.
- Distribucion como fuente de descarga alternativa para aplicaciones que integren Z-Image-Turbo.
- Soporte de tool calling / function calling: no aplica (modelo de generacion de imagenes).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de sintesis de imagen.

## Casos de uso

- Fuente de descarga redundante: un proyecto que dependa de Z-Image-Turbo puede configurar este repositorio como fallback si el repositorio original no esta disponible, gracias a que los ficheros son identicos byte a byte y verificables por SHA-256.
- Verificacion de integridad en pipelines de CI: los sidecars `.sha256` permiten automatizar la comprobacion de que los pesos descargados no han sido alterados antes de desplegarlos.
- Generacion de imagenes en aplicaciones creativas: integrado via diffusers, sirve para producir ilustraciones o assets visuales a partir de descripciones textuales en herramientas como VOXPrint AI Canvas.
- Prototipado de interfaces texto-a-imagen: desarrolladores que evaluen la clase `ZImagePipeline` pueden usar este espejo para montar entornos de prueba sin tocar el repositorio upstream.
- Despliegue en entornos con espejos internos: organizaciones que replican modelos en su propia infraestructura pueden tomar este repositorio como referencia de estructura y hashes para su copia interna.
- Archivado a largo plazo: al fijar un commit concreto y aportar hashes, el espejo sirve como referencia reproducible para experimentos que necesiten exactamente esa version del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio completo ocupa 67,7 GB y el transformer solo ronda los 24,6 GB en safetensors, por lo que la inferencia en precision completa requiere aceleradores con memoria amplia.
- GPU recomendadas: no disponible en la documentacion; por el tamano del transformer, se orienta a GPU de datacenter (A100, H100) o a consumer GPU de gama alta con cuantizacion, aunque no se confirma ningun requisito concreto.
- Compatibilidad con consumer GPU: no disponible; existe una conversion BF16 del transformer en repositorio separado que puede reducir requisitos de memoria frente a precision completa.
- Opciones de despliegue: diffusers (`ZImagePipeline`) es la via documentada; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a este pipeline de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| voxprint-mirror-z-image-turbo | 6.154.908.736 (agregado) | no disponible | Apache-2.0 | Espejo sin modificaciones de Z-Image-Turbo |
| Tongyi-MAI/Z-Image-Turbo (original) | no disponible en la informacion | no disponible | Apache-2.0 | Repositorio upstream; incluye README y assets |
| Mitroshenkov87/voxprint-z-image-turbo-bf16 | no disponible | no disponible | no disponible | Conversion BF16 del transformer del mismo autor |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo: no anade mejoras, correcciones ni documentacion tecnica respecto al original; cualquier duda sobre entrenamiento o comportamiento debe consultarse en Tongyi-MAI/Z-Image-Turbo.
- No incluye el README original ni las imagenes de ejemplo, por lo que la model card upstream no esta disponible aqui.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de generacion de imagenes, es esperable que herede los sesgos de sus datos de entrenamiento, pero no se documentan.
- Riesgo de alucinacion visual (contenido generado que no se corresponde con el prompt): no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el autor del espejo declara no estar afiliado a Tongyi-MAI/Alibaba; los derechos del modelo pertenecen al desarrollador original.
- Para produccion, conviene fijar el commit y verificar los hashes SHA-256 antes de desplegar, y valorar la conversion BF16 si la memoria es limitada.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Mitroshenkov87/voxprint-mirror-z-image-turbo
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Conversion BF16 del transformer: https://huggingface.co/Mitroshenkov87/voxprint-z-image-turbo-bf16
- Proyecto VOXPrint AI Canvas: https://github.com/Mitroshenkov87/voxprint-canvas
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
