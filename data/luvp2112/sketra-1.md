# luvp2112/sketra-1

## Resumen

Sketra-1 es un modelo de generacion de bocetos vectoriales a partir de texto, desarrollado por Luv Patel (usuario luvp2112). Se trata de un transformer decoder-only de 35,5 millones de parametros que genera secuencias de posiciones de lapiz sobre una rejilla de 64 x 64, produciendo dibujos como trazos vectoriales con un orden de trazo definido. El modelo emplea un codificador de texto OpenCLIP ViT-B/32 congelado (entrenado con LAION-2B) para interpretar la peticion, lo que le permite dibujar palabras que nunca vio dibujadas durante el entrenamiento.

El modelo resuelve la tarea de text-to-sketch (generacion de bocetos a partir de texto) con una salida estructurada y vectorial, en lugar de una imagen rasterizada. Es relevante porque combina un tamano muy reducido (35,5M de parametros, repo de 0,1 GB) con capacidad de generalizacion a conceptos no vistos, y puede ejecutarse en CPU en unos segundos por dibujo. La licencia Apache 2.0 facilita su uso y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 10 capas, anchura 512, 8 cabezas, RMSNorm con QK-norm, MLP con ReLU al cuadrado, sin sesgos, logits con soft-cap a +/-15 |
| Parametros totales | 35.502.336 (35,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt se procesa via OpenCLIP ViT-B/32, orientado a texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB), con config.json y codigo de inferencia en PyTorch |

## Arquitectura y entrenamiento

Sketra-1 es un transformer decoder-only de 10 capas con anchura 512 y 8 cabezas de atencion, con un contexto de 384 tokens. Usa RMSNorm con QK-norm, MLP con ReLU al cuadrado, sin sesgos, y logits con soft-cap a +/-15. El vocabulario tiene 4.100 tokens: 4.096 celdas de rejilla, pen-up, start, end y padding. La generacion se realiza con temperatura 0,3, top-p 0,95, classifier-free guidance de 2,5, estilo limpio, nivel de calidad maximo y un paso de "tidy" determinista. La condicion de texto proviene de un codificador OpenCLIP ViT-B/32 congelado (LAION-2B), que aporta el embedding agrupado y 24 estados de token.

El entrenamiento se realizo sobre 189.860 dibujos de 1.558 palabras: bocetos humanos de Quick, Draw! (79.490), Drawings of THINGS (11.598) y TU-Berlin (7.424); 82.564 dibujos de linea generados por modelos de imagen y convertidos en trazos ordenados; y 8.652 bocetos de ControlSketch. El modelo base se entreno durante 40.000 pasos, y Sketra-1 es el promedio de cuatro ejecuciones de autoentrenamiento que aprendieron de los propios dibujos limpios y reconocidos del modelo base. Se reservaron 192 palabras en todas las etapas para evaluacion. Los datos y el codigo de entrenamiento no se han publicado.

## Capacidades

- Generacion de bocetos vectoriales a partir de texto, con orden de trazo definido sobre una rejilla de 64 x 64.
- Generalizacion a palabras no vistas: el codificador CLIP permite dibujar conceptos que no aparecieron en el entrenamiento.
- Salida en formato vectorial (trazos de puntos [x, y] normalizados en 0..1), con renderizado a imagen y exportacion JSON.
- Muestreo con classifier-free guidance y modo best-of-N: CLIP selecciona el dibujo mas reconocible de varias intentos.
- Estilo de linea limpio unico (no dispone de multiples estilos).
- No dispone de tool calling, function calling, modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles; el prompt se procesa con OpenCLIP ViT-B/32, orientado a texto en ingles.

## Casos de uso

- Generacion de iconos y pictogramas vectoriales: el modelo produce trazos con orden, utiles para exportar a SVG o animar el dibujo paso a paso en interfaces de usuario.
- Ilustracion rapida para prototipos y wireframes: con 35,5M de parametros y ejecucion en CPU en segundos, permite generar bocetos de conceptos en herramientas de diseno sin depender de GPU.
- Educacion y demostraciones de dibujo: al generar secuencias de trazos ordenadas, se puede reproducir el proceso de dibujo como animacion para explicar como se construye una figura.
- Generacion aumentada en pipelines creativos: el modo best-of-N con juicio CLIP permite obtener variantes seleccionadas automaticamente por reconocibilidad en flujos de generacion de contenido.
- Investigacion en generacion de trazos y graficos vectoriales: modelo pequeno y reproducible (pesos y codigo de inferencia publicados) para experimentar con text-to-sketch y autoentrenamiento.
- Aplicaciones de accesibilidad o juego: dibujos simples y reconocibles generados a partir de palabras para juegos de adivinanza, tarjetas o material didactico.
- Prototipado de asistentes de dibujo por voz/texto: integrable en aplicaciones donde el usuario dicta una palabra y recibe un boceto vectorial editable.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 192 palabras reservadas, 10 dibujos por palabra. El reconocimiento lo juzga CLIP ViT-L/14 (OpenAI) entre 1.854 palabras, por lo que son juicios automaticos y no un estudio humano.

| Modelo | Clean | Broken lines | Never-seen top-1 / top-5 | Trained top-5 |
|---|---|---|---|---|
| Sketra-1 | 77% | 17% | 15% / 35% | 47% |
| Sketra-1, best of 4 | 78% | 15% | 20% / 39% | 51% |

El autor indica que Sketra-1 no alcanza los objetivos fijados (90% clean, 56% top-5). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,5M de parametros en safetensors (repo de 0,1 GB) el modelo cabe holgadamente en cualquier GPU consumer, y el autor indica ejecucion en CPU (cuatro dibujos en unos segundos).
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para el modelo y el codificador OpenCLIP ViT-B/32 (unos 600 MB de pesos descargados en la primera ejecucion) es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna; el cuello de botella es el codificador CLIP, no el transformer.
- Opciones de despliegue: codigo de inferencia propio en PyTorch (`python -m sketra.draw` o la clase `Artist`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor indica que cuatro dibujos tardan unos segundos en CPU; no se publican cifras de latencia o throughput en GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card solo compara Sketra-1 consigo mismo (configuracion base frente a best-of-4).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sketra-1 | 35,5M | 384 tokens | 77% clean, 35% top-5 en palabras no vistas (juicio CLIP) | Apache 2.0 | Pesos y codigo de inferencia en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El reconocimiento es la principal carencia: en 77 de las 192 palabras reservadas, ninguno de diez dibujos aparecio en el top-5. Alimentos, materiales y objetos pequenos que se distinguen por detalles funcionan peor; los objetos con contorno distintivo funcionan mejor.
- Solo dibuja de forma fiable en un unico estilo de linea limpio.
- Gran parte de su trazo se aprendio de dibujos de modelos de imagen, por lo que sus sesgos pueden trasladarse a los bocetos.
- No hay filtro de contenido: dibuja lo que se le pida, en lineas simples.
- El prompt se procesa con OpenCLIP ViT-B/32, orientado a texto en ingles; el soporte multilingue no esta documentado.
- Los datos de entrenamiento y el codigo de entrenamiento no se han publicado, lo que limita la reproducibilidad.
- Los datos de entrenamiento provienen de conjuntos con licencias propias (Quick, Draw! es CC BY 4.0) y de modelos de generacion de imagen; conviene verificar que el uso previsto encaja con esas licencias.
- Los resultados de reconocimiento son juicios automaticos de CLIP ViT-L/14, no una evaluacion humana.
- El modelo no cumple los objetivos de calidad fijados por el autor (90% clean, 56% top-5).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvp2112/sketra-1
- Post de lanzamiento, resultados y demo: https://sketra.luvvv.me
- Cita (BibTeX): Patel, Luv (2026), "Introducing Sketra-1", https://sketra.luvvv.me
