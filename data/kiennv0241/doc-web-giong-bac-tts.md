# Kiennv0241/doc-web-giong-bac-tts

## Resumen
`Kiennv0241/doc-web-giong-bac-tts` no es un modelo de lenguaje generativo, sino un paquete de despliegue que agrupa tres voces vietnamitas de Piper TTS en formato ONNX y las expone mediante un servidor HTTP optimizado para el plan gratuito de Render (512 MB de RAM, sin coste y sin tarjeta de credito). El repositorio lo publica el usuario Kiennv0241 y empaqueta modelos de voz procedentes de `vnhellboy/vietnamese-piper-voices`, unificando su descarga en la fase de construccion de la imagen Docker para que el servicio arranque en menos de 3 segundos.

El problema que resuelve es la sintesis de voz (texto a audio) en vietnamita con requisitos de memoria muy estrictos, algo relevante para prototipos y demos de bajo presupuesto: un gestor LRU limitado a dos voces cargadas simultaneamente mas una llamada explicita a `gc.collect()` mantienen la huella dentro del umbral de 512 MB. La relevancia actual de la ficha es limitada, ya que se trata de un contenedor de despliegue con 0 descargas y 0 likes en Hugging Face y sin informacion publicada de licencia ni de rendimiento objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper TTS en formato ONNX (sintetizador neuronal de texto a voz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: es un sintetizador TTS) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos ONNX ya empaquetados |
| Idiomas soportados | vietnamita (variante de tono septentrional, "giong Bac") |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo propio entrenado desde cero, sino tres modelos de voz Piper TTS en ONNX preentrenados por terceros y agrupados bajo el identificador `vnhellboy/vietnamese-piper-voices`: `vi_VN-tramvang-medium` (voz masculina septentrional grave, pensada para noticias y audiolibros), `vi_VN-diemdam-medium` (voz masculina septentrional serena, orientada a recitado religioso) y `vi_VN-altotram-medium` (voz femenina septentrional de registro grave). Piper es un sistema de sintesis neuronal de texto a voz que trabaja sobre modelos de pequeno tamano en ONNX; la ficha del autor no detalla la arquitectura interna, el tipo de entrenamiento, el volumen de datos de voz utilizado ni si hubo etapas de ajuste fino.

La innovacion tecnica relevante de este paquete no esta en el modelo sino en la capa de servicio: los tres ONNX se descargan durante el build de la imagen Docker, un cache LRU limitado por `MAX_LOADED_VOICES` (por defecto 2) decide que voces permanecen en memoria y se invoca `gc.collect()` al liberar una voz. El audio generado se convierte a MP3 de 22050 Hz, mono y 64 kbps mediante `ffmpeg`, con respuesta alternativa en WAV si la conversion no esta disponible.

## Capacidades
- Sintesis de voz en vietnamita con tres timbres seleccionables: masculino grave, masculino sereno y femenino grave septentrional.
- Endpoint HTTP `POST /tts` que acepta un cuerpo JSON con `text`, `voice`, `style` y `rate`, y devuelve audio codificado (MP3 22050 Hz mono 64 kbps o WAV).
- Control de velocidad mediante el parametro `rate` (por ejemplo, `1.0`), reflejado en la cabecera `X-TTS-Applied-Rate`.
- Cabeceras de trazabilidad en la respuesta: `X-TTS-Provider: piper-cloud`, `X-TTS-Voice` y `X-TTS-Cache: HIT|MISS` para indicar si el audio provino de cache.
- Endpoints de estado `GET /` y `GET /health` que reportan `ok`, `provider`, `ready`, `loadedVoices`, `availableVoices` y `uptimeSec`.
- Autenticacion opcional mediante `Authorization: Bearer <token>` cuando se define la variable de entorno `VIENEU_TTS_TOKEN`.
- Gestion de memoria con cache LRU y limite configurable de voces simultaneas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio de entrada.

## Casos de uso
- Lectura de noticias por voz: la voz `vi_VN-tramvang-medium` esta pensada especificamente para este escenario y encaja con un endpoint que convierte textos largos en MP3 listo para un reproductor web o un podcast automatizado.
- Audiolibros generados dinamicamente: el servidor acepta lots de texto y devuelve MP3 de 64 kbps, un formato de bajo ancho de banda adecuado para distribucion y reproduccion en dispositivos moviles.
- Recitado de textos religiosos y budistas: la voz `vi_VN-diemdam-medium` esta orientada explicitamente a "Kinh Phat / Tung doc", por lo que sirve para aplicaciones de lectura devocional o temporizadores para practicas de meditacion.
- Narracion femenina en contenidos educativos o informativos: `vi_VN-altotram-medium` cubre el timbre femenino dentro del mismo servicio sin necesidad de un segundo despliegue.
- Prototipado y demos sin coste: el despliegue en Render Free con 512 MB y arranque inferior a 3 segundos permite validar la experiencia de usuario de un asistente de voz sin contratar GPUs ni servicios de TTS de pago.
- Accesibilidad para usuarios vietnamitas: leer en voz alta paginas web, articulos o avisos en aplicaciones moviles para fasilitar la comprension a personas con dificultades visuales o lectoras.
- Integracion en pipelines de generacion de contenido: un calendario editorial puede enviar el texto al endpoint `POST /tts` y almacenar el MP3 resultante; la cabecera `X-TTS-Cache` permite detectar reutilizacion de audios ya sintetizados.
- Evaluacion comparativa de voces para un producto: las cabeceras `X-TTS-Voice` y `X-TTS-Applied-Rate` junto con el parametro `style` permiten trenazar pruebas A/B sobre distintas locuciones sin cambiar de infraestructura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Al ser un servidor de Piper TTS en ONNX y ejecutarse en Render Free con 512 MB de RAM total, se descarta el uso de GPU y se opera en CPU.
- GPU recomendadas: no aplica; el paquete esta disenado para CPU en un contenedor con 512 MB de RAM.
- Cabe en GPU de consumo: si, pero el diseno apunta a CPU; no se reporta uso de CUDA ni de aceleracion por hardware.
- Opciones de despliegue: servidor HTTP propio empaquetado en Docker con los ONNX precargados; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: el arranque en frio declarado es inferior a 3 segundos con las tres voces ya en la imagen; no se publican cifras de latencia por peticion ni de caracteres por segundo.
- Nota de memoria: con `MAX_LOADED_VOICES=2` el servicio mantiene como maximo dos modelos ONNX en RAM simultaneamente y llama a `gc.collect()` al liberar uno, lo que condiciona la concurrencia: una tercera voz solicitada exigira recargar el modelo correspondiente.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kiennv0241/doc-web-giong-bac-tts` | Paquete de servicio alrededor de Piper TTS ONNX | vietnamita | ONNX + Docker | no disponible | Hugging Face, 0 descargas |
| `vnhellboy/vietnamese-piper-voices` | Modelos de voz Piper TTS originales | vietnamita | ONNX | no disponible | Hugging Face (fuente citada por el autor) |
| Piper TTS (proyecto base) | Sintetizador TTS neuronal en ONNX | multiples idiomas | ONNX | no disponible en la informacion proporcionada | Proyecto open source de referencia |

La comparativa se limita a los modelos mencionados en la model card; no hay datos publicados de rendimiento, licencia ni metricas de calidad de voz para establecer una valoracion cuantitativa frente a alternativas.

## Limitaciones y advertencias
- El repositorio es un empaquetado de despliegue, no un modelo de lenguaje: no genera texto, no soporta razonamiento ni tool calling y no debe evaluarse como un LLM.
- Cobertura linguistica reducida a vietnamita con la variante de tono septentrional; no se declaran datos para otros idiomas.
- La licencia no esta especificada ni en la informacion de Hugging Face ni en la model card, lo que impide confirmar los terminos de uso comercial de los ONNX subyacentes; se recomienda verificar la licencia de `vnhellboy/vietnamese-piper-voices` antes de cualquier uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face y se creo el 2026-12-27: no hay evidencia de adopcion, mantenimiento ni pruebas de terceros.
- No se publican metricas de calidad de voz (MOS, inteligibilidad, naturalidad) ni benchmarks de latencia o throughput, por lo que su rendimiento real no puede verificarse con datos.
- El limite de 512 MB del plan gratuito de Render y el cache LRU de dos voces implican que peticiones concurrentes dirigidas a diferentes voces pueden provocar recargas constantes de modelo y degradacion de la latencia.
- El endpoint `POST /tts` solo exige autenticacion si se define `VIENEU_TTS_TOKEN`; sin esa variable el servicio queda abierto a cualquiera que conozca la URL publica.
- La model card esta redactada en vietnamita y no incluye informacion de versionado de los modelos, fecha de los pesos ni autorizacion de redistribucion.

## Enlaces
- Hugging Face: https://huggingface.co/Kiennv0241/doc-web-giong-bac-tts
- Modelos de voz de referencia citados en la model card: `vnhellboy/vietnamese-piper-voices` (procedencia de los ONNX; enlace no disponible en la informacion proporcionada)
