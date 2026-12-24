# Believer-cell/Kynox-AI-1.0

## Resumen

Kynox AI 1.0 es un ensamblado enrutado (*routed ensemble*) de modelos de imagen médica desarrollado por el usuario Believer-cell y publicado en Hugging Face bajo la librería `kynox`. No es un único checkpoint denso, sino una configuración de codificadores (*encoders*), votantes (*voters*) y redactores (*writers*) con rutas safetensors basadas en roles, un índice explícito y un router que carga únicamente las modalidades que necesita cada estudio (rayos X, CT, MRI, PET, ecografía y neuroimagen).

El repositorio registra 229,6B de parámetros en 45 componentes únicos (34 encoders, 10 voters y 2 writers), con unos 114B servidos por petición según la modalidad enrutada. El router se ejecuta en CPU y lee píxeles y metadatos DICOM para seleccionar el corte de modalidad; solo los pesos enrutados se materializan en memoria.

Es relevante ahora porque propone un patrón de orquestación multi-modelo para salud con trazabilidad de licencias upstream (`indexes/weight_manifest.json`) y segregación de roles, aunque el propio autor advierte de que es un andamiaje de investigación: no contiene pesos propios y no reclama precisión hasta disponer de un benchmark etiquetado y estratificado por paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado enrutado (routed ensemble) de encoders, voters y writers; no es una red neuronal única fusionada |
| Parametros totales | 229,6B registrados / 45 componentes únicos |
| Parametros activos | ~114B servidos por petición (según modalidad enrutada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoders), INT4/FP8 (voters), BF16 (writers) |
| Idiomas soportados | no disponible |
| Licencia | other (`mixed-upstream`; cada peso conserva su licencia de origen) |
| Formato de pesos | safetensors (encoders también en ONNX/PyTorch) |

Otros datos del repositorio: 34 slots de encoder, 10 voters, 2 writers y 6 cabezas de percepción. Tamaño del repo: 331,2 GB. Descargas: 0. Likes: 0.

## Arquitectura y entrenamiento

El sistema organiza los pesos por rol y no por carpeta de proveedor: `weights/encoders/<modalidad>-encoders-01.safetensors`, `weights/detection/ct-perception-01.safetensors`, `weights/vision_language/ct-vision_language-01.safetensors` y `weights/language/ct-writer-01.safetensors`. Un router ligero en CPU lee los píxeles o los metadatos DICOM, determina la modalidad (X-ray, CT, MRI, PET, Ultrasound, Neuro imaging) y activa la porción correspondiente del ensamblado; el resto de pesos permanece en frío. La agregación, la selección de modalidad y el cálculo de confianza viven en `inference/routing`, `inference/aggregation`, `inference/modality_selection` y `inference/confidence`.

El autor es explícito en que se trata de un ensamblado de arquitecturas heterogéneas y que no puede tensor-promediarse; un `AutoModel.from_pretrained` convencional no lo orquesta. Los pesos no se almacenan como artefacto propio: `scripts/copy_weights.py` los copia en servidor desde sus releases oficiales y `indexes/weight_manifest.json` mantiene la procedencia y licencia de cada fuente, marcando `requires_approval` en los pesos NC o con acceso restringido. No se han publicado datos sobre composición del dataset de entrenamiento, número de tokens ni uso de RLHF o DPO.

## Capacidades

- Procesamiento multimodal de imagen médica: rayos X, CT, MRI, PET, ecografía y neuroimagen.
- Cabezas de percepción para segmentación, clasificación y detección (6 heads registradas).
- Componentes de visión-lenguaje (10 voters) que emiten juicios sobre el estudio.
- Componentes de lenguaje (2 writers) que generan el texto final del informe.
- Enrutado dinámico por modalidad con selección explícita de la porción del ensamblado que se carga.
- Calculo de confianza y agregación de votos como parte del propio modelo.
- Ejecución con runtimes diferenciados: PyTorch/ONNX para encoders y vLLM para voters y writers.
- No se especifican capacidades de tool calling, agentes ni idiomas soportados.

## Casos de uso

- Triage radiológico multmodalidad: el router lee el DICOM de la petición y activa solo los encoders de la modalidad detectada (por ejemplo, CT frente a MRI), evitando cargar los 229,6B completos en cada estudio.
- Detección asistida de hallazgos: los encoders de `<modalidad>-perception` se utilizan para detección y segmentación, y los voters de visión-lenguaje priorizan las regiones candidatas antes de emitir el informe.
- Generación de borradores de informe radiológico: los writers de lenguaje producen el texto estructurado a partir de las salidas de los voters, manteniendo separada la fase de percepción de la fase de redacción.
- Investigación en ensamblados médicos: el repositorio separa `evaluation/benchmarks` y `evaluation/validation` con manifold de licencias, lo que facilita reproducir experimentos con trazabilidad de origen.
- Orquestación con vLLM: los voters (INT4/FP8) y los writers (BF16) pueden desplegarse en vLLM como servicios independientes, mientras los encoders corren en ONNX/PyTorch, permitiendo escalado selectivo por modalidad.
- Auditoría de licencias en entornos clínicos: `weight_manifest.json` permite identificar qué componentes upstream requieren aprobación (NC/gated) antes de desplegar una combinación concreta.
- Prototipado de flujos de confianza: el módulo `inference/confidence` devuelve puntuaciones que pueden usarse para enrutar casos ambiguos a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que "no se reclama precisión" hasta ejecutar un benchmark etiquetado y estratificado por paciente, y que las diez pruebas de humo servidas en la documentación solo verifican la plomería.

## Requisitos de hardware

- VRAM estimada: ~114B parámetros activos por petición según modalidad; con voters en INT4/FP8 y writers en BF16, la huella efectiva depende de los componentes enrutados, pero el repositorio ocupa 331,2 GB en disco.
- GPU recomendadas: no disponibles (el autor no fija mínimos). Dado el volumen de parámetros activos por petición, un despliegue serio requiere nodos multi-GPU tipo A100/H100 de 80 GB.
- GPU de consumo: no cabe en una única GPU de gama consumer para las porciones completas; el diseño fragmentado permitiría, en teoría, ejecutar componentes parciales, pero no está documentado.
- Runtimes: PyTorch y ONNX para encoders, vLLM para voters y writers, router en CPU.
- Latencia y throughput: no disponibles. La copia de pesos funciona en servidor cuando origen y destino comparten región de almacenamiento de HF; si no, el script recurre a transferencia local.

## Comparativa con modelos similares

No disponible. El repositorio no identifica los modelos upstream concretos que componen el ensamblado y no se han publicado comparativas frente a sistemas de imagen médica comparables.

## Limitaciones y advertencias

- El autor indica de forma explícita que es un ensamblado enrutado y no una red única: un `AutoModel.from_pretrained` no lo orquesta; el router y la agregación forman parte del modelo.
- El repositorio es un andamiaje: no se incluyen pesos en el commit y las copias provienen de releases oficiales externos.
- Las diez pruebas de humo no demuestran precisión; cualquier uso clínico requiere un benchmark etiquetado y estratificado por paciente.
- Licencia `other` con nombre `mixed-upstream`: cada componente conserva su licencia de origen y los pesos NC o con acceso restringido aparecen marcadas como `requires_approval`. Revisar `LICENSES/` y `weight_manifest.json` antes de cualquier uso comercial.
- Uso declarado solo para investigación; no está validado como dispositivo médico.
- Sin información sobre sesgos, idiomas soportados, contexto admitido ni latentes de alucinación en la generate de informes.
- Repositorio sin descargas ni likes en la fecha de publicación; ecosistema de validación mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Believer-cell/Kynox-AI-1.0
- Repositorio de peso referenciado en el script de copia: https://huggingface.co/treasurenleanya/kynox-ai-ensemble
- No se han encontrado papers, blogs, demos ni otras referencias en la información disponible.
