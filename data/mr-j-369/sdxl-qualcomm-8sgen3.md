# Mr-J-369/SDXL-Qualcomm-8sGEN3

## Resumen

SDXL-Qualcomm-8sGEN3 es un paquete de pesos de Stable Diffusion XL (SDXL) convertidos al formato QNN (Qualcomm Neural Network) para su ejecución íntegra en la NPU Hexagon (HTP) de los SoC Snapdragon de Qualcomm. Lo publica el usuario Mr-J-369 en Hugging Face bajo licencia Apache 2.0, y su propósito es habilitar la generación de imágenes text-to-image completamente en el dispositivo, sin conexión a la nube y sin depender de un puesto de trabajo para la conversión.

El modelo resuelve un problema concreto de despliegue: SDXL es una arquitectura de difusión de gran tamaño (unos 2.600 millones de parámetros en el UNet, más los codificadores de texto y el VAE) que tradicionalmente requiere GPU de escritorio o servidores. Esta conversión empaqueta el grafo en contextos QNN calibrados en cuantización W8A16, de modo que la inferencia se ejecuta sobre la NPU del móvil o tableta con un consumo energético muy inferior al de una GPU.

La relevancia actual radica en que demuestra la viabilidad de la difusión de alta resolución (1024×1024) en hardware móvil de gama alta: el autor reporta unos 74 segundos por imagen en una tableta con Snapdragon 8s Gen 3 y unos 41 segundos en un Snapdragon 8 Elite, con 20 pasos de muestreo. El paquete admite prompts de hasta 231 tokens mediante procesamiento por trozos (chunked) y atención enmascarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet de difusion latente + doble codificador de texto CLIP + VAE), convertida a grafo QNN para NPU Hexagon (HTP) |
| Parametros totales | no disponible (SDXL base ronda los 2.600 M en el UNet; el autor no publica el desglose) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 231 tokens de prompt (procesamiento chunked con atencion enmascarada) |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (el prompt de texto depende de los codificadores CLIP de SDXL) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquetes QNN (contextos calibrados para NPU); entrada en safetensors para la conversion |
| Tamano del repositorio | 33,3 GB |
| Resolucion de generacion | 1024×1024 (segun instantanea de generacion) |

## Arquitectura y entrenamiento

El modelo subyacente es SDXL, un modelo de difusion latente que opera en el espacio comprimido de un VAE y combina un UNet con dos codificadores de texto CLIP (uno de ellos con mayor capacidad) para el condicionamiento textual. Sobre esa base, el autor aplica una conversion a QNN: se exporta el grafo, se calibra con cuantizacion W8A16 y se generan contextos ejecutables por la NPU Hexagon (HTP) del Snapdragon. El paquete resultante incluye soporte de prompts de 231 tokens mediante troceado y atención enmascarada, una adaptación necesaria porque la ventana nativa de los codificadores CLIP es de 77 tokens.

No se detalla en la model card el proceso de entrenamiento o ajuste fino del modelo original (SDXL se entrena desde cero con un pipeline de difusion estándar y ajuste por preferencias humanas, pero el autor no aporta información específica). La innovación técnica destacable es la propia conversión: el autor afirma que su herramienta FancyAI puede convertir cualquier checkpoint SDXL a paquetes QNN completamente offline, con safetensors como entrada y un contexto NPU calibrado como salida, sin necesidad de AIMET ni de estación de trabajo. También se menciona la posibilidad de convertir en el propio dispositivo en flagships de Snapdragon 8 Elite en adelante.

## Capacidades

- Generacion de imagenes text-to-image a 1024×1024 píxeles con 20 pasos de muestreo.
- Soporte de prompts largos de hasta 231 tokens mediante troceado y atencion enmascarada.
- Ejecucion completamente offline en la NPU Hexagon (HTP) del Snapdragon, sin nube.
- Cuantizacion W8A16 que reduce el coste computacional y de memoria frente al modelo en precision completa.
- Instalacion mediante el flujo "Get Models" de la aplicacion o carga lateral (sideload) en la carpeta de modelos de la app.
- Conversion de checkpoints SDXL propios en el dispositivo en flagships de Snapdragon 8 Elite y superiores.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento, ya que es un modelo de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en aplicaciones moviles sin conexion: el paquete se integra en la app y permite crear ilustraciones a 1024×1024 en el propio dispositivo, util para apps de creatividad o edicion fotografica que no pueden depender de la nube por privacidad o conectividad.
- Prototipado de experiencias de IA generativa en hardware movil: equipos que evaluan la viabilidad de difusion en Snapdragon pueden medir latencia real (unos 74 s en 8s Gen 3 y 41 s en 8 Elite) antes de comprometerse con una arquitectura en la nube.
- Privacidad de contenido: al no enviar prompts ni imagenes a servidores externos, encaja en escenarios regulados donde el contenido generado no debe salir del dispositivo.
- Generacion de assets en campo: aplicaciones de diseno o documentacion que operan en entornos sin red (obra, campo, aviacion) pueden producir imagenes de referencia localmente.
- Demostraciones y ferias sin infraestructura: mostrar generacion de imagenes en una tableta o telefono sin depender de Wi-Fi ni de servidores, con tiempos de decenas de segundos por imagen.
- Investigacion sobre cuantizacion y despliegue en NPU: sirve como referencia reproducible de conversion SDXL a QNN W8A16 con prompts de 231 tokens, para estudiar el equilibrio entre calidad y latencia en aceleradores moviles.
- Personalizacion de checkpoints en el dispositivo: en Snapdragon 8 Elite o superior, el usuario puede convertir sus propios checkpoints SDXL y generar con ellos sin salir del telefono.

## Benchmarks y rendimiento

La model card solo publica una instantanea de generacion medida (1024×1024, 20 pasos). No hay resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible.

| Dispositivo | Paquete | Resolucion y pasos | Tiempo |
|---|---|---|---|
| Tableta Snapdragon 8s Gen 3 | `8sgen3` | 1024×1024 · 20 pasos | ~74 s |
| Snapdragon 8 Elite (S25 Ultra) | `8sgen3` | 1024×1024 · 20 pasos | ~41 s |

No se han publicado resultados de benchmarks de calidad de imagen en la informacion disponible.

## Requisitos de hardware

- SoC: Snapdragon con NPU Hexagon (HTP); el paquete esta etiquetado para Snapdragon 8s Gen 3 y funciona tambien en 8 Elite.
- Memoria: el repositorio ocupa 33,3 GB, aunque el paquete descargado para un dispositivo concreto sera menor; no se especifica la RAM necesaria en la model card.
- GPU de escritorio: no aplica; el diseno es para NPU movil. Para ejecutar SDXL en GPU convencional habria que usar el checkpoint original, no este paquete QNN.
- Despliegue: aplicacion del autor con flujo "Get Models" o sideload en la carpeta de modelos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan contextos QNN.
- Latencia: ~74 s por imagen en 8s Gen 3 y ~41 s en 8 Elite, a 1024×1024 y 20 pasos.
- Throughput: no disponible mas alla del tiempo por imagen reportado.
- Conversion: en flagships 8 Elite y superiores, la app puede convertir checkpoints SDXL en el dispositivo; en otros casos se requiere el paquete ya convertido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Qualcomm-8sGEN3 | no disponible (SDXL base ~2,6 B en UNet) | 231 tokens (chunked) | QNN para NPU Hexagon | Apache 2.0 | Hugging Face, 0 descargas |
| SDXL original (Stability AI) | ~2,6 B en UNet | 77 tokens nativos | safetensors / diffusers | CreativeML Open RAIL++-M | Amplia, ecosistema maduro |
| SDXL-Turbo | ~2,6 B en UNet | 77 tokens | safetensors / diffusers | no disponible en esta ficha | Hugging Face |
| Otros paquetes QNN para difusion | no disponible | no disponible | QNN | variable | no disponible |

La comparativa de rendimiento con alternativas no esta disponible: el autor no publica metricas de calidad frente a SDXL original ni frente a variantes destiladas.

## Limitaciones y advertencias

- El paquete esta atado a la NPU Hexagon de Qualcomm; no es portable a GPU NVIDIA, AMD ni a CPU convencional sin reconvertir.
- La cuantizacion W8A16 puede degradar la fidelidad de la imagen respecto al SDXL en precision completa; no se aportan metricas de calidad que lo cuantifiquen.
- Ventana de prompt limitada a 231 tokens; prompts mas largos pueden truncarse o requerir estrategias adicionales no documentadas.
- El repositorio tiene 0 descargas y 3 likes, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- La model card no documenta sesgos del modelo base ni limitaciones de idioma; al depender de CLIP, los prompts en idiomas distintos del ingles pueden rendir peor.
- Riesgo de alucinacion visual y de artefactos propios de la difusion, agravado por la cuantizacion.
- La licencia Apache 2.0 se declara para el paquete, pero conviene verificar la licencia del checkpoint SDXL de origen antes de uso comercial.
- El rendimiento depende fuertemente del dispositivo: 74 s frente a 41 s entre dos generaciones de Snapdragon; en modelos inferiores el tiempo puede ser prohibitivo.
- La fecha de creacion del repositorio (2026-12-09) es posterior a la de esta ficha; tratar los metadatos con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mr-J-369/SDXL-Qualcomm-8sGEN3
- Modelo SDXL original: no disponible en la informacion proporcionada
- Documentacion de QNN de Qualcomm: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio del codigo o demo: no disponible en la informacion proporcionada
