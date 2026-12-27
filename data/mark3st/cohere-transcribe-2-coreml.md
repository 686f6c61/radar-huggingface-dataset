# mark3st/cohere-transcribe-2-coreml

## Resumen

Cohere Transcribe 2 CoreML es un repositorio de conversion a CoreML de los modelos de reconocimiento automatico del habla (ASR) Cohere Transcribe 2, publicados por el usuario mark3st. Incluye tres variantes cuantizadas a `int8` pensadas para inferencia en dispositivo (on-device) sobre Apple Silicon, iOS y macOS: una version nano compacta, una version completa multilingue y una variante afinada para japones.

El modelo base es de CohereLabs y resuelve la transcripcion de audio a texto con arquitectura encoder-decoder (24 a 48 capas de encoder y 4 a 8 capas de decoder, segun variante) con cabecera de alineamiento incluida. Su relevancia reside en que permite ejecutar reconocimiento del habla localmente en hardware Apple sin depender de la nube, en un formato ya empaquetado para CoreML.

El repositorio ocupa aproximadamente 4,8 GB y no registra descargas ni valoraciones en el momento de la consulta. La licencia del proyecto es Apache 2.0 y los pesos derivan de los modelos oficiales de CohereLabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (variantes: nano con 24 capas de encoder y 4 de decoder; completa y ja-v2-soup con 48 capas de encoder partidas en 2 y 8 de decoder; cabecera de alineamiento incluida) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `int8` |
| Idiomas soportados | no disponible a nivel de listado; la variante completa se describe como multilingue y la variante `ja-v2-soup` esta afinada para japones |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`int8`) |

## Arquitectura y entrenamiento

Los artefactos son conversiones a CoreML de los modelos `CohereLabs/cohere-transcribe-2.0` y `CohereLabs/cohere-transcribe-2.0-nano`, con cuantizacion `int8` para reducir huella de memoria y habilitar ejecucion en dispositivo. La topologia sigue un esquema encoder-decoder propio de ASR: la variante nano emplea 24 capas de encoder y 4 de decoder; las variantes completa y japonesa emplean 48 capas de encoder particionadas en dos bloques y 8 capas de decoder. Todas incluyen una cabecera de alineamiento, es decir, capacidad de devolver timestamps de las palabras transcritas.

La variante `transcribe-2-ja-v2-soup-coreml` corresponde a un ensamblado (`soup`) afinado para japones sobre el modelo completo. No se han indicado en la informacion disponible datos de entrenamiento, numero de tokens, composicion del dataset ni uso de tecnicas de ajuste como RLHF o DPO. El repositorio incluye un `manifest.json` con indice de ficheros, tamanos exactos en bytes y digests SHA-256 de todos los artefactos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) para inferencia en dispositivo Apple.
- Variantes con distinta huella: nano compacta y completa multilingue.
- Cabecera de alineamiento que permite obtener marcas temporales por palabra.
- Variante afinada especificamente para japones.
- Ejecucion local sin llamadas a la nube sobre Apple Silicon, iOS y macOS via CoreML.
- Soporte multilingue en la variante completa (sin listado detallado de idiomas disponible).
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion, tool calling ni generacion de texto libre.

## Casos de uso

- Transcripcion local en macOS: la variante nano permite transcribir notas de voz, reuniones o dictado directamente en el dispositivo sin salida a Internet, reduciendo exposicion de datos sensibles.
- Aplicaciones iOS de apuntes por voz: las variantes CoreML se integran en apps nativas para convertir dictado en texto en tiempo real, aprovechando la ejecucion con Neural Engine y CPU.
- Subtitulado con marcas temporales: la cabecera de alineamiento incluida permite generar subtitulos sincronizados a partir de audio, util en produccion audiovisual.
- Subtitulado o transcripcion de contenido en japones: la variante `ja-v2-soup` esta afinada para japones, siendo apropiada para transcripcion de material audiovisual nippon.
- Privacidad en entornos regulados (sanidad, legal): al ejecutarse en local y sin nube, encaja en flujos con requisitos de confidencialidad donde no es viable enviar audio a terceros.
- Prototipado rapido en frente de la app: el formato CoreML y el `manifest.json` con checksums facilitan la integracion y verificacion en pipelines de CI para apps Apple.
- Transcripcion offline en dispositivos sin conectividad: util en grabaciones de campo, entrevistas o aulas sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano total del repositorio: 4,8 GB (incluye las tres variantes, no solo una). El consumo real por variante ha de calcularse a partir del `manifest.json`.
- Destinado a inferencia sobre Apple Silicon (M-series), iOS y macOS via CoreML.
- No hay datos sobre VRAM o memoria unificada especifica por variante en la informacion disponible.
- Opciones de despliegue: CoreML en dispositivos Apple. No se documentan otros formatos (no hay GGUF ni safetensors en este repositorio).
- No se proporcionan datos de latencia ni throughput.
- No es aplicable a GPU NVIDIA de forma nativa; el parity con GPU consumer no esta documentado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Cohere Transcribe 2 CoreML (este repo) | Encoder-decoder ASR, cuantizacion `int8` | no disponible | Apache 2.0 | CoreML para Apple | Incluye nano, completa y ja-v2-soup |
| CohereLabs/cohere-transcribe-2.0 | ASR (modelo base) | no disponible | Apache 2.0 | Pesos oficiales (formato no detallado) | Origen del que derivan las conversiones |
| CohereLabs/cohere-transcribe-2.0-nano | ASR compacto | no disponible | Apache 2.0 | Pesos oficiales | Origen de la variante nano |
| Otros ASR on-device para Apple | no disponible | no disponible | no disponible | no disponible | No hay informacion comparativa en la fuente consultada |

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos del modelo, dominios de audio o posibles alucinaciones en transcripcion.
- No hay listado de idiomas soportados ni de cobertura por variante; solo se confirma que la completa es multilingue y que `ja-v2-soup` esta afinada para japones.
- La cuantizacion `int8` puede degradar la precision frente a los pesos originales en `CohereLabs/cohere-transcribe-2.0`; no se documentan cifras de esa degradacion.
- La conversion esta hecha por un tercero (mark3st), no por el equipo de CohereLabs; conviene validar la fidelidad respecto a los modelos originales en el caso de uso concreto.
- Licencia Apache 2.0 permite uso comercial con atribucion; hay que mantener avisos de licencia y comprobar condiciones de la licencia del modelo base.
- El repositorio no registra descargas ni validacion de la comunidad; su madurez de produccion no esta demostrada.
- No se proporciona informacion sobre hardware minimo ni consumo de memoria por variante; hay que consultar `manifest.json` y medir en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mark3st/cohere-transcribe-2-coreml
- Modelo base completo: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Manifest de artefactos (dentro del repo): https://huggingface.co/mark3st/cohere-transcribe-2-coreml/blob/main/manifest.json
