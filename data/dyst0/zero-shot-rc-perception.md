# Dyst0/zero-shot-rc-perception

## Resumen

El repositorio `Dyst0/zero-shot-rc-perception` contiene un conjunto de pesos de percepción para robótica de manipulación, publicados por el autor Dyst0 bajo el paraguas del equipo "Team Zero-Shot" en el contexto de una competición denominada "Reality Check". No se trata de un modelo de lenguaje ni de un modelo generativo multimodal al uso, sino de un paquete de detectores visuales especializados que alimentan una política de control (referida como `policy.assembly:Policy`) para tareas de ensamblaje robótico con piezas de un kit.

El repositorio agrupa cinco artefactos de pesos diferenciados: un detector de partes entrenado sobre imágenes de cámara de muñeca (arquitectura ConvNeXt-T con FPN y cabezas estilo CenterNet), dos modelos específicos para piezas sostenidas por la pinza (un modelo de tornillo y un modelo v2 basado en ResNet-34 para tuerca/arandela), un detector multivista de keypoints para calibración de cámara lateral y plantillas de autocalibración. El tamaño total del repositorio es de 0,4 GB y la licencia es MIT.

La relevancia de esta publicación es acotada: se trata de pesos de percepción de un sistema de competición, con cero descargas y cero likes en el momento de la consulta, y sin model card extendida más allá de la descripción de los ficheros. No hay información publicada sobre el modelo de lenguaje subyacente, el contexto, los idiomas ni los benchmarks, por lo que esta ficha se limita a documentar lo que el autor declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples detectores visuales: ConvNeXt-T + FPN con cabezas CenterNet (detector de partes), ResNet-34 (modelo in-hand v2), detector multivista de keypoints (pose) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepcion visual, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con ficheros JSON de configuracion asociados) |

## Arquitectura y entrenamiento

El componente principal (`perc/perc.safetensors` y `perc/perc.json`) es un detector de partes de piezas basado en ConvNeXt-T como backbone con un FPN, y cabezas de tipo CenterNet que predicen mapas de calor de centro por parte, junto con cabezas de altura, eje, yaw de tuerca y pose inicial. Las posiciones detectadas se elevan a coordenadas 3D usando el modelo de cámara exacto. Según la model card, este detector fue entrenado por el equipo sobre aproximadamente 115.000 renders de simulador auto-etiquetados, cubriendo todas las piezas del kit y todas las poses iniciales.

El resto de componentes son modelos auxiliares: `perc_held` (tornillo sostenido, detecta punta y parte superior de la cabeza desde la cámara de muñeca, usado para enderezar y alinear el tornillo sobre su agujero antes de la inserción), `perc_held2` (modelo in-hand v2 con backbone ResNet-34, detecta punta/cabeza del tornillo, centro de tuerca/arandela, punto de asiento objetivo y yaw de tuerca, para alinear una tuerca transportada sobre su alojamiento hexagonal antes de soltarla), `pose` (detector multivista de keypoints para calibración y detección gruesa con cámara lateral) y `bench_calibration` (plantillas de autocalibración de la cámara lateral). No se especifican en la información disponible detalles sobre función de pérdida, aumentación de datos, número de épocas ni proceso de validación.

## Capacidades

- Detección de partes de piezas de un kit de ensamblaje a partir de imágenes de cámara de muñeca, con predicción de centro, altura, eje y yaw.
- Elevación de detecciones 2D a posiciones 3D mediante el modelo de cámara exacto.
- Detección de tornillo sostenido por la pinza (punta y parte superior de la cabeza) para tareas de alineación e inserción.
- Detección in-hand de tornillo, tuerca y arandela, incluyendo punto de asiento objetivo y yaw de tuerca para alineación sobre alojamiento hexagonal.
- Detección multivista de keypoints para calibración de cámara lateral y detección gruesa.
- Autocalibración de cámara lateral mediante plantillas.
- Modo de degradación controlada: si faltan `perc/`, `perc_held/` o `perc_held2/`, la política cae a su comportamiento clásico para esa parte.

## Casos de uso

- Ensamblaje robótico de kits con piezas heterogéneas: el detector `perc` permite localizar cada parte del kit y su pose inicial a partir de la cámara de muñeca, habilitando la recogida autónoma sin necesidad de CAD o modelos 3D por pieza.
- Inserción de tornillos en agujeros: `perc_held` detecta la punta y la cabeza del tornillo en la pinza, lo que permite enderezar y alinear el tornillo sobre su agujero antes de la inserción, reduciendo fallos de ensamblaje.
- Colocación de tuercas sobre alojamiento hexagonal: `perc_held2` proporciona el centro de la tuerca, su yaw y el punto de asiento objetivo, permitiendo alinear la tuerca antes de soltarla.
- Calibración de cámara lateral en celda de trabajo: el detector `pose` y las plantillas `bench_calibration` permiten recalibrar la cámara lateral de forma autónoma, útil en entornos donde la cámara puede moverse entre sesiones.
- Investigación en manipulación zero-shot: los pesos sirven como referencia para reproducir o comparar pipelines de percepción para ensamblaje sin entrenamiento específico por pieza.
- Prototipado de políticas de ensamblaje con fallback clásico: la arquitectura de carga condicional permite integrar los detectores en una política existente y desactivarlos por partes si no están disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,4 GB, por lo que los pesos en FP32 caben holgadamente en cualquier GPU consumer con al menos 4 GB de VRAM, asumiendo que se cargan todos los detectores simultáneamente.
- GPU recomendadas: no disponible. Por el tamaño de los backbones (ConvNeXt-T y ResNet-34), es razonable esperar que funcione en GPUs consumer tipo RTX 3060 o superiores, pero el autor no publica requisitos.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,4 GB), aunque no se especifica el consumo real en inferencia.
- Opciones de despliegue: no disponible. La model card menciona que los pesos se cargan en modo solo lectura desde `/weights` por `policy.assembly:Policy`, lo que sugiere un pipeline propietario del equipo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (detectores de percepción para ensamblaje robótico zero-shot) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en esos ámbitos es inadecuado.
- No se publican métricas de precisión, recall ni errores de localización de los detectores, por lo que no es posible evaluar su fiabilidad en producción.
- El entrenamiento se basa en renders de simulador auto-etiquetados (~115.000), lo que puede provocar una brecha de dominio (sim-to-real) no cuantificada en la información disponible.
- Los detectores están especializados en las piezas de un kit concreto; no se documenta su generalización a otras piezas u objetos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene cero descargas y cero likes, lo que sugiere ausencia de validación por la comunidad.
- No se documentan sesgos, pero al ser un modelo visual entrenado en simulador, puede fallar ante condiciones de iluminación, oclusiones o texturas no representadas en el dataset de entrenamiento.
- El uso requiere integrarse con la política `policy.assembly:Policy` del equipo; no se documenta una API pública de inferencia independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dyst0/zero-shot-rc-perception
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
