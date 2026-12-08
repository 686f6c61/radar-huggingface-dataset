# Illaitar/dbisf

## Resumen

dbisf es una coleccion de pesos optimizados para desenfoque de movimiento (motion deblurring) en imagen y video, publicada por Nikita Alutis, Egor Chistov y Dmitriy Vatolin en el marco del proyecto "Deblurring Is Solved" (dbis). No es un modelo unico, sino un repositorio que agrupa versiones "fast and light" de redes de desenfoque ya publicadas (NAFNet, BSSTNet, DSTNet+, Turtle, AdaRevD, ALGNet, BasicVSR++, CDVD-TSP, ChaIR, Concertormer, ConvIR-L, entre otras), reempaquetadas en ficheros `.wpk` de menor tamano y menor tiempo de ejecucion que los checkpoints originales de sus autores.

El objetivo del proyecto es hacer reproducible y accesible la investigacion en deblurring: cada carpeta contiene un unico fichero de pesos, una tarjeta JSON con el sha256, el checkpoint de origen con su md5 y los argumentos de red, una model card y los terminos de licencia heredados del checkpoint original. La promesa declarada es que estas versiones ligeras quedan como maximo 0,05 dB por debajo de la PSNR media de los autores en cada conjunto de test del benchmark.

La relevancia actual es doble: por un lado ofrece un catalogo de 116 modelos de restauracion listos para descargar de forma granular (un solo modelo, no el repositorio entero de 2,8 GB); por otro, expone con transparencia las condiciones legales de cada checkpoint de origen, algo poco habitual en repositorios de vision por computador. El paper asociado es arXiv:2612.10878.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: NAFNet, BSSTNet, DSTNet+, Turtle, AdaRevD, ALGNet, BasicVSR++, CDVD-TSP, CDVD-TSPNL, ChaIR, Concertormer, ConvIR-L, entre otras redes de deblurring publicadas |
| Parametros totales | no disponible (depende de cada red; los ficheros van de 6 MB a 148 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.wpk` propietarios del paquete `dbis`, no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | no disponible (procesa imagenes y video, no texto) |
| Licencia | per-model-terms-of-the-authors; varia por carpeta (MIT, Apache-2.0, BSD-3-Clause, Academic Public License no comercial, o sin licencia) |
| Formato de pesos | `.wpk` (fichero propio del paquete `dbis`), con tarjeta JSON asociada |
| Tamano del repositorio | 2,8 GB (116 modelos) |
| Entrada / salida | imagen o secuencia de video a imagen restaurada (pipeline image-to-image) |
| Framework | PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

dbisf no entrena redes nuevas: redistribuye checkpoints ya publicados por sus autores originales, reempaquetados en un formato `.wpk` mas ligero. Cada entrada del catalogo corresponde a una arquitectura distinta (NAFNet de ECCV 2022, BSSTNet de CVPR 2024, DSTNet+ de TPAMI 2025, Turtle de NeurIPS 2024, AdaRevD de CVPR 2024, ALGNet de ACM MM 2024, BasicVSR++ de CVPR 2022, CDVD-TSP de CVPR 2020, ChaIR de Knowledge-Based Systems 2023, Concertormer de ICCV 2025, ConvIR-L de IEEE TPAMI 2024), por lo que no existe una unica arquitectura ni un unico esquema de entrenamiento comun.

La mayoria de los modelos estan entrenados sobre el conjunto GoPro, el benchmark de referencia para motion deblurring. Algunas variantes incorporan sufijos que indican estrategias de inferencia o entrenamiento especificas: `TLC` (probablemente tiled o test-time local, segun la nomenclatura del proyecto), `Btiled` (procesamiento por teselas) y `NL` (no-local). El autor advierte que ALGNet, aunque se distribuye con el fichero GoPro de sus autores, tiene datos de entrenamiento que no son exclusivamente GoPro segun las notas del benchmark. No se documentan en la informacion disponible detalles sobre numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que son modelos de restauracion de imagen y no de lenguaje.

## Capacidades

- Desenfoque de movimiento en imagenes individuales (single-image motion deblurring).
- Desenfoque de movimiento en video (video deblurring) mediante modelos como BasicVSR++ y CDVD-TSP.
- Restauracion de imagen generica dentro del ambito del deblurring (image restoration).
- Procesamiento por teselas para imagenes de alta resolucion en las variantes `Btiled` y `TLC`.
- Seleccion de compromiso entre calidad y coste: las variantes ligeras (`dbisf-*`) frente a las que reproducen exactamente la salida de los autores (`dbis-*`, en el repositorio Illaitar/dbis).
- Carga selectiva de un unico modelo mediante `dbis.load("dbisf-<metodo>")` o `hf_hub_download`, sin descargar el repositorio completo.
- Verificacion de integridad mediante sha256 del fichero de pesos y md5 del checkpoint de origen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro.

## Casos de uso

- Restauracion de video de vigilancia: aplicar `dbisf-BasicVSRPlusPlus` (9 MB) o `dbisf-CDVD-TSP` (18 MB) sobre secuencias grabadas con camaras de seguridad donde el movimiento de sujetos o vehiculos introduce desenfoque, con un coste de almacenamiento minimo por modelo.
- Postproduccion fotografica: usar `dbisf-NAFNet-64` (66 MB, 33,70 dB en GoPro) para recuperar imagenes tomadas a pulso o con exposicion larga, integrándolo en un pipeline de retoque por lotes.
- Restauracion de metraje historico o de archivo: `dbisf-DSTNetPlus-L` (16 MB, 35,70 dB) ofrece una relacion calidad/tamano muy alta para digitalizar y limpiar grabaciones antiguas con desenfoque de movimiento.
- Preprocesado para vision por computador: limpiar frames desenfocados antes de pasarlos a un detector de objetos o un sistema de reconocimiento facial, usando `dbisf-Concertormer-lite` (34 MB) por su bajo coste en GPU.
- Investigacion reproducible en deblurring: descargar un unico modelo con verificacion sha256 y comparar su PSNR contra el checkpoint original, ya que el proyecto garantiza como maximo 0,05 dB de diferencia en la PSNR media del benchmark.
- Despliegue en dispositivos con recursos limitados: `dbisf-CDVD-TSPNL` (6 MB) o `dbisf-BasicVSRPlusPlus` (9 MB) caben en GPUs de gama baja o incluso en entornos embebidos para restauracion en tiempo casi real.
- Evaluacion de licencias en produccion: usar la columna Terms del catalogo para filtrar solo modelos MIT o Apache-2.0 (por ejemplo `dbisf-NAFNet-64`, `dbisf-BSSTNet`, `dbisf-DSTNetPlus-L`) y evitar los 26 modelos no comerciales y los 27 sin licencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los valores de PSNR en GoPro para cada modelo del catalogo. No se aportan resultados de otros benchmarks (SSIM, LPIPS, RedS, etc.) ni comparaciones con modelos externos al proyecto.

| Modelo | Metodo | PSNR GoPro (dB) | Tamano |
|---|---|---:|---:|
| dbisf-BSSTNet | BSSTNet (CVPR 2024) | 35,9425 | 42 MB |
| dbisf-DSTNetPlus-L | DSTNet+ L (TPAMI 2025) | 35,6999 | 16 MB |
| dbisf-Turtle | Turtle (NeurIPS 2024) | 34,5316 | 68 MB |
| dbisf-AdaRevD-Btiled | AdaRevD (CVPR 2024) | 34,4935 | 148 MB |
| dbisf-Concertormer-TLC | Concertormer (ICCV 2025) | 34,4150 | 59 MB |
| dbisf-Concertormer-lite-TLC | Concertormer-lite (ICCV 2025) | 34,1788 | 34 MB |
| dbisf-Concertormer | Concertormer (ICCV 2025) | 34,0725 | 59 MB |
| dbisf-BasicVSRPlusPlus | BasicVSR++ (CVPR 2022) | 34,0288 | 9 MB |
| dbisf-Concertormer-lite | Concertormer-lite (ICCV 2025) | 33,8562 | 34 MB |
| dbisf-NAFNet-64 | NAFNet (ECCV 2022) | 33,7041 | 66 MB |
| dbisf-ALGNetTLC | ALGNet (ACM MM 2024) | 33,4933 | 35 MB |
| dbisf-AdaRevD-B | AdaRevD (CVPR 2024) | 33,4369 | 148 MB |
| dbisf-RevD-S | AdaRevD (CVPR 2024) | 33,3428 | 105 MB |
| dbisf-ChaIR | ChaIR (KBS 2023) | 33,2475 | 16 MB |
| dbisf-ConvIR-L | ConvIR-L (TPAMI 2024) | 33,2164 | 17 MB |
| dbisf-CDVD-TSPNL | CDVD-TSPNL (TPAMI 2023) | 32,9310 | 6 MB |
| dbisf-ALGNet | ALGNet (ACM MM 2024) | 32,8874 | 35 MB |
| dbisf-CDVD-TSP | CDVD-TSP (CVPR 2020) | 31,5990 | 18 MB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, los ficheros de pesos van de 6 MB a 148 MB, por lo que la VRAM necesaria para inferencia es muy inferior a la de un modelo de lenguaje; las variantes ligeras caben en cualquier GPU consumer actual.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100) puede ejecutar los modelos; las variantes `Btiled` y `TLC` estan pensadas para reducir el pico de memoria en imagenes grandes mediante teselado.
- Cabe en GPU consumer: si, todas las variantes del catalogo, incluidas las de 148 MB (AdaRevD-B), dado que el coste dominante es la resolucion de la imagen, no los pesos.
- Opciones de despliegue: paquete Python `dbis` (`pip install "deblurring-is-solved @ git+https://github.com/illaitar/deblurring-is-solved"`), `huggingface_hub` (`hf_hub_download`) o la CLI `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor afirma que las versiones `dbisf-*` tienen un tiempo de ejecucion menor que los checkpoints originales, pero no se aportan cifras.

## Comparativa con modelos similares

La comparacion natural es contra los checkpoints originales de los autores, que el propio proyecto distribuye en el repositorio Illaitar/dbis. No se dispone de datos de modelos externos al proyecto.

| Modelo | Tipo | PSNR GoPro | Tamano | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| dbisf-NAFNet-64 | Version ligera | 33,7041 | 66 MB | MIT | Hugging Face |
| dbis-NAFNet-64 | Salida original del autor | no disponible en esta ficha | no disponible | MIT | Hugging Face (Illaitar/dbis) |
| dbisf-BSSTNet | Version ligera | 35,9425 | 42 MB | MIT / BSD-3-Clause | Hugging Face |
| dbisf-AdaRevD-B | Version ligera | 33,4369 | 148 MB | Academic Public License (no comercial) | Hugging Face |
| dbisf-CDVD-TSPNL | Version ligera | 32,9310 | 6 MB | MIT | Hugging Face |

La diferencia declarada entre `dbisf-*` y `dbis-*` es de como maximo 0,05 dB de PSNR media en cada conjunto de test, con menor tamano y menor tiempo de ejecucion para las versiones `dbisf-*`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso. Cualquier uso en esos ambitos es inaplicable.
- Terminos heterogeneos por carpeta: de los 116 modelos, 26 son solo para uso no comercial y 27 provienen de repositorios sin licencia declarada (todos los derechos reservados, compartidos solo para investigacion y evaluacion). Es obligatorio leer el `LICENSE.md` de cada carpeta antes de usar un fichero.
- La licencia global del repositorio es `per-model-terms-of-the-authors`, no una licencia unica; no se puede asumir MIT o Apache-2.0 para todo el catalogo.
- El autor advierte que ALGNet se distribuye con el fichero GoPro de sus autores, pero sus datos de entrenamiento no son exclusivamente GoPro; los resultados de PSNR pueden no ser comparables de forma estricta con el resto.
- Formato de pesos propietario `.wpk`: requiere el paquete `dbis` o el conocimiento del formato para cargarlo; no hay conversion documentada a safetensors, ONNX ni GGUF.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque el modelo no procesa texto; el riesgo principal es la aparicion de artefactos de restauracion (halos, sobre-suavizado, texturas inventadas) en imagenes con desenfoque severo o fuera de la distribucion de GoPro.
- Sin datos publicados de latencia, throughput ni consumo de VRAM: la planificacion de produccion debe medirse empiricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente fuera del paper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Illaitar/dbisf
- Repositorio de versiones originales: https://huggingface.co/Illaitar/dbis
- Paper: https://arxiv.org/abs/2612.10878
- Repositorio GitHub del proyecto: https://github.com/illaitar/deblurring-is-solved
- Sitio del benchmark: https://deblurring.io/
- Ejemplo de carpeta de modelo: https://huggingface.co/Illaitar/dbisf/tree/main/dbisf-NAFNet-64
