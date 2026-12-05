# dronefreak/oknet-csd

## Resumen

OKNet-CSD es un checkpoint de la red Omni-Kernel Network (OKNet), una arquitectura convolucional disenada para restauracion de imagenes, especializada aqui en la tarea de eliminacion de nieve (desnowing) sobre imagenes individuales. Lo desarrolla Yuning Cui y colaboradores, publicado en el paper "Omni-Kernel Network for Image Restoration" (AAAI 2024). Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que replica los pesos oficiales sin modificarlos, anade una copia en safetensors, un config.json y una evaluacion independiente.

El modelo resuelve un problema acotado pero bien definido: dada una fotografia con nieve sintetica superpuesta, devuelve una version limpia de la escena. Con solo 4,72 millones de parametros, OKNet consigue un campo receptivo amplio gracias a situar convoluciones de gran tamano (63x63, 1x63, 63x1) en el cuello de botella de una U-Net convolucional de tres escalas. Es relevante para quien necesite un modelo ligero de restauracion de imagen que quepa en cualquier GPU consumer y que pueda integrarse en pipelines de vision por computador.

El checkpoint se ha entrenado exclusivamente sobre el split de entrenamiento del dataset CSD (8.000 pares sinteticos nieve/limpio) y ha sido evaluado por el autor del espejo sobre el split de test de 2.000 pares, obteniendo 37,99 dB de PSNR y 0,988 de SSIM. La licencia es MIT, lo que facilita su uso comercial, aunque la naturaleza sintetica de los datos de entrenamiento limita su transferencia a fotografias reales con nieve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OKNet (Omni-Kernel Network), U-Net convolucional de tres escalas con modulo omni-kernel en el cuello de botella |
| Parametros totales | 4.722.857 (4,72 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original; el modelo es lo bastante pequeno para FP32/FP16 sin cuantizar) |
| Idiomas soportados | no aplica (procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y pickle de PyTorch original (csd.pkl) |

## Arquitectura y entrenamiento

OKNet es una red convolucional con estructura de U-Net de tres escalas en estilo multi-entrada y multi-salida: devuelve tres salidas a resolucion 1/4, 1/2 y completa, siendo la ultima el resultado final. El elemento distintivo es el modulo omni-kernel, situado en el cuello de botella (la resolucion mas baja), que combina tres ramas: una rama local con convoluciones depthwise de 63x63, 1x63 y 63x1; una rama global que repondera caracteristicas en el dominio de la frecuencia mediante atencion de canal basada en FFT y una etapa de compuerta frecuencial; y una rama local 1x1. Colocar los kernels grandes en el cuello de botella permite obtener un campo receptivo amplio con solo 4,72 M de parametros.

El entrenamiento se ha realizado sobre el split de entrenamiento del dataset CSD, compuesto por 8.000 pares sinteticos de imagen con nieve e imagen limpia. No se dispone de informacion sobre el numero exacto de iteraciones, funcion de perdida detallada, composicion completa del dataset ni sobre si se aplicaron tecnicas de refinamiento posteriores como RLHF o DPO (no aplicables en este dominio). La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal, mas alla del propio modulo omni-kernel.

## Capacidades

- Eliminacion de nieve en imagenes individuales (single image desnowing): recibe una imagen RGB con nieve sintetica y devuelve la version limpia.
- Restauracion de imagen a resolucion completa: la salida final es la de resolucion completa (la tercera de las tres salidas), recortada a las dimensiones originales tras el padding reflectante.
- Procesamiento de imagenes de cualquier tamano: el codigo de uso rellena (padding reflectante) los lados derecho e inferior hasta un multiplo de 4 y recorta la salida.
- Inferencia ligera: 4,72 M de parametros permiten ejecucion en CPU y GPU de gama baja.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision image-to-image.
- No dispone de modo thinking, vision adicional, audio ni otras capacidades especiales mas alla de la restauracion de imagen.

## Casos de uso

- Preprocesado en pipelines de vision por computador: eliminar la nieve sintetica de imagenes antes de tareas de deteccion, segmentacion o seguimiento, mejorando la calidad de la entrada para modelos posteriores.
- Limpieza de datasets de imagenes: aplicar el modelo a lotes de imagenes con artefactos de nieve para normalizar la calidad visual antes de entrenar otros modelos.
- Demostraciones y prototipos de restauracion de imagen: su tamano reducido y su licencia MIT lo hacen idoneo para pruebas de concepto y cuadernos de investigacion.
- Integracion en herramientas de edicion fotografica: como paso de restauracion automatica en aplicaciones de escritorio o web que procesen imagenes con nieve sintetica.
- Evaluacion comparativa de arquitecturas de restauracion: sirve como referencia ligera (4,72 M de parametros) frente a modelos mas pesados en estudios de eficiencia.
- Investigacion academica sobre modulos omni-kernel: el checkpoint permite reproducir y extender los experimentos del paper AAAI 2024 con un coste computacional minimo.
- Despliegue en dispositivos con recursos limitados: al caber en CPU y en GPUs consumer, puede ejecutarse en entornos sin aceleradores de gama alta.

## Benchmarks y rendimiento

Resultados medidos por el autor del espejo sobre el split de test del dataset CSD (2.000 pares), usando el codigo de evaluacion oficial:

| Metrica | Valor |
|---|---|
| PSNR (dB) | 37,99 |
| SSIM | 0,988 |

La model card indica que el README oficial no lista resultados por dataset (estan en el paper AAAI 2024, no transcritos en la ficha). No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,72 M de parametros, los pesos ocupan aproximadamente 19 MB en FP32 y unos 9,5 MB en FP16, mas el espacio de activaciones segun la resolucion de la imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (el codigo oficial vive en el repositorio c-yn/OKNet); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card del espejo incluye una tabla de otros modelos de restauracion de Yuning Cui medidos con el mismo codigo de evaluacion. Comparativa con alternativas de la misma categoria (desnowing y dehazing):

| Modelo | Tarea | Entrenado en | Parametros | Test set | PSNR / SSIM |
|---|---|---|---|---|---|
| OKNet (este) | desnowing | CSD | 4,72 M | CSD test | 37,99 / 0,988 |
| ConvIR-S | desnowing | CSD | 5,53 M | CSD test | 38,43 / 0,988 |
| ConvIR-S | dehazing | RESIDE-ITS | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| ConvIR-B | dehazing | RESIDE-ITS | 8,63 M | SOTS indoor | 42,72 / 0,997 |

En la tarea de desnowing sobre CSD, ConvIR-S obtiene un PSNR ligeramente superior (38,43 frente a 37,99) con algo mas de parametros (5,53 M frente a 4,72 M) y el mismo SSIM. No se dispone de comparaciones con otros modelos de desnowing fuera de la familia de Yuning Cui en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (CSD): la propia model card advierte que los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales con nieve.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de restauracion, puede generar texturas o detalles inexistentes en zonas donde la nieve ocluye informacion.
- Dominio limitado: solo realiza desnowing; no es un modelo de texto, codigo, razonamiento ni vision general.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos, pero la composicion del dataset CSD no esta detallada en la informacion disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo es un espejo no oficial de pesos oficiales; conviene verificar la procedencia y los terminos del repositorio original.
- Requisito de padding: la entrada debe rellenarse a un multiplo de 4 en los lados derecho e inferior; omitir este paso puede producir errores o resultados incorrectos.
- Sin soporte de cuantizacion documentado: no se han publicado variantes GGUF ni cuantizadas; el uso se limita a PyTorch con los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/oknet-csd
- Repositorio oficial de codigo: https://github.com/c-yn/OKNet
- Paper (AAAI 2024): https://ojs.aaai.org/index.php/AAAI/article/view/27907
- Dataset CSD (espejo): https://huggingface.co/datasets/dronefreak/CSD
- Repositorio ConvIR-S entrenado en CSD: https://huggingface.co/dronefreak/convir-s-csd
- Repositorio ConvIR-S entrenado en RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Repositorio ConvIR-B entrenado en RESIDE-ITS: https://huggingface.co/dronefreak/convir-b-reside-its
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
