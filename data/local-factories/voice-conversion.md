# local-factories/voice-conversion

## Resumen

`local-factories/voice-conversion` no es un modelo entrenado por su autor, sino un espejo de descarga (mirror) de pesos publicados por terceros. En concreto, el repositorio aloja una copia byte a byte del checkpoint `DiT_seed_v2_uvit_whisper_base_f0_44k_bigvgan_pruned_ft_ema_v2.pth` y su fichero de configuracion YAML, ambos procedentes del proyecto Seed-VC del autor Plachtaa, con licencia GPL-3.0. El autor declara explicitamente que no ha reentrenado, convertido ni editado ningun fichero.

El modelo subyacente es Seed-VC, un sistema de conversion de voz (voice conversion, VC) zero-shot basado en un Diffusion Transformer (DiT) combinado con un codificador de contenido derivado de Whisper, estimacion de F0 y un vocoder BigVGAN a 44 kHz. Su proposito es transformar la identidad vocal de una grabacion de entrada hacia la de un hablante de referencia sin necesidad de entrenamiento especifico por hablante.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta un checkpoint concreto (variante de 44 kHz con F0 y Whisper base) util para pipelines de conversion de voz; por otro lado, advierte de que el repositorio es solo un espejo y de que los datos de rendimiento y uso deben consultarse en el proyecto original. El tamano del repositorio es de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con U-ViT, codificador de contenido Whisper base, estimacion de F0 y vocoder BigVGAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de conversion de voz, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pth` de precision completa) |
| Idiomas soportados | no disponible (depende del audio de entrada; el codificador Whisper base es multilingue) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.pth` (PyTorch) y configuracion `.yml` |

## Arquitectura y entrenamiento

El checkpoint corresponde a Seed-VC, un sistema de conversion de voz zero-shot. La arquitectura combina un Diffusion Transformer con estructura U-ViT que actua como modelo generativo sobre representaciones mel, un codificador de contenido basado en Whisper (variante base en este checkpoint) que extrae representaciones linguisticas independientes del hablante, un extractor de F0 para preservar el contorno prosodico y un vocoder BigVGAN que sintetiza la forma de onda final a 44 kHz. El sufijo `pruned` del nombre indica que el checkpoint ha sido podado, y `ft_ema_v2` sugiere un ajuste fino con pesos EMA en su version 2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Al tratarse de un modelo de conversion de voz, el entrenamiento se realiza sobre pares de audio y no sobre texto. La innovacion principal de Seed-VC es permitir la conversion hacia voces no vistas durante el entrenamiento con pocos segundos de audio de referencia, sin fine-tuning por hablante.

## Capacidades

- Conversion de voz zero-shot: transforma la identidad vocal de un audio de entrada hacia la de un hablante de referencia.
- Preservacion de prosodia: el uso de F0 mantiene el contorno de entonacion del audio original.
- Sintesis a 44 kHz mediante vocoder BigVGAN, con mayor fidelidad que variantes a 22 kHz.
- Extraccion de contenido linguistico independiente del hablante gracias al codificador Whisper base.
- Procesamiento de audio en multiples idiomas en la medida en que el codificador Whisper base los soporte.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente de audio.
- No es un modelo de texto ni de vision.

## Casos de uso

- Doblaje y localizacion: convertir la voz de un actor hacia la de un hablante de referencia manteniendo la prosodia original, util para adaptar contenido audiovisual.
- Anonimizacion de voz: transformar grabaciones para proteger la identidad del hablante en datasets publicos o entrevistas, aplicando una voz de referencia consistente.
- Prototipado de personajes en videojuegos: generar variantes de una misma locucion con distintas identidades vocales sin reentrenar el modelo por personaje.
- Postproduccion de podcast: corregir o unificar la identidad vocal de invitados que graban con equipos distintos hacia una voz de referencia acordada.
- Investigacion en privacidad del hablante: evaluar la robustez de sistemas de reconocimiento de locutor frente a conversion de voz, usando el checkpoint como generador de ataques controlados.
- Creacion de datasets sinteticos de voz: aumentar la diversidad de hablantes en corpus de entrenamiento para sistemas ASR, partiendo de un conjunto reducido de voces de referencia.
- Restauracion de contenido historico: adaptar grabaciones antiguas hacia una voz de referencia moderna preservando el ritmo y la entonacion originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un espejo de pesos sin tabla de metricas propia; para datos de evaluacion (SIM, WER, MOS) debe consultarse el proyecto original Seed-VC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint ocupa 0,8 GB y el pipeline completo (DiT, Whisper base, BigVGAN) requiere adicionalmente memoria para activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del checkpoint, es plausible su ejecucion en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado; el tamano de los pesos lo hace factible, pero el vocoder a 44 kHz y el proceso de difusion incrementan el consumo.
- Opciones de despliegue: el codigo de referencia esta en el repositorio GitHub de Seed-VC (`Plachtaa/seed-vc`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seed-VC (este checkpoint) | Conversion de voz zero-shot con DiT | no disponible | no aplica | GPL-3.0 | Mirror en HF y repo GitHub original |
| RVC (Retrieval-based Voice Conversion) | Conversion de voz | no disponible | no aplica | MIT (segun version) | Amplia comunidad |
| so-vits-svc | Conversion de voz con VITS | no disponible | no aplica | AGPL-3.0 (segun version) | Amplia comunidad |
| OpenVoice | Clonacion y conversion de voz | no disponible | no aplica | MIT (segun version) | Repo oficial y HF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no hay garantia de soporte, actualizaciones ni correccion de errores por parte de `local-factories`.
- La licencia GPL-3.0 es copyleft fuerte: cualquier distribucion de obras derivadas o integracion en productos requiere liberar el codigo bajo la misma licencia, lo que puede ser incompatible con despliegues comerciales cerrados.
- Riesgo de uso indebido: la conversion de voz puede emplearse para suplantacion, fraude o desinformacion; es responsabilidad del usuario cumplir la normativa aplicable sobre deepfakes y consentimiento.
- No se documentan sesgos especificos, pero al depender de Whisper base y de los datos de entrenamiento de Seed-VC, puede heredar sesgos de idioma, acento y genero.
- Posible perdida de fidelidad en audios con ruido, solapamiento de hablantes o dominios acusticos alejados del entrenamiento.
- No apto para tareas de texto, codigo, razonamiento ni vision.
- No se especifican requisitos de hardware ni limites de longitud de audio; deben consultarse en el proyecto original.
- El checkpoint es una version concreta (44 kHz, F0, Whisper base, podada, EMA v2); otras variantes pueden comportarse de forma distinta.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/local-factories/voice-conversion
- Proyecto original Seed-VC en Hugging Face: https://huggingface.co/Plachta/Seed-VC
- Codigo fuente de Seed-VC: https://github.com/Plachtaa/seed-vc
