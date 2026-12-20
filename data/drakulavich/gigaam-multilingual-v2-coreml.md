# drakulavich/gigaam-multilingual-v2-coreml

## Resumen

`drakulavich/gigaam-multilingual-v2-coreml` es una conversión a Core ML del encoder int8 del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, originalmente desarrollado por el equipo de Sber (ai-sage). El repositorio empaqueta cinco etapas compiladas (`stage-00.mlmodelc` a `stage-04.mlmodelc`) para que el kit de voz `kesha-voice-kit` pueda transcribir audio en Macs con Apple Silicon sin necesidad de compilar nada durante la instalación.

El modelo cubre 22 idiomas (ruso, inglés, kazajo, kirguís, uzbeco, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro) y se distribuye bajo licencia MIT. No es una publicación oficial de los autores de GigaAM ni del autor de la conversión original, según advierte la propia model card.

Su relevancia radica en ofrecer una vía de despliegue local y eficiente en hardware Apple para un modelo ASR multilingüe de calidad, con pesos int8 y etapas precompiladas que reducen la fricción de integración en aplicaciones de voz de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de GigaAM Multilingual v2 (conversión Core ML, 5 etapas secuenciales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de 512, 1.024, 2.048 y 3.072 frames mel según función) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | 22: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | Core ML (`mlmodelc` compilado, 5 etapas) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original ni los datos de entrenamiento. Lo que se documenta es la estructura de la conversión: cinco etapas encadenadas, cada una con cuatro funciones que comparten pesos (`short`, `main`, `medium`, `long`) para 512, 1.024, 2.048 y 3.072 frames mel respectivamente, seleccionables mediante `MLModelConfiguration.functionName` (requiere macOS 15).

Las entradas de cada etapa son `features` con forma `[1, 64, F]`, `mask` con forma `[1, F]` y `lang` con forma `[1, 128]` (una fila de `languages.f32`, con 22 filas de 128 valores fp32). La salida es `encoded` con forma `[1, 1024, F/4]`. La etapa 1 es numéricamente sensible y debe ejecutarse en CPU. La compilación no altera los pesos: cada `weights/weight.bin` es idéntico byte a byte al del `.mlpackage` de origen.

El preprocesador, el decodificador, el joint y el vocabulario se encuentran en el repositorio complementario `drakulavich/gigaam-multilingual-v2-onnx`.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 22 idiomas.
- Selección dinámica de ventana de audio mediante cuatro funciones (`short`, `main`, `medium`, `long`) para 512, 1.024, 2.048 y 3.072 frames mel.
- Condicionamiento por idioma mediante vector de 128 dimensiones (`languages.f32`).
- Ejecución local en Apple Silicon con Core ML, sin compilación en tiempo de instalación.
- Inferencia cuantizada a int8.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de voz en aplicaciones de escritorio para macOS: el encoder compilado se integra en `kesha-voice-kit` y permite dictado o subtitulado local en Apple Silicon sin dependencias de nube.
- Subtitulado de vídeo multilingüe: con 22 idiomas soportados y ventanas de hasta 3.072 frames mel, el modelo puede transcribir contenido en ruso, inglés, español, alemán, francés y otras lenguas desde una única tubería.
- Asistentes de voz offline: al ejecutarse completamente en local con Core ML, es adecuado para escenarios con requisitos de privacidad donde el audio no debe salir del dispositivo.
- Herramientas de accesibilidad: dictado por voz para usuarios con movilidad reducida en Macs, con latencia baja al no requerir red.
- Anotación y archivado de reuniones: transcripción por lotes de grabaciones en varios idiomas usando las funciones de ventana larga (`medium`, `long`).
- Investigación en ASR: punto de partida para experimentos de reconocimiento de voz en dispositivos Apple con pesos int8 y sin necesidad de recompilar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Macs con chip M). No se documenta soporte para GPU NVIDIA ni CPU x86.
- Sistema operativo: macOS 15 o superior (requerido por `MLModelConfiguration.functionName`); las etapas compiladas en macOS 15 cargan también en macOS 26 según la verificación enlazada.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,8 GB en disco con pesos int8.
- Etapa 1 debe ejecutarse en CPU por sensibilidad numérica.
- Despliegue: Core ML nativo; el resto de componentes (preprocesador, decodificador, joint, vocabulario) están en el repositorio ONNX complementario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| drakulavich/gigaam-multilingual-v2-coreml | no disponible | no disponible | 22 | MIT | Core ML (int8) |
| ai-sage/GigaAM-Multilingual-v2 | no disponible | no disponible | 22 | no disponible | no disponible |
| ilsvls/gigaam-multilingual-v2-int8-coreml | no disponible | no disponible | 22 | no disponible | Core ML (int8, `.mlpackage`) |
| drakulavich/gigaam-multilingual-v2-onnx | no disponible | no disponible | 22 | no disponible | ONNX |

La diferencia principal frente a los repositorios de origen es el formato: este paquete ofrece `.mlmodelc` ya compilado, mientras que `ilsvls/gigaam-multilingual-v2-int8-coreml` distribuye `.mlpackage` sin compilar y `drakulavich/gigaam-multilingual-v2-onnx` cubre el resto de la tubería en ONNX.

## Limitaciones y advertencias

- No es una publicación oficial de los autores de GigaAM ni del autor de la conversión; ninguno de ellos respalda esta copia.
- Solo cubre el encoder: el preprocesador, decodificador, joint y vocabulario deben obtenerse del repositorio ONNX complementario.
- Requiere macOS 15 o superior y hardware Apple Silicon; no es portable a otras plataformas.
- La etapa 1 es numéricamente sensible y debe permanecer en CPU, lo que condiciona el rendimiento.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación en transcripción: no cuantificado en la información disponible.
- Restricciones de licencia: MIT, uso comercial permitido manteniendo el aviso de copyright.
- No se han publicado benchmarks ni mediciones de latencia en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/drakulavich/gigaam-multilingual-v2-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Conversión Core ML de origen: https://huggingface.co/ilsvls/gigaam-multilingual-v2-int8-coreml
- Repositorio ONNX complementario: https://huggingface.co/drakulavich/gigaam-multilingual-v2-onnx
- Kit de voz: https://github.com/drakulavich/kesha-voice-kit
- Verificación de carga en macOS 26: https://github.com/drakulavich/kesha-voice-kit/actions/runs/50569747574
