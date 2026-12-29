# myaRyonosiku/Llama-Synapse-English-3D-v2

## Resumen

Llama-Synapse-English-3D-v2 es un modelo de investigacion de autor unico (myaRyonosiku) publicado en Hugging Face el 26 de diciembre de 2026. No es un Llama de Meta ni comparte pesos con ninguno: se trata de una red PyTorch de arquitectura propia y personalizada que combina un backbone con una capa de memoria espacial de 1.000 sitios dispuestos en un cubo, mas un adaptador de recuperacion (recall) con 12 picos y enrutamiento dinamico. El objetivo declarado es estudiar si una red pequena puede mantener el seguimiento de una eleccion cuando se invierte el orden de dos opciones en una conversacion, un test de memoria contextual muy acotado.

El modelo totaliza 845.740 parametros entrenables (el Hub reporta 915.936 parametros en el archivo de pesos, incluida la sonda lineal de evaluacion) y ocupa unos 3,74 MB en SafeTensors. Es un artefacto de laboratorio para CPU, sin pipeline declarado, sin licencia especificada y con un unico idioma soportado (ingles). Su relevancia no esta en el rendimiento conversacional, sino en la exploracion de arquitecturas con memoria estructural explicita y en la honestidad metodologica de su model card respecto a los limites de sus pruebas.

El proyecto tiene una version posterior, v3 ("GRU-free spatial generation"), que el autor enlaza como ultima release. Los resultados reportados son estrechos y basados en plantillas, y el propio autor advierte que no establecen capacidad conversacional general ni rendimiento de nivel 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero con backbone dinamico + capa de memoria espacial de 1.000 sitios (cubo) + adaptador de recall de 12 picos con enrutamiento dinamico (arquitectura personalizada, no estandar) |
| Parametros totales | 845.740 entrenables (backbone + adaptador de recall, sin sonda ni buffers fijos); 915.936 en los metadatos del Hub |
| Parametros activos | no disponible (no es MoE; el enrutamiento es dinamico pero no hay dato de parametros activos) |
| Longitud de contexto | no disponible de forma explicita; el tokenizador es byte-level BPE de 2.048 tokens de vocabulario |
| Tipos de cuantizacion | no disponible (pesos en precision completa PyTorch; no se documenta GGUF ni cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | no especificada por el autor para el codigo original ni los pesos; se enlazan los terminos de Llama 3.1 por la procedencia del tokenizador |
| Formato de pesos | SafeTensors (PyTorch); ~3,74 MB incluyendo la sonda; el nodo del repo reporta 7 archivos |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal personalizada escrita en PyTorch con inferencia propia (no usa transformers ni librerias estandar de inferencia). Se compone de un backbone con enrutamiento dinamico y una capa de memoria espacial: 1.000 sitios organizados en un cubo, de los cuales 400 son "lentos" y cercanos a las entradas y 600 son mas rapidos. Cada sitio dirige una senal en funcion de la actividad entrante y de su propio estado, con siete enlaces locales y un enlace entre las dos regiones. El adaptador de recall usa un diseno de 12 picos sobre los mismos identificadores de sitio. El checkpoint fija un layout de geometria seleccionado experimentalmente (los sitios se movieron por pares durante la busqueda); las direcciones de las senales cambian en tiempo de inferencia. Las camaras y amplificadores de paso experimentales posteriores quedan excluidos del artefacto.

Datos y computo: entrenamiento de dialogo corto con 733 prompts escritos a mano, 80 prompts de desarrollo y 160 frases de respuesta; entrenamiento contextual con 72 pares de topicos (16 de desarrollo, 32 de test). El tokenizador byte-level BPE de 2.048 tokens proviene del proyecto original, construido con datos sinteticos generados por un profesor Llama y basado en el dataset HuggingFaceTB Everyday Conversations (llama3.1-2k). El entrenamiento en CPU local (Intel Core i5-1334U, 16 GB de RAM, cuatro hilos) ejecuto la fase de backbone dinamico con semilla 713 en unos 85 segundos para diez epocas, sin contar el entrenamiento inicial, el de recall, la busqueda geometrica ni la evaluacion; el computo total no fue medido. El checkpoint distribuido usa la semilla 713; la media reportada incluye tambien la semilla 714, que no se publica.

## Capacidades

- Generacion de texto muy acotada: respuestas cortas sobre temas concretos mediante plantillas aprendidas, no generacion abierta.
- Clasificacion de topicos en un prompt aislado: 80 temas evaluados (72/80 correctos con el checkpoint incluido, 88,1 % de media en dos semillas).
- Seleccion contextual de topico: distingue entre dos opciones segun el contexto (244/256, 95,3 %).
- Seguimiento de orden: mantiene la eleccion cuando se intercambian dos opciones ("coffee or tea" frente a "tea or coffee") en el 90,6 % de los pares (116/128).
- Memoria de estado a corto plazo: la sonda lineal sobre el estado final de memoria alcanza 45,2 % y 38,1 % en recuperar el primer color tras 24 mensajes intermedios (azar: 12,5 %), frente a 100 % para el color mas reciente.
- Inferencia en CPU y sin conexion tras la instalacion; ruta de prompt unico (solo backbone) y ruta contextual con memoria.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Investigacion academica sobre memoria explicita en redes pequenas: el modelo sirve como banco de pruebas reproducible para estudiar si una memoria espacial estructurada mejora el seguimiento de referencias en dialogos de dos opciones, usando los comandos de evaluacion incluidos.
- Estudio de enrutamiento dinamico: el backbone con senales cuya direccion cambia en tiempo de inferencia permite experimentos sobre routing no fijo, comparando configuraciones mediante la busqueda geometrica que el autor documenta.
- Educacion en arquitecturas personalizadas: con 845.740 parametros y un script de PyTorch autocontenido de siete archivos, es adecuado para ilustrar en docencia como disenar un adaptador de memoria y una sonda de evaluacion sin depender de librerias de alto nivel.
- Pruebas de metodologia de evaluacion: el autor separa explicitamente seed de desarrollo, test revisitados y advierte del sesgo de seleccion de layout; sirve como ejemplo de protocolo de evaluacion con sesgos documentados.
- Demostracion de inferencia en CPU: el script `synapse_v2.py` imprime el topico predicho y la respuesta generada, lo que permite mostrar generacion determinista y offline en hardware de portatil.
- Analisis de riesgos de sobreajuste a plantillas: comparando las 160 frases de respuesta con los prompts fuera de plantilla, sirve para estudiar como evaluar modelos que fallan con entradas no vistas, util en revisiones de protocolos de benchmark.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (tareas de plantilla, semilla 713 incluida y media de dos semillas 713 y 714):

| Tarea | Checkpoint incluido | Media de dos ejecuciones |
|---|---:|---:|
| Prompt unico, clasificacion de 80 topicos | 72/80 (90,0 %) | 88,1 % |
| Seleccion contextual de topico | 244/256 (95,3 %) | 93,6 % |
| Ambos ordenes de opciones correctos | 116/128 (90,6 %) | 87,1 % |
| Respuesta generada coincide con una frase aceptada | 218/256 (85,2 %) | 86,5 % |
| Primer color tras 24 mensajes intermedios, set A | 45,2 % | 44,2 % |
| Primer color tras 24 mensajes intermedios, set B | 38,1 % | 36,9 % |

Notas del autor: la evaluacion de prompt unico promedia tres variantes de texto; los tests contextuales cubren 32 pares de topicos no vistos en ambos ordenes, con dos plantillas de respuesta y dos elecciones; la coincidencia exacta acepta cualquiera de dos respuestas escritas para el topico objetivo; la tarea de color es una sonda lineal separada por conjunto con 24 flujos y 64 pares de colores, con azar en 12,5 % y 100 % para el color mas reciente. No se han publicado comparativas con MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 845.740 parametros y un archivo de ~3,74 MB, el modelo corre en CPU.
- GPU recomendadas: no requeridas; sido validado en Intel Core i5-1334U con cuatro hilos y 16 GB de RAM. Cualquier GPU consumer puede ejecutarlo.
- Cabe en GPU consumer: si, en cualquier GPU, incluida integrada.
- Opciones de despliegue: unicamente el script propio `synapse_v2.py` con `requirements.txt` (Python 3.13 probado). Sin soporte documentado de vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no medidos ni publicados; el unico dato temporal es el entrenamiento (aproximadamente 85 segundos para diez epocas de la fase de backbone dinamico con semilla 713).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Synapse-English-3D-v2 | 845.740 entrenables | no disponible | Memoria espacial + enrutamiento dinamico, investigacion en CPU | No especificada | Hugging Face, autor unico, sin descargas ni likes |
| Llama-Synapse-English-3D-v3 | no disponible | no disponible | Variante sin GRU con generacion espacial (release posterior) | No especificada | Hugging Face, mismo autor |
| Llama-Synapse-English-3D (v1) | no disponible | no disponible | Memoria con 100 sitios espaciales | No especificada | Hugging Face, mismo autor |

No se identifican en la informacion disponible modelos comparables de terceros: el objeto de estudio (memoria espacial de sitios en cubo con enrutamiento dinamico) es especifico de esta linea de releases del autor, y las cifras publicadas no son comparables con benchmarks estandar (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento usa 733 prompts escritos a mano y 160 frases de respuesta, con un dominio de dialogo muy restringido.
- Riesgo de alucinacion: alto fuera de plantilla; el autor indica que las respuestas irrelevantes son esperables con prompts no familiares.
- Limitaciones de contexto e idioma: solo ingles; contexto declarado no disponible; la tarea de memoria de color tras 24 mensajes apenas supera el azar (38,1 %-45,2 % frente a 12,5 %), por lo que la recuperacion de hechos arbitrarios no esta demostrada.
- Restricciones de licencia: no se especifica licencia para el codigo original ni para los pesos, lo que impide asumir uso comercial; el tokenizador procede de un proyecto con datos de Everyday Conversations generados con Llama, y se enlazan los terminos de Llama 3.1, por lo que conviene revisar la cadena de procedencia antes de cualquier uso distribuido.
- Caveats para produccion: pruebas estrechas y basadas en plantillas; el layout se selecciono tras multiples comparaciones y los conjuntos de test se revisitaron durante el desarrollo, lo que introduce sesgo de seleccion; no se aislado el beneficio de la geometria; el autor descarta explicitamente capacidad conversacional general y rendimiento de nivel 8B; sin pipeline definido, sin cuantizacion y sin codigo de inferencia estandar, el despliegue en produccion no esta soportado.
- Version a fecha de uso: el autor enlaza la v3 como ultima release; este artefacto corresponde a la v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v2
- Version anterior (v1): https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D
- Version posterior (v3): https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v3
- Dataset de procedencia del tokenizador: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Terminos de Llama 3.1: https://www.llama.com/llama3_1/license/
