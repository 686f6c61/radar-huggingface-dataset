# JuanP31/LLIE-VLM-Benchmark

## Resumen

LLIE-VLM-Benchmark no es un modelo generativo al uso, sino un repositorio de 22 checkpoints entrenados de forma controlada para comparar metodos de mejora de imagenes en condiciones de baja luminosidad (low-light image enhancement, LLIE), tanto clasicos como basados en modelos vision-lenguaje (VLM). Lo publica JuanP31 y su proposito es la reproducibilidad: cada checkpoint se ha reentrenado bajo un protocolo comun (P2) sobre el mismo conjunto de entrenamiento (LOLv2-Real, 689 pares) y con la receta original de cada autor, evaluando siempre el ultimo checkpoint para evitar fugas de informacion.

El repositorio cubre familias muy distintas: desde metodos clasicos como Zero-DCE, EnlightenGAN, Retinexformer, SCI, SCI++ o HVI-CIDNet, hasta metodos guiados por VLM como CFWD, NeRCo, CLIP-LIT, RAVE, TMM-SEM, Semi-LLIE, GEFU o HVI-CIDNet+. Cada entrada incluye la etiqueta P2 (ranking principal), P2-variant (variantes de ablacion) o P2-best (checkpoints seleccionados sobre test, solo para comparar con numeros publicados).

Es relevante ahora porque la evaluacion de LLIE sufre de protocolos heterogeneos y de seleccion de checkpoint sobre test; este repositorio fija datos, receta, criterio de seleccion y verificacion SHA-256, lo que permite comparaciones honestas entre metodos con y sin VLM. El tamano del repo es de 2,5 GB y el pipeline declarado es image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: redes de mejora de imagen (CNN, Retinex, transformers, difusion con VAE) y metodos guiados por VLM; no es una arquitectura unica |
| Parametros totales | no disponible (varia por checkpoint; VLM31/GEFU pesa 1,46 GB e incluye VAE de SD-Turbo, adaptadores LoRA, dos discriminadores y estado del optimizador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; los VLM se usan como guia visual, no como generadores de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en precision de entrenamiento: .pth, .pt, .pth.tar, .pkl) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: MIT/BSD-2-Clause para AI17, AI19, AI20, AI28, AI33 y VLM31; CC BY-NC 4.0 para AI16 (Zero-DCE); sin licencia declarada para VLM01, VLM02, VLM07, VLM08, VLM11, VLM16 y VLM37 |
| Formato de pesos | PyTorch (.pth, .pt, .pth.tar, .pkl); no se distribuyen en safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa 22 checkpoints de metodos distintos, no una sola red. Los metodos clasicos incluyen Zero-DCE (curva de mejora sin referencia), EnlightenGAN (GAN no supervisado), Retinexformer (Retinex con transformer), SCI y SCI++ (mejora auto-supervisada), y HVI-CIDNet y HVI-CIDNet+ (espacio de color HVI). Los metodos guiados por VLM incluyen CFWD, NeRCo, CLIP-LIT (aprovecha CLIP para guiar la mejora), RAVE, TMM-SEM (con guia semantica), Semi-LLIE (semi-supervisado con 950 imagenes no emparejadas) y GEFU, que emplea un VAE de Stable Diffusion Turbo con adaptadores LoRA, proyeccion de imagen y adaptador de atencion cruzada, ademas de dos discriminadores.

El entrenamiento sigue el protocolo P2: reentrenamiento sobre LOLv2-Real train (689 pares) con la receta de los autores y evaluacion con el ultimo checkpoint. Se distinguen P2-variant (variantes de ablacion, como Zero-DCE solo con imagenes oscuras o TMM-SEM sin guia semantica) y P2-best (checkpoints marcados como "mejor" por los autores o su codigo, varios seleccionados sobre test, excluidos del ranking). VLM01 se entreno 100k de las 200k iteraciones con reescalado del schedule. Los ficheros se verifican por SHA-256 y se fija la revision en la descarga.

## Capacidades

- Mejora de imagenes con poca luz: aumento de luminosidad, correccion de color y recuperacion de detalle en escenas oscuras.
- Comparacion controlada entre metodos con y sin VLM bajo un mismo protocolo de datos y evaluacion.
- Inferencia image-to-image mediante adaptadores por metodo (`adapters/<ID>/`) sobre el codigo original en `third_party/`.
- Reproducibilidad verificable: SHA-256 por fichero en `configs/weights.csv` y script de descarga con pin de revision.
- Variantes de ablacion para estudiar el efecto de componentes concretos (guia semantica, datos oscuros frente a mixtos).
- No ofrece generacion de texto, tool calling, agentes ni capacidades multilingues: es un benchmark de vision, no un asistente.

## Casos de uso

- Investigacion en LLIE: usar los checkpoints P2 como linea base reproducible para comparar un metodo nuevo bajo el mismo conjunto de entrenamiento y criterio de evaluacion.
- Auditoria de articulos: reproducir los numeros publicados con los checkpoints P2-best y detectar seleccion sobre test (tags `best-test-*`).
- Estudio de metodos guiados por VLM: comparar CLIP-LIT, RAVE, TMM-SEM o GEFU frente a metodos clasicos para medir la aportacion real de la guia vision-lenguaje.
- Fotografia computacional en produccion: integrar un checkpoint con licencia MIT (por ejemplo Retinexformer o HVI-CIDNet) en un pipeline de revelado o preprocesado de imagenes nocturnas.
- Preprocesado para vision por computador: mejorar imagenes de camaras de vigilancia o drones antes de tareas de deteccion o segmentacion, eligiendo el metodo segun coste y licencia.
- Docencia y formacion: emplear las variantes P2-variant para explicar ablaciones y el impacto del diseno de datos en la mejora de imagen.
- Benchmarking interno: fijar el protocolo P2 como referencia al evaluar modelos propios de mejora de imagen de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados del repositorio de GitHub (`https://github.com/JuanPabloGJ31/LLIE-VLM-Benchmark`), pero no incluye cifras (PSNR, SSIM, LPIPS) en el texto proporcionado. El unico dato numerico de rendimiento es el nombre de un fichero de VLM31/Retinexformer (`best_psnr_22.03_23000.pth`), que sugiere un PSNR de 22,03 en el checkpoint seleccionado, sin contexto suficiente para presentarlo como resultado del benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del metodo. Los metodos clasicos (Zero-DCE, SCI, Retinexformer) caben holgadamente en GPU de consumo; GEFU, al incluir el VAE de SD-Turbo y dos discriminadores, requiere mas memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: probable para los metodos ligeros (Zero-DCE, SCI, Retinexformer, EnlightenGAN); no confirmado para GEFU ni para los metodos VLM mas pesados.
- Despliegue: inferencia mediante los adaptadores del repositorio de GitHub y el codigo de cada metodo en `third_party/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLIE-VLM-Benchmark (este repo) | Coleccion de 22 checkpoints LLIE | Varia por metodo | no aplica | Mixta (MIT/BSD/CC BY-NC/sin declarar) | Hugging Face, 2,5 GB |
| Retinexformer (AI19, incluido) | Mejora de imagen con Retinex + transformer | no disponible | no aplica | MIT | Incluido como checkpoint P2 |
| Zero-DCE (AI16, incluido) | Mejora sin referencia por curvas | no disponible | no aplica | CC BY-NC 4.0 | Incluido como checkpoint P2 |
| GEFU (VLM31, incluido) | Difusion con VAE de SD-Turbo y LoRA | 1,46 GB de checkpoint | no aplica | MIT (VAE bajo su propia licencia) | Incluido como checkpoint P2 |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a alternativas externas.

## Limitaciones y advertencias

- No es un modelo unico: mezclar checkpoints de licencias distintas exige revisar cada fichero antes de uso comercial.
- AI16 (Zero-DCE) es CC BY-NC 4.0: prohibido uso comercial.
- VLM01, VLM02, VLM07, VLM08, VLM11, VLM16 y VLM37 no declaran licencia: riesgo legal para produccion.
- Varios checkpoints P2-best se seleccionaron sobre el conjunto de test (tags `best-test-*`): no son validos para ranking y pueden inflar cifras publicadas.
- El benchmark se limita a LOLv2-Real (689 pares): la generalizacion a otros dominios de baja luz no esta garantizada.
- VLM31/GEFU incluye el VAE de SD-Turbo bajo su propia licencia y estado del optimizador; el fichero no es un peso limpio de inferencia.
- VLM01 se entreno solo 100k de 200k iteraciones y VLM16 uso 950 imagenes no emparejadas no redistribuidas: la reproducibilidad exacta de estos metodos queda condicionada.
- Riesgo de artefactos y alucinacion visual (colores o texturas inventadas) inherente a los metodos de mejora; no hay evaluacion de sesgos en la informacion disponible.
- Sin datos de cuantizacion ni de formatos ligeros: el despliegue en produccion requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/JuanP31/LLIE-VLM-Benchmark
- Codigo, protocolo, adaptadores y resultados: https://github.com/JuanPabloGJ31/LLIE-VLM-Benchmark
- Salidas mejoradas: https://huggingface.co/datasets/JuanP31/LLIE-VLM-Benchmark-outputs
- Conjuntos de evaluacion (gated): https://huggingface.co/datasets/JuanP31/LLIE-VLM-Benchmark-datasets
- Licencia del repositorio: https://huggingface.co/JuanP31/LLIE-VLM-Benchmark#license
