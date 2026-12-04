# ainergiz/veacom-landmarks

## Resumen

VEAcom deformity landmark models es un conjunto de tres grafos ONNX publicados por el autor ainergiz como parte del proyecto VEAcom, un visor de radiografías orientado a la planificación de osteotomías. Los modelos resuelven la detección automática de puntos anatómicos de referencia (landmarks) sobre radiografías de pierna completa (long-leg radiograph) y la lectura de la rotación de la rodilla para el planificador quirúrgico. Se ejecutan localmente, en el ordenador del lector o en el navegador mediante onnxruntime-web, de modo que la imagen clínica nunca abandona el dispositivo.

El paquete se compone de tres archivos: una etapa A que localiza los centros de cadera, rodilla y tobillo de ambas piernas sobre la radiografía completa a 2 mm por píxel, con visibilidad por articulación; una etapa B que refina 26 landmarks con su incertidumbre sobre recortes de 320 × 320 a 0,35 mm por píxel alrededor de esos centros; y un modelo de pose de rodilla para la lectura de rotación del planificador de osteotomía. Los grafos son ONNX de opset 17 en archivo único, con pesos en FP16 y entrada y salida en float32.

La relevancia del modelo es doble: por un lado, aborda una tarea de imagen médica muy específica con un pipeline en dos etapas que combina detección gruesa y refinamiento local; por otro, su diseño de ejecución local y confirmación humana encaja con los requisitos de privacidad y supervisión clínica. La licencia es CC BY 4.0, pero el autor marca explícitamente el modelo como solo para investigación y no apto para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales exportadas a ONNX (backbones Apache 2.0, no especificados) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | Pesos en FP16 (weight-only); entrada y salida en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0, con atribución al proyecto VEAcom |
| Formato de pesos | ONNX, opset 17, archivo único (tres grafos: stage A, stage B y pose de rodilla) |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas secuenciales más un modelo auxiliar de pose. La etapa A procesa la radiografía completa a una resolución de 2 mm por píxel para localizar los centros de cadera, rodilla y tobillo de ambas piernas, emitiendo además una señal de visibilidad por articulación. La etapa B toma recortes de 320 × 320 píxeles a 0,35 mm por píxel centrados en esos puntos y refina 26 landmarks, cada uno con una estimación de incertidumbre. El tercer grafo, `veacom-pose-v3-femto.onnx`, estima la pose de la rodilla para la lectura de rotación del planificador de osteotomía. Los backbones empleados son de licencia Apache 2.0, aunque la model card no detalla su topología concreta.

El entrenamiento se basa en destilación desde un ensemble de cinco profesores entrenado sobre 14 conjuntos de datos. Entre las fuentes citadas figuran radiografías BMPLE (con 69 películas reservadas para la evaluación final), HipRay, PlaTiF, radiografías de rodilla y pelvis de CGMH, y 1.258 radiografías clínicas de consenso estricto. También se incluyen TC de fémur HFValid, los conjuntos KISTI DataON `10.22711/idr/1473` y `1472` (CC BY 4.0), DRR generados a partir de TotalSegmentator y TC de tobillo de Keast, además de TC pediátrica y radiografías pélvicas infantiles. No se especifican el número de tokens ni detalles de RLHF, algo esperable en un modelo de visión.

## Capacidades

- Detección de landmarks anatómicos sobre radiografías de pierna completa en dos etapas (detección gruesa y refinamiento local).
- Localización de los centros de cadera, rodilla y tobillo de ambas piernas con indicación de visibilidad por articulación.
- Refinamiento de 26 landmarks con estimación de incertidumbre por punto.
- Lectura de la rotación de la rodilla para la planificación de osteotomías.
- Ejecución local en el dispositivo del usuario o en el navegador mediante onnxruntime-web, sin envío de la imagen a servidores externos.
- Flujo de confirmación humana: cada sugerencia del modelo permanece como propuesta hasta que el lector la acepta o la corrige.
- Fijación de versiones: VEAcom fija los archivos exactos que utiliza y rechaza cualquier otro.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Planificación de osteotomías: el cirujano carga la radiografía de pierna completa en VEAcom y el pipeline propone los centros articulares y los 26 landmarks; el planificador usa la lectura de rotación de rodilla para calcular los ángulos de corrección. La ventaja es que la imagen no sale del equipo clínico.
- Investigación en imagen médica ortopédica: los grafos sirven como referencia reproducible para estudiar detección de landmarks en radiografías de pierna completa, con una partición de test documentada de 69 películas BMPLE.
- Evaluación de incertidumbre en landmarks: la etapa B emite una estimación de incertidumbre por punto, útil para investigar métodos de rechazo o de revisión humana selectiva en anotación asistida.
- Anotación asistida de datasets: el modelo puede preanotar radiografías y TC/DRR para acelerar el etiquetado, siempre con revisión humana obligatoria dado el carácter de solo investigación.
- Despliegue en navegador para docencia: al ejecutarse con onnxruntime-web, permite demostraciones interactivas de detección de landmarks sin infraestructura de servidor ni cesión de datos de pacientes.
- Integración en visores DICOM de código abierto: el contrato de entrada, decodificación y resultados está documentado en la model card del proyecto, lo que facilita incorporar los grafos a otras herramientas de visualización.
- Comparación de pipelines de destilación: el uso de un ensemble de cinco profesores sobre 14 datasets constituye un caso práctico para estudiar destilación en tareas de regresión de puntos anatómicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la documentación del proyecto VEAcom para consultar los resultados sobre películas reales, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de pesos FP16 y recortes de 320 × 320, la huella debería ser moderada, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el diseño apunta a ejecución en el equipo del lector e incluso en navegador, lo que sugiere que puede funcionar en hardware modesto, pero no se especifica.
- Opciones de despliegue: onnxruntime (escritorio) y onnxruntime-web (navegador); otros runtimes ONNX no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de landmarks en radiografía de pierna completa ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Restricción de uso explícita: el autor marca el modelo como solo para investigación y no apto para uso clínico. No debe emplearse en decisiones diagnósticas o terapéuticas sin validación adicional.
- Licencia CC BY 4.0: permite uso comercial con atribución al proyecto VEAcom, pero los conjuntos de datos de entrenamiento conservan sus propias licencias, lo que puede imponer condiciones adicionales.
- Dependencia de la versión: VEAcom fija los archivos exactos y rechaza cualquier otro, de modo que sustituciones o reexportaciones pueden romper el contrato de entrada y decodificación.
- Incertidumbre y alucinación: la etapa B emite incertidumbre por landmark, pero no se documentan tasas de fallo ni umbrales de rechazo en la información disponible.
- Sesgos: no se documentan sesgos demográficos, aunque la inclusión de datos pediátricos y de varias instituciones sugiere cierta diversidad; no hay análisis publicado al respecto.
- Limitaciones de dominio: el modelo está especializado en radiografías de pierna completa y pose de rodilla; no es un modelo de propósito general ni procesa texto.
- Idiomas: no aplica, al no ser un modelo lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ainergiz/veacom-landmarks
- Repositorio del proyecto VEAcom: https://github.com/veacom-viewer/veacom
- Model card del proyecto (contrato de entradas, decodificación y resultados): https://github.com/veacom-viewer/veacom/blob/main/docs/landmark-model.md
- Conjunto KISTI DataON `10.22711/idr/1473`: https://doi.org/10.22711/idr/1473
- Conjunto KISTI DataON `10.22711/idr/1472`: https://doi.org/10.22711/idr/1472
