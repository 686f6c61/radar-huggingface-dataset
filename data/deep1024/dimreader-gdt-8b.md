# deep1024/DimReader-GDT-8B

## Resumen

DimReader-GDT-8B es un adaptador LoRA sobre el modelo de visión-lenguaje Qwen/Qwen3-VL-8B-Instruct, desarrollado por deep1024, especializado en la extracción de tolerancias geométricas (marcos de control de características, GDT por sus siglas en inglés) a partir de planos técnicos de ingeniería. El modelo devuelve un JSON estructurado con el tipo de tolerancia, zona, valor de tolerancia, modificadores y datums de referencia para cada marco de control presente en el plano.

El problema que resuelve es concreto: la lectura automática de simbología GDT en documentación de fabricación, una tarea tradicionalmente manual y propensa a errores. Sobre 25 láminas reales de NIST alcanza un 79,1 % de puntuación parcial frente al 55,3 % del Qwen3-VL-8B-Instruct sin entrenar. Se trata de un modelo de investigación con limitaciones explícitas documentadas por el autor.

La relevancia actual reside en que demuestra que un adaptador LoRA de rango bajo con entrenamiento supervisado más GRPO puede especializar un VLM de 8B en una tarea industrial de extracción estructurada de información sin reentrenar desde cero, usando datos generados sintéticamente reconstruidos con semillas fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-8B-Instruct (vision-language transformer) |
| Parametros totales | No disponible el numero de parametros del adaptador; el modelo base es de 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la informacion; hereda la del Qwen3-VL-8B-Instruct |
| Tipos de cuantizacion | No disponible; los pesos en bf16 ocupan unos 17,5 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, adaptador LoRA r=32) |
| Tamano del repositorio | 0,1 GB |
| Relacion con el modelo base | Adaptador (adapter) de Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-VL-8B-Instruct. La entrada recomendada son cinco imagenes simultaneas: la lámina completa más sus cuatro cuadrantes ampliados, junto con el texto que un motor OCR (RapidOCR) detecta en el plano. El adaptador se entrena sobre la atencion del modelo de lenguaje. Las dos fases se fusionan en un único adaptador de rango 32 que aplica el mismo cambio a los pesos que la suma secuencial de los dos adaptadores de rango 16 (verificado matriz a matriz).

El entrenamiento tiene dos partes. La primera es supervisada: 300 pasos, batch 8, tasa de aprendizaje 2e-5, sobre 2.000 láminas. La segunda es de aprendizaje por refuerzo con GRPO (TRL, pérdida DAPO, upper clip 0,28), 400 pasos, 2 prompts × 4 respuestas por paso, tasa 1e-5, sobre las otras 1.000 láminas. La recompensa es la puntuación parcial por lámina más 0,1 si el formato es correcto. Los datos consisten en 3.000 láminas generadas con 17.933 líneas de marco (vistas 3D con marcos en los planos de la pieza y dibujos 2D, algunos impresos y escaneados), reconstruidos con semillas fijas mediante make_gdt.py, con un 10 % de items de cinco láminas reales de NIST de otras piezas mezcladas. Las 25 láminas de test nunca se usaron en entrenamiento. El entrenamiento se realizó en una NVIDIA A100 (80 GB) compartida.

La mayor parte de la mejora proviene de la parte 1 (74,4 % en el test principal); la parte 2 añade 4,7 puntos (p = 0,094) y 15,8 puntos con una sola imagen (p = 0,004).

## Capacidades

- Extraccion de marcos de control de caracteristicas (feature control frames) de planos tecnicos a JSON estructurado.
- Campos extraidos: `type` (position, profile_surface, profile_line, flatness, straightness, roundness, cylindricity, perpendicularity, parallelism, angularity, circular_runout, total_runout, coaxiality, symmetry), `zone` ("dia", "sph" o null), `tol` (valor de tolerancia impreso), `modifiers` (letras en circulo como ["M"]) y `datums` (referencias de datum en orden, como ["A", "B(M)", "C"]).
- Lectura de planos impresos y escaneados, vistas 3D y 2D.
- Integracion con pipeline OCR (RapidOCR) para aportar texto adicional al VLM.
- Inferencia multimodal imagen-texto a texto (pipeline image-text-to-text).
- Soporte de despliegue con vLLM tras fusionar el adaptador en el modelo base.
- No extrae a que caracteristica apunta cada marco, ni notas como "4X INDIVIDUALLY", alturas de zona proyectada o simbolos de datum feature.

## Casos de uso

- Digitalizacion de archivos de planos escaneados: convertir tolerancias geometricas de planos en PDF renderizados a ~2000 px a tablas JSON estructuradas para alimentar sistemas de inspeccion.
- Control de calidad en fabricacion: extraer automaticamente las tolerancias de un plano de pieza para contrastarlas con las mediciones de una maquina de coordenadas (CMM).
- Poblacion de bases de datos de ingenieria: indexar tolerancias GDT de documentos historicos para busquedas y trazabilidad, usando el script read_gdt.py para construir la entrada multispectral (lamina completa y cuadrantes).
- Revisión previa en documentacion tecnica: marcar marcos candidatos en un plano para que un ingeniero los verifique uno a uno, aprovechando la salida estructurada campo a campo.
- Integracion en pipelines MLOps de inspeccion: con el adaptador fusionado en el modelo base se puede servir con vLLM, permitiendo procesar lotes de planos de forma programatica.
- Formacion y asistencia: generar anotaciones iniciales de tolerancias sobre planos sinteticos (reconstruidos con semillas fijas) para entrenar modelos auxiliares o como borrador revisable.
- Extracción en entornos con OCR: el pipeline combina texto OCR con cinco imagenes (lamina completa y cuadrantes), lo que mejora las puntuaciones frente a la imagen unica (79,1 % frente a 73,6 % en las 25 laminas NIST).

## Benchmarks y rendimiento

Puntuacion parcial media por lamina (cada linea de marco se compara en los cinco campos; los marcos ausentes e inventados restan puntos):

| Test | Laminas | 8B sin entrenar | Este modelo |
|---|---|---|---|
| Laminas reales NIST, con texto OCR y cuadrantes | 25 | 55,3 % | 79,1 % |
| Laminas reales NIST, una sola imagen | 25 | 27,4 % | 73,6 % |
| Laminas generadas, con texto OCR y cuadrantes | 200 | 46,4 % | 90,5 % |

Precision por campo sobre las 179 lineas de marco de las 25 laminas NIST (una linea ausente cuenta como incorrecta):

| | type | zone | tolerancia | modifiers | datums | linea completa |
|---|---|---|---|---|---|---|
| 8B sin entrenar | 43 % | 54 % | 65 % | 53 % | 55 % | 19 % |
| Este modelo | 71 % | 79 % | 81 % | 77 % | 78 % | 55 % |

Datos estadisticos del test principal (pre-registrado el 14 de diciembre de 2026): +23,8 puntos, p = 0,0002 en sign-flip pareado; 22 laminas mejores, 1 peor, 2 iguales. El 8B sin entrenar repuntuado en la maquina de entrenamiento obtuvo 57,5 %, frente al cual p = 0,0003. En el mismo test, el 4B sin entrenar obtiene 21,9 % y DimReader-4B (que no entreno con marcos) obtiene 30,3 %. De las 200 laminas generadas, 38 son completamente correctas.

## Requisitos de hardware

- Pesos en bf16: unos 17,5 GB; el autor recomienda planificar una GPU de 24 GB.
- No se ha medido la tarjeta mas pequena en la que funciona.
- Entrenamiento realizado en una NVIDIA A100 (80 GB); no se proporcionan datos de VRAM minima en cuantizacion.
- No se listan opciones de cuantizacion ni despliegue con llama.cpp/Ollama en la informacion disponible.
- Despliegue con vLLM tras fusionar el adaptador en el modelo base con serve/merge_lora.py; es el modo con el que se puntuaron los resultados.
- Pipeline de usuario: Python 3.10 a 3.12 con torch, torchvision, transformers, accelerate, peft, pillow y rapidocr_onnxruntime 1.4.4; renderizar la pagina PDF a una imagen de unos 2000 px de ancho antes de la inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Datos clave | Licencia |
|---|---|---|---|---|
| DimReader-GDT-8B | LoRA sobre Qwen3-VL-8B-Instruct | 8B base | 79,1 % en 25 laminas NIST (test principal) | Apache 2.0 |
| Qwen3-VL-8B-Instruct sin entrenar | VLM base | 8B | 55,3 % en el mismo test | Apache 2.0 |
| Qwen3-VL-4B sin entrenar | VLM base | 4B | 21,9 % en el mismo test | No disponible en la informacion |
| DimReader-4B | Modelo especializado (no entrena con marcos) | 4B | 30,3 % en el mismo test | No disponible en la informacion |

No se dispone de resultados de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion: falla en el 45 % de las lineas de marco en las 25 laminas NIST y solo acierta por completo 3 de las 25 laminas; el autor recomienda revision humana de cada marco.
- No extrae a que caracteristica apunta cada marco ni notas como "4X INDIVIDUALLY", alturas de zona proyectada o simbolos de datum feature.
- Los resultados empeoran si se omite read_gdt.py, si se formula la peticion en lenguaje natural propio o si se usa una sola imagen pequena.
- Idioma: solo ingles.
- El adaptador fusionado de rango 32 no se ha puntuado de nuevo; las metricas se midieron con los dos adaptadores aplicados uno tras otro.
- La mejora de la fase de RL (parte 2) no es estadisticamente clara en el test principal (p = 0,094).
- Riesgo de marcos inventados o repetidos: la evaluacion penaliza ambos, y el autor senala que una sola imagen produce mas respuestas repetidas.
- Licencia Apache 2.0 en el adaptador; el uso comercial queda sujeto tambien a la licencia del modelo base Qwen3-VL-8B-Instruct.
- Sesgos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/deep1024/DimReader-GDT-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo DimReader-4B: https://huggingface.co/deep1024/DimReader-4B
- Repositorio DimBench-RL: https://github.com/Deepesh1024/DimBench-RL/blob/main
- Plan pre-registrado del test: https://github.com/Deepesh1024/DimBench-RL/blob/main/PREREG_GDT.md
- Script de fusion del adaptador: https://github.com/Deepesh1024/DimBench-RL/blob/main/serve/merge_lora.py
- Generador de datos: https://github.com/Deepesh1024/DimBench-RL/blob/main/make_gdt.py
- Resultados y verificaciones: RESULTS_GDT8B.md (en el repositorio de Hugging Face)
