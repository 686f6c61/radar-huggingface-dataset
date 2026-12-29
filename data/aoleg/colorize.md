# aoleg/colorize

## Resumen

aoleg/colorize es un repositorio de modelos de colorizacion de imagen publicado por el desarrollador aoleg, pensado para la aplicacion de escritorio SR Upscale (Windows, C++ con motor CUDA propio). Contiene tres checkpoints de DDColor-L en formato safetensors (variantes Artistic, Natural y un ajuste fino llamado Old photos), una coleccion de adaptadores LoRA para Kandinsky ImageSR 2.0 orientados a estilos de color, y un modelo de seleccion derivado de SAM 2.1 (Hiera tiny) sin las partes de video.

El problema que resuelve es doble: colorizar fotografias en blanco y negro o en sepia, y recuperar tonalidad y color en fotografias desvaidas, quemadas o con slides oscuros. La parte principal se basa en DDColor (ICCV 2023, Xiaoyang Kang et al.), una arquitectura de doble decodificador para colorizacion fotorrealista; el repositorio redistribuye los pesos originales de piddnad/ddcolor_artistic y piddnad/ddcolor_modelscope convertidos a safetensors en bfloat16, junto con un ajuste propio entrenado sobre fotografias del archivo PastVu y transporte de epoca simuladas en gris.

Es relevante porque empaqueta en un unico repositorio, con nombres de tensor y metadatos listos para un motor de inferencia nativo, tanto los modelos de colorizacion como los LoRA de restauracion de color y el modelo de segmentacion por punto, todo con licencia Apache-2.0. No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto ni soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor-L (doble decodificador para colorizacion) para los tres checkpoints principales; LoRA sobre Kandinsky ImageSR 2.0 (4B) en la carpeta adapters; SAM 2.1 Hiera tiny en la carpeta selection |
| Parametros totales | No disponible para DDColor-L en la informacion proporcionada; Kandinsky ImageSR 2.0: 4B; SAM 2.1 Hiera tiny: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | Pesos en bfloat16 para los DDColor; half precision para las matrices del modelo de seleccion; no se documentan cuantizaciones adicionales |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

Los tres checkpoints principales son DDColor-L, el modelo de colorizacion de doble decodificador presentado en "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (ICCV 2023). El repositorio no reentrena los pesos base de Artistic ni Natural: los convierte de pickle de PyTorch a safetensors en bfloat16, con nombres de tensor y metadatos adaptados al motor de SR Upscale. Segun el model zoo de DDColor, Natural (ModelScope) se entreno sobre ImageNet y Artistic sobre ImageNet mas datos privados.

El checkpoint Old photos si es un ajuste fino propio: se partio de Artistic y se entreno con fotografias en color del archivo PastVu y un conjunto de fotografias de transporte de epoca, convertidas a gris mediante una respuesta de pelicula simulada; ademas se entreno para el pase local por mosaicos (tiled local pass) de la aplicacion. Los adaptadores LoRA de la carpeta adapters no derivan de DDColor, sino que se entrenaron sobre Kandinsky ImageSR 2.0 (4B, MIT) y requieren sus pesos para funcionar. El modelo de seleccion es SAM 2.1 en su variante mas pequena (Hiera tiny), convertido a safetensors con otros nombres de tensor, sin las partes de video, con los pasos lineales fijos plegados en los pesos y las matrices en media precision.

## Capacidades

- Colorizacion de fotografias en blanco y negro con dos estilos: Artistic (color vivido) y Natural (color contenido).
- Colorizacion especifica de fotografias en blanco y negro y viradas, en especial pelicula de los anos 1950 a 1980, con el checkpoint Old photos.
- Coloreado con estilos de pelicula antigua (Vintage film, Vintage film 2) y aspecto moderno (Modern look) mediante adaptadores LoRA sobre Kandinsky ImageSR 2.0.
- Recuperacion de tonos en blancos quemados y negros empastados, y apertura de diapositivas oscuras (adaptador Recover tones 2).
- Recuperacion de color en fotografias desvaidas y teñidas (adaptador Faded photos).
- Colorizacion guiada por el color residual de fotografias desvaidas y teñidas (adaptador Guided color), con la advertencia de que los colores pueden diferir de los originales.
- Recuperacion experimental de cielos sobreexpuestos (Sky recovery, trial 3), con efecto limitado en cielos totalmente blancos segun el autor.
- Seleccion de objetos por punto en una fotografia (modelo de seleccion SAM 2.1), destinado a herramientas de retoque de versiones posteriores de SR Upscale.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, soporte de agentes, capacidades multilingues ni thinking mode, porque no es un modelo de lenguaje.

## Casos de uso

- Restauracion de archivo fotografico familiar: pasar por el checkpoint Old photos las copias en blanco y negro o sepia de pelicula de 1950-1980 en SR Upscale, que aplica el pase por mosaicos para el que el modelo fue entrenado.
- Digitalizacion de fondos historicos: usar Natural o Artistic segun se prefiera color contenido o vivido, con la ventaja de que ambos pesos estan bajo Apache-2.0 y verificados en safetensors.
- Recuperacion de color en copias desvaidas: aplicar el adaptador Faded photos sobre Kandinsky ImageSR 2.0 para devolver el color a copias impresas que han perdido saturacion.
- Recuperacion de tonos en escaneos de diapositivas: aplicar Recover tones 2 a diapositivas oscuras o con altas luces quemadas antes de la ampliacion, de modo que el rango tonal recuperado no se amplifique despues.
- Acabado estilistico de una restauracion: elegir Vintage film, Vintage film 2 o Modern look para fijar la paleta de una coleccion completa y mantener coherencia visual entre imagenes.
- Segmentacion para retoque local: usar el modelo de seleccion (SAM 2.1 Hiera tiny) en versiones posteriores de SR Upscale para senalar una region con un punto y aplicar el retoque solo a esa zona.
- Integracion en un flujo de trabajo propio: al estar los pesos en safetensors con nombres de tensor documentados por el autor, un desarrollador puede cargarlos en su propio pipeline, siempre que respete la dependencia de los pesos de Kandinsky ImageSR 2.0 para los LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los checkpoints DDColor-L en bfloat16: no disponible en la informacion proporcionada; el peso total del repositorio es de 3,8 GB e incluye tres DDColor, varios LoRA y el modelo de seleccion, por lo que cada checkpoint individual es una fraccion de ese total.
- Los adaptadores LoRA requieren los pesos de Kandinsky ImageSR 2.0, un modelo de 4B parametros; la VRAM concreta de inferencia no esta documentada.
- GPU recomendadas: no documentadas por el autor para los modelos. La aplicacion SR Upscale exige GeForce RTX serie 30 o posterior y Windows 11 de 64 bits, con lo que se deduce compatibilidad con GPU de consumo de esa generacion en adelante, pero no se publican cifras de VRAM por modelo.
- Opciones de despliegue: la via prevista es SR Upscale (aplicacion Windows en C++ con motor CUDA propio, sin Python). Al estar en safetensors, los checkpoints pueden cargarse desde Python u otros motores, aunque el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI (ninguno aplica a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| aoleg/colorize | No disponible para DDColor-L; LoRA sobre 4B | Colorizacion, recuperacion de tonos y color, seleccion por punto | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| piddnad/ddcolor_artistic | No disponible | Colorizacion fotorrealista (DDColor-L artistico) | Apache-2.0 | Hugging Face (pesos originales de los que deriva) |
| piddnad/ddcolor_modelscope | No disponible | Colorizacion fotorrealista (DDColor-L entrenado en ImageNet) | Apache-2.0 | Hugging Face (pesos originales de los que deriva) |
| Kandinsky ImageSR 2.0 | 4B | Superresolucion y colorizacion de imagen | MIT | Hugging Face (base de los LoRA) |

La ventaja de aoleg/colorize frente a los originales es el empaquetado: pesos en safetensors en bfloat16, adaptadores de estilo y restauracion adicionales y un ajuste para pelicula antigua que no existe en los repositorios base. Su desventaja es la falta de documentacion sobre parametros, hardware y metricas, y que los adaptadores dependen de otro modelo de 4B.

## Limitaciones y advertencias

- El modelo coloriza; no recupera el color real original: los adaptadores Guided color y Faded photos pueden producir colores distintos de los que habia en la fotografia.
- El adaptador Guided color no funciona en SR Upscale 0.4.0: requiere una version posterior segun el propio autor.
- El modelo de seleccion no se usa en SR Upscale 0.4.2 ni en versiones anteriores.
- Sky recovery (trial 3) es experimental y, segun el autor, tiene poco efecto sobre cielos completamente blancos.
- Los adaptadores LoRA no son autonomos: necesitan los pesos de Kandinsky ImageSR 2.0 (4B) para ejecutarse, con el coste de memoria correspondiente.
- No hay datos publicados de benchmarks, tamano de parametros de DDColor-L, VRAM ni latencia, lo que impide estimar rendimiento sin medir directamente.
- La aplicacion de referencia solo funciona en Windows 11 de 64 bits con GeForce RTX serie 30 o superior; el uso en Linux o macOS no esta soportado por el autor.
- El repositorio no documenta sesgos ni riesgos de alucinacion propios; al ser colorizacion de imagen, el riesgo relevante es la invencion de colores no presentes en la escena, especialmente en paisajes, piel y objetos con color canonico.
- Las restricciones de licencia del codigo de SR Upscale son distintas de las del repositorio: el codigo es MIT y los pesos son Apache-2.0; verificar la cadena de licencias al redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aoleg/colorize
- Carpeta de adaptadores LoRA: https://huggingface.co/aoleg/colorize/tree/main/adapters
- Carpeta del modelo de seleccion: https://huggingface.co/aoleg/colorize/tree/main/selection
- Aplicacion SR Upscale: https://github.com/aoleg/SR-Upscale
- DDColor, codigo original: https://github.com/piddnad/DDColor
- DDColor Artistic en Hugging Face: https://huggingface.co/piddnad/ddcolor_artistic
- DDColor ModelScope en Hugging Face: https://huggingface.co/piddnad/ddcolor_modelscope
- Kandinsky ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- SAM 2, codigo original: https://github.com/facebookresearch/sam2
- Pesos originales SAM 2.1 Hiera tiny: https://huggingface.co/facebook/sam2.1-hiera-tiny
