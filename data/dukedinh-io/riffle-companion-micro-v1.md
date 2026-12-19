# dukedinh-io/riffle-companion-micro-v1

## Resumen

Riffle Companion Micro v1 es un modelo de lenguaje compacto y bilingue (ingles-vietnamita) desarrollado por `dukedinh-io`, disenado para ejecutarse integramente en dispositivos moviles de gama de entrada con 4 GB o mas de RAM. Se trata de un ajuste fino del modelo base `unsloth/Qwen3-1.7B`, que a su vez deriva de Qwen3-1.7B del equipo Qwen de Alibaba Cloud. Su proposito es servir como companero de lectura dentro de la aplicacion Riffle: Tactile Book Reader (`app.riffle.reader`), ofreciendo preguntas y respuestas sin spoilers, resumenes concisos y explicaciones bilingues de lectura sin enviar texto a servidores externos.

El modelo se distribuye en dos artefactos empaquetados para plataformas moviles: un formato LiteRT-LM para Android (~951 MiB) y un GGUF cuantizado en IQ4_XS para iOS (~964 MiB). Ambos comparten una ventana de contexto de 4096 tokens (con respaldo de 2048). La inferencia es 100% offline y el modelo se descarga de forma opcional bajo demanda, nunca por defecto.

Su relevancia radica en demostrar que un modelo de 1.7B parametros puede empaquetarse y ejecutarse en telefonos de gama baja con cuantizacion agresiva, manteniendo capacidades conversacionales y bilingues utiles para un caso de uso muy concreto (lectura asistida). La licencia Apache-2.0 heredada del modelo base facilita su redistribucion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B); no se detalla si es densa o MoE en la informacion disponible |
| Parametros totales | 1.7B (segun el modelo base Qwen3-1.7B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (respaldo de 2048) |
| Tipos de cuantizacion | IQ4_XS (GGUF, iOS); LiteRT-LM cuantizado (Android); imatrix |
| Idiomas soportados | Ingles (en), vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), GGUF (`IQ4_XS`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-1.7B`, un checkpoint empaquetado por Unsloth AI del Qwen3-1.7B original de Alibaba Cloud. La arquitectura subyacente es un transformer de 1.7B parametros con capacidad conversacional y soporte para etiquetas think (segun las etiquetas del modelo base). No se dispone de informacion detallada sobre el proceso de ajuste fino aplicado por `dukedinh-io`: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta si se aplico decodificacion especulativa u otras optimizaciones de inferencia.

La innovacion principal del proyecto no reside en la arquitectura, sino en el empaquetado y la cuantizacion para despliegue movil. El modelo se distribuye en dos formatos especificos de plataforma: LiteRT-LM para Android (runtime `litertlm-android`) y GGUF cuantizado en IQ4_XS para iOS. El uso de cuantizacion IQ4_XS con imatrix permite reducir el peso a menos de 1 GiB por artefacto, lo que posibilita la ejecucion en dispositivos con 4 GB de RAM. Los checksums SHA-256 de ambos artefactos estan documentados en la model card.

## Capacidades

- Generacion de texto conversacional en ingles y vietnamita.
- Preguntas y respuestas sobre el contenido de un libro sin revelar spoilers (funcionalidad "Ask Book").
- Resumenes concisos de pasajes o capitulos.
- Explicaciones bilingues de lectura (traduccion y aclaraciones EN ↔ VI).
- Modo conversacional con soporte para etiquetas think del modelo base.
- Inferencia 100% offline, sin llamadas a servidores externos.
- Ejecucion en dispositivos moviles de gama de entrada (>= 4 GB RAM).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Companero de lectura integrado en aplicacion movil: el modelo responde preguntas sobre el libro que el usuario esta leyendo sin desvelar tramas posteriores, gracias a su contexto de 4096 tokens y su ajuste especifico para la tarea "Ask Book" dentro de Riffle.
- Traduccion y explicacion bilingue EN ↔ VI: un lector vietnamita que lee en ingles puede solicitar aclaraciones o traducciones de pasajes concretos, con el modelo generando respuestas concisas en vietnamita.
- Resumenes de capitulos o secciones: el modelo condensa pasajes largos en resumenes breves utiles para repasar o para lectores con dificultades de comprension.
- Asistencia offline en entornos sin conectividad: al ejecutarse integramente en el dispositivo, es adecuado para viajes, zonas rurales o situaciones donde no hay acceso a red.
- Aplicaciones educativas de lectura asistida: el modelo puede servir como apoyo a estudiantes que necesitan explicaciones simplificadas de textos en ingles o vietnamita.
- Prototipado de asistentes conversacionales moviles de bajo coste: al pesar menos de 1 GiB por artefacto y requerir solo 4 GB de RAM, es una opcion viable para desarrolladores que quieran integrar un LLM en apps Android/iOS sin depender de la nube.
- Privacidad en lectura: al no enviar texto del libro a servidores externos, cumple requisitos de privacidad para usuarios que no quieren compartir su contenido de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los artefactos pesan aproximadamente 951 MiB (Android, LiteRT-LM) y 964 MiB (iOS, GGUF IQ4_XS). El modelo esta disenado para dispositivos con >= 4 GB de RAM reportada (`minRamGb = 4`), con recomendacion de `<= 4.5 GiB` de RAM reportada.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo esta orientado a aceleracion movil (NPU/GPU integrada en Android e iOS).
- Cabe en GPU consumer: no aplica directamente; esta disenado para moviles. En un PC con llama.cpp podria ejecutarse con el GGUF IQ4_XS, pero no es el caso de uso previsto.
- Opciones de despliegue: LiteRT-LM (`litertlm-android`) en Android; GGUF (IQ4_XS) en iOS. No se documenta soporte para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riffle Companion Micro v1 | 1.7B | 4096 | en, vi | Apache-2.0 | LiteRT-LM (Android), GGUF IQ4_XS (iOS) |
| Qwen3-1.7B (base) | 1.7B | 4096 (segun base) | multilingue | Apache-2.0 | safetensors, GGUF, multiples runtimes |
| unsloth/Qwen3-1.7B | 1.7B | 4096 (segun base) | multilingue | Apache-2.0 | safetensors, GGUF |

La comparativa se limita al modelo base y su empaquetado por Unsloth, ya que no se dispone de datos de rendimiento ni de otros modelos moviles equivalentes en la informacion proporcionada. Riffle Companion Micro v1 se diferencia por su ajuste especifico para lectura asistida bilingue y por su empaquetado para LiteRT-LM y GGUF IQ4_XS orientado a moviles.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte que un modelo compacto cuantizado de 1.7B puede contener imprecisiones o alucinaciones.
- Fuera de alcance: no debe usarse para consejo medico, legal, financiero ni en aplicaciones criticas para la seguridad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Limitaciones de idioma: solo soporta ingles y vietnamita; no se garantiza un rendimiento adecuado en otros idiomas.
- Limitaciones de contexto: ventana de 4096 tokens con respaldo de 2048; insuficiente para libros completos o conversaciones muy largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card incluye una nota de borrador (`GATE-LAUNCH-C6`) que indica que el modelo no debe publicarse sin aprobacion del CEO y sin verificar la presencia del archivo `LICENSE` y del `NOTICE` upstream. Ademas, se debe verificar que la licencia del dataset de ajuste fino permita redistribucion comercial bajo Apache-2.0.
- Caveat de produccion: la model card contiene secciones de borrador y listas de verificacion que deben eliminarse antes de la publicacion; el estado actual del repositorio puede no reflejar una version final.
- Dependencia de plataforma: los artefactos estan empaquetados especificamente para LiteRT-LM (Android) y GGUF IQ4_XS (iOS); el uso en otras plataformas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/dukedinh-io/riffle-companion-micro-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Politica de privacidad de Riffle: https://riffle-reader-prod.web.app/privacy
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Contacto de soporte: ducdinh08239@gmail.com
