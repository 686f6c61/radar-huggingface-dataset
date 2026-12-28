# cordutie/SCAPES-models

## Resumen
SCAPES-models es un repositorio de Hugging Face publicado por el usuario cordutie que agrupa seis modelos de generacion de audio basados en flow matching, disenados para producir "atomos" de audio condicionados por embeddings semanticos CLAP. El proyecto SCAPES se orienta a la sintesis de paisajes sonoros y texturas ambientales, no a voz ni a musica convencional.

Los modelos se organizan en tres familias de datos (`microtex`, con 16 texturas ambientales; `objets_sonores`, con 17 texturas electroacusticas; y `glitchi`, con 21 sonidos glitch, granulares y sinteticos), y cada familia se ofrece con dos representaciones de audio: `music2latent` (mas rapida y ligera) y `spectrostream` (mayor calidad, mas pesada). Todos comparten una configuracion `small_10hz_500ms`: modelo de flujo pequeno, condicionamiento semantico a 10 Hz y 0,5 s de pasado atendido.

Su relevancia radica en que proporciona pesos listos para usar en herramientas del mismo autor (SCAPES studio para generacion en tiempo real y offline, y un Space de demostracion), con licencia MIT y un peso total de repositorio de 1,2 GB. No se han publicado parametros exactos, contexto ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre transformer de flujo (flow transformer) con condicionamiento semantico CLAP a 10 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible; memoria de pasado atendida de 0,5 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`), `atlas.npz`, `inference.gin` y latents en `.pt` |

## Arquitectura y entrenamiento
SCAPES genera atomos de audio mediante flow matching condicionado por embeddings semanticos CLAP. Cada carpeta contiene un `best_flow_model.pt` (transformer de flujo seleccionado por mejor perdida de validacion), un `best_local_encoder.pt` que codifica los atomos pasados, un `inference.gin` con la configuracion de entrenamiento y `latent_stats.pt` para normalizacion de latentes. El modelo trabaja a 10 Hz de condicionamiento semantico y atiende 0,5 s de pasado.

Cada modelo se entrena exclusivamente con su propio dataset, de modo que solo produce sonidos de esa familia. La representacion generada depende del codec elegido: `music2latent` es mas rapido y ligero, mientras que `spectrostream` ofrece mayor calidad a mayor coste. Ademas, cada carpeta incluye un `decoder.pt`, un decoder surrogate causal que aproxima el decoder del codec para el modo rapido; el modo HQ del studio emplea el decoder real del codec. No se han publicado datos sobre numero de tokens, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades
- Generacion de audio ambiental y texturas: applause, lluvia, rio, bosque, helicoptero, tormenta, viento (`microtex`); drones, sonidos granulares, resonantes y estaticos (`objets_sonores`); glitches digitales, sonidos alienigenas y granos ambientales (`glitchi`).
- Condicionamiento semantico mediante embeddings CLAP, lo que permite controlar el contenido generado a partir de representaciones semantico-auditivas.
- Generacion en tiempo real (modo Live del SCAPES studio) y generacion offline con partitura (modo Score).
- Mapa 2D del dataset (`atlas.npz`) para colocar y controlar fuentes en el studio.
- Reproduccion de ejemplos de audio del dataset mediante los snippets mp3 incluidos.
- Decodificacion rapida mediante el decoder surrogate causal, o decodificacion de alta calidad con el decoder real del codec.
- No dispone de tool calling, agentes, capacidades multilingues de texto ni vision.

## Casos de uso
- Diseno de paisajes sonoros interactivos: el modelo genera capas ambientales (lluvia, bosque, viento) condicionadas por CLAP a 10 Hz, adecuado para instalaciones, videojuegos o entornos inmersivos que necesitan respuestas sonoras en tiempo real.
- Sonido ambientacion para produccion audiovisual: con los modelos `microtex` o `objets_sonores` se pueden sintetizar colchones de textura con el decoder real (modo HQ) para escenas que requieren alta fidelidad.
- Prototipado rapido de efectos de friccion o diseno sonoro digital: la familia `glitchi` genera glitches, granos y sonidos sinteticos utiles en postproduccion y experimentacion sonora.
- Instalaciones artisticas electroacusticas: `objets_sonores` produce drones y resonancias, apropiadas para obras de arte sonoro o performances generativas.
- Investigacion sobre generacion condicionada por CLAP: el repo incluye checkpoints, encoder, configuracion y estadisticas de latentes, lo que facilita reproducir y evaluar el enfoque de flow matching aplicado a audio.
- Aplicaciones en tiempo real con restricciones de computo: los modelos `music2latent` combinados con el decoder surrogate ofrecen una ruta mas ligera para entornos con GPU limitada.
- Demos y prototipos web: el Space oficial descarga directamente estos modelos, por lo que pueden reutilizarse para construir aplicaciones que generen sonidos de forma interactiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; cada carpeta declara tamano en `model.txt`, no accesible en esta informacion. El repositorio completo ocupa 1,2 GB para seis modelos, lo que sugiere pesos pequenos por carpeta, pero no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; por el tamano del repositorio es plausible, pero no se confirma.
- Opciones de despliegue: SCAPES v0.6.0 (libreria Python `scapes`), SCAPES studio (modos Live y Score) y el Space de demostracion `cordutie/SCAPES-demo`. El ejemplo de model card usa `device="cuda"`.
- Latencia y throughput estimados: no disponible. La model card menciona ejecucion en tiempo real en el studio, pero no aporta cifras.

## Comparativa con modelos similares
No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada; las cifras de SCAPES tampoco se han publicado, por lo que la comparacion numerica no es posible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCAPES-models | no disponible | no disponible (0,5 s de pasado) | no disponible | MIT | Hugging Face, codigo en GitHub |
| Alternativas de audio generativo por flow matching | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Cada modelo se entrena solo con su dataset: no generalizara a familias de sonidos distintas de las 16, 17 o 21 categorias de su corpus.
- El decoder surrogate del modo rapido es una aproximacion del decoder del codec; para maxima fidelidad debe usarse el modo HQ con el decoder real.
- Dependencia estricta de version: los modelos requieren SCAPES v0.6.0; otra version puede no cargarlos.
- No se han publicado sesgos, tasas de alucinacion ni evaluaciones objetivas.
- No se informa de cuantizaciones disponibles ni de idiomas, lo que limita el despliegue en entornos con cuantizacion estandar (GGUF, ONNX, etc.).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeno y poca validacion externa.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cordutie/SCAPES-models
- Proyecto SCAPES (codigo): https://github.com/cordutie/SCAPES
- SCAPES studio: https://github.com/cordutie/SCAPES-studio
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/cordutie/SCAPES-demo
- Instalacion del paquete (version fijada): `pip install "scapes @ git+https://github.com/cordutie/SCAPES.git@v0.6.0"`
