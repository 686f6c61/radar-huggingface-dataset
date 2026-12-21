# Mitroshenkov87/meais-mirror-z-image-turbo

## Resumen

meais-mirror-z-image-turbo es un repositorio espejo (mirror) de los componentes compartidos del modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba). El repositorio lo mantiene el usuario Mitroshenkov87 como fuente de descarga para su proyecto MEAIS Chat, e incluye, ademas de los ficheros originales byte a byte identicos al upstream, una compilacion FP8 del transformer y del text encoder en la carpeta `fp8/`.

El modelo subyacente es un pipeline text-to-image de tipo diffusers (`ZImagePipeline`) con arquitectura de transformer de difusion, VAE, text encoder y scheduler. El repo pesa 67,7 GB e incorpora cuantizacion FP8 para reducir el espacio de almacenamiento, mientras que la conversion BF16 del transformer se publica en un repositorio separado. Es relevante porque ofrece una fuente alternativa verificable (con hashes SHA-256 por fichero) del modelo original, util para despliegues que necesitan integridad de ficheros y versiones cuantizadas listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline text-to-image ZImagePipeline) con VAE, text encoder y scheduler |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (carpeta `fp8/`), BF16 (repositorio separado `meais-z-image-turbo-bf16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El pipeline sigue la estructura estandar de diffusers para generacion de imagenes: un transformer de difusion como denoiser, un text encoder para condicionar el prompt, un VAE para decodificar latentes a pixeles y un scheduler que controla el proceso de muestreo. El repositorio espejo incluye los ficheros de configuracion de cada componente (`model_index.json`, `transformer/config.json`, `text_encoder/config.json`, `vae/config.json`, `scheduler/scheduler_config.json`), el tokenizador completo y los pesos del VAE en safetensors (167,7 MB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Turbo" del modelo original sugiere un modelo destilado para inferencia en pocos pasos, pero este dato no esta confirmado en la informacion disponible. La innovacion tecnica de este repositorio concreto es la verificabilidad: cada fichero compartido incluye un sidecar `.sha256` y se documenta el commit exacto del upstream (`f332072aa78be7aecdf3ee76d5c247082da564a6`).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline `ZImagePipeline` de diffusers.
- Componentes de texto: tokenizador y text encoder incluidos para procesar prompts en lenguaje natural.
- Decodificacion de latentes a imagen mediante VAE.
- Control de muestreo mediante scheduler configurable.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Tool calling, agentes, vision, audio o modo thinking: no disponibles; es un modelo exclusivamente de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en aplicaciones de escritorio o chat: el modelo puede integrarse en clientes como MEAIS Chat (para el que fue creado el mirror) como fuente de descarga directa de los componentes del pipeline, con verificacion de integridad mediante los hashes SHA-256 incluidos.
- Despliegue con restricciones de memoria: la compilacion FP8 de `fp8/` reduce el espacio de almacenamiento del transformer y del text encoder, adecuada para entornos donde el peso en disco o la VRAM es limitada.
- Pipelines de difusion con diffusers: al incluir `model_index.json` y las configuraciones de todos los componentes, el repositorio se puede cargar directamente con la libreria diffusers para generar imagenes desde prompts.
- Auditoria y reproducibilidad de modelos: los sidecars `.sha256` y la referencia al commit upstream permiten verificar que los ficheros coinciden con el original, util en entornos con requisitos de trazabilidad o cadena de suministro de modelos.
- Prototipado de aplicaciones creativas: generacion de ilustraciones, conceptos visuales o assets para interfaces a partir de descripciones textuales, usando el scheduler y el VAE incluidos.
- Base para fine-tuning o conversion de precision: al ser un espejo del modelo original con licencia Apache-2.0, sirve como punto de partida para conversiones BF16/FP8 o ajustes posteriores sobre el transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 67,7 GB, pero ese tamano incluye todas las variantes de pesos (originales, FP8 y configuraciones), no solo lo necesario para una inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real del transformer y del text encoder, dato no publicado en esta ficha.
- Opciones de despliegue: diffusers (`ZImagePipeline`), con soporte de pesos FP8 en `fp8/` y BF16 en el repositorio `meais-z-image-turbo-bf16`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a pipelines de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meais-mirror-z-image-turbo | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (mirror) |
| Tongyi-MAI/Z-Image-Turbo (original) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Mitroshenkov87/meais-z-image-turbo-bf16 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo original, ya que no se dispone de datos de parametros ni de benchmarks para comparar con otros modelos text-to-image de la misma categoria.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no esta afiliado a Tongyi-MAI ni a Alibaba, y los derechos del modelo pertenecen a sus autores originales.
- No se incluyen las imagenes de ejemplo (`assets/`) ni el README original del upstream; solo los componentes compartidos y la compilacion FP8.
- Los pesos originales en FP32 del transformer y del text encoder fueron eliminados del repositorio el 2026-12-21, por lo que no estan disponibles en este mirror.
- Riesgo de alucinacion visual y sesgos del modelo original: no se documentan en la informacion disponible, pero son inherentes a los modelos generativos de imagen.
- No se documentan idiomas soportados ni limitaciones de contexto del text encoder.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo original y la atribucion requerida.
- Para produccion, verificar la integridad de los ficheros con los sidecars `.sha256` antes de desplegar, dado que se trata de un mirror de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mitroshenkov87/meais-mirror-z-image-turbo
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Conversion BF16 del transformer: https://huggingface.co/Mitroshenkov87/meais-z-image-turbo-bf16
- Proyecto MEAIS Chat: https://github.com/Mitroshenkov87/meais-chat
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
