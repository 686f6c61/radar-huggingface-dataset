# brushpenbob/protoart-studio

## Resumen

Protoart Studio no es un modelo de IA, sino una aplicacion de escritorio para macOS que actua como estudio local de generacion y edicion de imagenes sobre Apple Silicon. El repositorio de Hugging Face aloja unicamente el instalador `.dmg` (version 1.6.35), su checksum SHA-256 y la firma con la que la app verifica sus actualizaciones. El codigo fuente, las notas de version y la documentacion completa estan en GitHub.

La aplicacion integra multiples motores de difusion (MiniMax-H3-Image de 33B en 4-bit, FLUX.2 Klein, Z-Image, Qwen-Image 2.1, Krea 2, FLUX.1, SDXL con variantes Pony/Illustrious/NoobAI, SD 1.5, ERNIE-Image) y ejecuta todo el proceso en local, sin cuenta, sin nube y sin telemetria. Incluye herramientas de generacion texto-a-imagen, imagen-a-imagen, inpainting, ControlNet, LoRAs, embeddings, upscaling, restauracion facial, segmentacion de fondos, rotulacion de comic, relighting con IC-Light y entrenamiento de LoRAs.

Es relevante porque demuestra que es posible orquestar un stack completo de difusion y edicion de imagen en hardware de consumo Apple (desde 8 GB de memoria unificada), con soporte para reutilizar modelos ya descargados por DiffusionBee, ComfyUI, A1111/Forge, InvokeAI y Stability Matrix. La app es open source bajo Apache 2.0, pero los modelos que descarga conservan sus licencias individuales, algunas no comerciales y con restricciones geograficas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion de escritorio (no es un modelo); orquesta motores de difusion latente: MiniMax-H3-Image, FLUX.2 Klein, Z-Image, Qwen-Image 2.1, Krea 2, FLUX.1, SDXL (Pony/Illustrious/NoobAI), SD 1.5, ERNIE-Image |
| Parametros totales | No disponible (depende del motor; MiniMax-H3-Image reportado como 33B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a difusion) |
| Tipos de cuantizacion | 4-bit para MiniMax-H3-Image en Mac; otras cuantizaciones segun motor (no detalladas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (codigo de la app); los modelos descargados mantienen su licencia propia |
| Formato de pesos | `.dmg` (instalador); los pesos de los modelos se descargan dentro de la app (formato no especificado) |

## Arquitectura y entrenamiento

Protoart Studio es una aplicacion nativa para macOS que actua como frontend y orquestador de pipelines de difusion. No entrena un modelo propio: integra motores externos de generacion de imagen y los ejecuta en el GPU de Apple Silicon mediante aceleracion Metal. Para SDXL, Pony, Illustrious y SD 1.5 (con sus LoRAs y ControlNets) reporta una aceleracion de aproximadamente 6-7x en un Mac de 8 GB respecto a la ejecucion en CPU, con un enfoque similar a DiffusionBee. MiniMax-H3-Image se ejecuta cuantizado a 4-bit en el dispositivo.

La app incluye un sistema de extensiones: permite importar workflows de ComfyUI desde GitHub, Codeberg, Hugging Face o Civitai, instalando automaticamente los modelos y LoRAs que falten, y admite add-ons de terceros desde enlaces de GitHub o Codeberg, cada uno en su propio sandbox. Tambien incorpora entrenamiento local de LoRAs y embeddings a partir de un set de imagenes con captioning, con posibilidad de reanudar entrenamientos detenidos. No se detallan en la informacion disponible los datos de entrenamiento de los motores subyacentes ni procesos de RLHF/DPO.

## Capacidades

- Generacion texto-a-imagen con multiples motores (MiniMax-H3-Image, FLUX.2 Klein, Z-Image, Qwen-Image 2.1, Krea 2, FLUX.1, SDXL y variantes, SD 1.5, ERNIE-Image).
- Edicion imagen-a-imagen con instrucciones en lenguaje natural.
- Inpainting, expansion de fondo (outpainting) y ControlNet (pose, dibujo, contornos, profundidad) con biblioteca de poses.
- Uso de LoRAs, embeddings e IP-Adapter (Instant look) para personalizacion.
- Transferencia de estilo, cambios de vestuario por prenda, sustitucion de rostro (HyperSwap), face swap y restauracion facial.
- Rotulacion de comic: fuentes propias, bocadillos de dialogo, pensamiento y grito, efectos de texto (bisel, brillo, degradado, doble contorno), transformacion libre y modos de fusion.
- Herramientas de postproceso: 11 upscalers, eliminacion de objetos, vectorizacion, mapas de profundidad, corte de fondos con BiRefNet o rembg, ajustes fotograficos profesionales.
- Relighting con IC-Light a partir de descripcion textual o imagen de referencia.
- Generacion de patrones sin costuras, texturas y vistas tecnicas.
- Entrenamiento local de LoRAs y embeddings, con reanudacion de entrenamientos.
- Importacion de workflows de ComfyUI e instalacion de add-ons en sandbox.
- Compatibilidad con modelos ya descargados por DiffusionBee, ComfyUI, A1111/Forge, InvokeAI y Stability Matrix.
- Ejecucion 100% local sin cuenta, nube ni telemetria.

## Casos de uso

- Ilustracion y concept art en local: un artista puede generar variaciones de personajes y escenarios con FLUX.2 Klein o SDXL, aplicar LoRAs de estilo y refinar con ControlNet de pose, todo sin enviar material a servicios en la nube.
- Edicion fotografica profesional: retoque de retratos con restauracion facial, cambio de vestuario por prenda, sustitucion de fondo y relighting con IC-Light para igualar la iluminacion de una escena de referencia.
- Produccion de comic y manga: rotulacion integrada con bocadillos, efectos de sonido, fuentes propias y exportacion a `.psd` por capas, lo que permite llevar el resultado a Photoshop o Clip Studio Paint.
- Prototipado de producto y moda: generacion de vistas tecnicas, turnarounds de personaje, hojas de expresiones y development boards para presentar conceptos a clientes.
- Creacion de assets para videojuegos: generacion de texturas, patrones sin costuras, mapas de profundidad y recortes de fondos con BiRefNet para integrarlos en motores como Unity o Unreal.
- Flujos de trabajo reproducibles: importar un workflow de ComfyUI desde Civitai o Hugging Face y replicar exactamente la configuracion de modelo, LoRAs y prompt en la app, con instalacion automatica de dependencias.
- Entrenamiento de estilos propios: construir un dataset con captioning a partir de imagenes de un personaje o marca y entrenar un LoRA en el propio Mac para reutilizarlo en produccion.
- Uso en entornos con requisitos de privacidad: estudios juridicos, medicos o de diseno que no pueden subir imagenes a la nube pueden ejecutar todo el pipeline en un Mac local sin telemetria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento aportada por el autor es que SDXL, Pony, Illustrious y SD 1.5 (con sus LoRAs y ControlNets) se ejecutan en el GPU de Apple con una aceleracion de aproximadamente 6-7x en un Mac de 8 GB en comparacion con la ejecucion en CPU, con un enfoque similar a DiffusionBee.

## Requisitos de hardware

- Mac con Apple Silicon (M1, M2, M3, M4 o superior); los Mac Intel no estan soportados.
- macOS 13 Ventura o superior.
- 8 GB de memoria unificada como minimo funcional; 16 GB o mas recomendado para Krea 2 y flujos con varios motores.
- Espacio en disco: aproximadamente 2 GB para la app, mas 2-13 GB por cada modelo descargado.
- Los modelos, LoRAs e imagenes pueden residir en un disco externo (configurable en Ajustes).
- No se especifican latencias ni throughput por modelo en la informacion disponible.
- Opciones de despliegue: aplicacion de escritorio nativa; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de herramienta).

## Comparativa con modelos similares

| Herramienta | Tipo | Plataforma | Modelos integrados | Licencia | Notas |
|---|---|---|---|---|---|
| Protoart Studio | App de escritorio | macOS Apple Silicon | MiniMax-H3-Image, FLUX.2 Klein, Z-Image, Qwen-Image 2.1, Krea 2, FLUX.1, SDXL, SD 1.5, ERNIE-Image | Apache 2.0 (app); modelos con licencia propia | Enfocada en edicion, comic y entrenamiento de LoRAs; sin telemetria |
| DiffusionBee | App de escritorio | macOS Apple Silicon | SD 1.5, SDXL y derivados | Open source | Referencia citada por el autor en cuanto a aceleracion; menos motores y herramientas |
| ComfyUI | Interfaz de nodos | Multiplataforma (incluido macOS) | Amplio ecosistema de difusion | GPL-3.0 (nucleo) | Mayor flexibilidad y comunidad; curva de aprendizaje mas alta y sin herramientas de comic integradas |
| Draw Things | App de escritorio | macOS e iOS | SD 1.5, SDXL, FLUX y otros | Open source | Alternativa cercana en concepto; no se dispone de comparacion de rendimiento en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo: el repositorio solo contiene el instalador `.dmg`, el checksum y la firma; no hay pesos descargables desde Hugging Face.
- La app no esta notarizada por Apple; el primer arranque requiere abrir manualmente desde Ajustes del Sistema o con clic derecho, lo que puede generar friccion en entornos corporativos gestionados.
- Solo funciona en Apple Silicon; no hay soporte para Intel, Windows ni Linux.
- Los modelos descargados dentro de la app conservan sus licencias individuales; algunos son no comerciales y MiniMax-H3-Image excluye explicitamente su uso en Estados Unidos, Union Europea, Reino Unido y Corea. Es responsabilidad del usuario revisar cada licencia antes de un uso comercial.
- El rendimiento depende del motor y del hardware; en Macs de 8 GB solo son viables los motores ligeros (SD 1.5, SDXL) y con cuantizaciones, mientras que MiniMax-H3-Image de 33B en 4-bit requerira previsiblemente mas memoria.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion subyacentes (manos, texto, coherencia entre elementos), no mitigado de forma especifica por la app.
- La importacion de workflows y add-ons de terceros desde enlaces externos introduce superficie de ataque; aunque se ejecutan en sandbox, conviene verificar el origen.
- No se dispone de informacion sobre sesgos demograficos o culturales de los motores integrados; al depender de modelos de terceros, heredan los sesgos de sus datasets de entrenamiento.
- El proyecto tiene muy poca traccion en Hugging Face (0 descargas, 1 like en el momento de la consulta), por lo que la comunidad y el soporte a largo plazo son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brushpenbob/protoart-studio
- Descargas y notas de version: https://github.com/theprotoart/protoart-studio/releases/latest
- Codigo fuente: https://github.com/theprotoart/protoart-studio
- Avisos de terceros: https://github.com/theprotoart/protoart-studio/blob/main/THIRD_PARTY_NOTICES.md
- Discord: https://discord.gg/zRC6zrufYE
