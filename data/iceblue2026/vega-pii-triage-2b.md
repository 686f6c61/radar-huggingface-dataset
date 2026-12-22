# Iceblue2026/vega-pii-triage-2b

## Resumen

Vega PII Triage 2B es un modelo ligero de clasificación documental y triaje de información personal identificable (PII) publicado por Iceblue2026. Se construye sobre el backbone Edge-2B (2.000 millones de parámetros) y expone dos cabezas de clasificación ligeras que se ejecutan en un único forward pass: una para reconocer 22 tipos de documento y otra para clasificar fragmentos de texto en cuatro categorías de PII (`person`, `organization`, `address`, `not_pii`).

El modelo está pensado para despliegues en el borde o en entornos privados donde los datos no pueden salir de las instalaciones. Incluye calibración conformal y umbrales de abstención para operar de forma fiable sin conexión, y se distribuye con pesos en ONNX y SafeTensors junto con cabezas en formato NumPy comprimido. Su relevancia actual radica en la combinación de tamaño reducido, soporte de inferencia en CPU y un enfoque de triaje previo al proceso de redacción o revisión de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Edge-2B con puerto adaptativo y dos cabezas TTT ligeras |
| Parametros totales | 2B (backbone Edge-2B); cabezas: 12288 → 128 → 22 y 12288 → 128 → 4 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y SafeTensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`engine.onnx`), SafeTensors (`engine.safetensors`, `port.safetensors`), NPZ para cabezas y estadísticas |

## Arquitectura y entrenamiento

El modelo utiliza el backbone Edge-2B (copyright OpenBMB, Apache 2.0) como extractor de características. Sobre él se aplica un puerto adaptativo (`port.safetensors`, ~16 MiB) que proyecta las características del backbone hacia las tareas, y dos cabezas TTT ligeras implementadas como matrices NumPy: `head_doc_type.npz` (dimensión de características 12288 → capa oculta 128 → 22 clases) y `head_pii_triage.npz` (misma estructura, 4 clases). Un único forward pass produce las salidas de ambas cabezas simultáneamente.

El modelo incorpora calibración conformal ajustada sobre 456 muestras, con umbrales de abstención configurables según el nivel de riesgo (0.05, 0.10 y 0.20). También incluye embeddings de prototipo por clase para el reconocimiento de tipo documental (4096 dimensiones por clase, 24 grupos) y un fichero de referencia dorada (`golden_ttt.json`) con vectores de características y probabilidades esperadas para 8 casos con tolerancia de 1e-3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de tipo documental en 22 clases: `invoice`, `passport`, `driver_license`, `bank_statement`, `tax_form`, `receipt`, `contract`, `resume`, `medical_record`, `insurance_claim`, `purchase_order`, `shipping_label`, `company_registration`, `utility_bill`, `pay_stub`, `business_card`, `id_card`, `birth_certificate`, `marriage_certificate`, `loan_application`, `check` y `letter`.
- Triaje de fragmentos de texto PII en 4 clases: `person`, `organization`, `address` y `not_pii`.
- Inferencia en un único forward pass para ambas tareas.
- Calibración conformal con cobertura controlada (0.9836 a riesgo 0.10; 0.9887 a riesgo 0.05) y umbrales de abstención.
- Soporte de inferencia en CPU y en entornos de borde.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Triaje previo en pipelines de redacción documental: el modelo clasifica fragmentos extraídos como persona, organización, dirección o no PII antes de aplicar reglas de redacción, reduciendo el volumen que debe pasar a revisión humana.
- Clasificación automática de documentos recibidos en un sistema de gestión documental: con 22 clases predefinidas, permite enrutar facturas, contratos, nóminas o pasaportes al flujo correspondiente sin intervención manual.
- Cumplimiento normativo en entornos privados: al ejecutarse en CPU y sin dependencia de servicios externos, puede desplegarse en instalaciones donde los datos personales no pueden salir de las instalaciones (RGPD, PIPL).
- Filtrado previo en procesos de onboarding de clientes: identificación de documentos de identidad, nóminas y formularios fiscales para verificar que el expediente está completo antes de la revisión humana.
- Detección de PII en correos o correspondencia escaneada: el modelo marca fragmentos que contienen nombres, organizaciones o direcciones para su posterior anonimización.
- Control de calidad en digitalización masiva: clasificación de lotes de documentos escaneados para detectar tipos inesperados o mal etiquetados antes de archivarlos.
- Despliegue en dispositivos de borde: al requerir solo inferencia en CPU y ocupar ~55 MiB el motor, puede integrarse en dispositivos con recursos limitados para triaje local sin conexión.

## Benchmarks y rendimiento

| Tarea | Metrica | Valor |
|---|---|---|
| Tipo de documento | Precision en validacion cruzada | 97,37 % (linea base aleatoria 4,55 %) |
| Tipo de documento | Cobertura conformal a riesgo 0,10 / 0,05 | 0,9836 / 0,9887 |
| Tipo de documento | Umbral de abstencion a riesgo 0,05 / 0,10 / 0,20 | 0,5080 / 0,5080 / 0,4143 |
| Triaje PII | Precision en validacion cruzada | 96,36 % (linea base aleatoria 25 %) |
| Triaje PII | Precision en holdout | 94,58 % |

La calibración se ajustó sobre 456 muestras. El autor advierte de que las métricas pueden variar ligeramente según el runtime y el troceado de la entrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El motor del backbone ocupa ~55 MiB en disco y las cabezas ~6,2 MiB cada una, lo que sugiere requisitos de memoria muy reducidos.
- GPU recomendadas: no disponible. El modelo soporta inferencia en CPU.
- Cabe en GPU de consumo: no disponible como dato explícito, pero el tamaño de los ficheros (~55 MiB el motor) indica que es viable en hardware muy modesto.
- Opciones de despliegue: runtime `vegaml` (mencionado por el autor), ONNX Runtime y SafeTensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo pertenece a la categoría de clasificadores ligeros de documentos y PII sobre backbone de 2B, pero no se dispone de datos de alternativas para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El nombre "2B" hace referencia al backbone Edge-2B, no a un modelo de 2B entrenado específicamente para estas tareas.
- Solo soporta inglés; los documentos predominantemente no ingleses o alejados de la distribución de entrenamiento quedan fuera del uso previsto.
- No debe usarse como única base para decisiones de cumplimiento, legales o médicas.
- Las salidas son probabilísticas y no están libres de errores; en contextos con datos personales debe combinarse con revisión humana y cumplir la normativa aplicable (RGPD, PIPL).
- La licencia Apache 2.0 exige mantener la atribución de OpenBMB para los pesos del backbone Edge-2B, según los ficheros `LICENSE` y `NOTICE`.
- El runtime `vegaml` se menciona como acompañante, pero no se detalla su disponibilidad ni su API exacta en la información proporcionada.
- Los nombres de fichero del repositorio deben mantenerse idénticos a los declarados en `vega_config.json` para que el runtime los cargue correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Iceblue2026/vega-pii-triage-2b
