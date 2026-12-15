# jamescaden/Kestrel-Maths-Vision

## Resumen

Kestrel Maths Vision es una aplicacion de escritorio para Windows x64, publicada por el autor DudZ bajo el identificador `jamescaden/Kestrel-Maths-Vision`, que combina un modelo multimodal Qwen3-VL-2B-Instruct cuantizado (derivado de `Qwen/Qwen3-VL-2B-Instruct-GGUF`), una pequena red de digitos y un verificador aritmetico exacto para leer un problema de matematicas a partir de una imagen y comprobar el calculo en local. El pipeline declarado en el Hub es `image-text-to-text` y la libreria es `dudz-kestrel`.

El paquete ocupa 1,4 GB en el repositorio del Hub (el autor indica 1,338 GB para pesos de vision, red de digitos y tabla de reinicio de GPU) y esta pensado para inferencia local sin API en la nube ni segundo modelo generativo. El modelo base tiene 406.957.056 parametros de pesos completos segun los metadatos del Hub. La distribucion es un paquete ejecutable con runtime propio, no un GGUF estandar: el autor advierte que un lector GGUF independiente no puede abrir la release completa.

Es relevante ahora porque ejemplifica una tendencia de empaquetado vertical: modelos pequenos cuantizados mas verificadores deterministas y utilidades de escritorio para tareas acotadas (OCR matematico, comprobacion aritmetica), con mediciones locales publicadas y limitaciones explicitas. Su alcance es muy restringido: Windows x64, CUDA, un solo idioma (ingles) y una licencia de componentes propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-2B-Instruct), con red de digitos adicional y verificador aritmetico |
| Parametros totales | 406.957.056 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Texto: Q4_K_M (recuperado en memoria al arranque); encoder de imagen: Q5_K mixta con perdida |
| Idiomas soportados | en |
| Licencia | other (`kestrel-maths-vision-component-terms`) |
| Formato de pesos | Paquete propietario `dudz-kestrel` con runtime incluido; no compatible con lectores GGUF estandar |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct-GGUF (relacion: quantized) |
| Tamano del repo | 1.4 GB |
| Plataforma | Windows x64, CPython 3.13 con Tk, CUDA 13.5 (probado con RTX 5090) |

## Arquitectura y entrenamiento

El componente generativo es un Qwen3-VL-2B-Instruct cuantizado. Segun la model card, el modelo de texto recupera en memoria al arranque los bytes exactos del Q4_K_M original y la GPU utiliza tensores cuantizados convencionales; el encoder de imagen emplea cuantizacion Q5_K mixta con perdida. A esto se anaden una red de digitos y un verificador aritmetico exacto, de modo que la respuesta final no depende solo de la generacion del modelo. El formato personalizado requiere el cargador incluido en el paquete.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se describen innovaciones de arquitectura propias del autor mas alla del empaquetado, la cuantizacion mixta del encoder y el flujo de verificacion aritmetica. El autor indica que el paquete fue verificado descargando los 50 archivos de un candidato privado, comprobando sus digests y ejecutandolo en un entorno Python limpio.

## Capacidades

- Lectura de un problema de matematicas a partir de una foto, captura de pantalla o calculo dibujado.
- Modo "Solve maths" con doble comprobacion ("Double-check") que relee el problema por una segunda via y marca discrepancias.
- Modo "Stacked fraction" para leer una fraccion vertical unica en CPU, con peticion de confirmacion de numeros.
- Modo "Chart maths" para preguntas numericas escritas sobre un grafico.
- Modos auxiliares: "Ask about the picture", "Copy the writing" y "Copy maths as LaTeX", con salida susceptible de errores.
- Verificacion aritmetica exacta mediante el comprobador incluido.
- Correccion de un digito sin recargar el modelo.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Comprobacion de deberes de matematicas en escritorio: el usuario fotografia un ejercicio y la aplicacion extrae los numeros, muestra el desarrollo y verifica el resultado con el comprobador aritmetico, lo que reduce el riesgo de respuestas erroneas sin revisar.
- Digitalizacion de calculos manuscritos o capturas: los modos "Copy the writing" y "Copy maths as LaTeX" permiten pasar anotaciones a texto o LaTeX, utiles para preparar apuntes o material docente, siempre con revision humana.
- Lectura de fracciones apiladas en CPU: el modo "Stacked fraction" procesa una fraccion vertical sin GPU y solicita confirmacion de los numeros, adecuado para entornos sin acelerador.
- Preguntas numericas sobre graficos: "Chart maths" responde a una pregunta escrita sobre un grafico, util en analisis rapido de figuras de informes o articulos, verificando unidades y etiquetas manualmente.
- Validacion de ejercicios generados: el autor uso el paquete para responder 1.000 hojas de ejercicios generadas (995 correctas con la app 0.3), un flujo replicable para bancos de problemas.
- Evaluacion local de modelos multimodales pequenos: investigadores pueden reproducir las mediciones publicadas (MathVista testmini 526/1.000, ChartQA 94/200) en su propio hardware con reglas de calificacion conocidas.
- Despliegue sin nube en entornos con requisitos de privacidad: las imagenes se pasan a un proceso local en el mismo equipo y no se requiere API externa, lo que encaja en aulas o laboratorios con datos sensibles.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Hojas de ejercicios generadas (app 0.3) | 995/1.000 correctas | RTX 5090 local, incluye avisos de revision; 3 incorrectas sin aviso |
| Mismo modelo comprimido, solo el numero | 218/1.000 con opcion de abstenerse; 489/1.000 en repeticion sin esa frase | Prompt distinto al de la app |
| MathVista testmini | 526/1.000 | Evaluacion local, reglas de calificacion propias |
| ChartQA (subconjunto de calculo) | 94/200 | Evaluacion local |

El autor advierte que la puntuacion de las hojas de ejercicios no mide la precision bruta del modelo de vision, porque la app cambia tanto el prompt como el proceso de calculo. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete pesa 1,338 GB (pesos de vision, red de digitos y tabla de reinicio de GPU) y el autor recomienda 5 GB de disco libre para modelo, setup y archivos de soporte.
- GPU recomendadas: el autor solo ha probado RTX 5090 con driver compatible con CUDA 13.5; otras GPU no estan verificadas.
- GPU de consumo: no hay datos de compatibilidad con tarjetas de gama media o baja; el modo "Stacked fraction" se ejecuta en CPU.
- Opciones de despliegue: runtime propio incluido (`launcher.py` con `--setup`, `--smoke`, `--verify` y `--offline`), Python 3.13 con Tk y una descarga fijada de `cudart-llama-bin-win-cuda-13.5-x64.zip` (unos 426 MB) desde releases de llama.cpp. No se documenta uso con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel Maths Vision | 406.957.056 | no disponible | Paquete de escritorio para matematicas con verificador aritmetico | other (`kestrel-maths-vision-component-terms`) | Hub de Hugging Face, solo Windows x64 y CUDA |
| Qwen3-VL-2B-Instruct | ~2B (modelo base) | no disponible en la informacion | Modelo multimodal generalista | no disponible en la informacion | Hub de Hugging Face, GGUF |
| Alternativas de OCR matematico | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de plataforma muy estrecho: solo Windows x64, CPython 3.13 con Tk y CUDA 13.5; otras GPU no estan verificadas y el runtime incluido es exclusivo de Windows x64.
- Formato propietario: el paquete no se puede abrir con un lector GGUF independiente; requiere el cargador incluido.
- Licencia de componentes propia (`kestrel-maths-vision-component-terms`) enlazada en `NOTICE.txt`; no se detallan en la informacion disponible las condiciones para uso comercial.
- Idioma unico: solo ingles.
- Riesgo de alucinacion: el propio autor advierte de que las salidas de "Ask about the picture", "Copy the writing" y "Copy maths as LaTeX" pueden contener errores, y que no se debe confiar en respuestas sin revisar.
- Errores documentados: en las 1.000 hojas de ejercicios hubo 3 respuestas incorrectas sin aviso de revision.
- Dificultades reconocidas: escritura a mano, figuras complejas y fotos tenues siguen siendo problematicos.
- Seguridad del instalador: el setup verifica una firma autofirmada por DudZ contra una clave local (SHA-256 del certificado `47533d3eb7cfb7042405ab3236b0897d595dea8019c594a9878f0dce0b5f544d`); el autor recomienda inspeccionar el codigo antes de ejecutarlo.
- Consumo de recursos: el autor recomienda cerrar la app o seleccionar "Unload GPU" al terminar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el mismo dia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Maths-Vision
- Terminos de componentes: https://huggingface.co/jamescaden/Kestrel-Maths-Vision/blob/main/NOTICE.txt
- Mediciones y limitaciones (BENCHMARKS.md): https://huggingface.co/jamescaden/Kestrel-Maths-Vision/blob/main/BENCHMARKS.md
- Guia de usuario (Guide.html): https://huggingface.co/jamescaden/Kestrel-Maths-Vision/blob/main/Guide.html
- Origenes y hashes (provenance.json): https://huggingface.co/jamescaden/Kestrel-Maths-Vision/blob/main/provenance.json
- Registro de prueba de instalacion: https://huggingface.co/jamescaden/Kestrel-Maths-Vision/blob/main/results/private-check.json
- Candidato privado verificado: https://huggingface.co/jamescaden/Kestrel-Maths-Vision/tree/4da6489d886a65cc35cf49cd518e3421ace2c136
- Foro de la comunidad: https://huggingface.co/jamescaden/Kestrel-Maths-Vision/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Libreria CUDA fijada de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/download/b13007/cudart-llama-bin-win-cuda-13.5-x64.zip
