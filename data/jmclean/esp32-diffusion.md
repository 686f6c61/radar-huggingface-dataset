# jmclean/esp32-diffusion

## Resumen

ESP32 Diffusion es un modelo de difusión condicional e incondicional de imagen extremadamente pequeño (169.731 parámetros) desarrollado por Justin McLean, diseñado para ejecutarse íntegramente en un microcontrolador ESP32-S3, concretamente en una placa M5Stack CoreS3. Genera imágenes de mariposas de 64 x 64 píxeles a partir de ruido puro, en aritmética de enteros de 8 bits, en aproximadamente 3,2 segundos y sin conexión a ningún servicio externo. La relevancia del proyecto es demostrativa: prueba que un modelo generativo del tipo Stable Diffusion puede caber y ejecutarse en hardware embebido de bajo coste.

Técnicamente es una UNet de tres niveles (24, 48 y 96 canales) que predice v (mezcla de imagen limpia y ruido) y muestrea con un DDIM determinista de 10 pasos. Para reducir el coste computacional, el modelo dibuja solo la mitad izquierda de la mariposa (64 alto x 32 ancho) y la refleja especularmente, de modo que nunca tiene que hacer coincidir las alas y duplica el ancho efectivo para el mismo trabajo.

El modelo se entrenó sobre 1.000 fotografías de dominio público del Smithsonian, con cuantización consciente del entrenamiento (QAT) en los últimos 5.000 pasos para que los pesos y las activaciones se redondeen a 8 bits con escala potencia de dos, tal como opera ESP-DL. Se publica bajo licencia MIT, con pesos en safetensors (0,7 MB) y un artefacto `.espdl` de 210 KB para el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (3 niveles, canales 24/48/96) con bloques residuales de dos convoluciones 3x3 y Swish, convoluciones stride-2 para bajar, upsampling nearest-neighbour y skip connections |
| Parametros totales | 169.731 (0,17 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 64 x 32 píxeles, salida 64 x 64 tras espejo) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, escala potencia de dos) mediante ESP-PPQ 1.3; pesos completos en safetensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (0,7 MB, precisión completa) y `.espdl` (210 KB, INT8 para ESP-DL) |

## Arquitectura y entrenamiento

La red es una UNet de difusión incondicional con tres niveles de resolución y canales 24, 48 y 96. Cada nivel se compone de bloques residuales con dos convoluciones 3x3 y activación Swish; el descenso se hace con convoluciones stride-2 y el ascenso con upsampling nearest-neighbour más skip connections. El paso de tiempo se inyecta como un cuarto canal de entrada, un plano constante, de forma que la red tiene una única entrada. Una innovación clave para el despliegue es que cualquier convolución 3x3 con más de 24 KB de pesos se descompone en una depthwise 3x3 más una pointwise 1x1, al estilo MobileNet; así cada capa cabe en la caché de datos de 32 KB del ESP32-S3. Con convoluciones 3x3 planas el modelo tardaba 28 segundos por mariposa a 20 pasos; descompuesto, 4,6 segundos.

El entrenamiento usó 20.000 pasos con batch 64, AdamW, learning rate 2e-3 con schedule one-cycle (5% warmup), clipping de gradiente a 1.0 y media móvil exponencial de pesos a 0.999. El objetivo es v-prediction con schedule de ruido coseno y error cuadrático medio. En los últimos 5.000 pasos se aplicó cuantización consciente del entrenamiento: pesos y salida de cada capa se redondean a 8 bits con escala potencia de dos, replicando la aritmética de ESP-DL. El entrenamiento completo llevó 33 minutos en la GPU de un Apple M3. Los datos son 1.000 fotos CC0 del Smithsonian vía `huggan/smithsonian_butterflies_subset`, puestas sobre fondo blanco, cuadradas y escaladas a 64 x 64; el modelo aprende de mitades izquierdas y de mitades derechas reflejadas, es decir, 2.000 mitades de 64 x 32.

## Capacidades

- Generación incondicional de imágenes de mariposas de 64 x 64 píxeles a partir de ruido puro, sin prompt ni condicionamiento textual.
- Muestreo DDIM determinista configurable (10 pasos por defecto; se han evaluado 20, 10, 7 y 5 pasos).
- Inferencia INT8 completa en el ESP32-S3 con ESP-DL 3.3, sin acceso a red ni a memoria externa.
- Ejecución también en ordenador mediante PyTorch y los pesos safetensors del repositorio.
- Generación de mariposas simétricas por diseño (mitad izquierda generada, mitad derecha reflejada).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demostración educativa de modelos generativos en microcontroladores: sirve para explicar difusión, DDIM y cuantización INT8 en charlas y cursos, ejecutando el modelo en una placa de bajo coste sin infraestructura.
- Arte generativo embebido en instalaciones: la M5Stack CoreS3 puede generar una mariposa nueva cada 3,2 segundos de forma autónoma, útil para pantallas interactivas o exposiciones sin dependencia de la nube.
- Prueba de concepto de despliegue edge con ESP-DL: el artefacto `.espdl` y el flujo ESP-PPQ sirven de plantilla para llevar otros modelos pequeños a ESP32-S3.
- Validación de pipelines de cuantización: el modelo incluye comparativas entre 8 bits y precisión completa, útil para estudiar el impacto de la QAT y de ESP-PPQ en la calidad de salida.
- Benchmark de rendimiento en hardware embebido: con 116 M multiply-adds por paso y 0,23 s por paso en ambos núcleos a 240 MHz, permite medir y comparar optimizaciones de kernels de convolución en el ESP32-S3.
- Generación de assets decorativos de baja resolución: mariposas de 64 x 64 para prototipos de interfaz, sprites o texturas en proyectos de electrónica recreativa.
- Investigación sobre simetría como sesgo inductivo: el diseño de generar solo media mariposa y reflejar es un caso de estudio reproducible sobre cómo reducir cómputo sin perder realismo aparente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| 8 bits frente a precisión completa (32 mariposas, mismo ruido) | 6,8 niveles de 255 de diferencia absoluta media por píxel; desviación de color R -2, G -1, B +2 |
| 10 pasos frente a 20 pasos (16 mariposas, 8 bits) | 5,0 niveles de 255 |
| 7 pasos frente a 20 pasos | 8,0 niveles de 255 |
| 5 pasos frente a 20 pasos | 11,4 niveles de 255 |
| Copia de imágenes de entrenamiento (128 mariposas, distancia RMS a la mitad más cercana) | mediana 0,31, igual que una mariposa real a la más cercana de las demás |
| Coste computacional | 116 M multiply-adds por paso |
| Velocidad en ESP32-S3 a 240 MHz | 0,23 s por paso en ambos núcleos; 3,2 s por mariposa incluyendo el dibujado en pantalla |
| Velocidad en Apple M3 | unos 30 ms por mariposa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo: ESP32-S3 con al menos 210 KB para el modelo `.espdl`; probado en M5Stack CoreS3. El modelo INT8 ocupa 210 KB y los pesos completos 0,7 MB.
- Memoria: cada capa debe caber en la caché de datos de 32 KB del ESP32-S3, requisito que motivó la descomposición depthwise + pointwise de las convoluciones 3x3.
- GPU recomendadas: no aplica para inferencia en dispositivo; para entrenamiento o inferencia en ordenador basta una GPU integrada o Apple M3 (33 minutos de entrenamiento, 30 ms por mariposa).
- Cabe en cualquier GPU de consumo e incluso en CPU: los pesos completos son de 0,7 MB.
- Opciones de despliegue: ESP-DL 3.3 en el ESP32-S3; PyTorch con safetensors en ordenador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,2 s por mariposa en ESP32-S3 a 240 MHz (incluyendo pantalla); unos 30 ms por mariposa en Apple M3.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/entrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| ESP32 Diffusion (jmclean) | 0,17 M | 64 x 64 | ruido puro, incondicional | MIT | ESP32-S3 (ESP-DL), PyTorch |
| Stable Diffusion (referencia conceptual) | cientos de millones a miles de millones | 512 x 512 o superior | prompt textual | CreativeML Open RAIL-M y variantes | GPU |
| Modelos de difusión pequeños para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de difusión para microcontroladores en la información proporcionada.

## Limitaciones y advertencias

- Resolución fija de 64 x 64 píxeles y mariposas siempre exactamente simétricas por diseño.
- Sin control sobre lo que dibuja: no hay prompt ni condicionamiento, solo el ruido inicial.
- Los colores siguen las fotos de entrenamiento: predominantemente marrones, amarillos y blancos, con pocos azules.
- En 8 bits aparecen ocasionalmente moteado tenue en el fondo blanco o píxeles de color sueltos.
- Las mariposas son inventadas: no corresponden a especies reales y el modelo no tiene conocimiento biológico.
- Entrenado solo con 1.000 imágenes de mariposas del Smithsonian; no generaliza a otros objetos o dominios.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento.
- Licencia MIT, que permite uso comercial, pero el modelo no está pensado para aplicaciones que requieran precisión zoológica.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes, y un tamaño de repo de 0,0 GB; conviene verificar la disponibilidad real de los artefactos antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-diffusion
- Repositorio GitHub: https://github.com/justinmclean/esp32-diffusion
- Dataset: https://huggingface.co/datasets/huggan/smithsonian_butterflies_subset
- ESP-DL: https://github.com/espressif/esp-dl
- ESP-PPQ: https://github.com/espressif/esp-ppq
