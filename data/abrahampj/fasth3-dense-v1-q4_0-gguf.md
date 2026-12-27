# AbrahamPJ/fasth3-dense-v1-q4_0-gguf

## Resumen

AbrahamPJ/fasth3-dense-v1-q4_0-gguf es una cuantizacion Q4_0 en formato GGUF del denoiser de MiniMax H3, destilado a cuatro pasos por FastVideo (FastH3 Preview v1, variante Dense, Data-Free). El modelo resuelve la generacion de video y audio a partir de texto (text-to-video) en cuatro pasos de Euler, y esta empaquetado para ejecutarse en la ruta NPU Hexagon de Nightmare Mobile, una aplicacion Android de generacion de imagen y video en dispositivo desarrollada por el propio autor.

El repositorio deriva de una cuantizacion intermedia de Gestura (Q4_K_M) que se ha recuantizado a Q4_0 porque los kernels de la NPU solo ejecutan Q4_0. Los tensores F32 y la tabla de curva AdaLN se mantienen sin cambios. Segun el autor, evaluado en la CPU del telefono con la misma semilla y prompt, la salida Q4_0 no es mas blanda que la Q4_K_M. El repo ocupa 11,6 GB y los metadatos del Hub indican 20.116.279.777 parametros.

Su relevancia radica en que permite ejecutar un modelo de generacion de video de ~20B en un telefono Android mediante cuantizacion agresiva, destilacion a pocos pasos y aceleracion NPU. La licencia MiniMax H3 Community restringe explicitamente el uso en la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, lo que limita su adopcion en esos territorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de difusion (MiniMax H3) destilado a 4 pasos; el type exacto de la red no esta detallado en la informacion disponible |
| Parametros totales | 20.116.279.777 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | Q4_0 (GGUF); los tensores F32 y la tabla AdaLN se conservan sin cuantizar |
| Idiomas soportados | no disponible; el prompt estructurado de H3 admite segmentos de habla etiquetados (por ejemplo, `[English]`) |
| Licencia | MiniMax H3 Community License (license: other) |
| Formato de pesos | GGUF (unico archivo `fasth3_dense_v1_euler4_q4_0.gguf`, 11.583.540.608 bytes) |

## Arquitectura y entrenamiento

Se trata de un denoiser de difusion de MiniMax H3 destilado a cuatro pasos mediante el proceso de FastVideo (FastH3 Preview v1, Dense, Data-Free). La inferencia se realiza con cuatro pasos Euler sobre la tabla `gestura.adaln.timesteps`, con shift 12 para video y 3 para audio, y CFG 1. El modelo utiliza los VAE de video y audio de H3.

El archivo es una modificacion, no una release upstream: parte del GGUF Q4_K_M de Gestura y se recuantiza a Q4_0 para que los kernels de la NPU Hexagon puedan ejecutarlo. Los tensores F32 y la tabla de curva AdaLN permanecen intactos. En la aplicacion Nightmare Mobile, el codificador de texto es Qwen3-VL-4B con la proyeccion ClipProj de NicoLab28 en lugar del codificador de 32B de H3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con destilacion a cuatro pasos de Euler.
- Generacion de audio asociada, con VAE de audio propio y shift especifico.
- Acepta el prompt estructurado de H3: definiciones de sujeto, resumen, descripcion detallada con segmentos de habla etiquetados, paisaje sonoro y musica.
- Inferencia en dispositivo Android mediante la ruta NPU Hexagon de Nightmare Mobile.
- Integracion con codificador de texto externo (Qwen3-VL-4B con ClipProj) como alternativa al codificador de 32B de H3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues mas alla del etiquetado de idioma en los segmentos de habla.

## Casos de uso

- Generacion de video en dispositivo Android: el modelo se ejecuta en la NPU Hexagon de Nightmare Mobile con cuatro pasos de Euler, lo que permite crear clips de video sin conexion a un servidor y con latencia reducida gracias a la destilacion.
- Creacion de contenido social en movil: con prompts estructurados de H3, un usuario puede generar clips cortos con narracion y paisaje sonoro directamente en el telefono.
- Prototipado de pipelines de video generativo en entornos con recursos limitados: la cuantizacion Q4_0 reduce el peso a ~11,6 GB y conserva los tensores F32 criticos, lo que sirve para validar prompts y configuraciones antes de pasar a modelos de mayor precision.
- Integracion en aplicaciones de edicion de video para movil que requieran generacion de B-roll o fondos animados a partir de descripciones textuales, aprovechando el soporte de audio y habla etiquetada.
- Investigacion sobre cuantizacion NPU: el repositorio documenta la comparativa Q4_0 frente a Q4_K_M en CPU con la misma semilla y prompt, lo que lo convierte en referencia para estudios de degradacion por cuantizacion en modelos de difusion de video.
- Generacion de clips con dialogo y musica: el prompt estructurado permite especificar segmentos de habla (`<d>[English] ...</d>`), paisaje sonoro y musica, adecuado para prototipos de narrativa audiovisual generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una observacion cualitativa: en la CPU del telefono, con la misma semilla y prompt, la salida Q4_0 no es mas blanda que la Q4_K_M.

## Requisitos de hardware

- Tamano del archivo GGUF: 11.583.540.608 bytes (~11,6 GB), lo que implica al menos esa cantidad de almacenamiento y memoria/VRAM para cargar los pesos cuantizados (mas el estado de inferencia y los VAE).
- Dispositivo de referencia: ruta NPU Hexagon en Android (aplicacion Nightmare Mobile); no se especifica el chip concreto.
- No cabe en GPUs de consumo de 8 GB o 12 GB sin tecnicas adicionales de offloading; para 16-24 GB (por ejemplo RTX 4090) no hay datos de compatibilidad publicados.
- Opciones de despliegue: la ruta documentada es Nightmare Mobile con NPU Hexagon; el formato GGUF es compatible en teoria con runtimes GGUF, pero no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles. No se ofrecen tiempos medidos en la NPU, solo la comparacion cualitativa en CPU descrita arriba.
- Codificador de texto: Qwen3-VL-4B con ClipProj de NicoLab28 en la app, en lugar del codificador de 32B de H3, lo que reduce el requisito adicional de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbrahamPJ/fasth3-dense-v1-q4_0-gguf | 20.116.279.777 | GGUF | Q4_0 | MiniMax H3 Community | Hugging Face (9121 descargas) |
| ZawShiShawn/Gestura-FastH3-GGUF | no disponible | GGUF | Q4_K_M (base de este repo) | no disponible en la informacion | Hugging Face |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax H3 Community | Hugging Face |
| FastVideo/FastVideo-FastH3-4-step-Preview-v1-Dense-DataFree | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables alternativos con datos suficientes en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion geografica de licencia: la MiniMax H3 Community License no cubre la Union Europea, el Reino Unido, Corea del Sur ni Estados Unidos; no debe descargarse ni usarse en esos territorios.
- Las restricciones de uso de la seccion V y el Exhibit A de la licencia aplican a cualquier usuario que descargue el archivo.
- El archivo es una modificacion (recuantizacion Q4_0 de un GGUF Q4_K_M de terceros) y no una release oficial; no hay respaldo implicito de MiniMax, FastVideo ni Gestura.
- La cuantizacion Q4_0 puede introducir degradacion frente a modelos completos; la unica evidencia aportada es una comparacion cualitativa en CPU, sin metricas objetivas.
- El codificador de texto recomendado en la app es Qwen3-VL-4B con proyeccion ClipProj en lugar del codificador de 32B de H3, lo que implica un cambio de comportamiento respecto al modelo original.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados mas alla del etiquetado de habla.
- No se documentan requisitos de hardware fuera del entorno Android con NPU Hexagon ni rendimiento medido en GPU de escritorio.
- Repositorio con 0 likes y creado en octubre de 2026; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbrahamPJ/fasth3-dense-v1-q4_0-gguf
- Modelo base: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-Dense-DataFree
- Modelo origen: https://huggingface.co/MiniMaxAI/MiniMax-H3
- GGUF intermedio de Gestura: https://huggingface.co/ZawShiShawn/Gestura-FastH3-GGUF
- Proyeccion ClipProj: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Aplicacion Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
