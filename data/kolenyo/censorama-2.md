# kolenyo/censorama-2

## Resumen

Censorama 2 es un conjunto de modelos ONNX cuantizados desarrollados por el Human Rights Center Investigations Lab de UC Berkeley (publicados en Hugging Face bajo el usuario kolenyo) para cubrir visualmente a personas que parecen heridas o fallecidas en vídeos de violencia, catástrofes o conflictos. No es un modelo generativo ni un LLM: es un pipeline de detección de objetos y segmentación pensado para ejecutarse íntegramente en el navegador mediante transformers.js y WebGPU, de modo que el vídeo nunca se sube a un servidor.

El paquete combina varias piezas: un detector YOLO26s (38 MB) que busca personas heridas o muertas en el fotograma completo, un clasificador DINOv2 base con registros (50 MB, 4-bit) que juzga recortes individuales, un Grounding DINO tiny fine-tuneado (141 MB, 4-bit) para localizar personas, un estimador de postura DINOv2 (50 MB, 4-bit) y una copia de SAM 2.1 Hiera tiny (34 MB) para trazar contornos. El repositorio ocupa 0,3 GB.

Su relevancia ahora es doble: por un lado, es un caso práctico de inferencia en cliente con modelos cuantizados a 4 bits y WebGPU sin backend; por otro, ilustra los problemas de evaluación y licencias en modelos de moderación sensible, con licencias mixtas (AGPL-3.0, CC BY-NC-SA 4.0, CC BY-NC 4.0 y Apache-2.0) y un rendimiento medido con métricas propias sobre conjuntos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogéneo de visión por computador: YOLO26s (detección), DINOv2 ViT-B/14 con registros (clasificación y postura), Grounding DINO tiny fine-tuneado (detección guiada por prompt fijo) y SAM 2.1 Hiera tiny (segmentación) |
| Parametros totales | No disponible de forma agregada; el repositorio ocupa 0,3 GB con pesos cuantizados. Componentes: YOLO26s 38 MB, hurt.onnx 50 MB (4-bit), Grounding DINO tiny 141 MB (4-bit), postura 50 MB (4-bit), SAM 2.1 tiny 34 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada por fotograma) |
| Tipos de cuantizacion | 4-bit en los modelos hurt, people y posture; ONNX cuantizado en el conjunto; YOLO26s y SAM 2.1 tiny servidos como ONNX sin detalle de cuantización |
| Idiomas soportados | No disponible (modelo de visión sin capacidades lingüísticas evaluadas) |
| Licencia | Mixta ("mixed-licences"): AGPL-3.0 (YOLO26s y scripts de entrenamiento), CC BY-NC-SA 4.0 (hurt.onnx), CC BY-NC 4.0 (people y posture), Apache-2.0 (SAM 2.1 tiny). Uso no comercial |
| Formato de pesos | ONNX (ejecutables con transformers.js en navegador, backend WebGPU) |

## Arquitectura y entrenamiento

El sistema no es un único transformer sino una cadena de modelos especializados que se ejecutan secuencialmente sobre cada fotograma. Primero, el detector YOLO26s localiza en la imagen completa candidatos a personas heridas o fallecidas. En paralelo, Grounding DINO tiny con un prompt fijo localiza personas, incluidas las que están tumbadas o parcialmente visibles, y el estimador de postura DINOv2 clasifica la pose. Los recortes de personas se pasan a hurt.onnx, un DINOv2 ViT-B/14 con registros promediado sobre tres entrenamientos y cuantizado a 4 bits, que decide si esa persona concreta parece herida o muerta. Finalmente, SAM 2.1 Hiera tiny traza el contorno de la persona para aplicar la máscara de cobertura. La decisión de cubrir se toma si el clasificador supera el umbral `sureHurt` o el detector supera `yoloHurt`, con dos configuraciones: `careful` (por defecto) y `lighter`.

El entrenamiento de los modelos hurt usó 2.364 imágenes, de las cuales 429 se reservaron para elegir modelo y umbrales. El etiquetado lo realizó Claude Sonnet revisando cajas numeradas según el archivo `training/label_brief.md`. Las fuentes incluyen vídeos públicos de Siria (1.014 imágenes), CrisisMMD (331), el conjunto de caídas y peleas rabdan behaviour (246), el UCLA Protest Image Dataset (220) y varias colecciones de Ultralytics de peleas, violencia, caídas, accidentes y una pequeña muestra de personas durmiendo (50) y vehículos militares (36). El localizador de personas se entrenó con 5.976 imágenes. Los scripts de entrenamiento, promediado y compresión están incluidos en la carpeta `training/` bajo AGPL-3.0. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Detección de personas heridas o fallecidas en vídeo, integrada como capa de cobertura visual sobre el fotograma.
- Localización de personas en posturas no canónicas (tumbadas, parcialmente ocluidas) mediante Grounding DINO con prompt fijo.
- Clasificación binaria de estado aparente "herido o muerto" sobre recortes individuales mediante DINOv2.
- Estimación de postura corporal.
- Segmentación de contorno de personas con SAM 2.1 Hiera tiny para generar máscaras limpias.
- Ejecución 100 % en cliente con transformers.js y WebGPU: el vídeo no se transmite a ningún servidor.
- Sin capacidades de generación de texto, tool calling, agentes ni multilingüismo evaluado.
- No busca sangre, heridas concretas ni restos mortales de forma explícita: solo personas cuyo aspecto se asocia a daño o muerte.
- Dos perfiles de umbral configurables (`careful` y `lighter`) que intercambian exhaustividad por falsos positivos.

## Casos de uso

- Revisión de material de derechos humanos: investigadores que analizan grabaciones de conflictos o catástrofes pueden activar las máscaras para seguir la secuencia de acontecimientos sin exposición directa a personas heridas o fallecidas.
- Investigación periodística sensible: redactores que verifican vídeos aportados por testigos pueden visionarlos con cobertura parcial para extraer contexto espaciotemporal sin estar expuestos al contenido más duro.
- Documentación forense previa: el analista puede usar la cobertura como capa de trabajo sobre el fotograma mientras anota eventos; el vídeo permanece local, lo que elimina riesgo de exfiltración.
- Formación y supervisión: equipos que se entrenan en revisión de material traumático pueden graduar la exposición con el perfil `lighter` antes de pasar a visionado sin máscara.
- Archivado con acceso controlado: instituciones que almacenan vídeos sensibles pueden previsualizarlos en el navegador con cobertura automática antes de decidir si se catalogan o se restringen.
- Prototipado de herramientas de visualización ética: el paquete sirve como base técnica reutilizable (bajo AGPL-3.0 y licencias no comerciales) para construir visores con moderación en cliente, sin servidor y sin subida de datos.
- Demostración de inferencia edge con WebGPU: ejemplo de pipeline multimodal de múltiples modelos ONNX cuantizados a 4 bits ejecutándose en un navegador, útil como referencia de ingeniería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, COCO mAP, etc.) en la información disponible. El autor aporta métricas propias de evaluación en la página de la herramienta, ejecutadas en Chrome sobre imágenes no vistas:

| Imagenes | Ajuste | Personas heridas cubiertas | Imagenes sin nadie herido con algo cubierto | Porcentaje cubierto en esas imagenes |
|---|---|---|---|---|
| 322 de caídas, protestas, huracán María y terremoto de México de 2017 | careful | 93 de 98 | 97 de 235 | 13 % |
| Las mismas | lighter | 91 de 98 | 38 de 235 | 5 % |
| 98 de Siria, verificadas a mano | careful | 34 de 37 | 17 de 62 | 10 % |
| Las mismas | lighter | 31 de 37 | 7 de 62 | 4 % |

El primer conjunto se reservó para una única evaluación final tras fijar modelos y umbrales. El autor advierte de dos limitaciones de ese set: 88 de las 98 personas heridas proceden de caídas, y las etiquetas las generó Claude Sonnet con doble pasada, reteniendo solo las coincidencias. Una versión anterior, ajustada sobre todo con material de Siria, cubrió solo 102 de 127 personas heridas en otro conjunto y fue descartada.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 0,3 GB en disco; con pesos cuantizados a 4 bits y ejecución secuencial por fotograma, la memoria de trabajo por modelo es de decenas a pocos cientos de MB. La cifra exacta de VRAM pico no está disponible.
- GPU recomendadas: no se documenta un modelo de GPU concreto; el backend objetivo es WebGPU en navegador Chromium (Chrome). En escritorio, GPUs con soporte WebGPU (Apple Silicon, AMD RDNA, NVIDIA RTX recientes) son el escenario previsto.
- ¿Cabe en GPU de consumo? Sí: con 0,3 GB de pesos totales y cuantización 4-bit, es asumible en GPUs de consumo con WebGPU; el autor no detalla modelos mínimos.
- Opciones de despliegue: transformers.js con ONNX y backend WebGPU en el navegador (escenario principal); al ser ONNX estándar, los modelos pueden cargarse con otros runtimes ONNX, aunque no se documentan.
- Latencia y throughput: no disponibles. La referencia del autor es que la inferencia se ejecuta en el propio equipo del espectador durante la reproducción del vídeo, sin servidor.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros / tamano | Contexto o entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Censorama 2 | Detección de personas heridas/muertas y cobertura en vídeo | 0,3 GB en 0,3 GB de ONNX cuantizados | Fotograma individual | 93/98 heridas cubiertas en set careful (métricas propias) | Mixta, no comercial | Hugging Face, transformers.js |
| Grounding DINO tiny | Detección guiada por texto | ~172 M (modelo base) | Imagen + prompt | No evaluado aquí | Apache-2.0 (base) | Hugging Face |
| SAM 2.1 Hiera tiny | Segmentación promptable | ~38,9 M (base) | Imagen/vídeo + prompt | No evaluado aquí | Apache-2.0 | Hugging Face, ONNX community |
| DINOv2 ViT-B/14 | Features y clasificación visual | ~86 M (base) | Imagen | No evaluado aquí | Apache-2.0 (base) | Hugging Face, timm |

No se conocen modelos públicos equivalentes que ofrezcan exactamente la tarea de cobertura automática de personas heridas o fallecidas en vídeo; Censorama 2 es un pipeline compuesto, no un modelo único comparable directamente.

## Limitaciones y advertencias

- El propio autor advierte de que los modelos fallan y deben tratarse solo como ayuda de visualización: no sirven para anonimizar, moderar contenido sin revisión humana, identificar personas ni evaluar si alguien necesita atención médica.
- Rendimiento peor con personas parcialmente ocluidas, muy pequeñas en el plano o en condiciones de baja luz.
- No detectan de forma específica sangre, heridas ni restos mortales: solo personas cuyo aspecto general se asocia a daño o muerte.
- Riesgo de generalización deficiente fuera de las condiciones de entrenamiento: el autor reconoce que material con apariencia distinta puede dar resultados peores que los reportados, y que una versión previa entrenada sobre todo con Siria fue descartada por bajo rendimiento.
- Sesgos de dataset: el conjunto principal de evaluación está dominado por caídas (88 de 98 personas heridas), y las etiquetas proceden de un modelo (Claude Sonnet) con doble pasada.
- Licencias mixtas con componente no comercial (CC BY-NC-SA 4.0 y CC BY-NC 4.0) y AGPL-3.0 para YOLO26s y scripts: el uso comercial no está permitido y el copyleft AGPL-3.0 afecta a redistribuciones.
- Advertencia de privacidad: aunque la inferencia es local, los modelos detectan personas; una mala configuración de umbrales puede generar falsos positivos y cubrir contenido inocuo.
- No hay resultados de benchmarks públicos ni evaluación frente a terceros independientes.
- Licencias de los datasets de origen: varias fuentes no indican términos (vídeos de Siria, UCLA Protest, fight/violence, Fall/FallDown, Accident) y otras son solo académicas o no comerciales, lo que limita el reentrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kolenyo/censorama-2
- Herramienta Censorama 2 (Human Rights Center Investigations Lab, UC Berkeley): https://hrcberkeley.github.io/investigations_lab/tools/censorama-2/
- Código de la herramienta (models.js y masks.js): https://github.com/hrcberkeley/investigations_lab/blob/main/tools/censorama-2/models.js
- Dataset CrisisMMD: https://huggingface.co/datasets/QCRI/CrisisMMD
- SAM 2.1 Hiera tiny ONNX (onnx-community): https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
- Modelo base Grounding DINO tiny: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- UCLA Protest Image Dataset: https://github.com/wondonghyeon/protest-detection-violence-estimation
- Dataset AIDER: https://github.com/ckyrkou/AIDER
