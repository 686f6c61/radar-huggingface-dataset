# brownvc/R3GAN2-WebGPU

## Resumen

R3GAN2-WebGPU es un paquete de pesos y artefactos de inferencia para el modelo generativo R3GAN2, empaquetados especificamente para su ejecucion en el navegador mediante WebGPU. Lo publica el usuario brownvc (proyecto brownvc/R3GAN2) y deriva del articulo *Magnitude-preserving Discriminators Enable Efficient GANs*, presentado en NeurIPS 2026 por Nick Yiwen Huang, Jackson Woodleigh, Aaron Gokaslan, Xinjie Yi y James Tompkin. El repositorio no contiene checkpoints de PyTorch, sino ficheros `.bin` y `.json` con los generadores ya reempaquetados para WebGPU.

El paquete incluye los generadores de R3GAN2 para ImageNet 256x256 en tres tamanos (S con 17 M de parametros, M con 61 M y L con 131 M), el generador de FFHQ 256x256 en espacio de pixeles, y el decodificador del autoencoder de FLUX.2 (Black Forest Labs) exportado a ONNX y reconvertido a formato plano para WebGPU. Los generadores de ImageNet operan en el espacio latente de ese autoencoder y sus latentes se decodifican con TAEF2 (rapido) o con el decodificador completo de FLUX.2. Su relevancia actual es que permite ejecutar generacion de imagenes incondicional o condicionada por clase enteramente en el cliente, sin servidor, con un tamano de repositorio de 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN (R3GAN2, discriminador con preservacion de magnitud) |
| Parametros totales | 17 M (S), 61 M (M) y 131 M (L) para ImageNet 256x256; FFHQ 256x256 no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | No disponible (pesos en formato binario propio para WebGPU) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Mixta: ImageNet CC BY-NC 4.0 (decodificador TAEF2 MIT), FFHQ CC BY-NC-SA 4.0, decodificador FLUX.2 Apache 2.0; identificador `r3gan2-webgpu-mixed` |
| Formato de pesos | `.bin` y `.json` propios para WebGPU; `vae_dec.onnx` (ONNX) para el decodificador FLUX.2 |

## Arquitectura y entrenamiento

R3GAN2 es una red generativa adversarial (GAN) que, segun el articulo citado, introduce discriminadores con preservacion de magnitud para mejorar la eficiencia del entrenamiento. El repositorio no documenta el numero de tokens, el regimen de entrenamiento, el dataset exacto ni el uso de tecnicas de ajuste como RLHF o DPO; al tratarse de una GAN, estos ultimos no aplican en el sentido habitual de los modelos de lenguaje. Los generadores de ImageNet producen latentes en el espacio del autoencoder de FLUX.2, que se decodifican posteriormente con TAEF2 o con el decodificador completo de FLUX.2. El generador de FFHQ opera directamente en espacio de pixeles.

La innovacion tecnica destacable del paquete es el reempaquetado de los pesos para WebGPU: los ficheros `.bin` y `.json` contienen los pesos y la lista de pasos de ejecucion que la pagina del proyecto carga en el navegador, junto con embeddings de clase y salidas de referencia (`*_test*.bin`) para la autocomprobacion de la demo. Los checkpoints de PyTorch no estan incluidos y, segun la model card, se publicaran junto con el codigo.

## Capacidades

- Generacion incondicional de imagenes 256x256 en espacio latente (ImageNet) o en espacio de pixeles (FFHQ).
- Generacion condicionada por clase en ImageNet 256x256, mediante los embeddings de clase incluidos en los ficheros `imagenet_*_embed.bin`.
- Tres escalas de modelo (S, M, L) para ajustar calidad frente a coste computacional en el navegador.
- Decodificacion de latentes con dos opciones: TAEF2 (rapida) o el decodificador completo de FLUX.2.
- Ejecucion en cliente via WebGPU, sin dependencia de PyTorch ni de un servidor de inferencia.
- Autocomprobacion de la demo mediante salidas de referencia incluidas en el repositorio.
- No se documentan capacidades de texto, codigo, razonamiento, tool calling, agentes, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Demos interactivas en navegador: la pagina del proyecto carga los `.bin` y `.json` directamente en el cliente y genera imagenes 256x256 en WebGPU, por lo que es adecuada para exhibiciones y pruebas de concepto sin backend.
- Generacion de imagenes sin servidor en aplicaciones web: al ejecutarse en el navegador del usuario, evita costes de GPU en servidor y problemas de privacidad de datos, a cambio de un tiempo de carga inicial del orden del gigabyte.
- Prototipado de investigacion en GANs: los tres tamanos de ImageNet permiten comparar escalas S, M y L con los mismos datos de entrada y la misma tuberia de decodificacion.
- Generacion de caras sinteticas 256x256 con el generador FFHQ: util para aumentar datasets de rostros o para pruebas de pipelines de vision por computador, siempre respetando la licencia CC BY-NC-SA 4.0.
- Validacion de tuberias de decodificacion latente: los latentes de ImageNet pueden decodificarse con TAEF2 o con el decodificador FLUX.2, lo que permite comparar fidelidad y velocidad de ambos decodificadores.
- Integracion en herramientas de edicion o creacion web de bajo consumo: los modelos S (17 M) y M (61 M) son lo bastante pequenos para ejecutarse en GPU integradas compatibles con WebGPU, con la limitacion de la licencia no comercial.
- Referencia para reempaquetado de pesos: el formato `.bin`/`.json` y el script de pasos sirven como ejemplo de conversion de un modelo de difusion o GAN a WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, IS ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,4 GB en disco, por lo que el consumo de memoria en el navegador sera del orden de esa cifra o superior segun el modelo y el decodificador cargados.
- GPU recomendadas: no se especifican; al ejecutarse via WebGPU, requiere un navegador y una GPU con soporte WebGPU (Chrome, Edge o Firefox recientes).
- Compatibilidad con GPU de consumo: previsiblemente si en GPU integradas y dedicadas con WebGPU, dado el tamano reducido de los generadores (17 M a 131 M de parametros), aunque el decodificador FLUX.2 anade coste.
- Opciones de despliegue: navegador con WebGPU (pagina del proyecto); el decodificador FLUX.2 esta tambien en ONNX (`vae_dec.onnx`), lo que permite ejecutarlo con runtimes ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el paquete comparte espacio latente con el autoencoder de FLUX.2 (Black Forest Labs), pero no se ofrecen comparativas numericas con otras GANs ni con modelos de difusion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R3GAN2-WebGPU (S/M/L) | 17 M / 61 M / 131 M | No aplica | No disponible | Mixta (CC BY-NC 4.0, CC BY-NC-SA 4.0, Apache 2.0, MIT) | Hugging Face, WebGPU |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos no estan pensados para PyTorch: son artefactos especificos para WebGPU y los checkpoints de PyTorch se publicaran mas adelante con el codigo.
- Licencia no comercial para los generadores: ImageNet bajo CC BY-NC 4.0 y FFHQ bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de las imagenes generadas y de los pesos.
- La licencia del repositorio es mixta (`r3gan2-webgpu-mixed`) y cada componente tiene su propia licencia; es necesario revisar `LICENSE.md`, `NOTICE` y los ficheros de licencia incluidos antes de redistribuir.
- El generador FFHQ hereda las restricciones de la licencia de FFHQ (CC BY-NC-SA 4.0), incluida la obligacion de compartir igual.
- Riesgo de sesgos y de contenido no deseado propio de modelos generativos entrenados con datasets como ImageNet y FFHQ; no se documentan filtros de seguridad.
- Al ser una GAN incondicional o condicionada por clase, no admite prompts de texto ni control fino sobre el contenido generado.
- El tamano del repositorio (1,4 GB) implica una carga inicial considerable en el navegador, especialmente en conexiones lentas o dispositivos moviles.
- No se documentan idiomas ni capacidades multilingues porque el modelo no procesa texto.
- No hay informacion sobre latencia, requisitos minimos de GPU ni comportamiento en navegadores sin WebGPU.

## Enlaces

- Hugging Face: https://huggingface.co/brownvc/R3GAN2-WebGPU
- Pagina del proyecto y demos en vivo: https://cs.brown.edu/people/blank/jtompki1/r3gan2/
- Codigo: https://github.com/brownvc/R3GAN2
- Articulo citado: Huang, Woodleigh, Gokaslan, Yi y Tompkin, *Magnitude-preserving Discriminators Enable Efficient GANs*, NeurIPS 2026.
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
