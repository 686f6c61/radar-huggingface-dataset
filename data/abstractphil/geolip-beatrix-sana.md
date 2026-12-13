# AbstractPhil/geolip-beatrix-sana

## Resumen

geolip-beatrix-sana es un repositorio de experimentos de AbstractPhil que explora la condicionalidad del modelo de difusion texto-a-imagen Sana mediante un conector entrenado hacia Beatrix, un modelo de lenguaje a nivel de byte de la linea geolip. El modelo base es Efficient-Large-Model/Sana_600M_512px_diffusers, un transformer de difusion de 600 millones de parametros que genera imagenes a 512 px. El autor lo elige como banco de pruebas por su tamano reducido, que permite entrenar y medir en minutos.

El repositorio no contiene un modelo unico listo para produccion, sino una secuencia de experimentos numerados (e001 a e014) con sus recetas, configuraciones, pesos LoRA, evaluaciones y registros. El eje central es la manipulacion de la "mood" (tono emocional) de las imagenes generadas: se demuestra que una direccion de condicionamiento textual mueve el estado de animo de la imagen de forma sistematica y que un LoRA entrenado sobre imagenes concretas transfiere ese tono a captiones neutros.

La relevancia actual es metodologica: el repositorio documenta protocolos de evaluacion con reglas fijadas antes de cada ejecucion, controles negativos, replicas y comparadores uniformes entre lectores de distinta naturaleza (Qwen3, Beatrix 3s, cuerpos nano). Es material de investigacion reproducible sobre control de atributos en difusion, no un checkpoint de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Sana) con adaptadores LoRA; conector experimental hacia un lector de lenguaje a nivel de byte |
| Parametros totales | 600M en el modelo base Sana (512 px); el repositorio incluye adaptadores LoRA de tamano no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA en formato diffusers) |

## Arquitectura y entrenamiento

El modelo base Sana es un transformer de difusion para texto-a-imagen que emplea atencion lineal y un autoencoder de espacio latente profundo, disenado para generacion eficiente a alta resolucion. En este repositorio se usa la variante de 600M de parametros a 512 px. Sobre ella se aplican adaptadores LoRA en formato diffusers, cargables con `pipe.load_lora_weights("experiments/<id>/lora/epochN", weight_name="adapter_model.safetensors")`.

El entrenamiento se realiza con diffusion-pipe (fork de AbstractEyes, tipo de modelo `sana`), orquestado por anima-trainer mediante el cuaderno `notebooks/sana_colab_train.ipynb`. Los LoRA de estado de animo se entrenan sobre 24 escenas cotidianas y se evaluan en 8 escenas no vistas con 4 semillas cada una (32 celdas emparejadas). Se exploran tasas de aprendizaje de 5e-5, 1e-4 y 2e-4, con replicas sobre sorteos independientes de imagenes. La innovacion destacable es el protocolo de evaluacion: un juez de estado de animo basado en CLIP ViT-L/14 que puntua solo los pixeles, con controles negativos (LoRA entrenado sobre imagenes neutras del propio modelo) y lectura celda a celda.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 px mediante el modelo base Sana 600M.
- Control del tono emocional de la imagen mediante direccion de condicionamiento textual (dial de estado de animo), con efecto medido de +0.795 +- 0.039 por unidad.
- Transferencia de estado de animo mediante LoRA entrenado sobre imagenes concretas con captiones neutros (efecto +1.05 +- 0.15 a escala 1).
- Direccionalidad bidireccional del estado de animo: LoRA ascendente (+1.05) y descendente (-2.07).
- Evaluacion reproducible con juez CLIP y metrica de contenido conservado (coseno de imagen CLIP frente a la imagen sin LoRA).
- Comparacion de lectores de condicionamiento (Qwen3, Beatrix 3s, cuerpos nano) bajo una direccion fija.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Investigacion sobre control de atributos en difusion: el repositorio sirve como referencia metodologica para disenar experimentos con reglas fijadas antes de la ejecucion, controles negativos y replicas, aplicable a cualquier atributo (color, estilo, composicion) y no solo al estado de animo.
- Ajuste de tono en pipelines de generacion de imagenes: cargando el LoRA de estado de animo sobre Sana 600M se puede desplazar el tono de un lote de imagenes con captiones neutros, util para variantes de campana o ilustracion editorial.
- Prototipado rapido de condicionamiento alternativo: el conector hacia un lector de lenguaje a nivel de byte permite experimentar con representaciones de texto no basadas en tokens BPE en un modelo de difusion pequeno que se entrena en minutos.
- Validacion de adaptadores LoRA en produccion: los experimentos de paridad (e003) verifican que el pipeline del entrenador reproduce el pipeline de diffusers con diferencias de 0.32 niveles de brillo, lo que sirve para auditar integraciones propias.
- Docencia y formacion en difusion: la estructura de carpetas por experimento con README, meta.json, configuracion, pesos y registros facilita explicar el ciclo completo de hipotesis, receta, resultado y control.
- Benchmarking de lectores de condicionamiento: el comparador uniforme (e014) permite evaluar si un lector concreto transporta frases no vistas en ambas direcciones, util para seleccionar arquitecturas de texto en sistemas multimodales.

## Benchmarks y rendimiento

Los resultados publicados son metricas internas del repositorio, no benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo texto-a-imagen). Se recogen a continuacion.

| Experimento | Metrica | Resultado |
|---|---|---|
| e001 flavor test | Dial de estado de animo sobre Sana base | +0.795 +- 0.039 por unidad; 128 de 128 casos; direccion aleatoria del mismo tamano mueve un 14% |
| e001 flavor test | Separacion de palabras | 255 de 256 pares separan ascendente de descendente |
| e002 held-out | Dial con direccion de la otra mitad | +0.788 +- 0.039 por unidad; 128 de 128; coseno entre mitades 0.997 |
| e003 trainer parity | Diferencia de brillo frente al pipeline stock | 0.32 niveles de media |
| e004 LoRA mood up | Efecto de estado de animo a escala 1 | +1.05 +- 0.15; 97% de 32 celdas retenidas |
| e005 control LoRA | Efecto del control neutro | +0.30 +- 0.09; CONTROL QUIET frente a e004 |
| e006 LoRA mood down | Efecto espejo | -2.07 +- 0.16; 97% de 32 celdas |
| e007 reseed | Replica con nuevo sorteo | +1.16 +- 0.16; 94% de 32 celdas |
| e008 lr 5e-5 | Efecto a media tasa | +0.96 +- 0.13; 97% de 32 celdas |
| e009 lr 2e-4 | Efecto a doble tasa | +1.23 +- 0.15; 97% de 32 celdas |
| e014 comparador | Frases no vistas, g = 2 | Qwen3 +1.23 / -2.15; Beatrix 3s +1.04 / -2.25; nano y arranque sin entrenar no lo logran |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un transformer de difusion de 600M a 512 px es manejable en GPU de consumo, aunque el repositorio no publica cifras.
- GPU recomendadas: no especificadas; el entrenamiento se ejecuta mediante un cuaderno de Colab, lo que sugiere GPUs de consumo o de gama media-alta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 600M, pero no se documenta la VRAM concreta.
- Opciones de despliegue: diffusers (carga de LoRA con `load_lora_weights`), diffusion-pipe y anima-trainer para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geolip-beatrix-sana | 600M (base Sana) + LoRA | 512 px | Difusion con control de estado de animo y conector a lector de bytes | apache-2.0 | Hugging Face, 0 descargas |
| Sana 600M 512px (base) | 600M | 512 px | Difusion texto-a-imagen eficiente | no disponible en la informacion | Hugging Face (Efficient-Large-Model) |
| SD 1.5 | no disponible en la informacion | 512 px | Difusion texto-a-imagen | no disponible en la informacion | Amplia |
| SDXL | no disponible en la informacion | 1024 px | Difusion texto-a-imagen | no disponible en la informacion | Amplia |

La comparativa con alternativas de la misma categoria queda limitada: el autor afirma que Sana de este tamano ofrece como maximo calidad de grado SD15, pero no se aportan cifras de otros modelos en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte que Sana de este tamano "looks horrible" por defecto, con calidad de grado SD15 como maximo; no es un modelo para generacion de imagenes de calidad final.
- Es un repositorio de experimentos, no un checkpoint consolidado: cada carpeta contiene un estado intermedio con su propia receta y resultados.
- Las metricas de estado de animo dependen de un juez CLIP ViT-L/14 con frases fijas; pueden no generalizar a otros idiomas, culturas visuales o estilos.
- El conector hacia Beatrix no esta validado como capacidad de produccion: en e014 el lector nano y el arranque sin entrenar no transportan frases no vistas.
- Riesgo de alucinacion y sesgos: no documentados; al ser un modelo de difusion, los sesgos se manifestarian en la composicion y representacion de las imagenes, sin evaluacion publicada al respecto.
- Idiomas soportados: no disponibles; el condicionamiento textual se ha probado con frases en ingles.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los adaptadores deben verificarse por separado antes de desplegar.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso externo ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/geolip-beatrix-sana
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_600M_512px_diffusers
- Repositorio Sana (NVlabs): https://github.com/NVlabs/Sana
- diffusion-pipe (fork AbstractEyes): https://github.com/AbstractEyes/diffusion-pipe
- anima-trainer: https://github.com/AbstractEyes/anima-trainer
- Paper SANA (referencia citada en la model card): arXiv:2410.10629
- Referencias adicionales citadas por el autor: arXiv:2311.12092, arXiv:2308.10248, arXiv:2404.01154, arXiv:2301.12247, arXiv:2210.10960, arXiv:2208.01626, arXiv:2401.04608, arXiv:2103.00020
