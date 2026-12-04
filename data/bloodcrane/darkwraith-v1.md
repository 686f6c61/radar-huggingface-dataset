# Bloodcrane/DARKWRAITH-v1

## Resumen

DARKWRAITH-v1 es un adaptador LoRA de estilo para el modelo de difusion texto-a-imagen FLUX.2 klein base 4B, desarrollado por el usuario Bloodcrane. No es un modelo de lenguaje ni un modelo fundacional, sino un ajuste fino ligero (rank 16) que empuja las generaciones del modelo base hacia una estetica concreta: fantasia oscura y gotica, con grano de pelicula marcado, claroscuro de alto contraste, paletas sepia y monocromas, textura de papel desgastado y linework de manga gotico.

La relevancia de esta ficha es acotada y conviene ser honesto al respecto: se trata de un artefacto creativo de nicho, con 30 descargas y 0 likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y con un repositorio de tamano practicamente nulo (0.0 GB reportados, coherente con un adaptador de bajo rango). Su interes tecnico esta en la documentacion del proceso de entrenamiento (SimpleTuner, 750 pasos de una schedule de 2000, dataset privado de 37 imagenes) y en las recomendaciones de prompting, no en capacidades cognitivas.

El modelo base, FLUX.2 klein base 4B, es un transformer de difusion de 4B parametros de Black Forest Labs. DARKWRAITH-v1 se distribuye como un unico fichero safetensors en bf16 que debe cargarse sobre dicho modelo base mediante la libreria diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer de difusion FLUX.2 klein base 4B |
| Parametros totales | No disponible (el adaptador es rank 16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; `max_sequence_length` recomendado de 512 tokens de prompt |
| Tipos de cuantizacion | No disponible (el adaptador se publica en bf16; el modelo base admite las cuantizaciones habituales de diffusers) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (se aplica tambien la licencia del modelo base FLUX.2 klein 4B) |
| Formato de pesos | safetensors (`darkwraith-v1-750.safetensors`, bf16) |

Otros datos tecnicos: rank 16, alpha 16, tipo estandar, framework de entrenamiento SimpleTuner, learning rate 1e-4 con scheduler polinomial y 100 pasos de warmup, optimizador AdamW en bf16, batch 1 con acumulacion de gradiente 4, seed 42.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 16 en bf16 que se inyecta sobre las capas del transformer de difusion FLUX.2 klein base 4B. No modifica la arquitectura del modelo base; anade matrices de bajo rango entrenadas para desplazar la distribucion de salida hacia el estilo objetivo. La inferencia se realiza con `Flux2KleinPipeline` de diffusers, cargando el adaptador con `load_lora_weights` y fijando su escala con `set_adapters`.

El entrenamiento se realizo con SimpleTuner sobre un dataset privado de 37 imagenes extraidas de un tablero de referencias curado, con captions que describen solo contenido literal y llevan el trigger `DARKWRAITH` como prefijo. Se emplearon 13 imagenes a 1024 px y 24 a 768 px. El checkpoint publicado corresponde al paso 750 de una schedule de 2000 (epoca 9), elegido porque preservaba la anatomia mientras sostenia el estilo; el autor indica que el checkpoint de 500 pasos es visiblemente mas debil y no lo recomienda, y que existe una segunda ejecucion con mejor cobertura anatomica que no ha publicado. No se redistribuyen las imagenes de entrenamiento en el repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica de fantasia oscura y gotica sobre FLUX.2 klein base 4B.
- Aplicacion de grano de pelicula, claroscuro de alto contraste, paletas sepia o monocromas y textura de papel desgastado.
- Linework de manga gotico y tratamiento grafico de rostros, que pasan de fotograficos a tallados.
- Condicionamiento por imagen de referencia: con una imagen de entrada mantiene encuadre, pose y formas grandes mientras reestiliza.
- Sujetos unicos bien resueltos: retratos, calaveras, velas, ruinas y figuras encapuchadas.
- Control de paleta mediante frases como `black-and-white colour palette`, `blue colour palette` o `sepia colour palette`.
- Control de textura mediante palabras como `unfinished, rough, noisy`.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: es exclusivamente un modelo de generacion de imagen.
- Capacidades multilingues: no disponibles; el prompting se documenta en ingles.

## Casos de uso

- Ilustracion editorial de fantasia oscura: generar portadas o ilustraciones interiores para relatos goticos usando el trigger `DARKWRAITH` seguido de la descripcion literal de la escena, con paleta monocroma para impresion en blanco y negro.
- Concept art de personajes unicos: producir estudios de calaveras, velas o figuras encapuchadas a 1024 x 1024 con 20 pasos y guidance 4.0, apropiado porque el adaptador rinde mejor con un solo sujeto por imagen.
- Restilizado por referencia: partir de un boceto o fotografia existente y conservar encuadre y pose mientras se aplica la estetica; el autor reporta una correlacion media de layout de 0.429 frente a 0.092 sin adaptador, medida sobre miniaturas en escala de grises de 32 x 32.
- Ambientacion para juegos de rol o narrativa interactiva: generar escenarios de capilla en ruinas o mazmorras con textura de papel desgastado para manuales y fichas.
- Pruebas de direccion de arte: comparar variantes de paleta (sepia, azul, monocromo) manteniendo el mismo prompt y semilla para evaluar opciones antes de producir en serie.
- Prototipado rapido en pipelines de diffusers: integrar el adaptador en un script Python con `Flux2KleinPipeline`, `load_lora_weights` y `enable_model_cpu_offload` para generar lotes con semilla fija y resultados reproducibles.
- Material promocional de estetica gotica: carteles o ilustraciones para eventos, musica o publicaciones que requieran grano y alto contraste, anadiendo siempre la coletilla `no text, no letters, no writing, no signature, no watermark`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo aportado por el autor es una metrica interna de correlacion de layout (correlacion de Pearson de miniaturas en grises de 32 x 32) sobre cinco referencias de prueba: 0.429 con el adaptador frente a 0.092 con los mismos prompts sin el.

| Metrica | Con adaptador | Sin adaptador |
|---|---|---|
| Correlacion media de layout (5 referencias) | 0.429 | 0.092 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base FLUX.2 klein 4B en bf16, no del adaptador, que anade una sobrecarga marginal.
- El ejemplo oficial usa `enable_model_cpu_offload()`, lo que sugiere que el autor preve escenarios con VRAM limitada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 4B en bf16 es el factor determinante y el adaptador no cambia ese requisito.
- Opciones de despliegue: diffusers con `Flux2KleinPipeline` es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusion de este tipo).
- Latencia y throughput: no disponibles. Configuracion de inferencia recomendada: 1024 x 1024, 20 pasos, guidance 4.0, escala LoRA 1.0, `max_sequence_length` 512, bf16.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA de estilo para FLUX.2 klein base 4B ni datos de rendimiento comparables. Como referencia estructural, cualquier alternativa deberia compararse en base al modelo base comun (FLUX.2 klein base 4B, 4B parametros), al rango del adaptador (16 en este caso) y a la licencia (Apache 2.0).

## Limitaciones y advertencias

- Poses y escenas son el punto debil: las composiciones con varias figuras, las poses de accion inusuales y las escenas abarrotadas se descomponen. Conviene describir la pose de forma simple o aportar una imagen de referencia.
- Cobertura de dataset limitada para objetos empalados, ropa detallada y desnudos; el autor lo atribuye a un limite de datos, no a la configuracion del sampler.
- Las manos siguen los habitos del modelo base, no los del adaptador.
- Con escala LoRA alta y palabras de paleta fuertes la imagen puede aplastarse a negro; el autor recomienda bajar a 0.8 en ese caso.
- El trigger `DARKWRAITH` a veces se renderiza como texto sobre la imagen; la unica correccion validada es anadir `no text, no letters, no writing, no signature, no watermark` al prompt.
- Describir el estilo en el prompt combate contra el adaptador; solo debe describirse el contenido literal.
- Riesgo de alucinacion visual: el adaptador no garantiza fidelidad anatomica ni coherencia en escenas complejas, y el checkpoint de 500 pasos se desaconseja explicitamente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia: Apache 2.0 para el adaptador, pero se aplica tambien la licencia del modelo base FLUX.2 klein 4B a cualquier uso del modelo combinado; conviene revisarla antes de un despliegue comercial.
- No se redistribuyen las imagenes de entrenamiento, por lo que no es posible auditar el dataset original.
- Repositorio con 30 descargas y 0 likes: ecosistema de validacion practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bloodcrane/DARKWRAITH-v1
- Modelo base FLUX.2 klein base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Imagen comparativa checkpoint 500 vs 750: https://huggingface.co/Bloodcrane/DARKWRAITH-v1/resolve/main/samples/02-checkpoint-500-vs-750.png
- Galeria de muestras: https://huggingface.co/Bloodcrane/DARKWRAITH-v1/resolve/main/samples/00-gallery.png
- Pesos del adaptador: https://huggingface.co/Bloodcrane/DARKWRAITH-v1/resolve/main/darkwraith-v1-750.safetensors
- Ejemplo de inferencia: https://huggingface.co/Bloodcrane/DARKWRAITH-v1/blob/main/inference_example.py
