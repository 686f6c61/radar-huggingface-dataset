# MobiusDevelopment/MiniMax-H3-Uncensored-Q4_K_M

## Resumen

MiniMax H3 Uncensored Q4_K_M es un paquete de cuantizacion GGUF Q4_K_M del modelo generativo de video con audio MiniMax H3, preparado por el usuario MobiusDevelopment para su uso con stable-diffusion.cpp. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de tres componentes procedentes de distintos repositorios: el transformer de difusion pruned FL2VA en Q4_K_M, un text encoder "Sakura" sin censura tambien en Q4_K_M y los VAE de video (fp16) y audio (fp32). El modelo base es MiniMaxAI/MiniMax-H3, un sistema text-to-video con generacion de audio sincronizado.

La relevancia de esta publicacion es practica: empaqueta en un unico repositorio de aproximadamente 32,3 GB todos los ficheros necesarios para ejecutar MiniMax H3 en hardware de consumo mediante stable-diffusion.cpp, con el text encoder desplazado a CPU para reducir el requisito de VRAM a unos 20 GB. El componente "uncensored" corresponde al text encoder Sakura, que elimina las restricciones de contenido del encoder original.

El repositorio cuenta con 868 descargas y 1 like, fue creado el 7 de diciembre de 2026 y esta etiquetado como no apto para todas las audiencias. Los pesos declarados en safetensors suman 20.111.438.744 parametros, aunque el dato de parametros activos, contexto y composicion del entrenamiento no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FL2VA pruned) con text encoder y VAE de video y audio |
| Parametros totales | 20.111.438.744 (segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (transformer y text encoder), fp16 (VAE video), fp32 (VAE audio) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement) |
| Formato de pesos | GGUF (transformer y text encoder), safetensors (VAEs) |

## Arquitectura y entrenamiento

El modelo base MiniMax H3 es un sistema text-to-video con audio compuesto por un diffusion transformer FL2VA (en esta publicacion, en version pruned), un text encoder y dos VAE independientes, uno para video y otro para audio. La ficha del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion de este empaquetado es la integracion de todos los componentes en un flujo unico para stable-diffusion.cpp, con soporte de atencion flash en el backend de difusion (`--diffusion-fa`) y ejecucion del text encoder en CPU (`--backend te=cpu`). El text encoder Sakura es una variante sin censura del encoder original, procedente de otro repositorio. No se documentan innovaciones arquitectonicas adicionales respecto al modelo base.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resoluciones configurables; el ejemplo de la model card usa 640x384 y 25 frames.
- Generacion de audio sincronizado con el video, mediante el VAE de audio dedicado.
- Inferencia con pocos pasos de muestreo: el ejemplo oficial usa 4 steps con cfg-scale 1.0.
- Salida en formato WebM.
- Ejecucion en stable-diffusion.cpp con el text encoder en CPU, lo que permite desplegar en GPU de 20 GB.
- Variante sin censura del text encoder, orientada a contenido para adultos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Generacion de clips cortos para prototipado creativo: con 4 steps y 25 frames a 640x384, el modelo permite iterar rapidamente sobre ideas visuales en una GPU de consumo.
- Creacion de video con audio integrado para redes sociales o demos: el pipeline genera imagen y sonido en una sola pasada, evitando herramientas separadas de doblaje o Foley.
- Investigacion sobre modelos de difusion video-audio: el empaquetado facilita reproducir el modelo base en entornos con stable-diffusion.cpp y comparar el efecto de la cuantizacion Q4_K_M.
- Pruebas de contenido sin restricciones en entornos controlados: el text encoder Sakura permite explorar prompts que el encoder original rechazaria, siempre dentro de los limites legales y eticos indicados por el autor.
- Despliegue en estaciones de trabajo con una unica GPU de 20 GB: al mover el text encoder a CPU, el coste de VRAM se concentra en el transformer y los VAE.
- Integracion en pipelines de generacion por lotes: la CLI de stable-diffusion.cpp permite automatizar la produccion de clips con parametros fijos de resolucion, frames y steps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para el transformer de difusion y los VAE; el text encoder se ejecuta en CPU.
- Espacio en disco: unos 32,3 GB para el repositorio completo.
- GPU recomendadas: no se especifican modelos concretos; se indica un minimo de 20 GB de VRAM, lo que incluye tarjetas como RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo con 24 GB (RTX 3090, RTX 4090); no cabe en tarjetas de 16 GB o menos sin ajustes adicionales.
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli` en modo `vid_gen`; no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de text-to-video con audio que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Contenido solo para adultos: la model card prohibe explicitamente representar a menores y a personas reales sin su consentimiento.
- La licencia MiniMax H3 Community License no cubre la Union Europea, el Reino Unido, Corea del Sur ni Estados Unidos; el uso en esas jurisdicciones queda fuera del alcance de la licencia.
- Los productos construidos con estos pesos deben mostrar "MiniMax H3" en su interfaz.
- El componente "uncensored" elimina las restricciones del text encoder original, lo que incrementa el riesgo de generar contenido inapropiado o ilegal si no se aplican filtros externos.
- Al ser una cuantizacion Q4_K_M, es previsible cierta perdida de calidad frente a los pesos originales en fp16 o fp32, aunque no se cuantifica en la informacion disponible.
- El modelo es un ensamblaje de ficheros de terceros; la procedencia y el mantenimiento de cada componente dependen de sus repositorios originales.
- No se documentan sesgos, idiomas soportados ni comportamiento del modelo ante prompts ambiguos.
- Riesgo de alucinacion visual y de desalineacion entre audio y video no evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MobiusDevelopment/MiniMax-H3-Uncensored-Q4_K_M
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Transformer GGUF de origen: https://huggingface.co/leejet/MiniMax-H3-GGUF
- Text encoder Sakura: https://huggingface.co/webmp3/Sakura-MiniMax-H3-Uncensored-GGUF
- VAEs de origen: https://huggingface.co/unsloth/MiniMax-H3-GGUF
