# fushengji/lite-avatar-wasm

## Resumen

LiteAvatar WASM es un conjunto de pesos ONNX publicados por el desarrollador fushengji para ejecutar en el navegador una adaptación del pipeline de animación facial LiteAvatar, originalmente desarrollado por HumanAIGC. El modelo convierte audio de voz en parámetros de movimiento facial para generar un avatar parlante sincronizado, y lo hace integramente en el cliente mediante ONNX Runtime Web con backend WebAssembly, sin necesidad de servidor de inferencia.

El repositorio contiene dos artefactos principales: un export FP32 del encoder de Paraformer (633 MB) que extrae características ocultas del habla, y un modelo audio-a-boca (184 MB) que predice los parámetros de movimiento de la boca. En total, unos 817 MB de pesos. No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general, sino de un componente especializado dentro de una cadena de animación de avatares 2D/3D.

Su relevancia actual reside en la posibilidad de desplegar animación de avatares con sincronización labial sin infraestructura GPU en el servidor: todo el cómputo ocurre en el navegador del usuario. La licencia MIT y el formato ONNX facilitan su integración en aplicaciones web, aunque el proyecto depende de assets adicionales (encoder y decoder del avatar, muestras) alojados en el repositorio de código fuente y no en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: encoder Paraformer (reconocimiento de voz) exportado a ONNX + modelo audio-a-boca para predicción de parámetros faciales |
| Parametros totales | No disponible (el repo indica tamaños de fichero, no recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de audio con longitud fija de 150 frames de características en el export de Paraformer |
| Tipos de cuantizacion | No disponible; los pesos publicados son FP32 |
| Idiomas soportados | No disponible (el frontend Paraformer/FunASR suele cubrir chino e inglés, pero la model card no lo especifica) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime Web / WebAssembly) |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo de texto, sino una cadena de dos modelos especializados. La primera etapa es un encoder Paraformer, procedente del ecosistema FunASR de ModelScope, exportado a ONNX en FP32 (633 MB) y con una longitud de entrada fija de 150 frames de características. Su función es producir representaciones ocultas del audio de entrada. La segunda etapa, `model_1.onnx` (184 MB), toma esas características y predice los parámetros de movimiento de la boca que alimentan al renderizador del avatar.

La adaptación al navegador reutiliza componentes preentrenados de LiteAvatar e implementa el frontend de audio Paraformer en JavaScript. No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF/DPO (no procede en este tipo de modelo). La innovación técnica destacable es el propio port a WebAssembly: la inferencia se ejecuta en el cliente mediante ONNX Runtime Web, lo que elimina la dependencia de servidores GPU para la animación.

## Capacidades

- Conversión de audio de voz en animación facial sincronizada (audio-driven talking head).
- Extracción de características del habla mediante encoder Paraformer exportado a ONNX.
- Predicción de parámetros de movimiento de boca a partir de características de audio.
- Inferencia en el navegador con ONNX Runtime Web y backend WebAssembly, sin servidor.
- Entrada de audio recomendada en WAV a 16 kHz; admite audio de muestra o audio propio del usuario.
- No incluye generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingües específicas.
- No incluye visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Avatares de atención al cliente en web: integrar el pipeline en una página para que un avatar responda con sincronización labial a la voz del usuario, ejecutando la inferencia en el navegador y evitando costes de GPU en servidor.
- Asistentes virtuales embebidos: añadir una cara animada a un chatbot ya existente en el frontend, usando el audio sintetizado por un TTS del lado cliente como entrada del modelo audio-a-boca.
- Demostraciones y prototipos de investigación: validar pipelines de talking-head sin montar infraestructura, gracias a que los pesos ONNX se descargan y ejecutan directamente en el navegador.
- Contenido educativo interactivo: tutores virtuales que pronuncian lecciones con animación facial sincronizada, con el audio procesado localmente en el dispositivo del estudiante.
- Accesibilidad: avatares que acompañan la reproducción de audio para usuarios con dificultades auditivas, generando movimiento labial coherente con la locución.
- Aplicaciones de privacidad sensible: procesamiento de voz íntegramente en el cliente, sin enviar audio a servidores externos, adecuado para entornos con requisitos de confidencialidad.
- Integración en frameworks web: empaquetar los pesos ONNX en una aplicación JavaScript/TypeScript que use ONNX Runtime Web para animar avatares en tiempo de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el tiempo de descarga inicial, el uso de memoria y la velocidad de generación dependen del dispositivo y del navegador, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; la inferencia corre en CPU/GPU del navegador vía WebAssembly, por lo que el requisito es memoria RAM del dispositivo cliente.
- Memoria: los pesos suman unos 817 MB (633 MB + 184 MB), que deben descargarse y mantenerse en memoria durante la ejecución; se recomienda un dispositivo con al menos 2-3 GB de RAM libre para el navegador.
- GPU recomendadas: no aplica; el backend es WebAssembly (CPU). No se documenta aceleración WebGPU.
- ¿Cabe en GPU de consumo? No aplica: no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime Web con backend WebAssembly; servidor HTTP estático para servir la aplicación y los pesos; descarga de pesos mediante Hugging Face CLI (`hf download`).
- Latencia y throughput: no disponibles; dependen del dispositivo y del navegador según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiteAvatar WASM (este) | Animación audio-a-cara, ONNX/WASM | ~817 MB de pesos | Entrada fija de 150 frames | MIT | Hugging Face + demo web |
| LiteAvatar original (HumanAIGC) | Animación audio-a-cara | No disponible | No disponible | No disponible en la información | GitHub |
| Alternativas de talking-head (p. ej. SadTalker, Wav2Lip) | Animación audio-a-cara | No disponible en la información | No disponible | No disponible en la información | Repositorios públicos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El export de Paraformer usa una longitud de entrada fija de 150 frames de características, lo que limita la duración de audio procesable por fragmento.
- El tiempo de descarga inicial (unos 817 MB), el uso de memoria y la velocidad de generación dependen del dispositivo y del navegador; en equipos modestos puede ser lento.
- El pipeline completo requiere assets adicionales (encoder y decoder del avatar, muestras) alojados en el repositorio de código fuente, no en Hugging Face; sin ellos los dos pesos no bastan.
- No se documentan sesgos, pero al derivar de Paraformer/FunASR puede heredar sesgos del corpus de entrenamiento original en cuanto a idioma y acento.
- Riesgo de alucinación no aplica en el sentido de texto, pero la predicción de movimiento facial puede desincronizarse con audio ruidoso o de baja calidad.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los componentes upstream (LiteAvatar, Paraformer/FunASR) antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.
- No se especifican idiomas soportados; el rendimiento con voces en castellano no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/fushengji/lite-avatar-wasm
- Demo en navegador: https://fusheng-ji.github.io/lite-avatar-WASM/
- Código fuente y configuración: https://github.com/fusheng-ji/lite-avatar-WASM
- Assets del pipeline (data/preload): https://github.com/fusheng-ji/lite-avatar-WASM/tree/main/data/preload
- LiteAvatar original (HumanAIGC): https://github.com/HumanAIGC/lite-avatar
- Paraformer y FunASR (ModelScope): https://github.com/modelscope/FunASR
- ONNX Runtime Web: https://onnxruntime.ai/docs/get-started/with-javascript/web.html
