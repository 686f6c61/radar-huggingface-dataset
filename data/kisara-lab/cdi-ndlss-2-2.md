# Kisara-Lab/CDI-nDLSS-2.2

## Resumen

CDI-nDLSS 2.2 es una familia de modelos de renderizado neuronal en tiempo real desarrollada por Kisara-Lab para el simulador naval y aereo NTU Intercept, ejecutado en navegador. No es un modelo de lenguaje, sino un conjunto de dos redes convolucionales ultraligeras orientadas a reconstruccion de rayos, superresolucion temporal y generacion de fotogramas intermedios dentro de shaders compute de WebGPU. La familia completa suma 6.496 parametros en FP16 (12,75 KB en disco), una escala radicalmente distinta a la de los modelos fundacionales habituales.

El componente principal, NDS2 v5 (4.896 parametros), implementa una U-Net depthwise-separable en media o cuarta resolucion que combina reconstruccion temporal de rayos con demodulacion de albedo y un TAAU neuronal aprendido, con escalas internas desde 0,62x hasta 0,33x. El segundo modulo, NFG1 v1 (1.600 parametros), genera fotogramas intermedios a 2x, 3x y 4x mediante refinamiento de flujo y oclusion a media resolucion y sintesis con proteccion de profundidad a resolucion completa.

Su relevancia actual radica en que demuestra que tecnicas de calidad tipo DLSS pueden ejecutarse integramente en el navegador mediante WebGPU, sin runtime de inferencia externo, sin lectura de vuelta a CPU y con latencias de 1,60-1,95 ms a 1080p en una GPU RDNA 3.5 de 40 CU. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net depthwise-separable en FP16 (NDS2 v5) mas red de refinamiento de flujo y sintesis con proteccion de profundidad (NFG1 v1) |
| Parametros totales | 6.496 (4.896 en NDS2 v5 y 1.600 en NFG1 v1) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision image-to-image, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 nativo (IEEE-754, extension shader-f16); no se documentan otras precisiones |
| Idiomas soportados | No disponible (modelo de renderizado, no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Skeleton safetensors en PyTorch para entrenamiento; en produccion, binarios propios FP16: weights/cdi-ndlss2-f16.bin (9.824 B, 612 vec4\<u32\>) y weights/cdi-ndlss-fg-f16.bin (3.232 B, 200 vec4\<u32\>) |

## Arquitectura y entrenamiento

NDS2 v5 opera a media o cuarta resolucion y se centra en la reconstruccion temporal de rayos: demodula las sondas SSGINode y SSRNode de baja tasa de muestras (1 spp) por el albedo de la superficie antes de la fusion temporal. Incluye un clamp de fireflies estilo Karis de 5 taps sobre el vecindario de SSR, replicado de forma identica en WGSL y PyTorch, que elimina especulares blancos aislados en cubiertas de acero oscuro. Para el TAAU neuronal combina jitter subpixel Halton(2,3) de +-0,375 px, remuestreo Catmull-Rom de 5 taps sobre actual e historial, un clamp de varianza YCoCg 3x3 y una puerta de mezcla temporal aprendida de 12 a 8 a 2 neuronas, mas un ligero enfoque de bordes de casco y mastil. Admite presets de estilo "neutral" y "enhanced".

NFG1 v1 desacopla la generacion de fotogramas intermedios: a media resolucion fusiona color codificado en luminancia, profundidad y vectores de velocidad exactos del motor, con flujo residual acotado a +-0,012 para evitar dobles imagenes en antenas y radomos de alta velocidad angular. A resolucion completa aplica sintesis con guardas exactas de profundidad previa y actual, enmascarado OIT reactivo y un residual dominado por luminancia con tope de amplitud 0,14, entrenado con penalizacion de diferencia de croma (0,20 * c_loss) para suprimir franjas verde-magenta. Incluye una guarda de corte de camara que emite fotogramas reales en cambios de plano y un fallback a flujo optico bidireccional clasico si faltan los pesos.

El entrenamiento se realizo en 16 hilos de CPU con torch 2.16+cpu en menos de 2 minutos de reloj, lo que refleja el dominio cerrado de entrenamiento (cascos, celosia de radar, oleaje FFT y especulares 1-spp). No se documenta el numero de tokens ni el volumen del dataset, al no tratarse de un modelo de lenguaje.

## Capacidades

- Superresolucion temporal neuronal en tiempo real dentro de WebGPU, con escalas internas de 0,62x, 0,45x y 0,33x.
- Reconstruccion de rayos con demodulacion de albedo y supresion de fireflies en muestreo de 1 spp.
- Generacion de fotogramas intermedios neural a 2x, 3x y 4x con refinamiento de flujo y oclusion.
- Guardas de profundidad para desoclusion y fuera de limites, mas enmascarado OIT reactivo.
- Guarda de corte de camara que evita artefactos en cambios de plano.
- Ejecucion sin runtime de inferencia externo ni lectura de vuelta a CPU; pesos empaquetados en uniform storage de WGSL.
- Compatibilidad con presets de estilo "neutral" y "enhanced".
- Fallback determinista a flujo optico bidireccional clasico si los pesos no estan disponibles.
- Procesamiento image-to-image sobre color, profundidad y velocidad del motor grafico.

## Casos de uso

- Renderizado en navegador con WebGPU: integrar NDS2 v5 y NFG1 v1 como cadena de postproceso en un motor Three.js para obtener calidad de reconstruccion temporal y generacion de fotogramas sin servidor de inferencia ni backend nativo.
- Simuladores y juegos ligeros que necesiten 60 fps a 1080p o 1440p en GPU integrada o de gama media: las latencias documentadas (1,60-1,95 ms a 1080p en RDNA 3.5) encajan en presupuestos de 16,6 ms por fotograma.
- Demos tecnicas y portfolios en la web que requieran superresolucion neuronal con pesos de 12,75 KB, sin descargas de cientos de MB y con carga instantanea.
- Prototipado de algoritmos tipo DLSS en entornos academicos: el codigo WGSL y PyTorch replicado en ambos lados permite iterar sobre reconstruccion de rayos y TAAU con tiempo de entrenamiento inferior a 2 minutos en CPU.
- Aplicaciones de visualizacion 3D interactiva con foco en fluctuaciones especulares (agua, acero, cristal) donde el clamp de fireflies de 5 taps prevenga artefactos a 1 spp.
- Sistemas con restricciones de huella de memoria o de ancho de banda: los binarios de 9.824 B y 3.232 B caben en uniform storage y se cargan junto al paquete grafico sin coste apreciable.
- Motor de juego parado o en desarrollo con fallback a flujo optico clasico: usar NFG1 v1 cuando los pesos esten listos y degradar a ?mfgMode=classic si no lo estan, manteniendo la continuidad funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (tipo PSNR, SSIM o LPIPS) en la informacion disponible. Los unicos datos cuantitativos son latencias medidas por el autor en una GPU RDNA 3.5 de 40 CU:

| Operacion | 1080p | 1440p |
|---|---|---|
| Pasada combinada SR/RR/Neural-TAAU (NDS2 v5) | 1,60-1,95 ms | 3,03-3,16 ms |
| Generacion de fotogramas intermedios (NFG1 v1) | 0,93-1,22 ms | 1,79-2,28 ms |

No hay comparacion numerica con alternativas como FSR, XeSS, TSR o DLSS dentro de la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos suman 12,75 KB en FP16, pero la informacion no detalla las texturas y buffers intermedios que consume el pipeline de render.
- GPU recomendadas: RDNA 3.5 de 40 CU como referencia de latencia en la validacion del autor; cualquier GPU con soporte WebGPU y extension shader-f16 deberia poder ejecutar la cadena, aunque no se publican mediciones en otras arquitecturas.
- Compatibilidad con GPU de consumo: en principio si, dado el tamano de los pesos; no se documentan mediciones en RTX 4090, RTX 3080, Steam Deck ni Apple Silicon.
- Opciones de despliegue: WebGPU con shaders WGSL (entorno principal de produccion), PyTorch con torch 2.16+cpu para entrenamiento y validacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: segun la tabla anterior, 1,60-1,95 ms a 1080p y 3,03-3,16 ms a 1440p en la pasada de SR/RR, y 0,93-1,22 ms a 1080p y 1,79-2,28 ms a 1440p en la generacion de fotogramas intermedios. No se publica throughput en fotogramas por segundo ni mediciones en dispositivos moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CDI-nDLSS 2.2 | 6.496 (FP16, 12,75 KB) | No aplica | 1,60-1,95 ms a 1080p en RDNA 3.5 | Apache-2.0 | Pesos y codigo publicos segun el autor |
| DLSS (NVIDIA) | No disponible | No aplica | No disponible | Propietaria | Requiere GPU NVIDIA y SDK cerrado |
| FSR (AMD) | No disponible | No aplica | No disponible | Permisiva, pero distinta de Apache-2.0 | Multiplataforma, sin pesos de red abiertos para todas las versiones |
| XeSS (Intel) | No disponible | No aplica | No disponible | Propietaria | Requiere GPU Intel o compatibles |

Datos adicionales de los modelos comparables no disponibles en la informacion proporcionada. La diferencia estructural de CDI-nDLSS 2.2 frente a los anteriores es el tamano de los pesos (del orden de kilobytes) y la ejecucion nativa en WebGPU sin runtime externo.

## Limitaciones y advertencias

- Dominio muy restringido: los datos de entrenamiento se limitan a escenas navales y aereas de NTU Intercept (cascos de acero, celosia de radar, oleaje FFT), por lo que la generalizacion a otras escenas no esta demostrada.
- Ausencia de benchmarks publicos: las latencias documentadas provienen del autor y de una sola arquitectura (RDNA 3.5), sin validacion independiente ni metricas de calidad (PSNR, SSIM, LPIPS).
- Sin datos de sesgos: no se reportan sesgos conocidos, aunque el dominio cerrado de entrenamiento implica un riesgo de comportamiento impredecible fuera de el.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la red puede generar artefactos (doble imagen, franjas de croma, especulares erroneos) que, al igual que una alucinacion, no se detectan si no se validan visualmente con guardas como el clamp de Karis o la guarda de profundidad.
- Limitaciones de contexto o idioma: no aplica, al ser un modelo de vision; no procesa texto ni multiples idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara que el modelo se desarrollo para un juego concreto; conviene revisar si el repositorio y el codigo WGSL acompanante tienen condiciones adicionales.
- Caveat de produccion: el fallback a flujo optico clasico (?mfgMode=classic) debe contemplarse como parte del diseno del sistema, ya que la guarda de corte de fotogramas o la ausencia de pesos puede degradar la calidad de forma perceptible.
- El alcance del recuento de parametros no esta verificado por la plataforma, y el tamano del repo es 0,0 GB; aunque los pesos citados suman 13.056 B, no se ha verificado su contenido real en el remoto.
- Repositorio recien creado (31 de diciembre de 2026) con 0 descargas y 0 "likes": ausencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kisara-Lab/CDI-nDLSS-2.2
- Demo WebGPU en vivo: https://cwi.kisara.info
- Repositorio de codigo fuente: https://github.com/Kisara-Lab/game-coldwar-intercept
- Notas de la version 163: https://github.com/Kisara-Lab/game-coldwar-intercept/pull/163
- Informe tecnico (KL-TR-2026-01): referenciado en la model card como TECHNICAL_REPORT.md; no se ha encontrado URL directa en la informacion disponible.
