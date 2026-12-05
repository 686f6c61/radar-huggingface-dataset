# fernhoof/stable-audio-3-small-sfx

## Resumen

Stable Audio 3 Small-SFX es un modelo de generacion de audio a partir de texto (text-to-audio) especializado en efectos de sonido (SFX), desarrollado originalmente por Stability AI. La version aqui descrita es una conversion no oficial realizada por el usuario fernhoof, que adapta los pesos originales para su ejecucion en dispositivo (on-device) mediante ExecuTorch, con backends especificos para iOS (Core ML GPU) y Android (XNNPACK sobre CPU). El repositorio ocupa 3,0 GB e incluye los artefactos compilados en formato `.pte`, no los pesos originales en safetensors.

El modelo resuelve el problema de generar efectos de sonido cortos a partir de una descripcion textual directamente en el dispositivo, sin necesidad de conexion a un servidor ni de GPU dedicada en la nube. Esto lo hace relevante para aplicaciones moviles que requieren baja latencia, privacidad y funcionamiento offline, como editores de video, juegos o herramientas de accesibilidad.

La arquitectura combina un codificador de texto T5Gemma (empaquetado como `conditioners.pte`, cuantizado a int8) con un transformer de difusion (DiT) que opera sobre representaciones latentes, y un decodificador SAME-S que reconstruye la forma de onda. El modelo base esta bajo la Stability AI Community License, con restricciones de uso comercial que exigen registro previo ante Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) sobre latentes + codificador de texto T5Gemma + decodificador SAME-S |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (genera clips de 12, 30, 60 y 90 segundos segun el artefacto) |
| Tipos de cuantizacion | int8 (XNNPACK), 8-bit palettized (Core ML), float16 y float32 (decodificador) |
| Idiomas soportados | no disponible (el prompt de texto se procesa via tokenizador T5Gemma) |
| Licencia | Stability AI Community License (uso comercial requiere registro); componentes Gemma bajo Gemma Terms of Use |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Stable Audio 3 Small-SFX emplea un transformer de difusion que genera audio en el espacio latente, condicionado por embeddings de texto producidos por un codificador T5Gemma y por un embedder de duracion en segundos. La conversion a ExecuTorch divide el pipeline en tres componentes: `conditioners.pte` (codificador de texto y embedder temporal, int8 con XNNPACK en CPU), `dit.pte` (transformer de difusion, con variantes para distintas duraciones y cuantizacion 8-bit palettized en Core ML GPU para iOS o int8 dinamico con XNNPACK para Android) y `decoder.pte` (decodificador SAME-S que convierte latentes en audio, en float16 para iOS y float32 para Android, procesando en trozos de 128 latentes).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio convertido no los detalla y solo referencia el modelo base. La innovacion tecnica destacable de esta version es la compilacion para ExecuTorch con backends especificos por plataforma: Core ML GPU en iOS 18+ y XNNPACK CPU en Android, con artefactos multi-duracion (`dit_multi.pte` y `dit_multi2.pte`) que permiten generar clips de 12, 30, 60 y 90 segundos con un unico grafo.

## Capacidades

- Generacion de efectos de sonido a partir de descripciones textuales (text-to-audio), orientada a SFX cortos.
- Generacion de clips de duracion variable: 12, 30, 60 y 90 segundos segun el artefacto DiT seleccionado.
- Ejecucion on-device en iOS (Core ML GPU) y Android (XNNPACK CPU), sin dependencia de servidor.
- Procesamiento de prompts de texto mediante tokenizador T5Gemma compacto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte multilingue explicito ni capacidades de vision o audio de entrada.
- No se documenta modo de razonamiento (thinking mode) ni decodificacion especulativa.

## Casos de uso

- Edicion de video en movil: generar efectos de sonido (pasos, puertas, ambiente) directamente en el dispositivo mientras se edita, sin subir material a la nube y con latencia baja gracias a la ejecucion local en Core ML o XNNPACK.
- Videojuegos para movil: sintetizar SFX dinamicos en tiempo de ejecucion a partir de parametros de juego, usando los artefactos multi-duracion para adaptar la longitud del clip al evento.
- Aplicaciones de accesibilidad: producir avisos sonoros o ambientes personalizados descritos por el usuario, manteniendo la privacidad al no enviar texto a servidores externos.
- Prototipado rapido de diseno sonoro: iterar sobre descripciones textuales para explorar variantes de un efecto antes de producirlo con herramientas profesionales.
- Herramientas de creacion de contenido para redes: generar efectos de fondo para clips cortos en el propio telefono, aprovechando el artefacto de 12 o 30 segundos.
- Demos y aplicaciones offline: escenarios sin conectividad (campo, aviacion, zonas rurales) donde se necesita generar audio sin acceso a API remotas.
- Integracion en apps de mensajeria: crear efectos de sonido personalizados para stickers o mensajes de audio, con el modelo empaquetado dentro de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion on-device, no para GPU de escritorio.
- GPU recomendadas: no aplica en el sentido tradicional; en iOS se usa la GPU via Core ML (iOS 18+), en Android se usa CPU via XNNPACK.
- Cabe en consumer GPU: no disponible; el objetivo es ejecucion en dispositivos moviles, no en tarjetas graficas de consumo.
- Opciones de despliegue: ExecuTorch con backend Core ML (iOS) y XNNPACK (Android); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| fernhoof/stable-audio-3-small-sfx (esta version) | no disponible | clips de 12-90 s | Stability AI Community License + Gemma Terms | ExecuTorch `.pte` | Hugging Face |
| stabilityai/stable-audio-3-small-sfx (base) | no disponible | no disponible | Stability AI Community License | no disponible en esta informacion | Hugging Face |
| Otros modelos text-to-audio de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- No es una release oficial de Stability AI; es una conversion modificada por un tercero, por lo que puede contener diferencias de comportamiento respecto al modelo base.
- Licencia Stability AI Community License: el uso comercial requiere registro previo ante Stability AI.
- Los componentes `conditioners.pte` y `gemma_tokenizer.bin` incluyen un derivado de Gemma y estan sujetos a los Gemma Terms of Use, incluidas las restricciones de la seccion 3.2 y la Gemma Prohibited Use Policy.
- Riesgo de alucinacion sonora: el modelo puede generar efectos que no correspondan fielmente a la descripcion textual.
- Idiomas soportados no documentados; el rendimiento con prompts en castellano no esta verificado.
- Limitaciones de plataforma: iOS requiere iOS 18+ para el backend Core ML; Android usa CPU, lo que puede implicar mayor latencia.
- No se documentan sesgos conocidos ni evaluaciones de calidad o seguridad del modelo convertido.
- El repositorio no incluye los pesos originales en safetensors ni GGUF, lo que limita su reutilizacion fuera de ExecuTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fernhoof/stable-audio-3-small-sfx
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Licencia Stability AI: https://stability.ai/license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
