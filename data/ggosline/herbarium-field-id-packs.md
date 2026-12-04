# ggosline/herbarium-field-id-packs

## Resumen

Herbarium Field ID Packs es una colección de paquetes de modelos ONNX diseñados para la identificación offline de especies vegetales a partir de imágenes de pliegos de herbario. El autor, ggosline, publica estos packs como componentes del proyecto Herbarium Field ID, una aplicación Android de código abierto orientada a botánicos y personal de campo que necesita identificar especímenes sin conectividad. El modelo base es DINOv3 ViT-L (`vit_large_patch16_dinov3`) a resolución de 640 píxeles, cuantizado a 4 bits (INT4-W4, operador `MatMulNBits`), lo que reduce el peso del pack principal a 232,3 MB.

El problema que resuelve es concreto: clasificar pliegos de herbario entre miles de especies tropicales africanas y, al mismo tiempo, detectar especímenes que no pertenecen a ninguna clase conocida mediante un mecanismo de novedad basado en Relative Mahalanobis Distance (RMD). El pack `megaflora_v1` cubre 7.086 especies, 831 géneros y 72 familias de Ericales, Gentianales, Sapindales, Orchidaceae y helechos y gimnospermas del África tropical.

La relevancia actual radica en su enfoque de despliegue en dispositivo (on-device) sin conexión, con cuantización que el autor declara sin pérdida de precisión frente a FP32 en su benchmark interno, y con un módulo de detección de novedad que reporta una tasa de falsa alarma del 1,7 % sobre 58.805 pliegos reservados. Es un caso poco habitual de modelo de visión especializado, empaquetado para Android y con licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L, `vit_large_patch16_dinov3` (transformer de visión, patch 16, resolución 640 px) |
| Parametros totales | no disponible (el autor no publica el recuento; ViT-L de DINOv3 se sitúa habitualmente en el orden de 300 M, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | INT4-W4 weight-only (`MatMulNBits`) en formato ONNX; se compara contra FP32 |
| Idiomas soportados | no disponible (modelo de imagen; las etiquetas de especie son nombres científicos) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (packs cuantizados); `novelty_pack.bin` y `metadata.json` como artefactos auxiliares |
| Tamano del repo | 0,2 GB |
| Pack principal | `megaflora_v1/`: 232,3 MB |
| Cobertura taxonomica | 7.086 especies, 831 géneros, 72 familias |
| Modulo de novedad | RMD con PCA-256 (Ren et al. 2021), 5,7 MB, baselines mediana/MAD por familia |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de DINOv3 en configuración large con parches de 16 píxeles y entrada a 640 px. DINOv3 es un modelo de representación visual auto-supervisado; el autor no detalla en la model card el procedimiento de ajuste para la tarea de clasificación de especies ni el volumen de imágenes de entrenamiento. Lo que sí se documenta es el proceso de compresión: cuantización de solo pesos a 4 bits con el operador `MatMulNBits` de ONNX Runtime, con una pérdida de precisión declarada de 0,00 puntos porcentuales frente a FP32 sobre un benchmark reservado.

El componente diferencial es el pack de novedad. Se trata de un modelo RMD (Relative Mahalanobis Distance) compacto con reducción PCA a 256 dimensiones, acompañado de baselines robustos de mediana y MAD por familia en `metadata.json`. Este módulo permite rechazar especímenes de especies no vistas en lugar de forzar una asignación a la clase más cercana. El autor reporta una tasa de falsa alarma del 1,7 % sobre 58.805 pliegos reservados y la detección de 4 de 4 pliegos de *Diospyros onanae* no vistos durante el entrenamiento. No se especifican en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset.

## Capacidades

- Clasificación de imágenes de pliegos de herbario entre 7.086 especies de la flora tropical africana cubierta.
- Identificación a nivel de especie, género y familia dentro del ámbito taxonómico del pack.
- Detección de novedad: flag de espécimen fuera de distribución mediante RMD, con baselines por familia.
- Inferencia totalmente offline en dispositivo Android, sin llamadas a servidor.
- Ejecución con cuantización INT4 en ONNX Runtime, orientada a móviles.
- Procesamiento de imágenes a 640 px con el backbone ViT-L de DINOv3.
- No se documentan capacidades de texto, tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Identificación de campo sin cobertura: un botánico fotografía un pliego o espécimen fresco y la app ejecuta el pack ONNX localmente para obtener una predicción de especie entre las 7.086 cubiertas, sin depender de red.
- Triaje de digitalizaciones de herbario: integración del pack en un pipeline de pre-etiquetado que propone especie y familia para cada imagen escaneada, con revisión humana posterior; el flag de novedad ayuda a separar los casos dudosos.
- Control de calidad de bases de datos botánicas: comparar la etiqueta histórica de un pliego con la predicción del modelo para detectar posibles errores de determinación o de transcripción.
- Detección de especímenes atípicos: usar el módulo RMD para marcar pliegos que no encajan en ninguna familia conocida del pack, lo que puede indicar especies raras, mal montadas o fuera del ámbito geográfico previsto.
- Formación y divulgación: aplicación móvil que permite a estudiantes practicar determinación de flora tropical africana con retroalimentación inmediata y sin conexión.
- Despliegue en dispositivos de bajo coste: al pesar 232,3 MB el pack principal y 5,7 MB el de novedad, puede distribuirse en tablets o móviles de gama media usados en inventarios de campo.
- Investigación sobre cuantización: el pack sirve como referencia reproducible de cuantización INT4 weight-only de un ViT-L en ONNX con métricas de pérdida declaradas.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Pérdida de precisión INT4 vs FP32 | 0,00 pt | Benchmark reservado del autor |
| Tasa de falsa alarma del módulo de novedad | 1,7 % | 58.805 pliegos reservados |
| Detección de especies no vistas | 4/4 pliegos | *Diospyros onanae*, fuera de entrenamiento |
| Precisión de clasificación (top-1, top-5) | no disponible | No publicada en la información |
| MMLU, HumanEval, GSM8K | no aplica | Modelo de visión, no de texto |

No se han publicado resultados de benchmarks estándar de clasificación (top-1, top-5, macro-F1) en la información disponible. Los únicos datos numéricos son los del benchmark interno del autor para cuantización y novedad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pack INT4 de 232,3 MB sugiere un consumo de memoria del orden de cientos de MB en dispositivo, pero el autor no publica la cifra.
- GPU recomendadas: el destino declarado es Android con ONNX Runtime; no se especifican GPU de escritorio ni aceleradores concretos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no hay datos publicados de ejecución en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: ONNX Runtime en Android (destino principal); el formato ONNX permite también ejecución en servidor con ONNX Runtime, pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herbarium Field ID Packs (este) | ViT-L DINOv3 + RMD, ONNX INT4 | 7.086 especies, 72 familias | 640 px | CC BY 4.0 | Hugging Face, 0 descargas |
| DINOv3 ViT-L base | ViT auto-supervisado | genérico (sin clases de especie) | no disponible | según versión de DINOv3 | Hugging Face / Meta |
| Modelos de identificación de plantas tipo PlantNet | CNN/ViT especializado | flora global | no disponible | propietaria o restrictiva | API / app |
| CLIP ViT-L | ViT contraste imagen-texto | genérico | 224 px típico | MIT (versión abierta) | Hugging Face |

La comparación es aproximada: no se dispone de cifras de precisión de este pack frente a alternativas, y los modelos genéricos como DINOv3 o CLIP no incluyen clasificador de especies ni módulo de novedad. La ventaja diferencial del pack es el empaquetado offline con cuantización y el rechazo de clases no vistas; su desventaja es la cobertura geográfica limitada al África tropical y la ausencia de métricas públicas de exactitud.

## Limitaciones y advertencias

- Cobertura geográfica y taxonómica restringida: solo flora tropical africana de Ericales, Gentianales, Sapindales, Orchidaceae, helechos y gimnospermas; fuera de ese ámbito las predicciones no son fiables.
- No se publican métricas de precisión de clasificación (top-1, top-5, F1), por lo que no es posible evaluar su exactitud frente a alternativas.
- Riesgo de alucinación taxonómica: el clasificador siempre asigna una de las 7.086 clases si el módulo de novedad no se aplica o no se interpreta correctamente; debe usarse el flag RMD en producción.
- El módulo de novedad se ha validado con un número limitado de especies no vistas (4 pliegos de una sola especie); su generalización a otras especies fuera de distribución es incierta.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (no documentada): posibles desequilibrios por familia, género o calidad de imagen de los pliegos.
- Sin soporte de texto ni multilingüe: las salidas son etiquetas taxonómicas, no descripciones.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar los términos de DINOv3 subyacente y de las imágenes de entrenamiento, no detallados en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.
- No se documentan requisitos de memoria, latencia ni compatibilidad con versiones concretas de ONNX Runtime Android.

## Enlaces

- Hugging Face: https://huggingface.co/ggosline/herbarium-field-id-packs
- Manifest del pack: https://huggingface.co/ggosline/herbarium-field-id-packs/resolve/main/megaflora_v1/manifest.json
- Repositorio de la app Android: https://github.com/ggosline/herbarium-field-id
- Paper de RMD (Ren et al. 2021): no disponible en la información proporcionada
- DINOv3: no disponible en la información proporcionada
