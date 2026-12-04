# -1/Brigalow-QLD-v1

## Resumen

Brigalow (v1) es un modelo de segmentación de imágenes orientado a la detección de pérdida de vegetación leñosa (desmonte) en Queensland, Australia, a partir de imágenes del satélite Sentinel-2. Lo desarrolla Trajectory Labs y se distribuye con licencia Apache-2.0 en formato ONNX. Su objetivo es reproducir el mapa oficial anual de desmonte del programa SLATS (Statewide Landcover and Trees Study) del gobierno de Queensland aproximadamente dos años antes de que dicho mapa se publique, ofreciendo así una alternativa abierta y reproducible para investigadores, grupos conservacionistas y equipos de diligencia debida en cadena de suministro y finanzas.

El modelo aborda un problema de detección de cambios geoespeciales: dado un par de imágenes Sentinel-2 antes y después, genera una máscara de segmentación que indica píxeles con pérdida física de vegetación leñosa. Se apoya en capas auxiliares del estado (extensión leñosa, cicatrices de incendio y cultivos) usadas con la antigüedad que tendrían en el momento real de generación del mapa, aunque también puede ejecutarse únicamente con Sentinel-2. El repositorio ocupa 2,4 GB e incluye pesos ONNX, herramientas de línea de comandos para CPU y mapas estatales completos para 2023-24, 2024-25 y 2025-26.

La relevancia actual radica en que el mapa oficial de SLATS se publica con 22-24 meses de retraso (el de 2023-24 apareció el 3 de agosto de 2026), mientras que el sistema de detección temprana del gobierno no es público. Brigalow cubre ese vacío con una evaluación a nivel estatal y de polígono, dos biorregiones completamente reservadas y un test prospectivo preregistrado y fijado por hash para 2024-25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación de imágenes (detalles específicos no disponibles; entrenada sobre pares antes/después de Sentinel-2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, ejecutable en CPU) |
| Idiomas soportados | en (documentación y etiquetas en inglés) |
| Licencia | Apache-2.0 (pesos y código); mapas bajo CC BY 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna exacta (número de capas, tipo de backbone ni mecanismo de atención). Se sabe que el modelo procesa pares de imágenes Sentinel-2 antes y después para producir una máscara de cambio, y que puede incorporar opcionalmente capas estatales auxiliares: extensión de vegetación leñosa, cicatrices de incendio y capas de cultivos, utilizadas con la antigüedad que tendrían en el momento real de generación del mapa. El modelo también puede funcionar únicamente con Sentinel-2, aunque con menor rendimiento.

El entrenamiento se realizó contra los polígonos oficiales de desmonte de SLATS. Los pesos, la calibración de probabilidades (12,8 millones de píxeles entre 2019 y 2023, incluyendo la sequía de 2019-20) y los umbrales de alerta se fijaron exclusivamente con datos de 2023 o anteriores. Las biorregiones de Mulga Lands y Desert Uplands (5.023 polígonos) se excluyeron de todo el entrenamiento y calibración, sirviendo como conjunto de evaluación reservado. El modelo se ejecutó una sola vez sobre las 250 teselas Sentinel-2 de Queensland (99,98% de la superficie terrestre) y se evaluó contra 27.543 polígonos de desmonte de 1 ha o más (274.606 ha). No se especifica en la información disponible si hubo RLHF, DPO ni otras técnicas de alineación, algo esperable al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Segmentación de imágenes de teledetección para detección de cambios (pérdida de vegetación leñosa).
- Detección de desmonte a nivel de píxel y de polígono con umbrales de probabilidad configurables (modo "main" con p≥0,398 y modo "candidates" con p≥0,046).
- Funcionamiento con pares de imágenes Sentinel-2 antes/después.
- Integración opcional de capas auxiliares estatales (extensión leñosa, cicatrices de incendio, cultivos).
- Modo "immediate" sin cicatrices de incendio del año en curso, para escenarios de menor latencia.
- Ejecución en CPU mediante herramienta de línea de comandos sobre cualquier área de Queensland.
- Generación de mapas estatales completos reproducibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y geoespecial.

## Casos de uso

- Monitorización de deforestación por organizaciones conservacionistas: el modelo genera mapas estatales de pérdida de vegetación leñosa con aproximadamente dos años de antelación respecto a SLATS, permitiendo detectar focos de desmonte mientras el mapa oficial aún no existe.
- Diligencia debida en cadena de suministro: empresas y auditores pueden verificar si una parcela concreta de Queensland ha sufrido pérdida de vegetación reciente, usando el modo "candidates" (recall del 94,0%) para priorizar inspecciones manuales sobre las alertas de mayor probabilidad.
- Investigación académica en teledetección: el modelo sirve como referencia reproducible y de pesos abiertos para comparar metodologías de detección de cambios con Sentinel-2, con evaluación a nivel de polígono y biorregiones reservadas documentadas.
- Análisis financiero y de riesgo de cartera: fondos e instituciones pueden evaluar la exposición de activos agrícolas o forestales en Queensland a riesgos de cumplimiento ambiental antes de que se publiquen los datos oficiales.
- Verificación de alertas de cumplimiento: el modo "immediate" (sin cicatrices de incendio del año en curso) permite generar alertas con menor latencia, útiles para equipos que necesitan señales tempranas aunque con menor precisión.
- Despliegue en entornos sin GPU: al distribuirse en ONNX y ejecutarse en CPU mediante línea de comandos, el modelo puede integrarse en pipelines de análisis geoespecial en servidores sin aceleradores hardware.
- Generación de series temporales de cambio: con mapas para 2023-24, 2024-25 y 2025-26, permite construir series plurianuales de pérdida de vegetación por biorregión o tesela.

## Benchmarks y rendimiento

Resultados sobre SLATS 2023-24, evaluados sobre 250 teselas y 27.543 polígonos de 1 ha o más (274.606 ha), con Mulga Lands y Desert Uplands reservadas:

| Capa | Recall polígonos ≥1 ha (≥30% píxeles) | Recall ≥5 ha | Recall ponderado por área | Precisión, tolerancia 20 m + ventana 2 años | Precisión estricta mismo año | Precisión píxel exacto, 2 años | Área alertada |
|---|---|---|---|---|---|---|---|
| Mapa principal (`alerts`, p≥0,398) | 76,2% [73,9–78,2] | 82,1% | 84,9% | 88,8% [86,8–90,4] | 80,5% | 78,0% | 297.334 ha (1,08× SLATS) |
| Candidatos (`candidates`, p≥0,046) | 94,0% [93,2–94,7] | 94,5% | 95,9% | 55,7% [49,1–61,8] | 46,3% | 42,4% | 746.641 ha |
| Modo inmediato (sin cicatrices de incendio del año), principal | 73,9% | 81,2% | 84,0% | 88,8% [86,3–90,7] | 80,8% | 78,8% | 286.962 ha |
| Modo inmediato, candidatos | 94,2% | 94,9% | 95,9% | 51,7% [45,6–57,4] | 42,8% | 39,4% | 811.398 ha |
| Solo Sentinel-2 (sin capas estatales), candidatos | 87,1% | 91,7% | 93,7% | 49,0% [45,1–52,7] | 46,3% | 36,4% | 696.405 ha |
| Solo Sentinel-2, principal | 47,5% | 61,2% | 67,8% | 75,7% [71,6–79,2] | 73,1% | 66,4% | 214.326 ha |

La columna de precisión principal es la más generosa: cuenta un píxel alertado como correcto si está a 20 m (un píxel) o menos de un polígono SLATS 2023-24, o sobre desmonte SLATS 2022-23. Las columnas estricta y de píxel exacto eliminan cada tolerancia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo se distribuye en ONNX y está diseñado para ejecutarse en CPU.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU consumer: previsiblemente sí al ejecutarse en CPU, aunque no se detallan los requisitos exactos.
- Opciones de despliegue: ONNX Runtime en CPU mediante la herramienta de línea de comandos incluida en el repositorio; también existe una demo interactiva offline en un único archivo HTML con 16 sitios de Queensland.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Entorno | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Brigalow (v1) | Queensland, Australia | Segmentación profunda sobre pares Sentinel-2 contra etiquetas SLATS | Apache-2.0 (pesos), CC BY 4.0 (mapas) | Pesos abiertos ONNX, mapas estatales completos |
| Backman, Wood y Roff (NSW Government, IEEE TGRS 64, 2026) | Nueva Gales del Sur, Australia | CNN siamesa sobre etiquetas estilo SLATS, mismo año 2023-24 reservado | no disponible | No se indica disponibilidad de pesos abiertos |
| Modelos entrenados sobre PRODES (Brasil) | Amazonía brasileña | Redes profundas sobre el mapa oficial PRODES desde ~2019 | no disponible | no disponible |

Brigalow se posiciona como el primer modelo de pesos abiertos (Apache-2.0) para desmonte leñoso australiano, con mapas estatales completos y un test prospectivo preregistrado, según la propia model card. No se dispone de datos comparativos de rendimiento numérico con los modelos citados.

## Limitaciones y advertencias

- Brigalow mapea pérdida física de vegetación leñosa a partir de imágenes de satélite; no es un mapa oficial del gobierno de Queensland y no emite juicios sobre tenencia de la tierra, permisos, exenciones o legalidad.
- Las alertas individuales deben verificarse contra imágenes antes de actuar sobre ellas.
- El modelo se entrenó y calibró exclusivamente con datos de 2023 o anteriores; su comportamiento sobre años posteriores se valida mediante el test prospectivo preregistrado, aún no puntuado.
- Dos biorregiones (Mulga Lands y Desert Uplands) quedaron fuera de entrenamiento y calibración, por lo que su rendimiento en esas zonas puede diferir del global.
- El rendimiento cae notablemente sin capas estatales auxiliares: el recall del mapa principal baja al 47,5% en modo solo Sentinel-2.
- El modo "candidates" prioriza recall (94,0%) a costa de precisión (55,7% con tolerancia), generando un área alertada de 746.641 ha frente a las 274.606 ha reales.
- No se detallan sesgos conocidos ni tasas de alucinación (no aplica en el sentido generativo, pero sí falsos positivos en la detección).
- La documentación y las etiquetas están únicamente en inglés.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia Apache-2.0; los mapas derivados quedan bajo CC BY 4.0.
- No se dispone de información sobre la arquitectura interna, parámetros totales ni requisitos de hardware, lo que limita la evaluación técnica previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/-1/Brigalow-QLD-v1
- Trajectory Labs: https://trajectorylabs.com.au
- Paper de referencia (Backman, Wood y Roff, IEEE TGRS 64, 2026): https://arxiv.org/abs/2608.26489
- Guía en lenguaje llano: PLAIN_LANGUAGE_GUIDE.md (en el repositorio)
- Informe técnico: TECHNICAL_REPORT.md (en el repositorio)
- Demo interactiva offline: demo/index.html (en el repositorio)
- Tabla completa de resultados estatales: results/final/results_statewide.md (en el repositorio)
- Test prospectivo y preregistro: docs/PREREGISTRATION.md (en el repositorio)
