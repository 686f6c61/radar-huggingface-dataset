# dimdimz/mirage

## Resumen

MIRAGE es una aplicación de visuales en vivo con IA generativa para DJ y VJ, desarrollada por HOLY SMOKES LABS (autor del repositorio en Hugging Face: dimdimz). El repositorio `dimdimz/mirage` no contiene pesos de un modelo entrenado de forma independiente, sino los instaladores y el empaquetado de la aplicación (tamaño del repositorio: 0,1 GB), que en el primer arranque descarga el motor de IA y el modelo (unos 6 GB, con unos 9 GB libres necesarios).

El programa convierte la señal de cámara web, el seguimiento de manos y la música en vídeo generado en tiempo real, apoyándose en StreamDiffusion y SD-Turbo, según las etiquetas y la descripción del propio autor. Se distribuye como binario para Windows 10/11 con GPU NVIDIA y para macOS 12.3 o superior en Apple Silicon (M1 o posterior), y se comercializa desde el sitio del desarrollador.

Su relevancia radica en que empaqueta un pipeline de difusión en tiempo real (decodificación rápida orientada a streaming, menos pasos de denoising) dentro de una interfaz lista para uso en espectáculos y proyecciones, sin requerir configuración manual del stack de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de red neuronal; el pipeline declarado usa difusión (StreamDiffusion sobre SD-Turbo) |
| Parametros totales | No disponible (el modelo base se descarga aparte, ~6 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la interfaz y los prompts no se detallan) |
| Licencia | other (propietaria, sin texto especificado en la ficha) |
| Formato de pesos | No disponible (empaquetado como instalador: `.exe` para Windows y `.zip` para macOS) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura propia entrenada por el autor. Según las etiquetas y la descripción del repositorio, MIRAGE actúa como capa de aplicación sobre SD-Turbo (modelo de difusión de imagen de pocos pasos) y StreamDiffusion, un pipeline de difusión orientado a velocidad de fotogramas por segundo que reduce el número de iteraciones y reutiliza latentes entre fotogramas. A ello se añaden módulos de captura de cámara web, seguimiento de manos por visión por computador y reactividad al audio (etiquetas `hand-tracking` y `audio-reactive-visuals`).

No se especifican en la información disponible los datos de entrenamiento, la composición del dataset, el proceso de ajuste (fine-tuning) ni si existe algún entrenamiento propio. Tampoco se detalla si hay destilación o quantización adicional más allá de lo implicado por SD-Turbo. El uso de una segunda GPU de forma automática cuando está presente sugiere un reparto del trabajo entre detección de manos y generación, aunque el detalle técnico no se documenta.

## Capacidades

- Generación y filtrado de vídeo en tiempo real a partir de la señal de cámara web.
- Seguimiento de manos como entrada de control de los visuales.
- Reactividad al audio para modulación de los efectos en función de la música.
- Efectos de vídeo con IA (estilo, transformación y filtros generativos).
- Visualización musical y arte generativo en directo.
- «Projection mapping» y visuales para actuaciones en vivo, según las etiquetas del autor.
- Ejecución en Windows con GPU NVIDIA (aprovecha una segunda GPU si está disponible) y en macOS sobre Apple Silicon.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling ni agentes: el producto es de imagen/vídeo.

## Casos de uso

- Sesiones de DJ en directo: la aplicación genera visuales reactivos al audio y los proyecta sobre pantallas o superficies, ajustándose al ritmo y a la energía de la mezcla sin requerir equipos de iluminación dedicados.
- Actuaciones de VJ con proyección: el módulo de projection mapping y el filtrado en tiempo real permiten componer visuales sobre superficies irregulares u objetos del escenario, usando la cámara como capa de mezcla.
- Instalaciones interactivas y arte interactivo: el seguimiento de manos convierte la interacción del público en transformaciones visuales inmediatas con un equipo con GPU comercial.
- Streaming creativo y filtros de cámara con IA: sustituye o complementa filtros de software de streaming con efectos de difusión generativos que no requieren un servidor en la nube.
- Eventos y presentaciones con presupuesto contenido: al ser gratuito y funcionar sobre una sola GPU NVIDIA o un chip Apple Silicon M1 o superior, permite prototipar instalaciones sin contratar infraestructura de cómputo remota.
- Prototipado de pipelines de difusión en tiempo real: StreamDiffusion y SD-Turbo son componentes estudiados en investigación; la aplicación sirve como referencia práctica de latencias y encuadre de parámetros para desarrolladores que quieran replicar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: obligatoria en Windows, con tarjeta NVIDIA; se centraliza en una y una segunda GPU se utiliza automáticamente si está presente.
- Mac: macOS 12.3 o superior sobre Apple Silicon (M1 o posterior), con Unidad de Procesamiento Neural integrada.
- VRAM estimada: no disponible en detalle; el requisito indirecto es al menos ~6 GB de descarga del motor de IA y el modelo, más ~9 GB de espacio libre en disco en el primer arranque.
- Cabe en GPU de consumo: sí, el diseño asume una única GPU NVIDIA, aunque no se detallan modelos concretos (RTX 3060, 4090, etc.).
- Opciones de despliegue: exclusivamente aplicación de escritorio empaquetada (`.exe` y `.zip`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un pipeline de difusión de imagen.
- Latencia y throughput: no disponibles; la propuesta se orienta a tiempo real mediante StreamDiffusion, pero no hay cifras de FPS publicadas.

## Comparativa con modelos similares

| Aspecto | MIRAGE | StreamDiffusion (framework) | SD-Turbo (modelo base) |
|---|---|---|---|
| Tipo de producto | Aplicación de escritorio completa (VJ/DJ) | Pipeline de inferencia de difusión | Modelo de difusión de pocos pasos |
| Entrada | Cámara web, manos, audio | Imagen/prompt | Texto e imagen |
| Licencia | other (propietaria) | No disponible en la ficha | No disponible en la ficha |
| Uso comercial | Restringido por licencia propietaria | Depende del proyecto | Depende del proyecto |
| Distribución | Instalador binario desde web del autor | Código abierto | Repositorio del modelo |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparación cuantitativa entre estos componentes; la comparativa es funcional.

## Limitaciones y advertencias

- Licencia «other» sin texto de términos publicado en la ficha: es necesario revisar los términos del sitio del desarrollador antes de cualquier uso comercial o redistribución.
- El modelo no está incluido en el repositorio; depende de una descarga de ~6 GB en el primer arranque, lo que exige conexión y ~9 GB de espacio libre.
- Plataformas limitadas: Windows con NVIDIA y macOS sobre Apple Silicon; no se soporta Linux ni GPUs AMD/Intel de escritorio según la información disponible.
- No es un modelo de texto ni de propósito general: no ofrece capacidades de razonamiento, código, tool calling ni agentes.
- Riesgo de alucinación visual y artefactos: al ser un pipeline de difusión de pocos pasos orientado a velocidad, la coherencia temporal y los detalles finos pueden degradarse en escenas con movimiento rápido; no se publican métricas de calidad.
- Sesgos conocidos: no disponibles; cabe esperar los sesgos de los datos de entrenamiento de SD-Turbo, no documentados aquí.
- No hay descargas ni «likes» registrados en el repositorio a fecha de la ficha, ni evidencia de mantenimiento o soporte comunitario.
- Repositorio de 0,1 GB: su contenido son artefactos de instalación, no pesos inspeccionables, lo que limita la reproducibilidad y la auditoría del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dimdimz/mirage
- Sitio del producto: https://www.holysmokeslabs.com/mirage/
